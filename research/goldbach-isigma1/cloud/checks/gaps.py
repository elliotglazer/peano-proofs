"""Exact finite diagnostics for the denominator refinement of cf:minor.

Run python3 -I -B checks/gaps.py in the cloud directory. All constants
are rational. The tests do not establish the general proof.
"""

from fractions import Fraction as F
from math import gcd

PI_LO = F("3.14159")
PI_HI = F("3.14160")


def require(statement, label):
    if not statement:
        raise AssertionError(label)


def exact_endpoints():
    require(F("2.0000001")**2 < F("4.001"), "h-bound")
    c = max(F("1.21")*PI_HI**2, F("4.001")+F(".81")*PI_HI**2)
    require(c < 12 < F("3.55")**2, "linear envelope")
    require(F("1.02")*F(".0001") < 2, "major denominators")
    print("draft 05 upper endpoint", c)
    b = F(8,7)*PI_HI**2
    t = max(b*F("1.055")**2, F("3.501")+b*F(".89")**2)
    require(F("3.5")+F("4.0000001")/10**7 < F("3.501"), "optional h")
    require(t < F("3.55")**2, "optional quadratic envelope")
    print("optional quadratic upper endpoint", t)


def examples():
    trials = 0
    coverage = set()
    linear = 0
    quadratic = 0
    for h in range(2,74):
        # Twice the centered coordinate is 2j-h+1.
        require(sum(abs(2*j-h+1) for j in range(h)) == 2*(h*h//4),
                "centered first moment")
        require(3*sum((2*j-h+1)**2 for j in range(h)) == h*(h*h-1),
                "centered second moment")
        for d in [1,2,3,5,8,13,21,34,55,89]:
            for a in range(d):
                # Keep integer residue numerators mod d, with a nontrivial
                # ordering of ties at zero to exercise denominator reduction.
                xs = sorted(((j*a % d,j) for j in range(h)),
                            key=lambda v:(v[0],-v[1] if v[1] else -h))
                xs.append((d+xs[0][0],xs[0][1]))
                total = first = second = good = extra = 0
                for u,((x,i),(y,j)) in enumerate(zip(xs,xs[1:])):
                    g = y-x
                    k = abs(j-i)
                    total += g
                    first += k
                    second += k*k
                    # Compare h*g/d with the respective thresholds.
                    old = 10*h*h*g <= d*(11*h-2*k)
                    new = 200*h**3*g <= d*(211*h*h-33*k*k)
                    good += int(old)
                    extra += int(new)
                    if old or new:
                        sign = 1 if j>i else -1
                        num = k*a-sign*g
                        require(num % d == 0, "numerator")
                        q = k//gcd(num//d,k)
                        require(1<=q<=k<h and k%q==0, "reduction")
                        require(q*g<=k*g, "offset after reduction")
                    if old:
                        if q<k:
                            coverage.add("reduced")
                        if g==0:
                            coverage.add("exact")
                        if u==h-1:
                            coverage.add("wrap")
                        if h*g>d:
                            coverage.add("long")
                require(total==d and 2*first<=h*h and 3*second<=h*(h*h-1),
                        "total length and difference bounds")
                require(good and extra, "admissible gap")
                linear += good
                quadratic += extra
                trials += 1
    require(coverage=={"reduced","exact","wrap","long"},"test coverage")
    print(trials, "circle examples,", linear, "linear choices,",
          quadratic, "quadratic choices")
    print("linear cases include", ", ".join(sorted(coverage)))


def control():
    # An instance where the unique shortest gap gives X too large.
    s = 12000001
    n = s*s
    m = 2*s
    h = m+1
    a = F(1,h) + F(1,100*h*m)
    last_gap = 1 - m*a
    require(n>=132000000000000 and n%2, "target")
    require(n<F("2.7")**33 and F("1.02")*33**2<1111, "minor denominator")
    delta = F(67,n)
    require(2*F("1.005")*33<67 and delta<a<F(1,1111)-delta, "minor arc")
    require(0<last_gap<a and last_gap==F(99,100*h), "shortest wrap")
    old = F(m*m,n) + 4*PI_LO**2*n*last_gap**2
    require(old>F("3.55")**2, "negative control lost")
    require(h*last_gap > F(11,10)-F(2*m,10*h), "short gap qualifying")
    require(h*a <= F(11,10)-F(2,10*h), "long gap rejected")
    require(F(1,n)+4*PI_HI**2*n*a**2 < 12, "long gap wave bound")
    print("unique shortest gap fails at N =", n, "and alpha =", a)
    print("weighted criterion accepts every interior gap in that example")


if __name__ == "__main__":
    exact_endpoints()
    examples()
    control()
