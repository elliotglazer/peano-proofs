"""Integer and binary checks in LargeLocal.md, using zero-based coordinates."""
from itertools import product
from math import prod


def quotient(a, b):
    q, r = divmod(a, b)
    assert r == 0 and b > 0
    return q


def blocks(n, lengths, split=1):
    """Degrees dividing split*n after at most splitting each orbit in halves."""
    assert sum(lengths) + 1 == n
    degrees = []
    for mask in product(range(split + 1), repeat=len(lengths)):
        if any((a * k) % split for a, k in zip(lengths, mask)):
            continue
        degree = 1 + sum(a * k // split for a, k in zip(lengths, mask))
        if (n * split) % degree == 0:
            degrees.append(degree)
    return sorted(degrees)


def valuation(n, prime):
    e = 0
    while n % prime == 0:
        n //= prime
        e += 1
    return e


def symplectic(n):
    return 2**(n*n) * prod(2**(2*i) - 1 for i in range(1, n+1))


def orders():
    b = 4154781481226426191177580544000000
    m = 808017424794512875886459904961710757005754368000000000
    fi22 = 2**17 * 3**9 * 5**2 * 7 * 11 * 13
    fi23 = 4089470473293004800
    th = 90745943887872000
    co1 = 2**21 * 3**9 * 5**4 * 7**2 * 11 * 13 * 23
    co2 = 2**18 * 3**6 * 5**3 * 7 * 11 * 23
    mcl = 2**7 * 3**6 * 5**3 * 7 * 11
    hn = 2**14 * 3**6 * 5**6 * 7 * 11 * 19
    f4 = 2**24 * prod(2**i - 1 for i in [2, 6, 8, 12])
    e6 = quotient(2**36 * prod(2**i - (-1)**i for i in [2, 5, 6, 8, 9, 12]), 3)
    u6 = quotient(2**15 * prod(2**i - (-1)**i for i in range(2, 7)), 3)
    u4 = quotient(3**6 * prod(3**i - (-1)**i for i in range(2, 5)), 4)
    assert fi22 == 64561751654400
    assert co2 == 42305421312000 and f4 == 3311126603366400
    assert co1 == 4157776806543360000
    assert quotient(co1, co2) == 98280
    frames = quotient(co1, 2**11 * 244823040)
    assert frames == 8292375 == 2**23 + 2**11 - 1 - 98280
    assert frames != 8282375
    assert pow(2, 11, 23) == 1 and all(pow(2, i, 23) != 1 for i in range(1, 11))
    assert valuation(prod(2**i - 1 for i in range(1, 12)), 5) == 2
    assert valuation(prod(2**i - 1 for i in range(1, 8)), 5) == 1
    a, k = 4*e6, 2**23 * co2
    assert quotient(b, a) == 13571955000
    assert quotient(b, k) == 11707448673375
    a_blocks = [quotient(a, h) for h in (2**23*u6, 2*fi22, 2**23*u4, 4*f4)]
    assert a_blocks == [3968055, 2370830336, 11174042880, 23113728]
    k_blocks = [93150, 7286400, 262310400, 4196966400, 9646899200,
                470060236800, 537211699200, 4000762036224, 6685301145600]
    assert 93150 + 7286400 == 7379550
    assert sum(k_blocks) - 470060236800 + 4700602368 + 1 != b//k
    m_blocks = [quotient(2*b, h) for h in
                (4*e6, 2**24*co2, fi23, th, 2**23*mcl, 2*f4, hn, 2*fi22)]
    for label, degree, lengths, split in [('B on 2A', b//a, a_blocks, 2),
                                          ('B on 2B', b//k, k_blocks, 1),
                                          ('M on 2A', m//(2*b), m_blocks, 1)]:
        found = blocks(degree, lengths, split)
        assert found == [1, degree]
        print(label, 'degrees', *found)
        print('nontrivial subdegrees', *lengths)
    assert blocks(10, [4, 5]) == [1, 5, 10]
    s = symplectic(4)
    d4 = 2**12 * (2**4 - 1) * prod(2**(2*i) - 1 for i in range(1, 4))
    assert s == 47377612800 and d4 == 174182400
    assert 2**16*s == 3104939232460800 != 3104393923460800
    d = 2**26*d4
    assert 2**25*s == 136*d
    assert [valuation(n, 2) for n in (a, k, 8*f4, d, 2**25*s)] == [38, 41, 27, 38, 41]
    assert a % 17 == 0 and all(n % 17 for n in (k, d))
    assert d == 11689182992793600
    assert valuation(d4, 5) == 2
    # Relative end-deletions give a unitary A5 or twisted D4.
    # The two internal deletions give A2(4) x A1(2), A1(4) x A2(2).
    parabolics = [prod(2**i-(-1)**i for i in range(2, 7)),
                  (2**4+1)*prod(2**(2*i)-1 for i in range(1, 4)),
                  (4**2-1)*(4**3-1)*(2**2-1), (4**2-1)*(2**2-1)*(2**3-1)]
    assert [valuation(h, 5) for h in parabolics] == [1, 1, 1, 1]
    assert 2**36 * 3 * cell_sum(range(4)) == e6
    cells = [cell_sum(set(range(4)) - {i}) for i in range(4)]
    assert [valuation(h, 5) for h in cells] == [1, 1, 1, 1]
    assert 2 * fi22 == quotient(fi23, 31671)
    print('proper maximal parabolic cell sums', *cells)
    print('Leech singular orbits', 98280, frames)
    print('Sp8, Omega8+, C_B(2D)', s, d4, d)


def cell_sum(labels):
    neighbors = [(2,), (3,), (0, 3), (1, 2, 4), (3, 5), (4,)]
    steps = [(0, 5), (2, 4), (3,), (1,)]
    def reflect(v, i):
        return v[:i] + (sum(v[j] for j in neighbors[i]) - v[i],) + v[i+1:]
    roots = [tuple(int(i == j) for j in range(6)) for i in range(6)]
    for v in roots:
        for i in range(6):
            w = reflect(v, i)
            if w not in roots:
                roots.append(w)
    assert len(roots) == 72
    roots.sort(key=lambda v: min(v) < 0)
    assert all(min(v) >= 0 for v in roots[:36])
    assert all(max(v) <= 0 for v in roots[36:])
    generators = []
    for label in labels:
        images = roots[:]
        for i in steps[label]:
            images = [reflect(v, i) for v in images]
        generators.append([roots.index(v) for v in images])
    group = [tuple(range(72))]
    seen = set(group)
    for w in group:
        for g in generators:
            new = tuple(g[x] for x in w)
            if new not in seen:
                group.append(new)
                seen.add(new)
    if len(labels) == 4:
        assert len(group) == 1152
    return sum(2**sum(x >= 36 for x in w[:36]) for w in group)


def pairing(x, y):
    dual = ((x & 85) << 1) | ((x & 170) >> 1)
    return (dual & y).bit_count() & 1


def transvection(x, v):
    return x ^ (v if pairing(x, v) else 0)


def zeroes(q):
    return sum(((x & (x >> 1) & 85).bit_count() + pairing(q, x)) % 2 == 0
               for x in range(256))


def components(generators):
    # Edges are labels of products of two transvections. Close under conjugation.
    assert all(pairing(a, b) for a, b in generators)
    def apply(x, a, b):
        return transvection(transvection(x, a), b)
    orbit = list(generators)
    seen = set(orbit)
    for x, y in orbit:
        for a, b in generators:
            p = (apply(x, a, b), apply(y, a, b))
            if p not in seen:
                seen.add(p)
                orbit.append(p)
    color = list(range(256))
    for x, y in orbit:
        if color[x] != color[y]:
            old, new = color[x], color[y]
            color = [new if c == old else c for c in color]
    return len(orbit), len(set(color[1:]))


def rotation_check():
    basic = [(1 << i, 2 << i) for i in range(0, 8, 2)]
    extra = [(1 | (1 << i), 2) for i in (2, 4, 6)]
    edges, count = components(basic + extra)
    assert count == 1
    assert components(basic)[1] > 1
    z = [zeroes(x) for x in range(256)]
    assert (z.count(120), z.count(136)) == (120, 136)
    # Compute both orbits on quadratic refinements via the 255 transvections.
    unprocessed = set(range(256))
    orbits = []
    while unprocessed:
        orbit = [min(unprocessed)]
        unprocessed.remove(orbit[0])
        for x in orbit:
            for v in range(1, 256):
                d = ((v & (v >> 1) & 85).bit_count() + pairing(v, x)) & 1
                y = x if d else x ^ v
                if y in unprocessed:
                    orbit.append(y)
                    unprocessed.remove(y)
        assert all(z[t] == len(orbit) for t in orbit)
        orbits.append(len(orbit))
    assert sorted(orbits) == [120, 136]
    print('rotation edges and components', edges, count)
    print('quadratic orbits', *sorted(orbits))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('run with assertions enabled')
    orders()
    rotation_check()
