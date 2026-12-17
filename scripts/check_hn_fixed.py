"""Rational and integer checks for the planar fixed tower bound.

Work with logarithms and normalized inequalities. The proof, including all
change-of-variables and Fourier arguments, remains a paper proof.
"""
from fractions import Fraction as F


def p(e):
    return F(2)**e


def families():
    # Binary classes and packing cost F(beta), C(b).
    assert 10 + 12*5 + 15*2 < 2**12 and 4*4004 < 2**16
    diagonals = [{j, (j+2) % 5} for j in range(5)]
    assert all(d & {2, 3} for d in diagonals[:4])
    for rare in ({0, 2}, {1, 3}):
        other = set(range(4)) - rare
        pair = {4, min(other)}
        assert pair & {4} and pair & other
    assert 2**44*2**4 == 2**48
    assert F(1, 2)-p(-4) > F(1, 8)  # sample avoids exceptional balls
    # I1-I2, TT6, nearest pole and proper output.
    assert p(-6) < F(1, 16)
    assert sum(p(-8*j) for j in range(6)) + p(-10) < 2
    assert 2*p(-8) < 1 and p(-10) < F(1, 32)
    assert 6*p(-80) < F(1, 32)
    assert p(-80)*(1+20*6) < F(1, 10**8)
    assert F(1, 4) + F(1, 32) < F(1, 2)
    assert F(1, 4) + F(1, 32) + F(2, 32) < 1
    # Cap and raw angular errors. Use pi < 4, u_i <= 1.
    assert F(1, 2) + F(1, 4) + F(4, 64) < 2
    assert 8*7 < 128
    assert 6*4 + 8*(10+10+50*(2+3)) <= 2**12
    assert p(12-30) + 20*p(-20) + 8*p(-24) < 1
    assert F(1, 8)*(1+F(1, 64)) < 1
    print("TT2-TT7 binary classes, row packing, cap slack and annulus budgets")


def fields():
    assert 3*p(26-60) < p(-32)  # TT12, sqrt(5) < 3
    assert 10*p(-32) < p(-20)
    assert 200*p(-48) < p(-32)  # TT13
    assert F(1, 100)-8*p(-16) > F(1, 200)
    assert 4000*(8*p(-32)+20*p(19-50)) < F(1, 8)
    assert 50*p(-10)+F(1, 8)+F(1, 16) < 1
    assert p(-29)+F(4, 4000) < F(1, 200)
    # TT17. Diameter, growth, density, shell potential, patch count.
    assert 2*(F(1, 4)+F(4, 32))**2 < 1
    assert 16*2 <= 32 and 32*3 <= 6*16 and 32*4 <= 128
    assert 12*4 + 2*128 < 2**9
    assert (4*4002)**2 < 2**30
    assert 9 + 8 + 30 < 50
    assert p(50-70) < F(1, 4)
    assert p(12+26-42) <= F(1, 16)
    assert 10*p(-18) < p(-14)
    assert 2*(p(-32)*F(10, 4)+p(-7)) + F(1, 4) < F(1, 2)
    print("TT8-TT18 depth lists, soft exclusion, dyadic capacity, samples")


def towers():
    # Exact exponents for the first family. If x >= 1, x.bit_length()
    # upper bounds log_2(x). Round rho^{-1} up before dividing by 2^-6.
    n = (1 << (48+4*4096)) + (1 << 12)*(1+(1 << (16+1024)))**2
    assert n < (1 << 16433)
    rho = 80 + n.bit_length() + 339*n
    side = rho + 7
    budget = 9 + max(side, 1410+4*rho)
    mesh = 6 + 381 + 3*(side+3) + 21*(4096+1) + 4096 + 1
    mass = 3 + 4096 + 2 + side + mesh
    for bound, exponent in zip((rho, side, budget, mesh, mass),
                               (16443, 16444, 16447, 16450, 16451)):
        assert bound < (1 << exponent)
    # G_6 has log_2 equal to 2^32768. The ratio sqrt(T)/T
    # decreases as T increases.
    assert 16451 < 32768 and 2*10000 + 32768 + 2 < 65536
    assert 5*100 + 3*100 + 8*100 < 5000
    # U >= 1000, n <= U, v_0 <= U.
    assert 13 + 2*26 + 2 + 8*1000 < 16*1000
    assert 13 + 16 + 2 + 1000 < 16*1000
    assert 16*(1+1) == 32
    assert 5*(1000+1)+1000 < 10*1000
    # For T >= T_5, sqrt(T) + 42 < T. After the factor 2^-32
    # in L the desired epsilon depth and Z bounds have slack.
    assert 32768+1 < 65536 and 42 < (1 << 32768)
    assert p(-10) + (13+2*37)*p(-11) < F(1, 2)
    assert 1720 < 2**11 and 22 < 32
    height = 6 + 4 + 2  # families 2-5 and two interval lists
    assert height == 12 and height+1+5 == 18 and height+1+6 == 19
    print("First family exponents, block growth, depths and tower heights")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    families()
    fields()
    towers()
