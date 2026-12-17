"""TG-D arithmetic replay. No floating point or imported proof oracles.

Run using CPython 3.9+ without -O. The arc proof uses only the elementary
estimates of lower.tex. Each comparison here is over the rational numbers.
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



pi, piu, lam, c = rationals("3.14159 3.1416 .6932 .595")
T, N, H = 2**27, 2**28, 11585
lo,hi,m,m2= rationals("18.7 19.41 .00162 .0303")
assert H**2<T and lo <27*L(2) and 28*U(2)<hi
assert 27*lam/H<m and (27*lam)**2/H<m2
assert (27*lam)**4/H<F("10.6") and F("18.9")**4/exp_lo("9.45")<F("10.05")
assert F(T,66)>1400**2
assert 15*c+F(35,1400**2)+(F("3.5")*U(1400**2)+23)/1400 <10
assert F(10,1400)<F(".008") and 10**2<F(".0013")**2*T/2
print("D01 scale",dec((27*lam)**4/H),dec(F("18.9")**4/exp_lo("9.45")))

z,w,rho= rationals("1.62 5.06 3.142")
assert w**2<26
assert 4*(rho**2/z**2+z**2)<w**2
assert 4*7*rho*sq(3)/6<w**2
assert L(3)*F(".65")>F(".7")
assert F(".23")**2 < 4*F(".2695")*F(".1")
assert U(18500)<10 and 2*L(18500)>9
assert F("2.2")*135/18500 <F(".02")
assert z*H>18500
assert U(z)<F(".49") and U(w)<F("1.63")
assert 3*(F(".5")+F("1.63")/lo)*(1+1/lo)+F("3.5")/lo+23/lo**2<F("2.2")
assert 2*F("1.63")+35<3*lo
assert 4*w/H+F("2.2")*m<F(".0054")
assert 2*w/H+F("1.1")*m<F(".0028")
assert 32*c*m<F(".032")
assert m*(hi+1)/H<F(".000004") and 2*m/H<F(".000001")
print("D02 lattice",dec(2*sq(rho**2/z**2+z**2)),dec(2*sq(7*rho*sq(3)/6)))

q0=F(".2")*H
assert q0>200
assert (F(".032")/F(".004796"))**4 < q0
assert F("1.5")*hi/pow09(216)<F(".29")
assert hi/(2*pi*24)<F(".129")
rows=[tuple(rationals(s)) for s in ["18.9 10.60 1.057 .472 7.91 6.51",
                                   "19.41 10.05 1.032 .473 7.66 6.30"]]
for i,(u,a,d,C,g1,g2) in enumerate(rows):
    small=F(".29")+(c/2+F(".0054"))*sq(F(".2")*a)+F(".0321")
    def mid(x):
        return F("1.5")*u/pow09(H*x)+(c*(F(".5")-F("1.63")/u)+F(".0054"))*sq(x*a)+F(".0048")
    even=(c/2*(F(".5")-F(".47")/u)+F(".0028"))*sq(w*a)+F(".000004")
    energy=(F("1.0013")*(u+F(".347"))-F(".992")*F("1.469"))/(2*u)
    vals=(small,mid(F(".2")),mid(z),even,energy)
    print("D03 bounds",dec(u),*(dec(s) for s in vals))
    assert max(vals[:4])<d and energy<C

assert 4*24*215**2<T
assert 4*76**4<T
assert 2*25*215*76**2<T
assert 215**2+(48*piu*F(35,16))**2<400**2
assert F("6.4")*76**2 < w*H
assert 16*c*m*F("2.41")<F(".0375")
e1=16*c*m+(c/lo+F(".0054"))*m2*sq("6.4")+F(".000004")
assert e1<F(".019") and U("6.4")<2
def error_at_x(x):
    k=F(".0054")+c/lo*max(F(),U(x)-F("2.12"))
    return k*m2*sq(x)+F(".0375")/(sq(x)-F("1e-12"))+F(".000004")
print("D04 major",*(dec(s) for s in (e1,error_at_x(3),error_at_x(400))))
assert error_at_x(400)+F(".000001")<F(".08")
assert error_at_x(3)+F(".000001")<F(".0221")
assert F("4.5")*F(".0221")<F(".10")
assert F("4.5")*F(".08")==F(".36")
assert F("2.5")*F(".08")**3*10368/lo**3 < F(".0021")

loss=F(".019")/lo+F(5800)*(hi+1)/T
assert (1-2*loss)**2*F(".319")>F(".316")
assert (1-F("6.4")*loss)**2*F(".129")>F(".125")
assert hi*F("2.41")<47 and hi*F("2.41")*4/F("1.86")<101
def charge(s):
    return min(F(".36"),F(".08")+F(".02")*s) if s<=34 else F(".36")*s/34
def e(s):
    return error_at_x(2*s*s)
assert F("4.5")*(e(14)+F(".000001"))<charge(14)
assert F(".08")+F(".129")<charge(F("9.7"))
assert e(F("29.4"))+F(".129")<F(".36")
assert charge(76)<1
for j,cost in [(1,47),(2,101)]:
    for s in [j*F("14.65"),F(34),F(76)]:
        v=e(s)+cost/s**2
        assert v<charge(s)
        print("D05 local",j,dec(s),dec(v))

primes = [11,13,17,19,23,29]
assert 11*13*17*19*23*29*31 > 2**29
assert F(".68359375")-sum(F(".705")/(p-1)**2 for p in primes)>F(".664")
assert 4*F(".664")/F("2.71829")**2-F(".0018")>F(".3576")
assert F(216,216*24**2)+F(64*216,T*T)<F(".0018")
assert 25**6<N and 16000**2<N
assert 28*lam*(F(1,50)+F(1,16000))<F(".4")
assert 3*F(".473")*F("1.8")*sq(2)*m<F(".006")
def primitive(y,j,l):
    return 2*y*l(F(y,j))-F(".63")*y+F("8.5")*j**2/y
def save(d,j):
    return ((d-charge(76))*(2*L(F(76,j))+F("1.37")-F("8.5")*j**2/76**2)
             +F(".02")*(2*j+primitive(14,j,L)-primitive(2*j,j,U))
             +F(".36")/34*(primitive(76,j,L)-primitive(34,j,U)))
for u,a,d,C,g1,g2 in rows:
    assert save(d,1)>g1 and save(d,2)>g2
    v=F(".3576")-F(".0021")-F(".006")-d*C+(F(".316")*g1+F(".125")*g2)/u
    assert v>F(".0258")
    print("D06 saving",dec(u),dec(save(d,1)),dec(save(d,2)),dec(v))
assert U(2)-L(3)/29<F(".656")
assert 6*F("2.71828")**2*F(".0258")>4*F(".656")**3
print("All TG-D comparisons passed.")


# Printed intermediate bounds in the three-page note.
assert U(100)<F("4.61")
assert ((c*F("3.61")/lo+F(".0054"))*m2*10+16*c*m+F(".000004"))<F(".053")
assert error_at_x(3)<F(".022") and error_at_x(400)<F(".0799")
assert error_at_x(6)<F(".022")
for j,cost,roundings in [(1,47,".303 .311 .776"), (2,101,".339 .357 .786")]:
    for s,b in zip([j*F("14.65"),F(34),F(76)],rationals(roundings)):
        assert max(F(".022"),e(s))+cost/s**2 < b < charge(s)
assert (1-2*(F(".019")/lo+F(5800)*25/T))**2*F(".319")>F(".316")
assert (1-F("6.4")*(F(".019")/lo+F(5800)*25/T))**2*F(".129")>F(".125")
assert 4*76**4<T
assert (F("1.62")*H)>18500
print("All printed local comparisons passed.")

# All-range alternative of notes/common.md. Primed rows use a single
# local envelope with x=qr<=m_j*s^2 and m_1=2, m_2=1.6.
assert 28*lam<hi and hi+lam<30*L(2)
assert U(2)-L(3)/30<F(".657")
assert 6*F("2.71828")**2*F(".0258")>4*F(".657")**3
assert 6*F("2.71828")**2*F(".031")>4*lam**3
assert 2*F("2.71829")**20 <11*13*17*19*23*29*31
assert 3*F(".478")*F("1.8")*sq(2)*m<F(".006")
assert 3*F(".501")*F("1.8")*sq(2)*24/exp_lo(12)<F(".006")
assert m2*(1+1/lo)/H*H<F(".032")  # retained small-scale ceiling
assert m*(27*lam+1)/H <F(".000004")  # L(L+1)/T decreases
assert 24/pow09(216)*F("1.5")<F(".29")
assert 1/(2*pi)<F(".16")
assert 24*F("2.41")<58 and 4*58/F("1.86")<125
for j,k,qcost in [(1,F(2),58),(2,F("1.6"),125)]:
    def edge(s):
        return max(F(".022"),error_at_x(k*s*s))
    assert edge(j*F("14.7"))+F(".16")<F(".36")
    assert F(".08")+F(".16")<charge(F("9.7"))
    for s in (j*F("14.65"),F(34),F(76)):
        b=edge(s)+qcost/s**2
        print("D07 common local",j,dec(s),dec(b))
        assert b < charge(s)
assert F(".381")+4*piu*F("1.003")*sq(sq(F(".381")/24**2)) < 3
assert 3*m2 < z
assert (F(".5")*c+F(".0054"))*sq(3)*24**3/exp_lo(12)+F(".0321")<F(".08")
assert F(".381")/216+64*F(".381")*(24/T)**2<F(".0018")
assert F(".68359375")-sum(F(".705")/(p-1)**2 for p in primes+[31,37])>F(".663")
assert 4*F(".663")/F("2.71829")**2-F(".0018")>F(".357")
assert 4*F(".65")/F("2.71829")**2-F(".0018")>F(".350")
assert exp_lo(12)>160000
allrows = rows + [tuple(rationals(s)) for s in
    ["20.5 8.69 .970 .474 7.04 5.76", "24 6.25 .850 .478 5.84 4.73",
     "0 2.05 .60 .501 0 0"]]
floor = [None, F("18.9"), F("19.4"), F("20.5"), F("24")]
for i,(u,a,d,C,g1,g2) in enumerate(allrows):
    if floor[i]:
        assert floor[i]**4/exp_lo(floor[i]/2)<a
    small=F(".29")+(c/2+F(".0054"))*sq(F(".2")*a)+F(".0321")
    def mid(x):
        if not u:
            return 36/pow09(160000*x)+(c/2+F(".0054"))*sq(a*x)+F(".0048")
        return F("1.5")*u/pow09(H*x)+(c*(F(".5")-F("1.63")/u)+F(".0054"))*sq(x*a)+F(".0048")
    even=(c/2*(F(".5")-(F(".47")/u if u else F(0)))+F(".0028"))*sq(w*a)+F(".000004")
    energy=(F("1.0013")*(u+F(".347"))-F(".992")*F("1.469"))/(2*u) if u else F("1.0013")/2
    vals=(small,mid(F(".2")),mid(z),even,energy)
    print("D08 common",dec(u),*(dec(s) for s in vals))
    assert max(vals[:4])<d and energy<C
    lim=(".764 .398 1.052 1.056", ".752 .391 1.030 1.030")
    if i<2:
        assert all(x<b for x,b in zip(vals,rationals(lim[i])))
    J=F(".3576") if i<2 else (F(".357") if u else F(".350"))
    net=J-F(".0021")-F(".006")-d*C
    if u:
        assert charge(76)<d
        assert save(d,1)>g1 and save(d,2)>g2
        net+=(F(".316")*g1+F(".125")*g2)/u
    assert net>(F(".0258") if i<2 else F(".031"))
    print("D09 common saving",dec(u),dec(save(d,1)) if u else "-",
          dec(save(d,2)) if u else "-",dec(net))
print("All TG-D integrated comparisons passed.")

