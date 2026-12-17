"""PB-03. Enumerate normalized finite-group phases via exact derivative constraints.

Arguments are invariant factors, without a divisibility convention. Every
candidate built is checked again by finite differences. The comparisons use
integers and rational Taylor intervals. No floating-point comparison is used.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, lcm, factorial

SCALE = 10**14


def atan_interval(q, n):
    x = Fraction(1, q)
    a = sum((-1)**i * x**(2*i+1) / (2*i+1) for i in range(n))
    b = a + (-1)**n * x**(2*n+1) / (2*n+1)
    return min(a, b), max(a, b)


a0, a1 = atan_interval(5, 15)
b0, b1 = atan_interval(239, 5)
PI0 = 16 * a0 - 4 * b1
PI1 = 16 * a1 - 4 * b0
assert 3 < PI0 < PI1 < 4 and PI1 - PI0 < Fraction(1, SCALE * 100)


@lru_cache(None)
def cosine(j, m):
    j = min(j % m, -j % m)
    if j == 0:
        return SCALE
    if 2 * j == m:
        return -SCALE
    if 4 * j == m:
        return 0
    # Error < 2/SCALE, including flooring and replacement of pi.
    x = 2 * j * PI0 / m
    assert x**36 / factorial(36) < Fraction(1, SCALE * 100)
    return int(SCALE * sum((-1)**r * x**(2*r) / factorial(2*r)
                           for r in range(18)))


def group(sizes):
    pts = list(product(*(range(m) for m in sizes)))
    index = {x: i for i, x in enumerate(pts)}
    units = [index[tuple(int(k == l) for l in range(len(sizes)))]
             for k in range(len(sizes))]
    add = [[index[tuple((a+b) % m for a, b, m in zip(x, y, sizes))]
            for y in pts] for x in pts]
    paths = []
    for i, x in enumerate(pts[1:], 1):
        k = next(j for j, a in enumerate(x) if a)
        ancestor = next(y for y in range(i) if add[units[k]][y] == i)
        paths.append((k, ancestor))
    return pts, units, add, paths


def root_lifts(r, m, h, add, length):
    c = 0
    i = 0
    for _ in range(length):
        c = (c + r[i]) % m
        i = add[h][i]
    assert i == 0 and c % length == 0
    for j in range(length):
        base = ((-c + j*m) // length) % m
        yield tuple((t + base) % m for t in r)


def extend(prev, d, sizes, data):
    pts, units, add, paths = data
    exponent = lcm(*sizes)
    m = exponent**d
    if not sizes:
        return {(0,)}
    parents = [tuple(exponent * a for a in v) for v in prev]
    choices = {}
    # Compatibility of the generator derivatives is decided before adding
    # their unknown constants, which disappear after a further difference.
    def diff(v, h):
        return tuple((v[j] - a) % m for j, a in zip(add[h], v))
    for i, h in enumerate(units):
        for v in parents:
            key = (i, tuple(diff(v, u) for u in units[:i]))
            choices.setdefault(key, []).append(v)
    def compatible(chosen):
        i = len(chosen)
        if i == len(units):
            yield chosen
            return
        key = (i, tuple(diff(v, units[i]) for v in chosen))
        for w in choices.get(key, ()):
            yield from compatible(chosen + (w,))
    tables = set()
    for vs in compatible(()):
        for ds in product(*(root_lifts(v, m, h, add, length)
                            for v, h, length in zip(vs, units, sizes))):
            table = [0]
            for i, a in paths:
                table.append((table[a] + ds[i][a]) % m)
            if all(diff(table, h) == v for h, v in zip(units, ds)):
                tables.add(tuple(table))
    # Independent all-increments check using every previous normalized table.
    for tab in tables:
        for h in range(len(pts)):
            dr = tuple((tab[j] - a - tab[h]) % m
                       for a, j in zip(tab, add[h]))
            assert all(t % exponent == 0 for t in dr)
            assert tuple(t // exponent for t in dr) in prev
    return tables


def radial_interval(v, m, r):
    # r=2^d. Return lower/upper bounds on r^2 |H|^2 D_d.
    n = len(v)
    D = gcd(m, *v)
    m //= D
    v = [t // D for t in v]
    z = sum(cosine(a, m) for a in v)
    u = sum(cosine(a-b, m) for a in v for b in v)
    center = n*n*(r-1)**2*SCALE - (r*r*u - 2*r*n*z + n*n*SCALE)
    err = 2*n*n*(r*r+2*r)
    return center-err, center+err, z


def boundary(v, m, d, data):
    n = len(v)
    if d <= 1 or all(t == 0 for t in v):
        return True
    if any((2*t) % m for t in v):
        return False
    K = {i for i, t in enumerate(v) if t == 0}
    if len(K)*(2**d) != n:
        return False
    add = data[2]
    return (all(add[i][j] in K for i in K for j in K)
            and all(add[i][i] in K for i in range(n)))


def certify(sizes, depth):
    data = group(sizes)
    n = len(data[0])
    e = lcm(*sizes)
    codes = {(0,)*n}
    total = 0
    for d in range(1, depth+1):
        codes = extend(codes, d, sizes, data)
        r, m = 2**d, e**d
        total += len(codes)
        hits = 0
        best = None
        for v in sorted(codes):
            lo, hi, z = radial_interval(v, m, r)
            if boundary(v, m, d, data):
                assert lo <= 0 <= hi
                hits += 1
                continue
            assert d >= 2 and lo * r*r > n*n*SCALE
            if best is None or lo < best:
                best = lo
            if d == 2:
                # Exact radical-case refinements within a fixed Taylor margin.
                assert z <= n*SCALE//2 + 2*n
                assert z >= 0 or 5*(z+2*n)**2 <= (n*SCALE)**2
                assert lo * 10**6 >= 73223 * (r*n)**2 * SCALE
        gap = '-' if best is None else str((best*10**6)//((r*n)**2*SCALE))
        print('x'.join(map(str,sizes)) or '1', d, len(codes), hits, gap)
    return total


if __name__ == '__main__':
    cases = [((),3), ((2,),8), ((3,),5), ((4,),5), ((5,),4), ((6,),4),
             ((7,),3), ((8,),4), ((2,2),5), ((2,3),4), ((2,4),3),
             ((3,3),3), ((2,2,2),3)]
    print("orders degree normalized exact-boundary lower-gap-millionths")
    print("total tested including lower-degree repeats",
          sum(certify(sizes,d) for sizes,d in cases))
    sizes, d = (2,2,2), 2
    data = group(sizes)
    bad = (0,) + (2,)*7
    lo, hi, _ = radial_interval(bad, 4, 4)
    assert hi < 0
    def diff(v,h):
        return tuple((v[j] - a) % 4 for j,a in zip(data[2][h],v))
    v = bad
    for h in data[1]:
        v = diff(v,h)
    assert v == (2,)*8
    print("binary cube negative control: nonvanishing third difference, outside d=2 disk")
