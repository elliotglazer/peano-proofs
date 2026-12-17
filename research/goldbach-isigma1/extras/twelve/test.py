"""A finite negative test for the 1.65 and 5.18 length pair."""
from fractions import Fraction as F
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

N = 2**28+1
T = F(N,2)
alpha = F(9129,56756)
k,u,a,c=12027,16351,3869,5260
m=k+u
assert k*c-u*a==1
assert (2*k*alpha-a)==F(1,m)
assert (2*u*alpha-c)==-F(1,m)
assert alpha.denominator==2*m
for q in range(1,216,2):
    t=2*q*alpha
    assert abs(t-round(t))>2*q*24/T  # minor
assert k%2 and u%2
assert m*m>6*T and (k-u)**2<6*T and gcd(k-u,a-c)==1

for b in map(F,("3.14159","3.14160","3.142")):
    t=b*b*T/m**2
    sv=F(k*k)/T+t
    dp=F(k*u)/T-t
    assert F("1.65")**2 < sv < F("2.724")
    assert -sv/2 < dp < 0
    assert 4*b*b/sv>14
    assert b*b/sv>F("1.65")**2
    opposite=4*((k-u)**2/T+4*t)
    assert F("5.184")**2 < opposite < F("5.185")**2
    # |coefficient of w|=1, |coefficient of v|>=3
    assert 4*(sv*F(25,4))>opposite
print("TG-E04",N,alpha,2*m,2*(u-k),"5.184<X/sqrt(T)<5.185")

