"""Rational inequalities for the one-list sample-circle argument (SC1-SC11)."""
from fractions import Fraction as F


def p(e):
    return F(2)**e


def schedule():
    assert 4004*64 < 2**20 and 2*F(1, 64) <= F(1, 32)
    assert 200*p(-48) < p(-40)
    assert 10*p(-18) < p(-14)
    assert 2*(p(-40)*F(10, 4) + p(-7)) < F(1, 16)
    assert 4*(1-F(1, 16)*4) == 3
    assert 4*(1-F(1, 16)*8) == 2
    assert F(1, 2)+F(2, 32) < 1
    assert (8192 + 8)*2*128 < 2**24
    print("SC1-SC5 rounding, support, candidate sets and strips")


def traces():
    # Distances in units of the fine cell side. pi < 4.
    assert 2 < 2**2  # sum of two cell radii is sqrt(2) < 2
    assert 1+2+1 <= 4
    assert 4*2 == 8 and 4*4 == 16  # exact annulus area factors
    assert 8*4*16*4 <= 2**11
    # The interpolated chord stays on the branch with derivative > 1/2.
    assert 2+2+1 <= 5
    assert (1+5*p(-10))**2 < 3
    assert 2 + 2*5 <= 12 < 128
    # If u=(1,0), T_+ u=(1/2,sqrt(3)/2) so the difference is
    # (-1/2,sqrt(3)/2). The other orientation has the same length.
    assert (F(1, 2)-1)**2 + F(3, 4) == 1
    assert 2*p(12-40) < p(-26) < F(1, 8)
    assert F(1, 4)+F(1, 8) < 1
    print("SC6-SC11 cell radii, shell normalization, self-traces and union costs")


def height():
    # U >= 1000, logarithmic growth per interval as in TT.
    assert 48 + 3 + 4*1000 < 5*1000
    assert 13 + 2*26 + 2 + 2*5*1000 < 16*1000
    assert 5*(1000+1)+1000 < 10*1000
    assert 22 < 32
    depth = 6+4+1
    assert depth == 11 and depth+1+4 == 16 and depth+1+5 == 17
    print("Single list and graph height inequalities")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    schedule()
    traces()
    height()
