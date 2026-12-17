"""TG-E arithmetic replay. No floating point or imported proof oracles.

Run using CPython 3.9+ without -O. The arc proof uses only the elementary
estimates of twelve.md. Each comparison here is over the rational numbers.
"""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def dec(x):
    a = (x * 10**9).__floor__()
    return f"{a//10**9}.{a%10**9:09d}"


def sq(x):  # upper bound
    x = F(x)
    s = isqrt((x*10**24).__floor__())
    assert s*s <= x*10**24 < (s+1)*(s+1)
    return F(s+1,10**12)


def pow09(x):  # lower bound
    x = F(x)
    i, j = 0, (int(x)+2)*10**9
    y = x**9*10**90
    while j-i > 1:
        m = (i+j)//2
        if m**10 < y:
            i = m
        else:
            j = m
    assert i**10 < y <= j**10
    return F(i,10**9)


def exp_lo(x, depth=40):
    x = F(x)
    assert x >= 0
    t = y = F(1)
    for j in range(1,depth+1):
        t *= x/j
        y += t
    return y


def ln_raw(x):  # lower and upper bounds on 1<=x<=2
    x = F(x)
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**j/j for j in range(1,24,2))
    return lo, lo+2*z**25/(25*(1-z*z))


def ln(x):
    x = F(x)
    assert x >= 1
    n = 0
    while x>=2:
        x /= 2
        n += 1
    return tuple(a+n*b for a,b in zip(ln_raw(x),ln_raw(2)))


def L(x):
    return ln(x)[0]


def U(x):
    return ln(x)[1]


def rationals(t):
    return map(F,t.split())




b,z,w,c,H,L0,g,m = rationals("3.142 1.65 5.19 .595 11585 18.7 2.17 .00162")
assert U(z)<F(".51") and U(w)<F("1.65") and U(F(3,2))<F(".41")
# Tests at [z²,2b/sqrt(3)] for the two squared lengths.
assert z*z < 2*b/sq(3)
for sl,sh in [(z*z,z*z),(2*b/sq(3),2*b/(sq(3)-F("1e-12")))]:
    assert sl>0 and sl*6>b*b
    assert b*b/sl+sh/4<6
    assert sh<6
    nearest=b*b/sl+sh
    other=6+4*sh-4*(sq(6*sl-b*b)-F("1e-12"))
    assert max(nearest,other)<w*w/4
    print("TG-E01",dec(sl),dec(nearest),dec(other),dec(2*sq(other)))
assert 6+4*z*z-4*sq(6*z*z-b*b)>F("5.18")**2/4

assert 2*(F(".5")+F("2.06")/L0)*(1+1/L0)+F("3.5")/L0+23/L0**2<F("1.54")
h=F("1.54")*m+4*w/H
he=F(".77")*m+2*w/(4*H)
assert h<F(".0043") and he<F(".0015")
assert 2*F("1.65")+35<3*L0
assert z*H>18500
pi=F("3.14159")
u=F("1.15")
a=L(2*pi/(u+1))+1/(2*(u+1))+1/u
assert a>g and L(2*pi/F(".665"))>g
print("TG-E02",dec(h),dec(he),dec(a))
# Old major and local estimates available by weakening. Updated minor envelope.
rows=("18.9 10.60 1.057","19.41 10.05 1.032","20.5 8.69 .970","24 6.25 .850","0 2.05 .60")
for row in rows:
    u,A,D=rationals(row)
    def middle(x):
        p=F("1.5")*u/pow09(x*H) if u else 36/pow09(x*160000)
        return p+(c*(F(".5")-(F("1.66")/u if u else 0))+F(".0043"))*sq(x*A)+F(".0048")
    even=(c/2*(F(".5")-(F(".50")/u if u else 0))+F(".0015"))*sq(w*A)+F(".000004")
    vals=[middle(F(".2")),middle(z),even]
    assert max(vals)<D
    print("TG-E03",dec(u),*(dec(x) for x in vals))
print("All conductor comparisons passed.")

