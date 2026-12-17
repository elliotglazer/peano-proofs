"""Exact arithmetic regressions for class signs and the weighted split."""
from fractions import Fraction as Q
from math import gcd, factorial
from collections import Counter
from functools import lru_cache
from itertools import product


def check(statement):
    if not statement:
        raise ArithmeticError("regression")


def atan_inv(n):
    # Alternating upper then lower bounds for arctan(1/n).
    upper = sum(Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(13))
    return upper-Q(1, 27*n**27), upper


l5, h5 = atan_inv(5)
l239, h239 = atan_inv(239)
# tan(4 atan(1/5))=120/119 and tan(4 atan(1/5)-atan(1/239))=1.
check(Q(120,119)-Q(1,239) == 1+Q(120,119*239))
pi0 = Q(3141592653, 10**9)
check(pi0 < 16*l5-4*h239 < 16*h5-4*l239 < pi0+Q(1,10**9))
err = Q(1, 10**7)
check(Q(4**26, factorial(26))+Q(1,10**9) < err)


@lru_cache(None)
def cos0(t):
    x = 2*pi0*min(t, 1-t)
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(13))


def classes():
    counts = Counter()
    limit = Q(".35355")
    check(8*limit**2 < 1)
    def test(tag, values, den, expected):
        check(values[0] == 0)
        z = sum(cos0(Q(x % den, den)) for x in values)/len(values)
        if expected == "regular":
            check(z-err > -limit)
        else:
            r = {"binary": 4, "fifth": 5, "attained": 8}[expected]
            check(z+err < 0 and r*(z+err)**2 < 1 < r*(z-err)**2)
        counts[tag, expected] += 1
    for n in range(1, 8):
        for b in range(n):
            if gcd(b, n) != 1:
                continue
            for t in range(2*n):
                def q(j):
                    return (j*t+j*(j-1)*b) % (2*n)
                if q(n):
                    continue
                for x, y in product(range(n), repeat=2):
                    check((q((x+y) % n)-q(x)-q(y)-2*b*x*y) % (2*n) == 0)
                expected = "regular"
                if n == 5 and t in (4, 6) and b == t % n:
                    expected = "fifth"
                if n == 4 and t in (3, 5) and q(2) == 4:
                    expected = "attained"
                test("C"+str(n), [q(j) for j in range(n)], 2*n, expected)
    for t, u, b in product(range(4), range(4), range(2)):
        if (t*u-b*b) % 2 == 0:
            continue
        values = [0, t, u, (t+u+2*b) % 4]
        check(all(any((values[i ^ j]-values[i]-values[j]) % 4
                      for j in range(1, 4)) for i in range(1,4)))
        test("V4", values, 4, "binary" if values[1:] == [2]*3 else "regular")
    print("cyclic and binary classes", sorted(counts.items()))
    check(counts["C4", "attained"] == 2 and counts["C5", "fifth"] == 2)
    check(counts["V4", "binary"] == 1)
    check(8*Q(1, 3)**2 < 1)
    print("negative control C4 rules out a uniform gain 1/6")


def weights():
    a = Q(151,500)
    m = 2*a-1
    v, u = 1-m*m, -m
    c = Q(3,40)
    J = 2*c*c/Q(".604")
    F = c*c/(Q(".854")-3*c)
    check(F == Q(45,5032) and J == Q(45,2416))
    check(8*Q(".354")**2 > 1)
    check(5*Q(".448")**2 > 1 and 20*Q(".223")**2 < 1)
    check(4*c+4*F < Q(".354"))
    excess = c*c*max(4/Q(".577")-4/Q(".604"), 2/Q(".554")-2/Q(".604"))
    check(excess < Q(".002"))
    check(c-J > Q(".056") and Q("1.354")-3*F > Q("1.32"))
    check(c+3*F*(1+m)+c*(1-m) < Q(".197"))
    check(Q(".197")**2 < Q(".056")*Q("1.32"))
    # Coefficients recovered by differences at 0,1,2.
    def f(r):
        return (Q(".146")*r+2*c*(1-r)*(2*u-(1+u)*r)
                -3*F*(1+m)**2*(1-r)-J*v*(1-r)**2)
    f0, f1, f2 = (f(i) for i in range(3))
    A = (f2-2*f1+f0)/2
    B = f1-f0-A
    check((f0, B, A) == (Q(11738097,125800000), -Q(1108633,7862500), Q(38739,200000)))
    check(0 < -B/(2*A) < 1)
    zmin = f(-B/(2*A))
    check(zmin == Q(207359929624511,3065347339800000) and zmin > Q(".0676"))
    tau = a*a+a*(1-a)*(Q(".0676")-Q(".5"))
    check(tau == Q(".0000558096") and tau > Q(1,20000))
    print("F J excess", F, J, excess)
    print("minimum at", -B/(2*A), "value", zmin, "guaranteed endpoints", tau)
    # If only the square of the expectation is subtracted there is no variance
    # reserve on U=+/-1/4, V=0. This tests the scalar step alone.
    check(J/16 > 0 and (J-c)/16 < 0)
    print("negative control dropping variance leaves cost", J/16)


classes()
weights()
