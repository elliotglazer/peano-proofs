"""Verify exact unit directions over Z[zeta_42] and their additive colourings."""
import argparse
import hashlib
import itertools
from pathlib import Path

PHI = (1, 1, 0, -1, -1, 0, 1, 0, -1, -1, 0, 1)
ONE = (1,) + (0,) * 11
W = (4, -4, -6, 1, 1, 5, 1, -2, 0, 3, 1, 2)
F = (1, 4, 4, 3, 3, 3, 3, 4, 1, 1, 1, 1)
EXAMPLE = (0, 1, 4, 6, 7, 9, 12, 13, 15)
FILES = {
    440: (2099, "ec96c3a0a527cbe0ee184fc6b1e7b9b6654f363f0ebb485ba36595beedaa6b52"),
    442: (2100, "4f3b3a55ea559825ddcae760e56bb6ed69889ed2cd86e3596931a6bd3372a379"),
    449: (2198, "58a45c4e653ff63e0218e1dec988e0a532905969dda3fc7bf84a3c83874a3848"),
}


def require(t, message):
    if not t:
        raise ValueError(message)


def scale(c, x):
    return tuple(c * a for a in x)


def mul_x(x):
    return tuple(b - x[-1]*a for a, b in zip(PHI, (0,) + x[:-1]))


def line(x):
    require(any(x), "zero vector")
    return max(x, scale(-1, x))


def powers(x, n):
    for _ in range(n):
        yield x
        x = mul_x(x)


POW = list(powers(ONE, 42))
T = [tuple(a + b for a, b in zip(POW[i], POW[-i])) for i in range(1, 12)]


def unit(x, den):
    # Autocorrelations of the coefficient vector give the product with its conjugate.
    v = [sum(a*a for a in x) - den*den] + [0]*11
    for i, row in enumerate(T, 1):
        b = sum(a*c for a, c in zip(x[i:], x))
        for j, c in enumerate(row):
            v[j] += c*b
    return not any(v)


def read_rows(raw, n):
    lines = raw.decode("ascii").splitlines()
    require(len(lines) == n+1 and lines[0] == f"K21 42 12 49 {n}", "header")
    v = [tuple(map(int, s.split())) for s in lines[1:]]
    require(all(len(x) == 13 and 0 <= x[12] < 5 for x in v), "row")
    require(len(set(x[:-1] for x in v)) == n, "repeated vertex")
    return v


def graph(rows):
    edges, directions, known = 0, set(), {}
    for x, y in itertools.combinations(rows, 2):
        d = line(tuple(a-b for a, b in zip(x[:-1], y[:-1])))
        if d not in known:
            known[d] = unit(d, 49)
        if known[d]:
            require(x[-1] != y[-1], "improper colouring")
            directions.add(d)
            edges += 1
    return edges, directions


def orbit(x):
    return [line(y) for y in powers(x, 21)]


def data():
    require(POW[21] == scale(-1, ONE) and mul_x(POW[-1]) == ONE, "root")
    wc = tuple(sum(a*POW[-i][j] for i, a in enumerate(W)) for j in range(12))
    a, b, c = orbit(scale(7, ONE)), orbit(wc), orbit(W)
    require(len(set(a+b+c)) == 63 and all(unit(x, 7) for x in a+b+c), "directions")
    old = a+b+[c[i] for i in range(2, 21, 3)]
    add = {i: c[i] for i in range(21) if i % 3 != 2}
    require(all(sum(a*b for a, b in zip(x, F)) % 5 for x in old), "sample")
    return old, add


