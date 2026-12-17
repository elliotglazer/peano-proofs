"""TG-T arithmetic replay. No floating point or imported proof oracles.

Run using CPython 3.9+ without -O. The arc proof uses only the elementary
estimates of short.tex. Each comparison here is over the rational numbers.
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


pi, piu, h, lum, c1 = rationals("3.14159 3.1416 19.4 0.6932 0.595")
sqrtT = F(16384)
T = sqrtT**2
N = 2*T
m1,m2,a1 = rationals(".001186 .0231 8.67")
assert L(2)>F(".693") and U(2)<lum and L(3)>1
assert h < 28*L(2)
assert 28*lum/sqrtT < m1
assert (28*lum)**2/sqrtT < m2
assert (28*lum)**4/sqrtT < a1
assert U("3.82") < F("1.35")
assert U("1.91") < F(".65")
assert F("3.82")**2 < 16 and F("3.82") < sqrtT
assert F(2**28,66) > 2000**2
assert 15*c1 + F(35,2000**2)+(F("3.5")*U(2000**2)+23)/2000 < 10
assert F(10)**2 < F(".001")**2*T/2
print("T01 lower scale",dec(28*L(2)),dec((28*lum)**4/sqrtT))

assert 3*(F(".5")+F("1.35")/h)*(1+1/h)+F("3.5")/h+23/h**2 < F("2.2")
assert 2*F("1.35")+35 <= 3*h
assert 4*F("3.82")/sqrtT+F("2.2")*m1 < F(".0036")
assert m1*(28*lum+1)/sqrtT < F(".000002") and 2*m1/sqrtT < F(".000001")
assert 32*c1*m1 < F(".023")
assert U("6.4") < 2
assert (c1/h+F(".0036"))*m2*sq("6.4")+16*c1*m1+F(".000002") < F(".014")
assert F(65,100)*L(2)> F(4,10)
assert U(20000) < 10 and L(20000) > 9
assert 6*(1+F("1.5")*10)*(9*10+45) < 20000
print("T02 wave",dec(4*F("3.82")/sqrtT+F("2.2")*m1))

D0 = F(".3011")
assert F(".5")*c1+F(".0036")==D0
assert F("1.91")**4 *3 > (2*F("3.142"))**2
assert 4*24*215**2 < T
assert 24+F(1,16)<F("1.003")*24
assert F("1.003")**2*F(3,8)+F(2,24**2) < F(".381")
assert 4*F("1.003")*F(".381")**2 *24**5 < exp_lo(12)**2
assert F("1.003")*F(".381")*2 < F(".77")
assert 15**9 < (8*F("1.5"))**10 and 7**9 < 6**10
assert 1/(2*pi) < F(".16")
assert 36/pow09(216)<F(".29")
assert F(".2")*sqrtT > 3276
assert (F(".023")/(F(".0032")-F(".000002")))**4 < 3276
assert exp_lo(12)>160000
for r,w in [("19.6", "8.19"), ("20", "7.27"), ("21", "5.36")]:
    assert F(r)**4/exp_lo(F(r)/2) < F(w)
assert F(24)**4/exp_lo(12) < F("2.05")
rows = [tuple(rationals(s)) for s in ("19.6 8.67 1.05 .473 8.05 6.63",
                                      "20 8.19 1.025 .473 7.79 6.40",
                                      "21 7.27 .975 .474 7.28 5.95",
                                      "24 5.36 .855 .478 6.03 4.88",
                                      "0 2.05 .61 .501 0 0")]
targets = [tuple(rationals(s)) for s in (".710 .362 1.050 .996", ".699 .354 1.024 .968",
                                        ".677 .338 .973 .912", ".625 .302 .854 .784",
                                        ".506 .200 .600 .485")]
for (u,a,d,c,gi,go), target in zip(rows,targets):
    first = F(".29") + D0*sq(F(".2")*a) + F(".0231")
    even = (c1/2*(F(".5")+F("1.35")/h)+F(".0036"))*sq(F("3.82")*a)+F(".000002")
    def endpt(x):
        p,j = (F("1.5")*u,16384) if u else (36,160000)
        k = D0-c1*F("1.47")/u if u else D0
        return p/pow09(j*x)+k*sq(a*x)+F(".0032")
    vals = [first,endpt(F(".2")),endpt(F("1.91")),even]
    print("T03",dec(u),*(dec(x) for x in vals))
    assert max(vals)<d and all(v<t for v,t in zip(vals,target))

assert F("1.5")-F(1,65)-F(1,66) > F("1.469")
for u,a,d,c,gi,go in rows:
    e = F("1.001")/2 + (F("1.001")*F(".347")-F(".995")*F("1.469"))/(2*u) if u else F("1.001")/2
    assert e<c
    print("T04",dec(u),dec(e))


assert 3*5*7*11>215
assert 215+2*piu*24*F(35,16) < 545
assert U(545)<F("6.31") and U(100)<F("4.61")
for n,la,g in [(545,F("6.31"),F("2.12")),(100,F("4.61"),1)]:
    for m in (1,n):
        fourth=sq(sq(m))-F("2e-12")
        assert fourth**4 < m
        e=(c1*(la-g)/h+F(".0036"))*m2*sq(m)+F(".023")/fourth+F(".000003")
        print("T05 major",n,m,dec(e))
        assert e<F(".078")
assert F(".381")+4*piu*F("1.003")*sq(sq(F(".381")/24**2)) < 3
assert 3*m2 < F("1.91")
assert D0*sq(3)*24**3/exp_lo(12) + F(".0231") < F(".078")
assert F("4.5")*F(".078")<F(".61")
assert F("2.5")*F(".078")**3*max(10368/h**3,F(".77"))<F(".002")

primes = [11,13,17,19,23,29,31,37,41,43]
assert primes==[i for i in range(11,44) if all(i%j for j in range(2,i))]
assert F(3,4)*F(15,16)*F(35,36)==F(".68359375")
assert F(3,4)*F(15,16)<F(".705")
assert sum(F(1,(p-1)**2) for p in primes)<F(".031")
assert F(".68359375")-F(".705")*F(".031")-F(1,88)>F(".65")
assert max(F(216,216*24**2),F(".381")/216)+64*max(F(216,T**2),F(".381")*(24/T)**2)<F(".0018")
assert F("2.60")/F("2.71829")**2 - F(".0018")>F(".350")
assert 11*13*17*19*23*29*31*37*41>2*F("2.71829")**24
assert F(1,46**2)<F(".705")/36**2
assert F(".68359375")-F(".705")*sum(F(1,(p-1)**2) for p in primes[:8]) > F(".663")
assert 4*F(".663")/F("2.71829")**2-F(".0018")>F(".357")
print("T06 model",dec(F("2.60")/F("2.71829")**2 - F(".0018")))

assert 4*8100**2 < T and 2*25*215*8100 < T
assert 1+(pi/2)**2>F("1.86")**2 and 1+(piu/2)**2<4
assert 1+4*piu**2 < F("6.4")**2
assert F("6.4")*8100 < F("3.82")*sqrtT
B=F(".014")/h+F(8192*25,T)
assert 1-2*B > F(".997") and 1-F("6.4")*B>F(".990")
xm,xp=(pi-2)/(pi+2),(piu-2)/(piu+2)
assert F(1,4)+(xm-xm**3/3)/piu>F(".319")
assert F(1,4)+(xp-xp**3/3+xp**5/5)/pi<F(".32")
assert F(1,2)-1/(2*pi**2)>F(".449")
assert F(".997")**2*F(".319")>F(".317")
assert F(".99")**2*F(".129")>F(".125")
print("T07 inner, outer",dec(1-2*B),dec(1-F("6.4")*B))

g=F("2.12")
cutoff=F("14.5")
def charge(s):
    if s<=cutoff:
        return F(".08")+F(".28")*s/cutoff
    if s<=40:
        return F(".36")
    return F(".009")*s
def local(s):
    return F(".0176")+m2*sq(2)*s*(c1*(U(2*s*s)-g)/h+F(".0036"))
assert (F(".023")/(F(".0176")-F(".000002")))**4 < 3
assert U(2*cutoff**2)<F("6.05")
assert m2*sq(2)*(c1*(F("6.05")-g)/h+F(".0036"))<F(".0042")
for x in (0,cutoff):
    assert F("4.5")*(F(".017601")+F(".0042")*x) < charge(x)
assert F("4.5")*F(".078")<F(".36")
assert F("9.7")**2 < 96 and F("29.4")**2 > 4*215
assert F(".0176")+F(".0042")*cutoff+F(".16")<charge(F("9.7"))
assert local(F("29.4"))+F(".16")<F(".36")
assert 3*5*7*11*13>8192 and F(1155,480)<F("2.41")
assert 24*F("2.41")<58 and 4*58/F("1.86")<125
assert F("14.65")**2 < 216
for m,i in [(58,1),(125,2)]:
    limits = (".348 .298 .719", ".324 .339 .727")[i-1]
    for s,lim in zip([F("14.65")*i, F(40), F(90)],rationals(limits)):
        e = local(s)+m/s**2
        assert e < lim <= charge(s)
        print("T08 local",m,dec(s),dec(e))
assert charge(90)<F(".855")

assert F(".5")+L(2)+L(3)/6 > F("1.37")
assert F(1,2)+2+F(2*9+18,6)==F("8.5")
def FF(y,u,log_lohi):
    return 2*y*log_lohi(F(y,u))-F(".63")*y+F("8.5")*u*u/y
def weighted(d,u):
    derivative=2*L(F(90,u))+F("1.37")-F("8.5")*u*u/90**2
    j=(d-charge(90))*derivative
    j+=F(".28")/cutoff*(FF(cutoff,u,L)-FF(2*u,u,U))
    return j+F(".009")*(FF(90,u,L)-FF(40,u,U))

assert 2*lum<F("1.4")
assert 28**6 < N and 23000**2 < N
assert 29*lum*(F(1,56)+F(1,23000))<F(".4")
assert 3*F(".501")*F("1.8")*sq(2)*m1<F(".005")
for u,a,d,c,gi,go in rows:
    if u:
        j,k=weighted(d,1),weighted(d,2)
        print("T09 saving",dec(u),dec(j),dec(k))
        assert j>gi and k>go
    v=(F(".357") if u else F(".350"))-F(".002")-F(".005")-d*c
    if u:
        v+=(F(".317")*gi+F(".125")*go)/u
    assert v > {F("19.6"):F(".0258"),20:F(".0286"),21:F(".0331"),24:F(".0463"),0:F(".0373")}[u]
    print("T10 score",dec(u),dec(v))
assert 20+lum < 30*L(2) and lum-L(3)/30 < F(".657")
assert 6*F("2.71828")**2*F(".0258")>4*F(".657")**3
assert 6*F("2.71828")**2*F(".033")>4*lum**3
print("All TG-T comparisons passed.")

