"""Additional local tests at position 23. See Local23.md for proofs."""
from collections import Counter
from functools import reduce
from operator import xor
from check import ONE, check, generators, invert, mul, order, read, reject, table, times, word
from simple import STAB, V, independent


def tr(a):
    return tuple(sum(b for b, r in zip(ONE, a) if r & x) for x in ONE)


def power(x, n):
    return word([x], [0]*n)


def conjugate(x, y):
    return mul(mul(invert(y), x), y)


def elements(g):
    indices = {i: m for k, x in enumerate(g, 1) for i, m in [(k, x), (-k, invert(x))]}
    spec = read('B7/data/sporadic.json',
                '72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75')
    z, h = [word(indices, w) for w in spec['Th']['std']]
    order(z, 2)
    x, y = mul(z, h), mul(z, mul(h, h))
    p, q = word([x, y], [0, 0, 1]), word([x, y], [0, 0, 0, 1, 0, 1, 1])
    def delta(u):
        return mul(invert(mul(u, z)), mul(z, u))
    j, k = power(delta(q), 14), mul(mul(z, p), power(delta(p), 9))
    order(j, 2)
    order(k, 6)
    check(mul(z, j) == mul(j, z) and mul(z, k) == mul(k, z), 'centralization')
    return z, h, j, k


def extraspecial(z, j, k):
    e = power(mul(j, k), 6)
    labels = ['', 'j', 'k', 'kj', 'kk', 'kjk', 'kkj', 'kjkj']
    basis = [conjugate(e, word({'j': j, 'k': k}, w)) for w in labels]
    elements = [ONE]
    for x in basis+[z]:
        order(x, 2)
        elements += [mul(y, x) for y in elements]
    index = {x: i for i, x in enumerate(elements)}
    check(len(index) == 512, 'extraspecial size')
    masks = []
    for i, x in enumerate(basis):
        a = 0
        for s, y in enumerate(basis[:i]):
            h = index[mul(x, y)] ^ ((1 << i)+(1 << s))
            check(h in (0, 256), 'commutation')
            if h:
                a += 1 << s
        masks.append(a)
    def prod(x, y):
        b = sum((x >> i & 1)*(y & m).bit_count() for i, m in enumerate(masks))
        return x ^ y ^ ((b & 1) << 8)
    t = [[prod(x, y) for y in range(512)] for x in range(512)]
    check(all(any(t[i][x] != t[x][i] for x in ONE[:8])
              for i in range(1, 256)), 'bilinear radical')
    check(sum(t[x][x] == 0 for x in range(1, 256)) == 135, 'quadratic type')
    action = [[index[conjugate(x, s)] for x in basis] for s in (j, k)]
    print('commutator masks', *masks)
    print('j action', *action[0])
    print('k action', *action[1])
    return elements, index, t, action


def linear(cols):
    v = [0]
    for x in cols:
        v += [u ^ (x & 255) for u in v]
    return bytes(v)


def closure(v, images):
    q, seen = [v], {v}
    for i in q:
        for p in images:
            if p[i] not in seen:
                seen.add(p[i])
                q.append(p[i])
    return seen


