"""Check numerical slack and exponent identities in the 3D construction.

No tree or huge graph is materialised here. These are the scalar checks of
(S1)--(S11), (E1)--(E10) and (U18)--(U19), not a proof of the lemmas.
"""
from fractions import Fraction as F


def check(condition, item):
    if not condition:
        raise ArithmeticError(item)


def power_of_two(exponent):
    return F(2)**exponent


def sphere():
    a = power_of_two(-14)
    b = power_of_two(-20)
    # All comparisons use upper bounds for the larger rotation ball
    # and lower bounds for the smaller one.
    check(F(1, 2)**3/128/(F(1, 4)) == F(1, 256), "nested mass")
    check(12*a < F(1, 256), "dominant-label comparison")
    check(power_of_two(-30)*128 <= b, "pointwise chord error")
    check(a/3 > 2*b and a > b, "two visible labels")
    check(2*(1-b) > 1+b and 2*(1-a) > 1+b, "proper on pure points")
    check(2*(1-6*a) > 1+b, "final constant label")
    check(2*F(1, 16)+F(1, 16) < 1, "odd-chain exclusions")
    check(4*16*power_of_two(-42)/power_of_two(-34) < 1, "common threshold")
    check(64*2*power_of_two(-38) <= power_of_two(-30), "hardening")
    check((1+1152/b)*power_of_two(-34)+8*power_of_two(-6) < 1, "net cover")
    print("sphere: purity, hardening, two circle passes and net losses pass")


def space():
    M, V = 2**15, power_of_two(-15)
    check(M/V == 2**30, "block count")
    check(F(16, 3)*2 < 16, "two dyadic tails")
    # Exponents of 2, in the basis (1, q, h, d, J) of affine forms.
    # This verifies identities for all input values by coefficient matching.
    def coefficients(linear):
        zero = (0,)*4
        c = linear(*zero)
        return (c,) + tuple(linear(*(int(i == j) for j in range(4)))-c
                            for i in range(4))

    l = coefficients(lambda q, h, d, J: 2*q+h+5*d+5*J+96)
    budget = coefficients(lambda q, h, d, J: 2*q+44+h+5*(d+6+(J-1))+12+15)
    check(l == budget, "terminal conflict exponent")
    check(coefficients(lambda q, h, d, J: 15-(53+3*q)) ==
          coefficients(lambda q, h, d, J: -23-15-3*q), "energy loss")
    check(coefficients(lambda q, h, d, J: 60+2*h-35-2*h) ==
          (25, 0, 0, 0, 0), "sum of lower bounds")
    check(6*F(1, 32)+F(1, 32) < F(1, 2), "disjoint quotas")
    check(16*power_of_two(-22) == power_of_two(-18), "coarse mismatch")
    check(256*power_of_two(-18) < F(1, 100), "reservations")
    check(F(16*(15+6), 4096) < 1, "conflict after hardening")
    check(power_of_two(24-44)+7*power_of_two(-12) < F(1, 100), "translated pair")
    check(F(1, 7)-7*(F(1, 256)+F(3, 2048)) > F(1, 20), "rainbow ball")
    check(F(1, 7)-7*F(3, 2048) > F(1, 10), "component")
    check(F(4, 256**3) > power_of_two(-24), "ball volume")
    check(power_of_two(-24)/960-power_of_two(-44)/480 >=
          power_of_two(-35), "per-radius overlap")
    check(2**25 > 32*M+1, "final contradiction")
    print("space: recursion, cutoffs, overlap and Fourier losses pass")


def matrix():
    check(F(1) - F(1, 16) - F(1, 16) - F(3, 4) == F(1, 8), "assignment")
    check(F(1, 4)-F(64, 2**10) == F(3, 16), "radial")
    check(F(3, 4)-F(1, 4) == F(1, 2), "gap")
    print("grid: local, radial and objective margins pass")


if __name__ == "__main__":
    sphere()
    space()
    matrix()
