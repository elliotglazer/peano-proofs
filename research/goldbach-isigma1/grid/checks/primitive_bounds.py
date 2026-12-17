"""Exact diagnostic for rational calculations in TG-G03 through TG-G11.
Run from this folder with python3 -I -B primitive_bounds.py.
The proof uses the stated rational identities, independent of this check.
"""

from fractions import Fraction as F
from math import factorial


def require(proposition, case):
    if not proposition:
        raise ArithmeticError(case)
    print("pass", case)


def arc(u):
    return sum((-1)**j * u**(2*j+1) / (2*j+1) for j in range(5))


def multiply(left, right):
    result = [F()] * (len(left)+len(right)-1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i+j] += F(x)*F(y)
    return result


def add(left, right):
    result = [F()] * max(len(left),len(right))
    for poly in (left, right):
        for i, a in enumerate(poly):
            result[i] += F(a)
    return result


pi_lo, pi_hi = F("3.14159"), F("3.14160")
machin = 16*arc(F(1,5))-4*arc(F(1,239))
error = (F(16,5**11)+F(4,239**11))/11
require(F("3.141592") < machin < F("3.141594")
        and error < F(4,10**8)
        and pi_lo < machin-error < machin+error < pi_hi, "pi interval")
exp9 = sum(F(1,factorial(j)) for j in range(10))
require(F("2.71828") < exp9 < exp9+F(2,factorial(10)) < F("2.71829"),
        "exp(1) interval")
v = F(1,3)
require(2*v+2*v**3/(3*(1-v**2)) < F(7,10), "upper log 2")
require(F(7,5)**2 < 2 and
        (F("0.7")/2+2*(F("0.7")+2))/F("1.4") < F("4.2"),
        "Euler derivative numerator")
require(F(5,1)/(4*pi_lo)-1+F("4.2") < 4 and
        F(16,3) - 2*F(2,3) == 4, "Poisson slopes, log 2 strictly above 2/3")
require(1+3+F("2.1")+F(2,3)+2 <= 9
        and 9+F(3,2)*4 == 15 and
        15+1+1+3 == 20, "logarithmic derivative constants at zero")
require(8+2+F("2.1") <= 13 and 2*13+9 == 35
        and 2*pi_hi < pi_lo**2, "left edge and integrated gamma coefficient")
p4 = [F(1,factorial(j)) for j in range(5)]
p3 = p4[:-1]
q4 = multiply([F(-7,4),1],[F(-7,4),1])
q4 = multiply(q4,[F(5,16),F(1,24)])
q4 = [0] + add(q4,[F(11,256),F(251,9600)])
require(q4 == add(p4,[-1,0,F(-36,25)]), "regular polynomial")
q3 = add([F(2,3),F(-2,3),F(1,6)], [F(27,160),F(1,120)])
q3 = add(multiply([F(-1,4),1],q3), [F(17,1920)])
require(q3 == add(p3,[F(-6,5),0,F(-6,5)]), "quarter polynomial")
require(2*pi_hi < F("2.508")**2 and
        F("2.508")*5/6 == 2*F("1.045"), "regular gamma majorant")
require(pi_hi*F(6,5) < 4 and F(6,5)*pi_hi < F("1.95")**2
        and F("1.95")*F(17,16) < 2*F("1.045"), "small ordinate majorant")
require(F("3.5")*31+23 < F("5.25")*31**2 and
        F("3.55")**2 <= 1+31, "logarithmic floor")
require(2*pi_lo > F("2.506")**2, "negative control, 2.506 cannot replace 2.508")
require((1+36*F(1,25)*F(7,4)**2) > sum(
        F(7,4)**j/factorial(j) for j in range(4)),
        "negative control, degree three loses regular polynomial")
