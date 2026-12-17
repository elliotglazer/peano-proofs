"""Finite checks for (O1)-(O29) in the plane angular separation draft.

This audits the mask and window combinatorics, numerical slack and scalar
growth. The measure estimates and geometric transports still need proofs.
"""
from fractions import Fraction as F
from itertools import combinations


def small_masks():
    for n in (1, 2):
        for s in combinations(range(5), n):
            yield frozenset(s)


def mask_checks():
    diag = [{i, (i+2) % 5} for i in range(5)]
    for n, expected in [(3, 9), (4, 7), (5, 5)]:
        edges = [{i, (i+1) % n} for i in range(n)]
        count = 0
        for mask in small_masks():
            if not all(mask-edge for edge in edges):
                continue
            count += 1
            if n == 3:
                assert any(mask-edge <= {3, 4} for edge in edges)
                continue
            if n == 4:
                group = {4} if 4 in mask else set(mask)
                assert group in [{4}, {0, 2}, {1, 3}]
            else:
                group = set(mask)
                assert group in diag
            for i in group:
                assert any(mask-edge == {i} for edge in edges)
        assert count == expected
    assert all(d & {2, 3} for d in diag[:4])
    for i, d in enumerate(diag):
        assert {j for j, g in enumerate(diag) if not d & g} == {
            (i-1) % 5, (i+1) % 5}
        # A single avoiding sample represents i on both diagonals through it.
        edge = {(i+2) % 5, (i-2) % 5}
        assert edge in edges
        assert all(g-edge == {i} for g in diag if i in g)


def window_checks():
    labels = set(range(5))
    diag = [{i, (i+2) % 5} for i in labels]
    nb = [{(i-1) % 5, (i+1) % 5} for i in labels]
    lists = [frozenset(s) for n in range(1, 6) for s in combinations(labels, n)]

    def compatible(a, b):
        return not a & b and all(nb[i] & b for i in a) and all(nb[i] & a for i in b)

    def common(a):
        return set.intersection(*(diag[i] for i in a))

    def words(s):
        if len(s) == 6:
            if compatible(s[-1], s[0]):
                yield s
        else:
            for b in lists:
                if not s or compatible(s[-1], b):
                    yield from words(s + [b])

    for a in lists:
        assert bool(common(a)) == all(not nb[i] & a for i in a)
    total = opposite = 0
    for word in words([]):
        total += 1
        a, b = word[0], word[3]
        if not (common(a) or common(b)):
            opposite += 1
            assert any(nb[i] <= a | b for i in a & b)
    assert (total, opposite) == (3110, 40)


def binary_checks():
    h = F(1, 2)
    # Initial spindle mean and purity using pi < 4.
    assert F(1, 128*7*2*4*2) > h**14
    assert (1 + 5*2**17*5)*h**4096 * 2**16 < h**2048
    # Derivative numerators after clearing the indicated powers of v'.
    a, b, c = 4, 256, 2**16
    assert 4*(1+2*a*a) <= b
    assert 4*(1+6*a*b+2*a**3) <= c
    assert 4*(1+8*a*c+6*b**2+12*a*a*b+2*a**4) <= 2**32
    assert 2**32 * 2**7 <= 2**40
    assert 2**12 * 2**(40*5) < 2**224
    # Ideal word remainder and actual comparison in (O19)-(O21).
    assert 2**224 * h**1024 < F(1, 8)
    assert 2**41 * (2**8 - 1) < 2**50
    assert 8 * 2**7 * 2**40 * (2**50+2) < 2**110
    assert 2*(9*2**8 * (2**161+1)) + 2**110*8 + 2**51 < 2**224
    # Growth, oscillation, overlap and covering impurity.
    assert F(1, 4) - F(2, 128) >= F(1, 8)
    assert F(32*3, 256) < F(1, 2)  # exp(1/2) < 2
    assert 3**128 < 2**256
    assert h**264 + 2*h**1024 < h**263
    assert 2 + 8*2**264 <= 2**268
    assert 2*(h**2048 + 8*2**224*h**4096) < h**2046
    assert 2**(268+256)*(h**2046 + 32*2**224*h**4096) < h


