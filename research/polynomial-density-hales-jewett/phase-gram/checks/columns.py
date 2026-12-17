#!/usr/bin/env python3
"""Small exact collision and finite reconstruction controls for pg:direct."""
from collections import Counter
from itertools import product
from fractions import Fraction as R
from math import comb, gcd


def subgroup(vectors, modulus):
    S = {tuple(0 for _ in vectors[0])}
    for v in vectors:
        S = {tuple((x+t*a) % modulus for x, a in zip(y, v))
             for y in S for t in range(modulus)}
    return S


def verify(labels, m, polar):
    # Two infinite pools represented by one full alphabet each, duplicated
    # in the first pool to permit the missing diagonal.
    V = labels+labels
    columns = [tuple(polar(x, t) % m for x in V) for t in labels]
    G = subgroup(columns, m)
    assert len(G) == len(labels)
    # Recover active columns with omitted diagonal.
    lifts = []
    for i, x in enumerate(V):
        possible = [v for v in G
                    if all(v[j] == polar(x, y) % m for j, y in enumerate(V) if i != j)]
        assert len(possible) == 1
        lifts.append(possible[0])
        assert lifts[i][i] == polar(x, x) % m
    assert set(lifts) == G
    # A relation on up to three generators survives in evaluations omitting
    # the affected slots. Here use a copy of every label to evaluate.
    for i, j, k in product(range(len(labels)), repeat=3):
        relation = all((v[i]+v[j]-v[k]) % m == 0 for v in G)
        image_zero = all((x+y-z) % m == 0 for x, y, z in zip(lifts[i], lifts[j], lifts[k]))
        assert relation == image_zero
    return len(V)


def finite():
    seen = 0
    max_order = 0
    lifts = 0
    for m in range(1, 10):
        labels = tuple(range(m))
        for k in range(m):
            if gcd(k, m) != 1:
                continue
            lifts += verify(labels, m, lambda x, y: k*x*y)
            # q(j)=j theta + (j choose 2) k/m. Need order 2m in even modulus.
            theta = R(-comb(m, 2)*k, m*m)
            q = [(j*theta + R(comb(j, 2)*k, m)) % 1 for j in labels]
            for x, y in product(labels, repeat=2):
                assert (q[(x+y) % m]-q[x]-q[y]-R(k*x*y, m)) % 1 == 0
            assert q[0] == 0
            max_order = max(max_order, *(x.denominator for x in q))
            if not m % 2:
                assert (q[1]*m) % 1 != 0
            seen += 1
    for width in (2, 3):
        labels = list(product((0, 1), repeat=width))
        lifts += verify(labels, 2, lambda x, y: sum(u*v for u, v in zip(x, y)))
        seen += 1
    print("M7 perfect groups %d missing-diagonal lifts %d max quadratic order %d" %
          (seen, lifts, max_order))
    # With no duplicate rows the missing diagonal may have many extensions.
    possible = [v for v in subgroup([(1, 0), (0, 1)], 2) if v[1] == 0]
    assert len(possible) == 2
    print("M7 loss of cofinite generation, extensions", len(possible))


def collisions():
    # Sums in the free group (infinite-order column copies).
    for l in (1, 2, 8, 32, 128):
        p = [R(comb(l, i), 2**l) for i in range(l+1)]
        c = sum(a*a for a in p)
        assert c == R(comb(2*l, l), 4**l)
        assert c <= R(comb(l, l//2), 2**l)
        print("M8 repeated copies %d collision %.10f" % (l, float(c)))
    # Distinct powers with all subset sums distinct.
    for l in (1, 6, 12):
        values = {0}
        for i in range(l):
            values |= {x+2**i for x in values}
        assert len(values) == 2**l
    # If exchangeability fails a single exceptional infinite-order column
    # gives collision probability 1/2 for every greater number of sites.
    C = Counter({0: 1})
    for x in [1]+[0]*63:
        C += Counter({k+x: m for k, m in C.items()})
    collision = sum(R(v, 2**64)**2 for v in C.values())
    assert collision == R(1, 2)
    print("M8 negative nonexchangeable collision", collision)


if __name__ == "__main__":
    finite()
    collisions()
