"""Finite controls for the common group module. No proof depends on these."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def lattice_control():
    box = list(product(range(-2, 3), repeat=2))
    counts = [1, 0, 0]
    families = [([], 1)]
    for v in box:
        if v != (0, 0):
            counts[1] += 1
            families.append(([v], max(map(abs, v))))
    for v, w in combinations(box, 2):
        determinant = abs(v[0]*w[1] - v[1]*w[0])
        if determinant:
            counts[2] += 1
            families.append(([v, w], determinant))
    for columns, delta in families:
        modulus = 9*delta
        group = [t for t in product(range(modulus), repeat=2)
                 if all(dot(t, v) % modulus == 0 for v in columns)]
        # The two-variable Cramer numerators have modulus at most eight.
        span = {tuple(sum(r*v[i] for r, v in zip(coef, columns))
                      for i in range(2))
                for coef in product(range(-8, 9), repeat=len(columns))}
        for v in box:
            assert (v in span) == all(dot(v, t) % modulus == 0 for t in group)
    print("bounded lattice families checked for ranks 0, 1, 2:", counts)


def monomial(x, mask):
    return prod(x[i] for i in range(len(x)) if (mask >> i) & 1)


def weight(y, t, subset):
    return prod(1 + y[i]*t[i] for i in range(len(y)) if (subset >> i) & 1)


def normalize(point, home):
    return tuple(a*b for a, b in zip(point, home))


def sign_control():
    # The relation 2 e_i forces every group coordinate to be a sign.
    size = 3
    signs = list(product((-1, 1), repeat=size))
    masks = range(1 << size)
    cases = [0, 0, 0, 0]
    checked = 0
    for support in range(1, 1 << len(signs)):
        old = [x for i, x in enumerate(signs) if (support >> i) & 1]
        if any(len({x[i] for x in old}) < 2 for i in range(size)):
            continue
        checked += 1
        old = [normalize(x, old[0]) for x in old]
        moments = [sum(monomial(x, m) for x in old) for m in masks]
        relation = {m for m in masks if moments[m] == len(old)}
        group = [t for t in signs if all(monomial(t, m) == 1 for m in relation)]
        for subset in masks:
            if any(m & subset == m and moments[m] not in (0, len(old))
                   for m in masks):
                continue
            cases[bin(subset).count("1")] += 1
            c = sum(m & subset == m for m in relation)
            assert c >= 1
            for t in group:
                assert sum(weight(y, t, subset) for y in old) == c*len(old)
            for y in old:
                assert sum(weight(y, t, subset) for t in group) == c*len(group)
            for i in range(size):
                retention = {F(sum(t[i]*y[i]*weight(y, t, subset) for t in group),
                               c*len(group)) for y in old}
                assert len(retention) == 1
                coefficient = next(iter(retention))
                assert F((subset >> i) & 1, 2) <= coefficient <= 1
    print("three-sign laws checked:", checked)
    print("admissible subsets by size 0, 1, 2, 3:", cases)


def cyclic_control():
    # One variable uniform on cube roots. Store a+b ω as (a,b).
    roots = [(1, 0), (0, 1), (-1, -1)]
    for j in range(3):
        coefficients = [2 if j == i else F(1, 2) for i in range(3)]
        moment = tuple(sum(weight*root[k] for weight, root in
                           zip(coefficients, roots))/3 for k in range(2))
        assert moment == tuple(F(x, 2) for x in roots[j])
    print("exact first-character retention on third roots: 1/2")


def negative_controls():
    # Dropping phase normalization can make the density identically zero.
    group = [(x, y, x*y) for x, y in product((-1, 1), repeat=2)]
    old = [(x, y, -x*y) for x, y in product((-1, 1), repeat=2)]
    assert all(weight(z, t, 7) == 0 for z in old for t in group)
    # A modulus not divisible by the full minor can saturate a relation.
    v = (1, -1)
    doubled = (2, -2)
    ann = [t for t in product(range(3), repeat=2) if dot(t, doubled) % 3 == 0]
    assert all(dot(t, v) % 3 == 0 for t in ann)
    assert v[0] % 2 != 0
    # M=2 with no bounded relations introduces an accidental second power.
    # For z in {1,i,-1,-i} the transformed value is Re z.
    ratios = {(a*F(sum(t*(1+t*a) for t in (-1, 1)), 2),
               -b*F(sum(t*(1+t*a) for t in (-1, 1)), 2))
              for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))}
    assert ratios == {(0, 0), (1, 0)}
    # Pairwise unbiased signs can have a biased nonconstant triple product.
    signs = list(product((-1, 1), repeat=3))
    pmf = [F(2 + prod(x), 16) for x in signs]
    moments = [sum(p*monomial(x, m) for x, p in zip(signs, pmf))
               for m in range(8)]
    assert moments == [1, 0, 0, 0, 0, 0, 0, F(1, 2)]
    print("negative controls: phase loss, saturation, short modulus, partial lists")


if __name__ == "__main__":
    lattice_control()
    sign_control()
    cyclic_control()
    negative_controls()