def all_masks(good, old):
    Wrows = orbit(W)
    masks = set()
    while good:
        bit = good & -good
        good -= bit
        j = bit.bit_length() - 1
        a = (1,) + tuple(1 + (j >> (2*i) & 3) for i in range(11))
        def value(x):
            return sum(u*v for u,v in zip(a,x)) % 5
        require(all(value(x) for x in old[:42]), "42-pair character")
        masks.add(frozenset(k for k,x in enumerate(Wrows) if not value(x)))
    require([sum(len(x)==k for x in masks) for k in range(3,7)]
            == [315,357,315,252] and len(masks)==1239, "global mask counts")
    def images(x):
        return {frozenset((a*i+b) % 21 for i in x)
                for a in (1,4,10,13,16,19) for b in range(21)}
    small = {x for x in masks if not any(y < x for y in masks)}
    patterns = [(0,1,2),(0,1,3),(0,3,6),(0,1,4,5)]
    require(small == set().union(*map(images, patterns)) and len(small)==441,
            "global masks")
    frontier = {frozenset()}
    safe = set(frontier)
    while frontier:
        frontier = {x|{j} for x in frontier for j in range(max(x,default=-1)+1,21)
                    if not any(y <= x|{j} for y in small)}
        safe.update(frontier)
    require([sum(len(x)==k for x in safe) for k in range(7)] == [1,21,210,1015,1659,420,21]
            and len(safe)==3347, "omissions")
    maximal = {x for x in safe if not any(x|{i} in safe for i in set(range(21))-x)}
    types = (("01","01","01"),("124","0","0"),("124","","01"),
             ("124","","15"),("01","0","3"),("01","0","5"),("01","4","4"))
    orbits = [images([k for k in range(21) if str(k % 7) in rows[k % 3]])
              for rows in types]
    require([len(z) for z in orbits] == [21,42,126,126,126,126,63]
            and set().union(*orbits)==maximal and len(maximal)==630, "maximal orbits")
    weaker = (1,1,1,2,2,4,1,2,4,2,4,1)
    def killed(x):
        return sum(a*b for a,b in zip(weaker,x)) % 5 == 0
    require(not any(map(killed,old[:42])) and
            [i for i,x in enumerate(Wrows) if killed(x)] == [3,8,19], "weaker family")
    print("Initial 42: 441 minimal zero sets. Minimal obstructions: 21, 294, 315.")


