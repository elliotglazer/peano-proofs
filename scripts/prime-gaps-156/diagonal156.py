"""Symbolic check of the two-mark kernel by clearing linear factors.

Every summand has degree -5. The test compares all integer coefficients
after expansion. No Fourier data, test-point interpolation or CAS is used.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Assertions are required. Run without -O.")

a, b, c, d = [tuple(int(i == j) for j in range(4)) for i in range(4)]
zero = (0, 0, 0, 0)
basis = (a, b, c, d)


def add(*forms):
    return tuple(map(sum, zip(*forms)))


def minus(u, v):
    return tuple(x-y for x, y in zip(u, v))


def mul(poly, linear):
    out = Counter()
    for m, coef in poly.items():
        for v, z in zip(basis, linear):
            if z:
                out[add(m, v)] += coef*z
    return out


def expand(factors, coef):
    return reduce(mul, factors, Counter({zero: coef}))


def pieces(x, u):
    """Let P,Q,D,S stand for sum, difference, difference, sum in the paper."""
    A, B = add(a, b), add(c, d)
    twice = dict(P=A, Q=minus(add(x, x), A), S=B, D=minus(add(u, u), B))
    def term(word, power, k, weight):
        groups = [add(*(twice[v] for v in g)) for g in word]
        R = [add(*groups[i:]) for i in range(len(word))]
        R += [R[k]]*power
        assert len(R) == 5
        z = Q(weight, 2)
        den = Counter()
        for f in R:
            scale = gcd(*f)
            assert scale > 0 and min(f) >= 0
            den[tuple(t//scale for t in f)] += 1
            z /= scale
        return z, den
    # Counts times the lengths are the area terms multiplied by 16.
    area = {"QPDS": (0,0,0,8), "QDPS": (0,0,5,8), "QDSP": (0,0,4,0),
            "DQPS": (0,0,4,8), "DQSP": (0,0,3,0)}
    for word, v in area.items():
        for i, n in enumerate(v):
            if n:
                yield term(word, 1, i, n)
    # On the diagonals one factor of two comes from the square moment.
    for j, k in ("PS", "SP"):
        yield term(["QD", j, k], 2, 1, 1)
    for j, k in ("QD", "DQ"):
        yield term([j, k, "PS"], 2, 2, -1)


def main():
    z = add(*basis)
    target = Counter([c, d, z]+[add(i, j) for i, j in combinations(basis, 2)])
    terms = [piece for x in (a,b) for u in (c,d) for piece in pieces(x,u)]
    common = reduce(lambda u, v: u | v, (v for t, v in terms), target)
    scale = lcm(*(t.denominator for t, v in terms))
    left = Counter()
    for t, v in terms:
        left.update(expand((common-v).elements(), int(scale*t)))
    right = expand([minus(z, w) for w in basis]+list((common-target).elements()), scale)
    n = sum(common.values())-5
    assert n == 11 and all(sum(m) == n for m in right)
    assert left == right and right and all(v > 0 for v in right.values())
    print("Rational terms", len(terms), "denominator degree", n+5,
          "integer scale", scale, "nonzero coefficients", len(right))
    print("Cleared polynomials agree, including both line contributions")


if __name__ == "__main__":
    main()
