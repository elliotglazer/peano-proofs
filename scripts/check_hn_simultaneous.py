"""Scalar margins in simultaneous scales (SM1-SM16).

Only finite arithmetic checks. No graph enumeration or analytic verification.
"""
from fractions import Fraction as F


def p(e):
    return F(2)**e


def area():
    kappa = p(-1024)
    theta = p(-2200)
    lam = theta**2/16
    # SM2-SM4
    assert 50*p(-48) < p(-40)
    assert p(12+26-42) <= F(1, 16)
    # SM5-SM8, including boundary enlargement, conditional estimates
    # and exponent for the tail.
    assert F(1, 2)*p(-16) + 3 <= 4
    assert 20*p(-2233) + 4*p(18)*theta < kappa**2/16
    assert theta**2/8 == 2*lam and (1+lam)*(1-2*lam) <= 1
    assert kappa - 2*kappa/4 == kappa/2
    assert lam*kappa*p(5500)/2 >= 1
    # SM9. Divide by W and use 2^{-ceil(log2(1/W))} <= W.
    assert 25*(p(26-100) + p(-16)) < F(1, 4)
    # SM10-SM12
    assert F(16, 4)*2*p(-18) == p(-15)
    assert 2*kappa < 1
    assert F(1, 50) - 8*p(-16) > F(1, 100)
    assert p(-47) < (1-p(-14))/4
    assert p(-47) < (F(1, 100)-p(-15))/2
    print("SM2-SM12: relative variation, tail, joint event, exclusion")


def conditional():
    # A finite experiment with squared densities and all marked subsets.
    # For each sample, V^2/8 bounds the loss in the conditional square root.
    from itertools import product
    cases = 0
    for vals in product(range(6), repeat=4):
        squares = sum(v*v for v in vals)
        if not squares:
            continue
        variation = F(sum(abs(4*v*v-squares) for v in vals), 4*squares)
        rhs = 1-variation**2/8
        assert rhs >= 0 and sum(vals)**2 <= rhs**2 * 4*squares
        for mask in range(16):
            marked = [v for j, v in enumerate(vals) if mask & (1 << j)]
            assert sum(marked)**2 <= len(marked)*squares
            cases += 1
    print("SM7: checked", cases, "conditional moment and defect comparisons")


def geometry():
    # Pole and patch inequalities in units of r, with R_v <= 2^-10 r.
    assert F(1, 4) + 2*p(-2220) < F(1, 2)
    assert F(1, 32) + F(1, 8) < F(1, 4)
    assert 3*p(-10) < F(1, 128)
    assert F(2, 64)+F(1, 128) < F(1, 8)
    assert 4*p(-20)*32**2 < F(1, 64)
    assert 8*p(-2220)*32 < F(1, 64)
    assert (1-F(1, 64))*F(3, 5)-F(1, 64) > F(1, 2)
    assert 2*(F(1, 32)+F(1, 128)) < F(1, 2)
    # Angular pigeonhole and sign margin, gamma = 2^-160.
    assert 5*170 < 1024
    assert 8*p(-170) < p(-160)/100
    assert (2-F(1, 100))/2 > F(1, 2)
    # Midpoint records, common disk, translation and exterior label.
    assert 10*(4000*2**10+1)**2 < 2**48
    assert 1+48 < 1024
    assert F(915, 1000)+2*p(-10) < F(92, 100)
    assert F(195, 100)-F(92, 100) > 1
    assert F(91, 100)+F(5, 1000) <= F(915, 1000)
    assert F(7, 10**8) < 3*F(5, 1000)**2
    assert F(1, 10) > p(-1024)
    print("SM13-SM14: patch, path bins, midpoint and spindle margins")


def height():
    # Bound the count n and log2(U_0), working in exponents.
    n_max = 2**5500*(100+2**20012)
    assert n_max < 2**25514
    assert 25514 < 2**20012
    assert 10**4*(1+1+2**43+1+1+1+2**42) < 2**(13*20012)
    # U_0 >= 10^4. Logarithms in the recurrence for l+1 cost
    # 13+2 log2(M) + 2 log2(1/e_l), or 13+16+log2(1/h_min).
    assert 13 + 2*26 + 2 + 2*5*10**4 < 16*10**4
    assert 13 + 16 + 2 + 10**4 < 16*10**4
    assert 5*(n_max+1)+16*2**20012 < 2**25520
    assert 2**25520 + 42 < 2**65536
    assert p(-10) + (13+2*37)*p(-11) < F(1, 2)
    assert 1720 < 2**11 and 10 < 32
    assert 6+1+3 == 10 and 6+1+2 == 9
    print("SM15-SM16: level recurrence and tower comparisons")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    area()
    conditional()
    geometry()
    height()