def quotient(action):
    j, k = [linear(x) for x in action]
    J = bytes([1, 0, 3, 2, 5, 4, 7, 6, 8])+bytes(range(9, 256))
    K = bytes([0, 2, 4, 5, 6, 3, 7, 8, 1])+bytes(range(9, 256))
    identity = bytes(range(9))
    seen = {identity: bytes(ONE[:8])}
    queue = [identity]
    for x in queue:
        for s, S in [(j, J), (k, K)]:
            y, a = x.translate(S), seen[x].translate(s)
            if y not in seen:
                check(len(queue) < 181440, 'quotient cap')
                seen[y] = a
                queue.append(y)
            check(seen[y] == a, 'quotient relation')
    check(len(queue) == len(set(seen.values())) == 181440, 'quotient order')
    check(len(closure(1, (j, k))) == 135 and len(closure(3, (j, k))) == 120,
          'linear orbits')
    fixed = set(range(256))
    for x in seen.values():
        if x[0] == 1:
            p = linear(x)
            fixed = {i for i in fixed if p[i] == i}
    check(fixed == {0, 1}, 'point stabilizer')
    for w, d in [('jkk', 1), ('jkkjkkk', 4)]:
        p = bytes(range(256))
        for c in w:
            p = p.translate(j if c == 'j' else k)
        check(len(closure(1, [p])) in (3, 9) and
              all(len(closure(i, [p])) in (1, 3, 9) for i in range(256)) and
              any(len(closure(i, [p])) == 9 for i in range(256)), 'order nine')
        check(sum(i == a for i, a in enumerate(p)) == d, 'nine-cycle fixed points')
    for w, support in [('j', 8), ('jkjkjkkkjkjkkjkkkjkkk', 4)]:
        p = identity
        for c in w:
            p = p.translate(J if c == 'j' else K)
        check(all(p[p[i]] == i for i in identity) and
              sum(i != p[i] for i in identity) == support, 'involution type')
    print('quotient, orbits, stabilizer fixed, order-nine fixed', len(queue), 135, 120, 2, 1, 4)


def orbit(seed, generators):
    rows, index, tree = [seed], {seed: 0}, [()]
    images = [[] for _ in generators]
    tabs = [table(x) for x in generators]
    for i, x in enumerate(rows):
        for l, (p, t) in enumerate(zip(images, tabs)):
            y = times(x, t)
            if y not in index:
                check(len(rows) < 17472, 'orbit cap')
                tree.append(tree[i]+(l,))
                index[y] = len(rows)
                rows.append(y)
            p.append(index[y])
    check(len(rows) == 17472, 'orbit too small')
    return rows, images, tree


def colors(rows, dual, u):
    # Encode all evaluations on the dual orbit as bits of a single integer.
    # Blocks of four reduce the number of exclusive-ors.
    cols = [int(''.join('1' if x & v else '0' for x in reversed(dual)), 2)
            for v in ONE]
    blocks = []
    for i in range(0, 248, 4):
        b = [0]
        for x in cols[i:i+4]:
            b += [y ^ x for y in b]
        blocks.append(b)
    pairs = []
    tab = table(u)
    for x in rows:
        a, b = times(x, tab), 0
        for block in blocks:
            b ^= block[a & 15]
            a >>= 4
        pairs.append(b)
    counts = [x.bit_count() for x in pairs]
    masks = [sum(1 << i for i, v in enumerate(counts) if v == c)
             for c in sorted(set(counts))]
    return [(n, tuple((x & b).bit_count() for b in masks))
            for n, x in zip(counts, pairs)]


def hbound(g, z):
    f = 240385213438184159991928236647491581946980359157939374627273912640028882584
    rows, images, tree = orbit(V, g[:7])
    dual, perms, _ = orbit(f, [tr(invert(t)) for t in g[:7]])
    check(images == perms, 'dual correspondence')
    u = conjugate(z, word(g, map(int, '6075224467126300705167')))
    labels = colors(rows, dual, u)
    hist = Counter(labels)
    singles = [i for i, x in enumerate(labels) if hist[x] == 1]
    check(singles == [4251, 14154], 'fixed vertices')
    for t in reversed(tree[4251]):
        labels = [labels[i] for i in images[t]]
    seed = (1, 857, 17471, 17, 65, 1227, 3816, 9352, 5273, 16174, 42, 1637)
    queue, seen = [seed], {seed}
    for x in queue:
        for i in STAB:
            p = images[i]
            y = tuple(p[j] for j in x)
            if y not in seen:
                check(len(queue) < 36288, 'tuple cap')
                seen.add(y)
                queue.append(y)
    survivors = [x for x in queue if all(labels[i] == labels[j] for i, j in zip(x, seed))]
    check(len(queue) == 36288 and len(survivors) == 6, 'H centralizer bound')
    print('H colors, fixed vertices, tuple orbit, survivors', len(hist), *singles,
          len(queue), len(survivors))