def masks(old, add):
    # Bit j represents the character with values (1, 1+d_1,...,1+d_11),
    # j = sum d_i 4**(i-1). For each row, store five disjoint value classes.
    size = 4**11
    full = (1 << size)-1
    first = (0, full, 0, 0, 0)
    digits = [first]
    for i in range(11):
        m = 4**i
        run = (1 << m)-1
        if m < 4:
            block = bytes([sum(run << j for j in range(0, 8, 4*m))])
        else:
            block = run.to_bytes(4*m//8, "little")
        z = int.from_bytes(block * (size//8//len(block)), "little")
        digits.append((0, z, z << m, z << (2*m), z << (3*m)))

    def zeros(row):
        groups = tuple(full if k == row[0] % 5 else 0 for k in range(5))
        for col, c in enumerate(row[1:], 1):
            if c % 5:
                _, d, e, f, g = digits[col]
                groups = tuple((groups[(k-c) % 5] & d) | (groups[(k-2*c) % 5] & e)
                               | (groups[(k-3*c) % 5] & f) | (groups[(k-4*c) % 5] & g)
                               for k in range(5))
        return groups[0]

    good = full
    counts = []
    for i, x in enumerate(old, 1):
        if i > 12:
            good &= ~zeros(x)
        if i == 42:
            all_masks(good, old)
        if i in (21, 42, 49):
            counts.append(good.bit_count())
    require(counts == [358071, 1890, 420], "survivors")
    chars = []
    while good:
        b = good & -good
        j = b.bit_length()-1
        chars.append((1,) + tuple(1 + (j >> (2*i) & 3) for i in range(11)))
        good -= b
    failed = []
    for a in chars:
        def hit(x):
            return sum(xi*ai for xi, ai in zip(x, a)) % 5 == 0
        require(not any(map(hit, old)), "character")
        failed.append(sum(1 << j for j, x in enumerate(add.values()) if hit(x)))
    require(F in chars and len(set(failed)) == 196 and 0 not in failed, "zero masks")
    return set(failed)


def hits(add, failed):
    keys = list(add)
    sets = [set() for _ in range(15)]
    for mask in range(1 << 14):
        if all(mask & bad for bad in failed):
            s = tuple(x for j, x in enumerate(keys) if mask >> j & 1)
            sets[len(s)].add(s)
    require([len(s) for s in sets] == [0]*9 + [84, 322, 280, 91, 14, 1], "distribution")
    require(EXAMPLE in sets[9], "example")
    return sets


def minimal_zeros(failed):
    sets = set()
    for r in (0, 1):
        for a in range(7):
            for d in (1, 2, 3):
                sets.add(frozenset(3*((a+i*d) % 7)+r for i in (-1, 0, 1)))
    cycle = (0, 1, 6, 3, 2, 4, 0)
    for j in range(7):
        for x, y in zip(cycle, cycle[1:]):
            sets.add(frozenset((3*((j+x) % 7), 3*((j+y) % 7), 3*j+1)))
    require(len(sets) == 84 and all(len(s) == 3 for s in sets), "triple count")
    order = [i for i in range(21) if i % 3 != 2]
    tris = {sum(1 << order.index(i) for i in t) for t in sets}
    require(tris <= failed and all(any(t & m == t for t in tris) for m in failed),
            "triple certificate")
    require([sum(m.bit_count() == k for m in failed) for k in (3, 4, 5, 6)]
            == [84, 49, 21, 42], "mask counts")
    return tris


def validate(result):
    counts = [0]*15
    for n in range(1, 15):
        for s in result[n]:
            if not any(tuple(t for t in s if t != i) in result[n-1] for i in s):
                counts[n] += 1
                require((n, sum(i % 3 == 1 for i in s)) in ((9, 4), (10, 5), (10, 6)),
                        "minimal profile")
    require(counts == [0]*9+[84, 35]+[0]*4, "minimal sets")



ADDED = {
    440: [
        [3, 2, -5, -3, -4, 3, 3, -4, -3, 2, 2, 3, 1],
        [-5, -2, 4, 4, 4, -1, -3, 6, 7, -2, -3, -6, 2],
        [-1, 0, 3, 4, 0, 1, 0, 1, 2, 0, -4, 2, 0],
        [1, -2, 0, 1, -3, 0, 4, 0, 2, -2, 0, 3, 1],
        [-1, 0, 3, -3, 0, 1, 0, 1, 2, 0, 3, 2, 2],
        [3, -1, -4, -6, 2, 1, 2, 1, -4, -1, 3, 0, 2],
    ],
    442: [
        [3, 2, -5, -3, -4, 3, 3, -4, -3, 2, 2, 3, 0],
        [-5, -2, 4, 4, 4, -1, -3, 6, 7, -2, -3, -6, 0],
        [-1, 0, 3, 4, 0, 1, 0, 1, 2, 0, -4, 2, 0],
        [1, -2, 0, 1, -3, 0, 4, 0, 2, -2, 0, 3, 1],
        [-1, 0, 3, -3, 0, 1, 0, 1, 2, 0, 3, 2, 3],
        [3, -1, -4, -6, 2, 1, 2, 1, -4, -1, 3, 0, 1],
    ],
    449: [
        [-2, 1, 1, 2, -2, -2, -2, -2, 2, 1, 1, -2, 0],
        [1, 5, 0, 1, -3, 0, 4, 0, -5, -2, 0, 3, 1],
        [1, -4, -4, -1, 1, 1, 1, 1, -1, 3, 3, 1, 1],
        [-5, -4, 0, 2, 1, 0, -6, 0, 4, 3, 0, -1, 1],
        [1, 3, 3, -1, 1, 1, 1, 1, -1, -4, -4, 1, 0],
        [-7, -6, 2, 1, 5, -4, -2, 3, 5, 1, 2, -6, 0],
    ],
}

def plus(a, b):
    return tuple(x+y for x,y in zip(a,b))


def placements(rows):
    _, missing = data()
    steps = [(scale(sign, u), 1 << j)
             for j, u in enumerate(missing.values()) for sign in (7,-7)]
    d = {}
    for r in rows:
        for x,m in steps:
            y = plus(r, x)
            d[y] = d.get(y,0) | m
    require(not any(x[:-1] in d for x in rows), "old step")
    heavy = {y for y,v in d.items() if v.bit_count() >= 2}
    nbr = {y:[(plus(y,x), m) for x,m in steps if plus(y,x) in heavy] for y in heavy}
    return d, steps, nbr


def site_test(rows):
    d,steps,nbr = placements(rows)
    hist = tuple(sum(k.bit_count()==i for k in d.values()) for i in (1,2,3))
    require(sum(hist)==len(d), "more than three")
    tri = [v for v in nbr if d[v].bit_count()==3]
    sizes = []
    components = []
    todo = set(nbr)
    while todo:
        sites = [todo.pop()]
        cover = 0
        edges = 0
        for v in sites:
            cover |= d[v]
            for w,m in nbr[v]:
                cover |= m
                edges += 1
                if w in todo:
                    todo.remove(w)
                    sites.append(w)
        require((len(sites),edges) in ((1,0),(2,2),(3,4)), "component")
        sizes.append(len(sites))
        if len(sites)==3:
            components.append(cover)
    union = 0
    low = 0
    for v in tri:
        union |= d[v]
        require(not nbr[v], "type three and heavy")
        for step,m in steps:
            u = plus(v,step)
            require(sum(d.get(plus(u,t),0).bit_count()==3 for t,_ in steps)==1,
                    "common neighbour of type-three sites")
            if u in d:
                require(d[u].bit_count()==1 and
                        sum(plus(u,t) in nbr for t,_ in steps)==1, "light neighbours")
                low += 1
    require(union.bit_count()<=7, "triple labels")
    cap = max(((q|d[y]|d[z]).bit_count() for q in components
               for y,z in itertools.combinations(tri,2)),default=0)
    require(cap < 14, "two triples and one path")
    return hist + (sizes.count(1),sizes.count(2),sizes.count(3),low,cap)


def six(n):
    return [scale(7,tuple(row[:-1]))+(row[-1],) for row in ADDED[n]]


def anchors(n):
    v = six(n)
    labels = ([(24,30),(6,13),(12,36),(4,16),(0,18),(22,28,40)]
              if n!=449 else [(7,31),(4,34),(21,27,15),(1,37),(3,9,39),(22,40)])
    all_w = list(powers(scale(7,W),42))
    return [plus(v[j],all_w[k]) for j,t in enumerate(labels) for k in t]


def seed_test():
    old,missing = data()
    need = {scale(7,x) for x in missing.values()}
    allowed = need | {scale(7,x) for x in old}
    for n in (440,449):
        a = anchors(n)
        v = six(n)
        require(len(a)==len(set(a)) and len(set(a+[x[:-1] for x in v]))==len(a)+6,
                "anchor points")
        stats = site_test([p+(0,) for p in a])
        def lines(points):
            return {line(tuple(x-y for x,y in zip(p,q))) for p,q in itertools.combinations(points,2)}
        require(not lines(a)&need and need <= lines(a+[x[:-1] for x in v]),
                "coverage of anchors")
        print("Anchors:",len(a),stats)
    # One representative in each antipodal pair. No chord has unit length.
    wc = tuple(sum(a*POW[-i][j] for i,a in enumerate(W)) for j in range(12))
    leaves = [scale(7,x) for w in (scale(7,ONE),W,wc)
              for x in list(powers(w,42))[::2]]
    require({line(x) for x in leaves}==allowed and all(
        not unit(tuple(a-b for a,b in zip(x,y)),49) for x,y in itertools.combinations(leaves,2)
    ),"star")


def compare_extensions(rows, n, all_steps):
    expected = {440: (11751,271,9,217,0,21,2,10),
                442: (11809,273,7,217,0,21,0,10),
                449: (12061,245,7,189,0,21,14,12)}
    stats = site_test(rows)
    require(stats == expected[n], "site counts")
    coords = {v[:-1] for v in rows}
    require(set(anchors(n)) <= coords, "anchor inclusion")

    def check_extension(a, size, count):
        require(len({v[:-1] for v in a}) == len(a) == size and
                all(0<=r[-1]<5 for r in a), "extension data")
        e, lines = graph(a)
        require(e==count and lines==all_steps, "extension")
        print(f"G{n} extended: {len(a)} vertices, {e} edges, 63 pairs, proper.")

    print(f"G{n} sites:",stats)
    check_extension(rows+six(n), n+6, {440:2114,442:2115,449:2214}[n])
    if n==440:
        more = [mul_x(rows[k-1][:-1])+(c,)
                for k,c in zip((121,134,385,129,137,145,393),(1,2,1,2,2,2,1),strict=True)]
        check_extension(rows+more,447,2113)
        note = "hadwiger-nelson-direction-coverage-negative-controls-2026-12-16.md"
        raw = (Path(__file__).resolve().parents[1] / "research" / note).read_text("utf8")
        code = "".join(raw.split(chr(96)*3)[1].split())
        union = list(dict.fromkeys([x[:-1] for x in rows]+[mul_x(x[:-1]) for x in rows]))
        check_extension([x+(int(c),) for x,c in zip(union,code,strict=True)],879,4466)


def graphcheck(folder, old):
    expected = {scale(7, x) for x in old}
    for n, (edges, sha) in FILES.items():
        raw = (folder / f"G{n}.k21").read_bytes()
        require(hashlib.sha256(raw).hexdigest() == sha, "coordinate digest")
        rows = read_rows(raw, n)
        e, directions = graph(rows)
        require(edges == e and directions == expected, "coordinates")
        print(f"G{n}: {e} edges, supplied colouring proper, 49 common pairs, sha256={sha}")
        all_steps = expected | {scale(7,x) for x in data()[1].values()}
        compare_extensions(rows,n,all_steps)


def reject(call, message):
    try:
        call()
    except ValueError as e:
        if str(e) == message:
            return
        raise
    raise ValueError("negative test was accepted")


def check():
    old, add = data()
    failed = masks(old, add)
    tris = minimal_zeros(failed)
    res = hits(add, failed)
    require(res == hits(add, tris), "compressed test")
    validate(res)
    row = b"0 " * 12 + b"0\n"
    reject(lambda: read_rows(b"K21 42 12 49 1\n" + row*2, 2), "header")
    reject(lambda: read_rows(b"K21 42 12 49 1\n" + row[:-2]+b"5\n", 1), "row")
    reject(lambda: read_rows(b"K21 42 12 49 2\n" + row*2, 2), "repeated vertex")
    reject(lambda: graph([scale(49, ONE)+(4,), scale(0, ONE)+(4,)]), "improper colouring")
    reject(lambda: minimal_zeros(failed - {min(tris)}), "triple certificate")
    reject(lambda: minimal_zeros(failed | {1}), "triple certificate")
    reject(lambda: hits(add, failed | {0}), "distribution")
    bad = [s.copy() for s in res]
    bad[9].remove(EXAMPLE)
    reject(lambda: validate(bad), "minimal profile")
    print("Survivors: 358071, 1890, 420. Distinct masks: 196. Minimal triples: 84.")
    print("Obstructions for 0 through 14 additions:", *(len(s) for s in res))
    print("Inclusion-minimal: 84 of size 9, 35 of size 10. Rejected 8 invalid inputs.")
    return old


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graphs", type=Path, help="also compare the three pinned public K21 files")
    args = parser.parse_args()
    old = check()
    seed_test()
    if args.graphs:
        graphcheck(args.graphs, old)
