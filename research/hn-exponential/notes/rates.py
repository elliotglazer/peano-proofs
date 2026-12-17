"""Rational checks of scalar constants and induction bases in Sections 10.2 to 10.6."""
from fractions import Fraction as F
from math import factorial, comb

if not __debug__:
    raise RuntimeError("enable Python assertions")

def atan_sub(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))

# pi = 16 atan(1/5) - 4 atan(1/239), from the tangent formula.
pl=16*atan_sub(5,8)-4*atan_sub(239,7)
pu=16*atan_sub(5,7)-4*atan_sub(239,8)
assert 3<pl<pu<F(22,7)
el=sum(F(1,factorial(i)) for i in range(10))
eu=el+F(11,10*factorial(10))
assert eu<F(11,4) and eu**5<F(7,3)**6
assert F(1,2)/(1-F(1,8))<F(3,5)
assert F(1,3)/(1-F(1,18))<F(1,2)
assert 7**2-F(1,4)>3**3 and pu/2/(4*(7+6))<F(1,12)
assert 1/F(7)<(pl/6)**2
assert F(3,2)/pu>F(3,7)
assert 12 < (F(9,8)*pl)**2
assert ((F(3,14)+F(1,3))*pu)**2<3
assert ((F(1,2)-F(1,7)+F(1,3))*pl)**2>3
assert F(2,7)+(F(2,3)-F(1,2))*F(9,8)<=F(2,3)*F(3,4)
assert F(3,2)/pu>F(7,15)
assert F(7,15)*F(3,7)==F(1,5)
# Squared variation factor (3/4 * 2 sqrt(3)/pi / (3/(2 pi)))^2 * 5.
assert F(3,4)**2 * 4 * 3 * F(2,3)**2 * 5==15
assert F(1,8)**2+F(5,4)*F(49,64)**2<F(3,4)
assert eu<F(49,18) and F(49,18)**2 * 30<15**2
assert F(15,2**4)==F(15,16)
print('phase, quantile variation, Bessel, and normalization constants verified')

# Uniform inequalities are monotone beyond these initial values as explained
# in the manuscript and VERIFICATION.md. Loops also exercise nearby residues.
assert 2**7*factorial(7)<=7**7
assert 8*7**2<=2**16 and F(8,7)**2<4
assert 16**2>8*16+9 and 16>12
assert 27+16<16**2
for D in range(16,513,4):
    nu=(D-2)//2
    m=(nu-1)//2
    assert D==2*nu+2 and nu%2==1 and 2*m+1==nu
    assert (1+F(D,nu**2))**m<4
    assert 8*nu**2<=2**D
    assert 2**nu*factorial(nu)<=nu**nu
    assert 3**m<=2**(D//2)
    assert 5*D*D+6*D+4-6*D**2 < -2*D-5
    assert 1+D//2-3*D < -2*D-5
    for d in range(D,D+4):
        assert D==4*(d//4) and d-9<=D-6==2*nu-4
        assert 27+6*D**2+(D-1).bit_length()<7*d**2
for j in range(100):
    assert comb(4*j,2*j)<=4**j*comb(2*j,j)
print('uniform base cases, moment and exponent checks passed')

for d in range(5,25):
    m=(d-1)//2
    assert 9*(d-1)**(d-1)<2**108
    assert 54+10+30 < (100-10)*(d-1)//2
    assert 32*(d-1).bit_length() < 2**26
    assert d*2**27<2**32
    assert 8*(m+1)<=2**7
    assert 3+24+54+1+52==134
    E=2**134
    A=2*E**2*(8*(m+1)*E**3)**m
    assert E*A<=2**(403+409*m)<=2**4902
    if d%2==0:
        assert 225*d>=403+409*m
        assert 403+859*m<=9852
        assert E*A*2**(450*m)<=2**9852
    elif d in (7,11):
        assert 256*d>=403+409*m
        assert E*A*2**(512*m)<=2**5008
    else:
        C=2*E*A
        assert 2<=m<=11 and C<=2**4903 and C**2<=2**9806
assert 4902+11*(100+4903*2**9806)<2**9822
assert 9852+32<10000 and 2**9822+32<2**10000
print('all finite-dimensional projection, band and order budgets verified')
