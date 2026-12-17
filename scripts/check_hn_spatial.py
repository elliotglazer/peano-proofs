"""Rational scalar checks for the eight-colour spatial reduction (V1)--(V15).

No huge lists are expanded. These verify constants and affine recurrences,
not the covering or integral arguments in the paper.
"""
from fractions import Fraction as F


def check(condition, item):
    if not condition:
        raise ArithmeticError(item)


def p(k):
    return F(2)**k


def affine(fn):
    """Coefficients of an affine form in q,n0,m,d,J by evaluation at 0 and e_i."""
    c = fn(0, 0, 0, 0, 0)
    return (c,) + tuple(fn(*(int(i == j) for i in range(5)))-c for j in range(5))


def preparation():
    M, V = p(15), p(-15)
    check(M/V == p(30), "medium cubes")
    budget = affine(lambda q, n, m, d, J: 2*q+16+2*n+2*m+5*(d+6+J-1)+12+15)
    terminal = affine(lambda q, n, m, d, J: 2*q+2*n+2*m+5*d+5*J+68)
    check(terminal == budget, "V3 and V5")
    check(15-53 <= -22-15, "coarse energy")
    check(F(7+1, 32) < F(1, 2), "eight quotas")
    check(16*(17+6)*p(-12) < 1, "V6")
    check(100*256*16*p(-22) < F(1, 2), "volume of pure centres")
    # F*/r^5 <= 2^(-16) lambda^2 and m >= 110.
    check(p(24-16-220)+7*p(-12) < F(1, 100), "translated pair")
    check(32*M+1 < p(22), "V7")
    print("spatial: trial schedule, conflict, purity and energy pass")


def filling():
    check(7*2*p(-13) < p(-7), "recorded labels")
    check(32*16**2 == 2**13, "V8")
    # After division by 2^-b r^2, nu 2^b <= 2^-32 and lambda <= eta.
    check(2*p(-16-32)+p(13-16-32)+56*p(12-32) < 1, "V10")
    check(2*4096**2 == 2**25 and 25-160 < -100, "total radii")
    check(64*p(-100) < p(-15)/512, "excluded shells")
    check(2*9*7 == 126, "normalised Lipschitz factor")
    check(4*3**56*126 + 112*2048 < p(120), "filling Lipschitz factor")
    check(F(1, 8)-2*p(-8) > 0, "mesh")
    check(96*p(-16) < 1, "V11")
    print("spatial: volumes, shell avoidance and fillings pass")


def compatibility():
    # a <= 2^-24, beta = sqrt(a). The changes of A,B,C are at most 3a.
    # |AB-1|, |C^2-c^2| <= 9a. |A+B-2C| <= 8.
    check(9+9+F(9*8+12, 4) <= 2**8, "radicand")
    check(p(8-12) <= F(1, 2), "positive radicand")
    check(2*2**8 <= 2**10, "inverse square root loss")
    check(2+2+5+2*2**10 <= 2**13 and 3*2**13 <= 2**16, "V13")
    # 16w = 2^(4-8(m+40)); compare V13 and the square of V12 with lambda/2.
    check(8*8+4-8*40 < -8, "V14 displacement")
    check(32*p(-16) < F(1, 2), "V14 strip mass")
    check(5*p(15+4-8*40) < F(1, 4), "V15 displacement")
    check(3*p(6+1+12) <= p(21) and p(21-32) < F(1, 32), "angular cells")
    check(4*56+2+4*32*56 < 2**14, "bad cells")
    check((2**10*56**2 + 2**15)*p(-100) < 1, "V4 chord")
    check((32*56 + 2**15)*p(-100) < 1, "V4 independent")
    print("spatial: translated products, restrictions and both final margins pass")


if __name__ == "__main__":
    preparation()
    filling()
    compatibility()
