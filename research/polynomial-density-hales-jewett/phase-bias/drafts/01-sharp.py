#!/usr/bin/env python3
"""PB-15. Exact tests of spread relations and exponential growth examples."""
from collections import Counter, defaultdict
from itertools import combinations
from moments import parity, red, span, subspaces


def spaces(n, r):
    out = {()}
    for _ in range(r):
        out = {red(b+(x,)) for b in out for x in range(1, 1 << n)
               if all(x < x ^ a for a in span(b)[1:])}
    return [span(b) for b in sorted(out)]


def first(d, n):
    full = (1 << (1 << n))-1
    qs = [full ^ sum(1 << a for a in k) for k in spaces(n, n-d)]
    hits = 0
    target = 1 << d
    lookup = defaultdict(list)
    t = target//2
    for part in combinations(range(len(qs)), t):
        z = 0
        for j in part:
            z ^= qs[j]
        lookup[z].append(part)
    for firsts in combinations(range(len(qs)), t+1):
        z = 0
        for j in firsts:
            z ^= qs[j]
        for lasts in lookup.get(z, ()):
            if lasts[0] <= firsts[-1]:
                continue
            hits += 1
            ids = firsts + lasts
            common = full
            for j in ids:
                common &= full ^ qs[j]
            assert n >= 2*d and bin(common).count('1') == 1 << (n-2*d)
            assert all((full ^ (qs[i] | qs[j])) == common for i, j in combinations(ids, 2))
    assert (hits > 0) == (n >= 2*d)
    print('odd lists', d, n, 'first length', target+1, 'unordered count', hits)


def cubic_spread():
    # F_2[u]/(u^3+u+1)
    def mul(x, y):
        z = 0
        for _ in range(3):
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 8:
                x ^= 11
        return z
    lines = [[x+8*mul(x, a) for x in range(8)] for a in range(8)]
    lines.append([8*x for x in range(8)])
    assert all(len(red(line)) == 3 for line in lines)
    cnt = Counter(x for line in lines for x in line)
    assert cnt[0] == 9 and all(cnt[i] == 1 for i in range(1, 64))
    # Lifting the same relation with one extra unused orbit toggle
    # in an address pair leaves a nonzero kernel coordinate.
    z = 0
    for i, line in enumerate(lines):
        q = (1 << 64)-1 ^ sum(1 << x for x in line)
        z ^= q | ((1 << 64) if i == 0 else 0)
    assert z == 1 << 64
    print('cubic spread: 9 lines checked; a single bad lift breaks the mask relation')


def hadamard(vals):
    a = vals[:]
    step = 1
    while step < len(a):
        for i in range(len(a)):
            if i & step:
                u, v = a[i ^ step], a[i]
                a[i ^ step] = u+v
                a[i] = u-v
        step *= 2
    return a


def growth(d, m):
    n = d+m
    supports = [a for a in range(1, 1 << n) if bin(a).count('1') <= d]
    def anf(v):
        poly = [int(i not in v) for i in range(1 << n)]
        for j in range(n):
            for i in range(1 << n):
                if (i >> j) & 1:
                    poly[i] ^= poly[i ^ (1 << j)]
        assert not any(c for i, c in enumerate(poly) if i not in supports)
        return sum(poly[t] << j for j, t in enumerate(supports))
    allfreq = {anf(v) for v in spaces(n, m)}
    chart = [anf({(w << d) | parity(w & x) | (parity(w & y) << 1)
                  for w in range(1 << m)})
             for x in range(1 << m) for y in range(1 << m)]
    assert len(set(chart)) == 1 << (2*m)
    assert set(chart) <= allfreq
    support = [int(i in chart) for i in range(1 << len(supports))]
    h = hadamard(support)
    f = [(v > 0) - (v < 0) for v in h]
    fourier = hadamard(f)
    c = fourier[chart[0]]
    assert all(fourier[a] == (c if a in chart else 0) for a in allfreq)
    assert (c << (2*m)) == sum(map(abs, h))
    assert (c << (m+1)) > len(h)
    mass = Counter(map(abs, h))
    assert mass[1 << (2*m)] == len(h) >> (m*(m+1)//2 + 2*m)
    print('growth', d, m, 'ambient', len(h), 'chart/retained', len(chart),
          len(allfreq), 'coefficient numerator', c, 'histogram', sorted(mass.items()))


def symmetric(m):
    # Check the conditional D and first-moment formulas directly by nullities.
    positions = [(i, j) for i in range(m) for j in range(i, m)]
    hist = Counter()
    for t in range(1 << len(positions)):
        a = [0]*m
        for k, (i, j) in enumerate(positions):
            if (t >> k) & 1:
                a[i] |= 1 << j
                a[j] |= 1 << i
        r = len(red(a))
        hist[r] += 1
    n = sum(hist.values())
    assert sum(v << (m-r) for r, v in hist.items())*(1 << m) == n*((2 << m)-1)
    assert 2*sum(v << r for r, v in hist.items()) > n*(1 << m)
    print('symmetric ranks', m, sorted(hist.items()))


if __name__ == '__main__':
    for d, n in [(1,1),(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(2,5)]:
        first(d, n)
    cubic_spread()
    for d, m in [(2,0),(2,1),(2,2),(2,3),(3,0),(3,1),(4,0)]:
        growth(d, m)
    for m in range(6):
        symmetric(m)
    print('All checks passed.')