def end_bound(j, k):
    # Rows are a cyclic basis v times the recorded matrices.
    # Save the binary combinations giving each elimination pivot.
    v = 123456789
    rows, m = [v], [ONE]
    pivots = {v.bit_length(): (v, 1)}
    def expand(x):
        u = 0
        while x and x.bit_length() in pivots:
            y, b = pivots[x.bit_length()]
            x ^= y
            u ^= b
        return x, u
    for i, x in enumerate(rows):
        for d in [j, k]:
            a = reduce(xor, (b for b, h in zip(d, ONE) if h & x), 0)
            y, u = expand(a)
            if y:
                pivots[y.bit_length()] = y, u ^ (1 << len(rows))
                rows.append(a)
                m.append(mul(m[i], d))
    check(len(rows) == 248, 'cyclic basis')
    constraints = {}
    for d in [j, k]:
        a = mul(m[-1], d)
        y, u = expand(times(v, table(a)))
        check(y == 0, 'basis expansion')
        summands = [x for x, bit in zip(m, ONE) if u & bit]
        b = tuple(reduce(xor, c) for c in zip(a, *summands))
        check(times(v, table(b)) == 0, 'matrix relation')
        for column in tr(b):
            independent(constraints, column)
    check(len(constraints) == 245, 'constraint rank')
    print('cyclic basis, constraint rank', len(rows), len(constraints))


def lifts(j, k, index, elements, t):
    for w, size in [('j', 32), ('jkjkjkkkjkjkkjkkkjkkk', 0)]:
        x = word({'j': j, 'k': k}, w)
        sq = index[mul(x, x)]
        y = invert(x)
        action = [0]
        for i in ONE[:9]:
            a = index[conjugate(elements[i], y)]
            action += [t[b][a] for b in action]
        involutions = {i for i in range(512) if t[t[i][action[i]]][sq] == 0}
        check(len(involutions) == size, 'lift count')
        if size:
            orbit = {t[t[i][t[i][i]]][action[i]] for i in range(512)}
            check(orbit == involutions, 'conjugation by E')
    print('involutory lifts, four and two transpositions', 32, 0)


def refine(elements, t, x):
    xt = tr(x)
    traces = [sum((a & b).bit_count() for a, b in zip(e, xt)) % 2 for e in elements]
    labels = [traces[i]+traces[i+256] for i in range(256)]
    for _ in range(2):
        out, records = [], {}
        for i in range(256):
            counts = Counter(labels[j] for j in range(256) if t[i][j] != t[j][i])
            key = labels[i], tuple(sorted(counts.items()))
            out.append(records.setdefault(key, len(records)))
        labels = out
    hist = Counter(labels)
    pivots = {}
    for i, x in enumerate(labels):
        if hist[x] == 1:
            independent(pivots, i)
    check(len(pivots) == 8, 'color rank')
    return len(hist), sum(n == 1 for n in hist.values()), len(pivots)


def generation(z, h, j, k, elements, t):
    for u in [elements[1], j]:
        p = mul(conjugate(z, h), u)
        order(p, 19)
        r = mul(h, power(p, 10))
        check(conjugate(z, r) == u, 'fusion')
        gen = {'j': j, 'k': k, 'J': conjugate(j, r), 'K': conjugate(k, r)}
        x = conjugate(z, word(gen, 'KkjJKJ'))
        counts = refine(elements, t, x)
        comm = sum(mul(x, e) == mul(e, x) for e in elements)
        check(comm == 1, 'nontrivial centralizer in E')
        print('fusion order, colors, singletons, rank, centralizer', 19, *counts, comm)


if __name__ == '__main__':
    g = generators()
    z, h, j, k = elements(g)
    e, index, t, action = extraspecial(z, j, k)
    reject('quotient relation', quotient, [action[0], [0]*8])
    quotient(action)
    end_bound(j, k)
    hbound(g, z)
    lifts(j, k, index, e, t)
    reject('color rank', refine, e, t, ONE)
    generation(z, h, j, k, e, t)
    print('PASS')
