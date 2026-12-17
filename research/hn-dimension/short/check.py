"""Exact checks for the short Corollary 18 and the weaker floor proposal.
Python 3.9+, standard library. The universal estimates are proved in the papers.
"""
from fractions import Fraction as Q
from math import factorial, isqrt


def check(ok, tag):
    if not ok:
        raise ValueError(tag)


def p(m, j, x):
    """Partial radian spherical series through power x^(2j)."""
    value = Q(1)
    for i in range(j, 0, -1):
        value = 1-value*x*x/(2*i*(m+2*i-2))
    return value


def bases():
    for n, L, target in ((4, Q(2, 15), Q(9, 64)), (5, Q(1, 12), Q(4, 45))):
        b = 3+Q(n, 2)
        cubic = p(n+4, 3, b)
        # The derivative with respect to x^2/4 has the opposite sign to
        # P_{n+6,2}, whose x^2/4 discriminant is negative.
        z = Q(n+6, 2)
        check(Q(1)/z**2-2/(z*(z+1)) < 0, "discriminant")
        check(cubic > 0, "cubic base")
        check(0 < p(n+2,5,b) < p(n+2,6,b) < Q(3*n,100)/b, "derivative")
        check(-L < p(n,7,b) < p(n,6,b) < 0, "lower series")
        check(L**2 + Q(3,100)**2 < target**2, "energy")
        check(b*b < 8*(n+6), "monotone tails")
        print("HS-N1  n=%d  cubic=%s  P5=%s  P7=%s" %
              (n,cubic,p(n+2,5,b),p(n,7,b)))
    r = Q(19, 14)
    check(sum(Q(1,factorial(j)) for j in range(6)) > 2*r, "exp(1)")
    check(Q(4,45)*6*r*r < Q(63,64), "initial comparison")
    check(9*r < 16 and r < 2, "ceiling induction")
    check(p(4,6,Q(5)) < -Q(1,8), "negative control")
    print("HS-N2  comparison product", Q(4,45)*6*r*r, "<", Q(63,64))


def low():
    m = 3*259025+1184
    J = 2**72*m
    check(J+1400*m+4 < 4*10**27 < 2**92 < 2*J, "planar cutoff")
    b = Q(1, 10)+Q(17,100)
    a = Q(131,50)
    g = -(Q(91,1000)-a/5+8*b/5)
    rho = 5*g/(6*a)
    check(a-6*b == 1 and g == Q(1,1000) and rho == Q(1,3144), "simplex gap")
    check(3144*1024 <= 2**32 and 14*32 == 448 < 2**92, "transfer")
    check(Q(8,5000)-Q(1,2048)>g and (91-Q(2500,32))/1000>g, "radial margin")
    print("HS-N3  planar exponent", J+1400*m+4, "and RG normalized gap", rho)


def sizes():
    def k(d):
        return isqrt((36*19**(d-2)-1)//14**(d-2))
    check([k(i) for i in range(2,6)]==[5,6,8,9],"ceiling bases")
    check(96*2**14*512*25 < 2**35 and 7+34+64<128, "sizes")
    for d in range(4, 257):
        e = (d+1)//2+7
        j = k(d)
        x = Q(63,64*(j-1))
        check((1+x)/j - x == Q(1,64*j) >= Q(1,2**e), "gap")
        if d >= 5:
            check(d*(2**(26+e)+32*(d-1).bit_length()) < 2**max(128,d), "table")
    print("HS-N4  chromatic numbers at d=2,...,12", [k(d)+1 for d in range(2,13)])


def floor_alternative():
    b = Q(9, 2)
    check(0<p(6,3,b)<p(6,4,b)<Q(1,10), "f6")
    check(-Q(1,9)<p(4,5,b)<p(4,4,b)<0, "f4")
    check(Q(1,81)+Q(9,80)**2 < Q(1,36), "energy at 9/2")
    check((Q(7,4)*Q(314,100))**2>30 and Q(3*9,2)<Q(9,2)**2-3, "angle")
    check(9*21**2<4*(30**2+3*30+9), "f5 minimum")
    check(6**5*2<7**5<6**5*4<8**5, "floor bases")
    check(6**5*16 < Q(21,2)**5 and 4<Q(4,3)**5, "growth")
    check(96*2**14*64*22<2**32, "floor bound")
    print("HS-N5  alternate floor proof endpoint and growth checks pass")


if __name__ == "__main__":
    bases()
    low()
    sizes()
    floor_alternative()
