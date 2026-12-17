#!/usr/bin/env python3
"""Finite tests for higher moments on the binary optimizing masks.

Integer arithmetic throughout, with a pair of integers for Gaussian integers.
These test the stated proof mechanisms, not the general moment inequality.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def red(rows):
    """Reduced binary basis with increasing highest pivot."""
    b = {}
    for a in rows:
        while a and a.bit_length() in b:
            a ^= b[a.bit_length()]
        if a:
            b[a.bit_length()] = a
    order = sorted(b)
    for i in order:
        for j in order:
            if i < j and b[j] & (1 << (i - 1)):
                b[j] ^= b[i]
    return tuple(b[i] for i in order)


def span(rows):
    values = [0]
    for a in red(rows):
        values += [a ^ b for b in values]
    return tuple(sorted(values))


def subspaces(allowed):
    """All binary subspaces contained in this set, by extension."""
    vertices = set(allowed)
    done, current = [], {()}
    while current:
        new = set()
        for b in sorted(current):
            done.append(b)
            u = span(b)
            for x in vertices:
                if x and all(x < x ^ a and x ^ a in vertices for a in u[1:]):
                    new.add(red(b + (x,)))
        current = new
    return done


def components(x, d, k):
    return tuple((x >> (d * i)) % (1 << d) for i in range(k))


def even(x, d, k):
    return all(n % 2 == 0 for n in Counter(components(x, d, k)).values())


def wedge(x, y, d, k):
    sums = 0
    for a, b in zip(components(x, d, k), components(y, d, k)):
        for i in range(d):
            if (a >> i) & 1:
                sums ^= b << (i * d)
            if (b >> i) & 1:
                sums ^= a << (i * d)
    return sums


def test_thin(d, k):
    universe = range(1 << (d*k))
    allowed = [x for x in universe if even(x, d, k)]
    all_u = subspaces(allowed)
    slot = {b: tuple(red(v) for v in zip(*[components(x, d, k)
                                          for x in (b or (0,))])) for b in all_u}
    defect = {b: 2*len(b) - sum(map(len, slot[b])) for b in all_u}
    points = {b: frozenset(span(b)) for b in all_u}
    all_quotients = {}
    changed = 0
    for b in all_u:
        assert all(wedge(x, y, d, k) == 0 for x in b for y in b)
        high = [i for i, u in enumerate(slot[b]) if len(u) >= 2]
        mask = sum(((1 << d)-1) << (d*i) for i in high)
        assert 2*len(red(x & mask for x in b)) <= sum(len(slot[b][i]) for i in high)
        inside = [a for a in all_u if points[a] <= points[b]]
        winner = max(inside, key=lambda a: (defect[a], len(a)))
        wmask = sum(((1 << d)-1) << (d*i)
                    for i, u in enumerate(slot[winner]) if len(u) >= 2)
        new = red(a for a in points[winner] if not (a & wmask))
        assert defect[new] == defect[winner] and all(len(v) <= 1 for v in slot[new])
        changed += int(winner != new)
        all_quotients[b] = slot[new]

        # Direct check of every subspace inequality on the quotient.
        def proj(x):
            return sum(min(a, a ^ (f[0] if f else 0)) << (d*i)
                       for i, (a, f) in enumerate(zip(components(x, d, k), slot[new])))
        image = set(proj(x) for x in points[b])
        for sub in subspaces(image):
            dims = [len(red(v)) for v in zip(*[components(x, d, k) for x in sub])]
            assert 2*len(sub) <= sum(dims)
    assert len(all_u) == len(set(all_u)) == len(set(points.values()))
    print('thin', d, k, 'spaces', len(all_u), 'by dimension',
          sorted(Counter(map(len, all_u)).items()), 'changed', changed,
          'max deficiency', max(defect.values()))
    return all_quotients


def test_odd():
    for r in range(2, 65):
        rows = [0]*(2*r)
        def pair(i, j, mat):
            for l in range(2):
                rows[2*i+l] ^= mat[l] << (2*j)
                rows[2*j+l] ^= mat[l] << (2*i)
        for i in range(0, r - (3 if r % 2 else 0), 2):
            pair(i, i+1, (1, 2))
        if r % 2:
            pair(r-3, r-2, (1, 2))
            pair(r-3, r-1, (2, 0))
            pair(r-2, r-1, (0, 1))
        assert len(red(rows)) == 2*r
    assert max(len(red([2*a+4*b, a+4*c, b+2*c]))
               for a, b, c in product((0, 1), repeat=3)) == 2
    # Without even multiplicity, the full product in dimension two
    # has deficiency 2k, but every product of lines has deficiency <= k.
    assert not even(1, 2, 4)
    print('pairing ranks exact for dimensions 2..64; one-copy rank in dim 3 at most 2')


def parity(x):
    return bin(x).count('1') % 2


def matrix(y, m, h, w):
    return sum(parity((y >> (i*m)) & w) << i for i in range(h))


@lru_cache(None)
def diff(y, m, h, i):
    return sum(1 << ((w << h) + matrix(y, m, h, w))
               for w in range(1 << m) if (w >> i) & 1)


def test_fibres(m, h):
    by_size = Counter()
    max_rel = Counter()
    for b in range(1, h*m+2):
        for ys in combinations(range(1 << (h*m)), b):
            if len(red([y | (1 << (h*m)) for y in ys])) < b:
                continue
            by_size[b] += 1
            r = len(red(diff(y, m, h, i) for y in ys for i in range(m)))
            rel = b*m-r
            formrank = len(red((y >> (m*i)) % (1 << m)
                               for y in ys for i in range(h)))
            assert rel <= b*formrank <= h*b*b
            max_rel[b] = max(max_rel[b], rel)
    print('fibres', m, h, 'tested by size', sorted(by_size.items()),
          'maximum relation dimensions', sorted(max_rel.items()))


def test_dependence():
    # For h=1 use coefficients of x(w)(1+z+Y(w)).
    # A dependent list of four Y in dimension 17 has at least 17
    # relations; even the weaker uniform bound 16 would be false.
    m = 17
    def anf(y, i):
        a = (1 << i) ^ (1 << (m+i))
        for j in range(m):
            if (y >> j) & 1:
                a ^= (1 << i) if i == j else (1 << (2*m+m*min(i,j)+max(i,j)))
        return a
    rows = [anf(y, i) for y in range(4) for i in range(m)]
    rel = 4*m - len(red(rows))
    assert rel > 16
    print('negative control: affine-dependent four matrices have', rel, 'relations (>16)')


def mul(u, v):
    x, y = u
    s, t = v
    return (x*s-y*t, y*s+x*t)


def plus(u, v):
    return (u[0] + v[0], u[1] + v[1])


def conj(z):
    return (z[0], -z[1])


def norm(z):
    return z[0]**2 + z[1]**2


def transform(array):
    values = list(array)
    step = 1
    while step < len(array):
        for i in range(len(array)):
            if i & step:
                a, b = values[i ^ step], values[i]
                values[i ^ step] = plus(a, b)
                values[i] = (a[0]-b[0], a[1]-b[1])
        step *= 2
    return values


def test_expansion(quotients):
    # d=k/2=2, m=2. Encode a matrix by the two column symbols.
    def q(x):
        a, b = x % 4, x // 4
        return 65535 ^ sum(1 << (4*w+v) for w, v in enumerate((0, a, b, a^b)))
    truth = list(map(q, range(16)))
    basis = red(truth)
    n = 1 << len(basis)
    lut = {0: 0}
    for j, r in enumerate(basis):
        lut.update({v ^ r: a ^ (1 << j) for v, a in lut.items()})
    masks = [lut[v] for v in truth]
    assert len(set(masks)) == 16 and 0 not in masks
    # Unit complex inputs and one sparse-frequency probe.
    words = []
    seed = 19030311
    for j in range(3):
        vals = []
        for _ in range(n):
            seed = (seed * 1664525 + 1013904223) % (1 << 32)
            vals.append(((1, 0), (0, 1), (-1, 0), (0, -1))[(seed >> 30) % 4])
        words.append(vals)
    words.append([((-1)**parity(w & masks[7]), 0) for w in range(n)])
    subs = {u: frozenset(span(u)) for u in quotients}
    mobius = {}
    for u in subs:
        for l in subs:
            if subs[l] <= subs[u]:
                j = len(u)-len(l)
                mobius[u, l] = (-1)**j * (1 << (j*(j-1)//2))
    for f in words:
        hat = transform(f)
        c = [hat[a] for a in masks]  # multiplied by n
        assert sum(map(norm, c)) <= n*n
        pruned = [v if i in masks else (0, 0) for i, v in enumerate(hat)]
        g = transform(pruned)  # multiplied by n
        total = sum(norm(v)**2 for v in g)
        b = {}
        exact = {}
        for u, cols in subs.items():
            first = second = (0, 0)
            for a, v in product(cols, repeat=2):
                x = components(a, 2, 4)
                y = components(v, 2, 4)
                i, j, k, l = [r + 4*s for r, s in zip(x, y)]
                assert masks[i] ^ masks[j] ^ masks[k] ^ masks[l] == 0
                term = mul(mul(c[i], c[j]), conj(mul(c[k], c[l])))
                first = plus(first, term)
                if red([a, v]) == u:
                    second = plus(second, term)
            b[u], exact[u] = first, second
        for u in subs:
            s = (0, 0)
            for l in subs:
                if (u, l) in mobius:
                    s = plus(s, mul((mobius[u, l], 0), b[l]))
            assert s == exact[u]
        assert sum(s[0] for s in exact.values()) * n == total
        assert sum(s[1] for s in exact.values()) == 0

        # Verify every translated affine projection bound and exact sum of squares.
        for line in (1, 2, 3):
            fibres = {}
            for x in range(16):
                a, v = x % 4, x // 4
                fibres.setdefault((min(a, a^line), min(v, v^line)), []).append(x)
            for ell in range(16):
                for indexes in fibres.values():
                    tmp = [(0, 0)]*n
                    for x in indexes:
                        tmp[masks[x]] = mul(((-1)**parity(ell & x), 0), c[x])
                    vals = transform(tmp)
                    assert max(map(norm, vals)) <= n*n
                    assert sum(map(norm, vals)) == n*sum(norm(c[x]) for x in indexes)
        # Direct sums and Fourier convolution moments to order eight.
        pair = [(0, 0)]*n
        for i, j in product(range(16), repeat=2):
            idx = masks[i] ^ masks[j]
            pair[idx] = plus(pair[idx], mul(c[i], conj(c[j])))
        cur = [(1, 0)] + [(0, 0)] * (n-1)
        for power in range(1, 5):
            nxt = [(0, 0)]*n
            for i, s in enumerate(cur):
                if s != (0, 0):
                    for j, z in enumerate(pair):
                        nxt[i ^ j] = plus(nxt[i ^ j], mul(s, z))
            cur = nxt
            assert cur[0] == (sum(norm(v)**power for v in g)//n, 0)
            assert cur[0][0]*n == sum(norm(v)**power for v in g)
        print('chart size', n, 'exact fourth numerator', total,
              'denominator', n**5, 'eighth numerator', cur[0][0],
              'denominator', n**8)


def test_pairs(d, n):
    # Distinct codimension-d zero spaces. q sums are XORs of their indicators.
    data = {sum(1 << x for x in span(u)): u
            for u in subspaces(range(1 << n)) if len(u) == n-d}
    count = Counter()
    first = {}
    by_r = Counter()
    for a, b in combinations(data, 2):
        q = a ^ b
        r = n-d-(bin(a & b).count('1').bit_length()-1)
        assert bin(q).count('1') == 2*((1 << (n-d))-(1 << (n-d-r)))
        assert bin(q).count('1') < (1 << n) - (1 << (n-d))
        by_r[r] += 1
        if r >= 2:
            assert q not in count
        else:
            w = red(data[a]+data[b])
            assert w == first.setdefault(q, w)
        count[q] += 1
    print('pairs', d, n, 'by r', sorted(by_r.items()),
          'multiplicities', sorted(Counter(count.values()).items()))


if __name__ == '__main__':
    test_odd()
    test_fibres(4, 1)
    test_fibres(2, 2)
    test_dependence()
    q = test_thin(2, 4)
    test_thin(1, 6)
    test_thin(3, 4)
    test_expansion(q)
    test_pairs(2, 5)
    test_pairs(3, 5)
    test_pairs(4, 5)
    test_pairs(3, 6)
    print('All checks passed.')
