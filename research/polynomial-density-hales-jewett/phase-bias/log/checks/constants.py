"""PBG-09. Rational slack checks for the finite-degree comparisons."""
from fractions import Fraction as F
from math import isqrt


def root_bounds(x):
    x = F(x)
    den = 10**15
    n = isqrt(x.numerator*den*den//x.denominator)
    assert F(n,den)**2 <= x < F(n+1,den)**2
    return F(n,den),F(n+1,den)


def s(x):
    return root_bounds(x)[1]


def t(x):
    return root_bounds(x)[0]


# Degree two outside signs, then the low-index cubic comparison.
assert (F(1,4)+s(F(1,5)))**2 < (5+2*t(2))/16
assert (2-s(2))/8 > F(1,16)
g = 3*(2-t(2))/16
a = F(3,4)
assert g < F('.1099') < F('.11') < a/8+1/(64*a)
assert a-s(5)/4 > F('.19')
assert a-s(F(1,3)+F(1,16)) > F('.120')
assert F(1,2)-s(F(1,5)) > F('.0527')
assert a-s(F(1,6)+F(1,16)+s(F(1,48))) > F('.138')
assert F(1,2)-s(F(1,7)) > F('.122')
assert F(1,2)-s(F(1,9)) > F('.16666')
print('quadratic base, index two and cubic table checked')
# Even part of the cubic argument. For h of order four the odd-j orbit
# angle is pi/8, sin(pi/8)^2=(2-sqrt(2))/4.
assert (2-t(2))/4 < F(2,5)**2 and 2-t(2) < F(3,5)
for q,b in [(10,'.183'),(12,'.211'),(20,'.276')]:
    assert F(1,2)-s(F(1,q)) > F(b)
assert 2*F('.211')/3 > F('.1099')
assert F('.138')+F('.120') > F('.2357')
assert F('.183')+F('.0527') == F('.2357')
assert (F('.19')+2*F('.2357'))/3 > F('.2198')
assert min(2*F('.331')/3,4*F('.3287')/5)>F('.2198')
print('cyclic-four angle and mixed-order pair costs checked')
# Odd-order cases.
assert F(1,9) > F('.1099')
assert (2*F('.120')+2*(F('.0527')+F(2,6)))/9 > F('.1099')
assert (4*F('.0527')+2*(F('.0527')+F(4,6)))/15 > F('.1099')
assert (1+6*s(F(1,7)))/7 < F('.684')**2
assert F(7,8)**2-(F('.684')+F(1,8))**2 > F('.1099')
assert s(F(1,5)) < F('.45') and (5+s(5))/10 < F('.73')
assert F(7,8)**2-F('.73')**2-F(1,64) > F('.1099')
f = lambda x: 4*x**3-3*x+F(1,2)
assert f(F('.70')) < 0 < f(F('.77'))
assert 2*F('.78')**2-1 < F('.22')
assert (1+2*F('.78'))/3 < F('.854')
# The text uses c1<.78 for the displayed .854, and c1>.70 for >.5.
assert F('.70')*(1+2*F('.70'))/3 > F(1,2)
assert F(7,8)**2-(F('.854')**2+F(1,64)-F(1,8)) > F('.1099')
assert F(7,8)**2-F(5,8)**2 > F('.1099')
print('odd-order cosets and numerical cubic lines checked')
# All-degree induction bounds, positive endpoint and trigonometric inputs.
assert 4*F(48,49)*F(15,16) > 3
assert (1+2*F('.77'))/3 < F('.85')
assert F(1,5)+s(F(1,5)) < F('.85')**2
assert (2+t(2))/4 > F('.85')
def atan3(x):
    return x-x**3/3+x**5/5
assert (4*(atan3(F(1,2))+atan3(F(1,3))))**2 < 10
print('induction, positive endpoint and pi-squared upper bound checked')
