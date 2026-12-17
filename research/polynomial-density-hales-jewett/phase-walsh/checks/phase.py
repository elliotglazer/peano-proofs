#!/usr/bin/env python3
"""Finite exact checks for equality and for the alternate odd-order relation."""
from collections import Counter
from itertools import combinations, product
from math import gcd


def group(moduli):
    words = list(product(*[range(q) for q in moduli]))
    lookup = {w: j for j, w in enumerate(words)}
    def add(x, y):
        return tuple((a + b) % q for a, b, q in zip(x, y, moduli))
    return [[lookup[add(x, y)] for y in words] for x in words]


def bounds(table, modulus, f, top):
    # Test all possible differences (not only generator ones).
    derivatives = {f}
    for order in range(1, top + 2):
        derivatives = {tuple((p[row[i]] - p[i]) % modulus
                             for i in range(len(p))) for p in derivatives for row in table}
        if all(not any(p) for p in derivatives):
            return order - 1
    return top + 1


def disk_defect(table, q, f, d):
    # Real norm squared as an integer in Gaussian or Eisenstein coordinates.
    n = len(table)
    b = 1 << d
    if q == 4:
        x = b*(f.count(0)-f.count(2))-n
        y = b*(f.count(1)-f.count(3))
        norm = x*x+y*y
    elif q == 3:
        x = b*(f.count(0)-f.count(2))-n
        y = b*(f.count(1)-f.count(2))
        norm = x*x-x*y+y*y
    else:
        raise ValueError(q)
    return (n*(b-1))**2-norm


def is_extremal(table, q, f, d):
    if d == 1 or not any(f):
        return True
    n = len(f)
    K = {i for i, a in enumerate(f) if a == 0}
    return (q == 4 and all(x in (0, 2) for x in f) and (len(K) << d) == n
            and all(table[i][j] in K for i in K for j in K)
            and all(table[i][i] in K for i in range(n)))


def examples(moduli, q, top=4):
    table = group(moduli)
    n = len(table)
    counts = [0] * top
    exact = [0] * top
    for tail in product(range(q), repeat=n-1):
        f = (0,) + tail
        first = bounds(table, q, f, top)
        for d in range(1, top + 1):
            predicted = is_extremal(table, q, f, d)
            if first > d:
                assert d == 1 or not predicted
                continue
            counts[d-1] += 1
            D = disk_defect(table, q, f, d)
            assert D >= 0 and (D == 0) == predicted
            if D:
                assert D * (1 << (2*d)) > n*n
            else:
                exact[d-1] += 1
    print("Q1 H=%s q=%d admissible=%s boundary=%s" %
          ("x".join(map(str, moduli)), q, counts, exact))


def controls():
    t4 = group([4])
    f = (0, 2, 2, 2)
    assert disk_defect(t4, 4, f, 2) == 0
    assert bounds(t4, 4, f, 3) == 3
    # Counting values gives the same algebraic disk equality, but a
    # positive set which is not a subgroup violates degree two.
    t8 = group([8])
    f = (0, 0, 2, 2, 2, 2, 2, 2)
    assert disk_defect(t8, 4, f, 2) == 0
    assert bounds(t8, 4, f, 2) > 2
    t3 = group([3])
    assert bounds(t3, 3, (0, 1, 2), 1) == 1
    assert disk_defect(t3, 3, (0, 1, 2), 1) == 0
    print("Q2 cyclic index four, wrong positive set and ternary linear controls separated")


def hexagon():
    # Multiply -(UV)^-1 (U-1)(V-1)(UV-1), then translate by -A.
    terms = Counter({(-2, -1): -1})
    for dx, dy in [(1, 0), (0, 1), (1, 1)]:
        tmp = Counter()
        for (x, y), c in terms.items():
            tmp[x+dx, y+dy] += c
            tmp[x, y] -= c
        terms = Counter({k: v for k, v in tmp.items() if v})
    expected = {(0, 0): 1, (-1, 1): 1, (-2, -1): 1,
                (-2, 0): -1, (-1, -1): -1, (0, 1): -1}
    assert dict(terms) == expected
    rows = list(terms)
    dets = Counter(abs(u[0]*v[1]-u[1]*v[0])
                   for u, v in combinations(rows, 2) if any(u) and any(v))
    assert set(dets) == {1, 2, 3}
    full = [a+b+c for a, b, c in product(rows, repeat=3) if any(a+b+c)]
    bad = []
    for a, b in combinations(full, 2):
        minors = [a[i]*b[j]-a[j]*b[i] for i, j in combinations(range(6), 2)]
        g = gcd(*minors)
        assert g and g in (1, 2, 3, 4, 6)
        if g % 3 == 0:
            assert all((x+y) % 3 == 0 for x, y in zip(a, b))
            bad.append((a, b))
    assert len(full) == 215 and 2*len(bad) == 26
    assert 2*len(bad) + len(full) < (1 << 8)
    assert len({tuple(x % 2 for x in a) for a in rows}) < 6
    print("Q3 signed hexagon, |det|=%s, product rows=%d, exceptional ordered pairs=%d,"
          " mod-two excluded" % (dict(sorted(dets.items())), len(full), 2*len(bad)))


if __name__ == "__main__":
    for params in [[2], [4], [2, 2], [2, 2, 2], [2, 4], [8], [3], [2, 3]]:
        examples(params, 4)
    for params in [[3], [3, 3], [2, 3]]:
        examples(params, 3)
    controls()
    hexagon()
