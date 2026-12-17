"""PBW-06. Replay the numerical step and finite affine tests using integers."""
from fractions import Fraction as R
from itertools import product
from math import lcm


def calc():
    a = R(151,500)
    u = 1-2*a
    v = 1-u*u
    c = R(3,40)
    g0, g2, g4, gm, g5 = map(R, ('1.354', '.854', '.604', '.577', '.554'))
    assert R('.354')**2*8 > 1 and R('.448')**2*5 > 1
    assert 20*(gm-R('.354'))**2 < 1
    F = c*c/(g2-3*c)
    J = 2*c*c/g4
    assert F == R(45,5032) and J == R(45,2416)
    assert c*c*max(4/gm-4/g4, 2/g5-2/g4) < R('.002')
    assert 4*c+4*F < R('.354')
    assert c-J > R('.056') and g0-3*F > R('1.32')
    assert c+3*F*(1-u)+c*(1+u) < R('.197')
    assert R('.197')**2 < R('.056')*R('1.32')
    print('F J rank-one-fee',F,J,4*c+4*F)
    def test(r):
        z = 1-r
        return R('.146')*r+2*c*z*(2*u-(1+u)*r)-3*F*(1-u)**2*z-J*v*z*z
    C = test(0)
    A = 2*(test(1)-2*test(R(1,2))+C)
    B = test(1)-A-C
    assert (C,B,A) == (R(11738097,125800000),-R(1108633,7862500),R(38739,200000))
    star = -B/(2*A)
    assert A > 0 and 0 < star < 1
    assert test(star) == C-B*B/(4*A) == R(207359929624511,3065347339800000)
    assert test(star) > R('.0676')
    final = a*a+a*(1-a)*(R('.0676')-R('.5'))
    assert final == R('.0000558096') > R(1,20000)
    print('C B A',C,B,A)
    print('r* Delta pair-after-rounding',star,test(star),final)
    # A failure of these relaxations at a=3/10 is not a counterexample
    # to any threshold theorem. It tests only the printed arithmetic route.
    a = R(3,10)
    u = 1-2*a
    v = 1-u*u
    assert a*a+a*(1-a)*(test(R(9,25))-R(1,2)) < 0
    print('same cost polynomial at density 3/10 insufficient, r=9/25')
    return c,g2,F


def affine():
    c,gamma,F = calc()
    D = lcm(c.denominator,gamma.denominator,F.denominator)
    c,gamma,F = (int(x*D) for x in (c,gamma,F))
    # Each fiber has an independent fair sign chi. Input pairs are twice
    # the conditional means of s at chi=+1 and chi=-1 respectively.
    rows = [(a+b,a-b) for a,b in product(range(-2,3),repeat=2)]
    total = strict = can_vary = 0
    for data in product(rows,repeat=4):
        p = sum(a for a,b in data)    # 16 times table mean
        b0 = sum(b for a,b in data)   # 16 times rank-one coefficient
        X2 = Y2 = H = Z = 0
        varying = False
        for a,b in data:
            x,y = 4*a-p,4*b
            assert abs(y) <= 16+p+x
            varying |= abs(y) > 16+p
            X2 += x*x
            Y2 += y*y
            H += (y-b0)**2
            Z += x*(y-b0)**2
        assert Y2 == H+4*b0*b0 <= 4*16**2
        left = 2*c*16*Z-gamma*16**2*X2
        right = F*(16+p)**2*Y2+4*c*b0*b0*H
        assert left <= right
        total += 1
        strict += left < right
        can_vary += varying
    assert can_vary > 0
    print('affine tables strict omit-X-failures',total,strict,can_vary)


if __name__ == '__main__':
    affine()
