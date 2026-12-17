"""Scalar checks for the one-colouring argument (M1)–(M17).

This script checks scale-free inequalities with rational arithmetic. The
positive number in (M7) and the resulting graph are specified symbolically.
For the angular, strip and finite graph checks run check_hn_plane_angular.py,
check_hn_annulus.py and check_hn_five.py separately.
"""
from fractions import Fraction as F


def p(n):
    return F(2)**n


M = p(26)


def schedule():
    # (M3), (M5) against (I1), (I2). Divide each estimate by its budget.
    assert 10 + 15 + 12 * 5 < 2**12 and 4 * 4004 < 2**16
    assert p(-6) < F(1, 16)
    assert p(-8) * (1 + p(-10)) < 1
    assert p(-10) < F(1, 4 * 8)
    assert 3 * p(-80) < F(1, 32)
    assert p(-1420) < p(-1410)
    assert p(-1420) + 60 * p(-80) < F(1, 10**8)
    # (M4). Bound total area near both horizontal and vertical lines.
    assert 4 * 2 * 8194 * p(-20) < 1
    assert 3 * p(-10) < F(1, 100)
    # (M6), (M7). Reservation losses after dividing by M theta / P.
    assert F(1, 2) - F(4, 32) >= F(1, 32)
    assert F(1, 32) - 16 * p(-14) >= F(1, 64)
    # sqrt(5) < 3. Use theta' <= theta <= 2^-50 d for early tests.
    early = M * (30 * p(-42) + (100 + F(5, 32)) * p(-50))
    late = 30 * M * p(-42)
    assert max(early, late) < F(1, 16)
    assert 6 * F(1, 16) < 1
    assert 64 * (p(-16) * 2 + 10 * M * p(-50)) < 1  # (M8)


def squares():
    # (M9). 4 edges, each of length 8192, margin at most 5t.
    assert 4 * 8192 * 5 <= 2**18
    assert 2 * 2 * 8192 * 8 <= 2**19
    assert p(18-50) + 1000 * (8 * p(-20) + 4 * p(19-50)) < F(1, 4)
    assert F(1, 4) + F(1, 4*4) < 1  # N(h) union N(s)
    # (M10), (M11), (M12), including optional half-threshold.
    alpha = F(1, 10)
    assert p(-32) + F(4, 1000) < alpha < 1 - F(4, 1000)
    assert 32 * 4 <= 2**8
    assert 2 * p(12) * M < p(40)
    # (M13), (M14). Each average is 2/h Lipschitz. The second summand
    # in the normalized map uses that numerator <= denominator.
    assert 1 - 5 * alpha >= F(1, 2)
    assert 2 * (2 + 5 * 2) <= 64
    assert F(1, 128)**2 > p(-18)/alpha
    assert 2 * (p(-32)/(4*alpha) + F(1, 128)) + p(-16)/4 < F(1, 2)
    assert F(1, 4) + F(1, 32) + F(1, 16) < 1
    assert F(1, 4) + F(1, 32) < 1  # cyclic square after moving to the pole


def midpoint():
    # (M15). Radius and coordinate deviations of the translated spindle.
    assert F(9, 11) < F(91, 100)**2
    # |sqrt(11)/4 - 3/sqrt(11)| + 1/(4 sqrt(3))
    assert F(1, 4) * (F(31, 100) + F(58, 100)) < F(23, 100)
    assert 11 * 31**2 > 100**2 and 3 * 58**2 > 100**2
    assert F(11, 48) < F(48, 100)**2
    assert 23**2 + 73**2 < 91**2
    assert F(7, 10**8) < F(3, 10**4)
    assert 195 - 92 > 100 and 195 + 2 < 198 < 200
    assert F(100585, 10**8) < F(3, 100)  # (M17)
    assert 1720 < 2**11  # (B8) from (M1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    schedule()
    squares()
    midpoint()
    print("Plane budget, energy, two-scale, covering and spindle inequalities passed.")
