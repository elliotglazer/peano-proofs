"""Direct finite image checks for SmallImages.md. The arguments are input paths.
python -B -X utf8 small_images.py eights.json rank-data.json words.json
The checker uses no group library or externally named group properties.
"""
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

DIGESTS = (
    '5d3a69d9b29b60a8b900ad3c90763c12c2dfe394e6e8b826e1a1178e5a1ce75a',
    'dbcfd6ae9155a36900767df33b5a40d34851183703c76390785a647efbe5727d',
    '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198',
)
# index, name, involution seed (take the half-order power), pair positions,
# product order, class of the third involution and its position in that class.
# The second entry of the pair is always in the same class as the first.
CHOICES = [
    (0, 'M11', 'ab', 0, 3, 5, -1, 10),
    (1, 'M12', 'b', 0, 2, 5, -1, 197),
    (2, 'M22', 'aaB', 0, 6, 5, -1, 202),
    (3, 'M23', 'a', 0, 1, 6, -1, 3646),
    (4, 'M24', 'abababb', 1, 2, 11, -1, 27670),
    (5, 'J1', 'a', 0, 58, 7, -1, 788),
    (6, 'J2', 'bbbbaabbbb', 0, 24, 7, 0, 1577),
    (9, 'HS', 'a', 1, 21, 7, -1, 6311),
    (10, 'McL', 'a', 0, 1, 5, -1, 13268),
]
# Same two images as IV.22.3. No coset enumeration is repeated here.
M11 = [[3,4,9,8,7,0,5,10,1,6,2], [7,5,8,6,3,4,9,2,1,10,0]]
START = [0,1,0,0,1,1,0,0,0,0,2,2,1,0,0,0,2,1,0,0,1]


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def reject(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise AssertionError('invalid data accepted')


def load(path, expected):
    data = Path(path).read_bytes()
    require(sha256(data).hexdigest() == expected, 'input digest')
    return json.loads(data)


def matrix_data(rec):
    n, p = rec['n'], rec['p']
    require((n, p) in [(7,11), (14,5), (20,2), (21,3)], 'matrix type')
    bits = (p-1).bit_length()
    out = []
    for word in rec['out']:
        raw = base64.b64decode(word, validate=True)
        a = int.from_bytes(raw, 'little')
        require(len(raw) == (n*n*bits+7)//8 and a < 1 << (n*n*bits), 'padding')
        entries = [(a >> (j*bits)) & ((1 << bits)-1) for j in range(n*n)]
        require(max(entries) < p, 'entry')
        out.append(np.array(entries, dtype='<i2').reshape(n,n))
    return n, p, out


def projective(rec):
    n, p, mats = matrix_data(rec)
    require((n, p) == (21, 3), 'projective seed')
    def norm(v):
        nonzero = v[v != 0]
        require(len(nonzero), 'zero point')
        return (v * pow(int(nonzero[0]), -1, p)) % p
    seed = norm(np.array(START, dtype='<i2'))
    pts = [seed]
    seen = {seed.tobytes(): 0}
    rows = [[] for _ in mats]
    for v in pts:
        for j, m in enumerate(mats):
            w = norm((m @ v) % p)
            key = w.tobytes()
            if key not in seen:
                seen[key] = len(pts)
                pts.append(w)
                require(len(pts) <= 275, 'too many points')
            rows[j].append(seen[key])
    require(len(pts) == 275, 'point count')
    return rows


def operations(name, first, second):
    if name in ('J1', 'J2', 'HS'):
        n, p, mats = matrix_data(first[name])
        # Each dot product is nonnegative and at most 7*10^2 = 700.
        def view(w):
            return np.frombuffer(w, dtype='<i2').reshape(n,n)
        def mul(u,v):
            return ((view(u) @ view(v)) % p).astype('<i2', copy=False).tobytes()
        one = np.eye(n, dtype='<i2').tobytes()
        return one, mul, tuple(m.tobytes() for m in mats)
    if name == 'McL':
        rows = projective(second['groups'][name])
    else:
        rows = M11 if name == 'M11' else first[name]['perms']
    n = len(rows[0])
    require(all(sorted(row) == list(range(n)) for row in rows), 'permutation')
    if n <= 256:
        pad = bytes(256-n)
        return bytes(range(n)), lambda u,v: v.translate(u+pad), tuple(map(bytes, rows))
    def mul(u,v):
        return np.frombuffer(u,dtype='<i2')[np.frombuffer(v,dtype='<i2')].tobytes()
    return np.arange(n,dtype='<i2').tobytes(), mul, tuple(
        np.array(row,dtype='<i2').tobytes() for row in rows)


def order(x):
    y = x
    for j in range(1, 65):
        if y == one:
            return j
        y = mul(y, x)
    raise ValueError('order over 64 or nonunit')


def power(x, j):
    v = one
    for _ in range(j):
        v = mul(v, x)
    return v


def inv(x):
    return power(x, order(x)-1)


def evaluate(word, letters):
    v = one
    for j in word:
        v = mul(v, letters[j])
    return v


def check_tuple(gens, row):
    a, b = gens
    require(row['generators'] == 2 and mul(a,b) != mul(b,a), 'two noncommuting images')
    letters = [a,inv(a),b,inv(b)]
    for j in range(4):
        require(mul(letters[j], letters[j ^ 1]) == one, 'inverse')
    for word in row['words']:
        require(all(j in range(4) for j in word) and evaluate(word, letters) == one,
                'relator')
    return letters


def conjugate(h, v, ih):
    return mul(mul(h,v), ih)


def orbit(x, gens, transport=False, limit=None):
    # Left conjugation. A transporter T_y has T_y x T_y^-1 = y.
    symbols = [(h, inv(h)) for h in gens]
    tr = {x: (one,one)}
    queue = [x]
    for y in queue:
        for h, ih in symbols:
            z = conjugate(h, y, ih)
            if z not in tr:
                if transport:
                    t, it = tr[y]
                    tr[z] = mul(h,t), mul(it,ih)
                else:
                    tr[z] = None
                queue.append(z)
                require(len(queue) < 100000, 'orbit cap')
                if limit is not None and len(queue) > limit:
                    return queue, None
    return queue, tr


def closure(stream):
    gens = []
    members = {one}
    for s in stream:
        if s in members:
            continue
        gens.append(s)
        queue = list(members)
        for u in queue:
            for h in gens:
                v = mul(u,h)
                if v not in members:
                    members.add(v)
                    queue.append(v)
                    require(len(members) < 50000, 'centralizer cap')
    return gens, members


def centralizer(x, gens):
    orb, tr = orbit(x, gens, transport=True)
    def schreier():
        for h in gens:
            ih = inv(h)
            for y, (ty, _) in tr.items():
                z = conjugate(h,y,ih)
                yield mul(mul(tr[z][1], h), ty)
    cg, c = closure(schreier())
    require(all(mul(h,x) == mul(x,h) for h in cg), 'Schreier check')
    return orb, cg, c


def classes(pool, gens):
    visited = set()
    for x in pool:
        if x not in visited:
            orb, _ = orbit(x, gens)
            require(visited.isdisjoint(orb), 'overlap')
            visited.update(orb)
            yield orb
    require(len(visited) == len(pool), 'class coverage')


def cover_involutions(seed, gens):
    require(order(seed) == 2, 'bad seed')
    result = [centralizer(seed, gens)]
    known = set(result[0][0])
    # Discover only what we need. Coverage is checked at an odd orbit below.
    for y in sorted(result[0][2]):
        if y != one and mul(y,y) == one and y not in known:
            entry = centralizer(y, gens)
            require(known.isdisjoint(entry[0]), 'involution overlap')
            known.update(entry[0])
            result.append(entry)
    sizes = [len(v) * len(c) for v, _, c in result]
    require(len(set(sizes)) == 1, 'group order')
    require(len(set(len(c) for _, _, c in result)) == len(result), 'class label')
    odd_orbits = [c for v, _, c in result if len(v) % 2]
    require(odd_orbits, 'no odd orbit')
    for c in odd_orbits:
        require(all(y == one or mul(y,y) != one or y in known for y in c),
                'uncovered involution')
    return sizes[0], result


def odd_check(cg, c):
    m = len(c)
    while m % 2 == 0:
        m //= 2
    odd = []
    threes = []
    for cl in classes(c, cg):
        h = cl[0]
        o = order(h)
        if o == 3:
            threes.append(h)
        if o > 1 and o % 2:
            odd.append(len(cl))
    possible = {1}
    for size in odd:
        possible |= {k+size for k in possible if k+size <= m}
    require(all(m % k for k in possible if k > 1), 'odd escape')
    return sorted(odd), threes

def compare_signature(x, y, z, pool):
    # Each w(x,y,z) has a specified order. Retain every possible substitute
    # for z satisfying these necessary equalities.
    xy = mul(x,y)
    bound = [x, y, xy]
    for _ in range(4):
        bound.append(mul(x,xy))
        xy = mul(xy,mul(x,y))
        bound.append(xy)
    sizes = []
    keep = pool
    for h in bound:
        o = order(mul(h,z))
        keep = [k for k in keep if order(mul(h,k)) == o]
        sizes.append(len(keep))
    for w in ('xzyz', 'xzxyz', 'xyxzyz'):
        def test(k):
            return order(evaluate(w, dict(x=x,y=y,z=k)))
        o = test(z)
        keep = [k for k in keep if test(k) == o]
        sizes.append(len(keep))
    return keep, sizes


def triple_check(total, result, triple):
    x, y, z = triple
    require(len(set(triple)) == 3, 'repeated involution')
    orbit_x, _, subgroup = centralizer(x, triple)
    require(len(orbit_x) * len(subgroup) == total, 'nongenerating triple')
    require(set(orbit_x) == set(result), 'different x-orbit')
    return orbit_x


def outer_test(total, result, choice):
    ci, j, m, zi, k = choice
    cl, cg, c = result[ci]
    pool = result[zi][0]
    x, y, z = cl[0], cl[j], pool[k]
    require(order(mul(x,y)) == m, 'wrong pair order')
    admissible = [b for b in cl if order(mul(x,b)) == m]
    actual, _ = orbit(y, cg)
    require(set(admissible) == set(actual), 'not one pair orbit')
    d, rem = divmod(len(c),len(actual))
    require(rem == 0, 'stabilizer')
    keep, counts = compare_signature(x, y, z, pool)
    require(z in keep and len(keep) in (d,2*d), 'outer bound')
    orb = triple_check(total, cl, (x,y,z))
    print('  pair', len(cl), len(actual), d, 'third', *counts, 'Out<=', len(keep)//d)
    return len(keep)//d, (x, y, z, d, keep, orb)


def mcl_fixed(info, entry):
    x, y, z, d, keep, source = info
    cl, cg, c = entry
    inner = {conjugate(h,z,inv(h)) for h in c if mul(h,y) == mul(y,h)}
    require(len(inner) == d and inner <= set(keep), 'pair stabilizer images')
    w = next(k for k in keep if k not in inner)
    target = orbit(x, (x,y,w))[0]
    require(len(source) == len(target), 'outer action width')
    tau = dict(zip(source,target))
    fixed_set = [u for u in cl if u in c]
    r = {u:i for i,u in enumerate(fixed_set)}
    n = len(fixed_set)
    require(n <= 256, 'restricted action degree')
    def images(fn):
        row = bytes(r[fn(u)] for u in fixed_set)
        require(len(set(row)) == n, 'not a permutation')
        return row
    first = images(tau.__getitem__)
    alphabet = []
    for k in cg:
        ik = inv(k)
        alphabet.append(images(lambda u: conjugate(k,u,ik)) + bytes(256-n))
    queue, seen = [first], {first}
    for arr in queue:
        for letter in alphabet:
            v = arr.translate(letter)
            if v not in seen:
                seen.add(v)
                queue.append(v)
                require(len(queue) <= len(c), 'restriction count')
    limit = max(sum(i == j for i,j in enumerate(v)) for v in queue)
    require(limit < 43, 'possible four-transposition centralizer')
    print('  restricted maps', n, len(seen), 'fixed<=', limit)


def alternating(total, result, gens, threes, out_bound, info):
    for _, _, c in result:
        if len(c) >= 40320:
            require(len(result) == 1 and len(c) == 40320, 'inner case not settled')
    if out_bound == 1 or total % 20160:
        print('  no large outer case by order')
    elif len(result[0][2]) == 40320:
        mcl_fixed(info, result[0])
    else:
        # Partial conjugation orbit of every relevant 3-class is enough.
        for h in threes:
            seen = orbit(h, gens, limit=total//2880)[0]
            require(2880 * len(seen) > total, 'possible 3-cycle centralizer')
        print('  three-cycle test', len(threes), 'centralizer<2880')



def five_example(gens):
    # The subgroup test in Nine.md for s=5 really can occur.
    a,b = gens
    t = power(mul(a,b),3)
    _, _, c = centralizer(t,gens)
    require(len(c) == 240 and order(a) == 5, 'five-point case')
    u = bytes([1,0,3,2,6,7,4,5,9,8,11,10])
    v = bytes([0,8,3,4,5,7,6,2,9,10,11,1])
    h = bytes([0,1,11,10,7,6,5,4,8,9,3,2])
    require(u in c and v in c, 'missing S5 pair')
    start = bytes(range(5))
    words = {start:one}
    queue = [start]
    for x in queue:
        for y,k in [(bytes([1,0,2,3,4]),u), (bytes([1,2,3,4,0]),v)]:
            z = bytes(y[i] for i in x)
            w = mul(k,words[x])
            if z not in words:
                words[z] = w
                queue.append(z)
            require(words[z] == w, 'S5 product')
    require(len(set(words.values())) == 120 and t not in words.values(), 'S5 image')
    double = words[bytes([1,0,3,2,4])]
    require(mul(h,double) == mul(double,h) and mul(h,t) == mul(mul(t,double),h),
            'interchange')
    group = {one}
    queue = [one]
    for x in queue:
        for k in gens:
            y = mul(k,x)
            if y not in group:
                group.add(y)
                queue.append(y)
                require(len(queue) <= 95040, 'group growth')
    require(len(group) == 95040 and h in group, 'order or interchange membership')
    sizes = sorted(len(cl) for cl in classes(queue,gens) if cl[0] != one)
    sums = {1}
    for k in sizes:
        sums |= {r+k for r in sums}
    require(sorted(len(group)//s for s in sums if len(group) % s == 0)
            == [1,2,3,95040], 'possible normal subgroup index')
    print('  five-point example', len(c), len(words), 'class sizes', *sizes)


def verify(record, source, second, words):
    global one, mul
    i, name, seed, *choice = record
    row = words[i]
    require(row['name'] == name, 'row mismatch')
    one, mul, gens = operations(name, source, second)
    letters = check_tuple(gens,row)
    h = evaluate(seed,dict(zip('aAbB',letters)))
    seed_element = power(h,order(h)//2)
    total, result = cover_involutions(seed_element,gens)
    print(name, i, 'order',total, flush=True)
    threes = []
    for cl, cg, c in result:
        odd, t = odd_check(cg,c)
        print('  involution', len(cl), len(c), 'odd', *odd, flush=True)
        threes.extend(t)
    bound, info = outer_test(total,result,choice)
    alternating(total,result,gens,threes,bound,info)
    if name == 'M12':
        five_example(gens)
    if name == 'M11':
        reject(check_tuple,(one,one),row)
        reject(check_tuple,gens,dict(generators=2,words=[[0]]))
        reject(cover_involutions,one,gens)
        reject(triple_check,total,result[0][0],(seed_element,)*3)
        reject(outer_test,total,result,[0,3,2,0,10])
        # A real odd normal subgroup must fail. Centralizer of the
        # involution in an order-six cyclic group is the group itself.
        y = next(v for v in result[0][2] if order(v) == 6)
        reject(odd_check,*closure([y]))


def main(paths):
    require(len(paths) == 3, 'expected three data files')
    first, second, raw = [load(f,d) for f,d in zip(paths,DIGESTS)]
    for entry in CHOICES:
        verify(entry,first,second,raw['rows'])
    print('PASS', len(CHOICES), 'images and negative controls')


if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n')
    main(sys.argv[1:])