def mask_and_transport_checks():
    h = F(1, 2)
    # The cap, membership, raw failure and erasure estimates.
    assert 8*7 < 128
    assert 24*h**30+20*h**20+8*(10+10*(1+25))*h**30 < 1
    assert 6*(h**32 + 2*h**16 + 51*h**32) < 1
    assert h**20+16*8*h**16 < 1
    assert 2**41*h**130 < 1
    # For P >= 2^12 and J0=P/2^12, 24*P*2^(-8P) < 1/100.
    assert 24*F(4096, 2**(8*4096)) < F(1, 100)
    assert (1+16*4096)*6**(2*4096) < 2**(8*4096)
    assert 2*36 < 2**8  # ratio bound when increasing P
    # Joint reference cell, transversality and auxiliary arcs.
    assert 3*h**24 < F(1, 200)
    assert 200*h**16 < 1
    assert F(1+7*2, 100) < F(1, 3)
    assert 224*h**12 < h
    assert 16*h**12*h > 8*h**24
    assert 3*h**60 < h**25
    # Gap displacement, Taylor remainder and return sweep.
    assert 8*h**24 < F(1, 100)
    assert 4*h**24 < F(1, 16)
    assert 2*(4+2)*h**24+h**60 < F(1, 8)
    # The five-cycle contacts, forced steps and mass bound.
    assert (2+2+1)*h**36 < h**20
    assert 2**42*h**20*h**(128*2) < F(1, 8)
    assert 62*h**60 + 4*h**32 + 256*h**36 + 24*h**20 < F(1, 20)
    assert F(1, 16)+8*h**24 < 1


def scalar_growth():
    # Store exponents of X, with X >= 2^4096, all external inputs, L_j,
    # a_j, nu and mu and their reciprocals. Every factor <= 2^4096
    # costs at most one unit. P(t) uses one further unit for rounding.
    j0 = 4

    def q(a):
        return 1+a+j0

    def k(v):
        return 1+16*v

    def mask(eps):
        u = q(2+eps)+1
        beta = 1+u+eps
        radius = beta+2
        cells = beta+3
        return beta, radius, cells

    def reference(j):
        v = 1+j
        z = 1+v+k(v)
        return v, z

    beta1, r1, j1 = mask(3)
    v1, z1 = reference(j1)
    c, va, ma = 1+z1, 2, 3
    b1 = max(1, r1+1, 1+c+2*va+2*k(va))
    p0 = 1+c+ma+k(va)
    m = q(1)+1
    jm = 3+c+va
    e4 = 1+max(2, z1, p0+ma+jm, c+1+ma)
    beta2, r2, j2 = mask(1+2*m)
    v2, z2 = reference(j2)
    vs, B = 1+m, 1+m+j2
    w = max(z2+1, 1+B+2*k(vs))
    b2, occurrence = w+1, w+2
    e = max(e4, m+1, 2, 1+w)
    v = max(v1, v2, va, vs)
    gamma, chi = 1+m, 1+e
    omega = 1+gamma+chi+k(v)
    beta3, r3, j3 = mask(1+chi+omega)
    j = max(j3, 1+w)
    df = chi+1+j+k(v)
    tau = max(1, beta1, beta2, beta3)
    r = max(2, 1+max(r1, r2, r3), 1+chi+j, df,
            q(1)+1+j, occurrence+1)
    eta = max(2*tau, 1+gamma+2*df, 2)
    assert max(b1, b2, r, eta) < 2**30


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run the checks without -O")
    mask_checks()
    window_checks()
    binary_checks()
    mask_and_transport_checks()
    scalar_growth()
    print("Plane angular checks passed, including 3110 window lists and 40 contact cases.")
