#!/usr/bin/env python3
"""Exact finite diagnostics for the Walsh game. Python 3.9, stdlib only.
No random seeds, input data, numerical eigenvalues or external solvers.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from functools import reduce
from operator import xor


def weight(a):
    return bin(a).count("1")


def span(vectors):
    out = {0}
    for v in vectors:
        out |= {x ^ v for x in out}
    return frozenset(out)


def kernels(n, dimension):
    return {s for b in combinations(range(1, 1 << n), dimension)
            for s in [span(b)] if len(s) == 1 << dimension}


def table(s):
    return sum(1 << k for k in s)


def truth_variables(n, d):
    return [table(z for z in range(1 << n) if z & u == u)
            for u in range(1, 1 << n) if weight(u) <= d]


def truth_tables(n, d):
    q = [0]
    for f in truth_variables(n, d):
        q += [x ^ f for x in q]
    return q


def columns(n, r):
    # Compute the uniform law, the point sampler perturbations, and the
    # exact second weight independently from truth tables.
    d = n - r
    npt, t = (1 << n) - 1, (1 << r) - 1
    ks = kernels(n, r)
    sharp = {table(k) for k in ks}
    assert len(sharp) == len(ks)
    count = len(ks)
    for v in range(1, npt + 1):
        assert npt * sum(v in k for k in ks) == count * t
        for u in range(1, v):
            assert npt * (npt - 1) * sum(v in k and u in k for k in ks) == count * t * (t - 1)
    full = (1 << (1 << n)) - 1
    supports = [full ^ q for q in truth_tables(n, d)]
    assert len(set(supports)) == len(supports)
    sizes = [weight(s) - 1 for s in supports]
    assert min(sizes) == t
    assert {s for s, w in zip(supports, sizes) if w == t} == sharp
    gap = min(w - t for w in sizes if w > t)
    assert gap == ((1 << (r - 1)) if r >= 2 and d >= 2 else (1 << r))
    if t:
        # Small sampler perturbation: p_1=1/N +/- 1/(4N),
        # p_v=1/N -/+ 1/(4N(N-1)) elsewhere, at total denominator L.
        den = 4 * npt * (npt - 1)
        for sign in [-1, 1]:
            b1 = 4 * (npt - 1) + sign * (npt - 1)
            b0 = 4 * (npt - 1) - sign
            assert b1 + (npt - 1) * b0 == den
            min_num = min((b1 - b0) * ((s >> 1) & 1) + w * b0
                          for s, w in zip(supports, sizes))
            loss = Fraction(2 * (den * t // npt - min_num), den)
            error = Fraction(abs(b1 - den // npt), den)
            assert error == loss * (npt - 1) / (2 * (t if sign > 0 else npt - t))
    else:
        # Any law is optimal. Non-uniform point mass is a control.
        assert table([0]) in sharp
        assert min(1 if s & 2 else -1 for s in supports) == -1
    print("P1 n=%d D=%d truth=%d kernels=%d gap=%d value=%s"
          % (n, d, len(supports), len(ks), gap, Fraction(2*t, npt) - 1))


def rank_test(n, d):
    # Top coefficient by direct parity on the face vs. determinant by Leibniz.
    number = 0
    for forms in permutations(range(1, 1 << n), d):
        if len(span(forms)) != 1 << d:
            continue
        number += 1
        K = [v for v in range(1 << n) if all(weight(v & a) % 2 == 0 for a in forms)]
        assert len(K) == 1 << (n - d)
        present = False
        for J in combinations(range(n), d):
            mask = sum(1 << i for i in J)
            c = sum(v not in K for v in range(1 << n) if v & mask == v) % 2
            det = sum(all(a & (1 << i) for a, i in zip(forms, perm))
                      for perm in permutations(J)) % 2
            assert c == det
            present |= bool(c)
        assert present
    return number


def sparse():
    ks = sorted(kernels(4, 2), key=table)
    def tilings(rest, k):
        if not rest:
            return [k]
        first = min(rest)
        out = []
        for x in ks:
            if first in x and x <= rest | {0}:
                out.extend(tilings(rest - x, k + [x]))
        return out
    solutions = tilings(set(range(1, 16)), [])
    assert len(solutions) == 56
    for S in solutions:
        assert len(S) == 5
        assert all(sum(x in k for k in S) == 1 for x in range(1, 16))
    bad = solutions[0][:-1] + [solutions[0][0]]
    assert any(sum(x in k for k in bad) != 1 for x in range(1, 16))
    print("P3 n=4 r=2 56 partitions into 5 spaces, repeated-space control rejected")


def orbits(n, d, group):
    left = set(product(range(n), repeat=d))
    out = []
    while left:
        a = min(left)
        orbit = {tuple(a[i] for i in p) for p in group}
        assert orbit <= left
        out.append(orbit)
        left -= orbit
    return out


def physical(n, d, group):
    # Determine the active addresses on each tuple directly.
    cells = orbits(n, d, group)
    bits = 1 << len(cells)
    signed = [(-1) ** weight(x) for x in range(bits)]
    p = 0
    used = set()
    for z in range(1, 1 << n):
        active = 0
        for j, o in enumerate(cells):
            values = {all(z & (1 << site) for site in a) for a in o}
            assert len(values) == 1
            active |= int(values.pop()) << j
        used.add(active)
        support = [sum(1 << i for i in set(min(o))) for o in cells]
        by_support = sum((1 << j) for j, s in enumerate(support) if s & z == s)
        assert by_support == active
        for x in range(bits):
            if x & active:
                continue
            y = x | active
            for m in range(bits):
                assert signed[m & x] * signed[m & y] == signed[m & by_support]
                p += 1
    assert len(used) == (1 << n) - 1
    q = [reduce(xor, [table(z for z in range(1 << n) if s & z == s)
                      for j, s in enumerate(support) if m & (1 << j)], 0) for m in range(bits)]
    assert set(q) == set(truth_tables(n, d))
    print("P4 n=%d d=%d group=%d orbitbits=%d pair-mask tests=%d" %
          (n, d, len(group), len(cells), p))


def controls():
    # Ignoring repeated sites in the ADDRESS SET destroys singleton changes.
    cells = orbits(2, 2, list(permutations(range(2))))
    off = [o for o in cells if len(set(min(o))) == 2]
    assert not any(all(i == 0 for i in min(o)) for o in off)
    # Counting the two images as two independent increments misses a sign.
    assert len(off) == 1 and (-1)**len(off[0]) == 1 and (-1)**len(off) == -1
    # If the two exteriors are allowed to differ, an exterior mask changes.
    x, y, mask = 0b000, 0b101, 0b100
    assert (-1)**(weight(x & mask) + weight(y & mask)) == -1
    assert (-1)**weight(0b001 & mask) == 1
    # Dependent forms can lose the expected top degree.
    assert [1 ^ ((1 ^ (x & 1)) ** 2) for x in range(4)] == [0, 1, 0, 1]
    # Uniform independent rows without rank conditioning are not extremal.
    agreements = sum(1 for a, b in product(range(4), repeat=2) if not ((a | b) & 1))
    assert agreements == 4   # 1/4 instead of 0 for a single point at n=d=2
    print("P5 missing loops, orbit double-count, wrong exterior, row dependence,"
          " and unrestricted rank controls separated")


if __name__ == "__main__":
    for n in range(1, 6):
        for d in range(1, n + 1):
            if len(truth_variables(n, d)) <= 16:
                columns(n, n-d)
    total = sum(rank_test(n, d) for n in range(1, 5) for d in range(1, n + 1))
    print("P2 independent ordered lists=%d" % total)
    sparse()
    for n, d in [(1, 3), (2, 2), (2, 3), (3, 2)]:
        P = list(permutations(range(d)))
        for g in [[P[0]], P]:
            physical(n, d, g)
    physical(2, 3, [(0, 1, 2), (1, 2, 0), (2, 0, 1)])
    physical(2, 3, [(0, 1, 2), (1, 0, 2)])
    controls()
