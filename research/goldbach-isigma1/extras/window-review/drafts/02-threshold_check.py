"""Independent exact endpoint checks for threshold.tex and the variant in narrow.tex.

Run python3 -I -B threshold_check.py from window-review/. Uses only the standard
library, reads the printed band table, and evaluates no prime waves or records.
All inequalities are rational and square-root upper bounds round upward.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib, re


def require(b, name):
    if not b:
        raise ValueError(name)


def numbers(s):
    return list(map(F,s.split()))


def lg1(t):
    # 1 <= t <= 2. Return both enclosures of log t.
    z = (t-1)/(t+1)
    require(0 <= z <= F(1,3), "argument out of range")
    lo = 2*sum(z**j/j for j in range(1,25,2))
    return lo, lo+2*z**25/(25*(1-z*z))


x2, y2 = lg1(F(2))


def lg(t):
    t, u = F(t), 0
    require(t >= 1, t)
    while t >= 2:
        t /= 2
        u += 1
    lo, hi = lg1(t)
    return lo+u*x2, hi+u*y2


def root(t):
    t=F(t)
    d=10**12
    return F(1+isqrt(t.numerator*d*d//t.denominator),d)


def exp_lo(x, n):
    x, e = F(x), F(1)
    for i in range(n,0,-1):
        e=1+e*x/i
    return e


p,P,e,E,lo,hi = numbers("3.14159 3.1416 2.71828 2.71829 .693 .6932")
v,V,d,T,k = numbers("21.48 26 46340 2147483648 .62")
require(lo < x2 < y2 < hi and 31*lo > v and 37*hi < V and 30*lo > 20,
        "log scales")
require(lg(e)[1] < 1 < lg(E)[0] and lg(3)[0] > F("1.09"),"logarithms")
A,W,B,J = numbers("4.61 .01 .000465 .429")
require(d*d < T and (31*hi)**4 < A*d and (31*hi)**2 < W*d and
        31*hi < B*d and 2*(31*hi)**3 < J*d, "scales")
M,m,ge = numbers("2.7 .078 .0001")
require(2*F("6.284") < M**2*F("1.732") and F("1.732")**2 < 3 and
        2*P < F("6.284") and M < e, "lattice")
require(lg(2*p/F("1.15"))[0]+F(10,23)>F("2.12") and
        lg(2*p/F(".665"))[0]>F("2.12") and
        lg(p/F("1.075"))[0]>1,"parity")
require(2*F("1.5")*11*21+F("3.5")*20+23 < F("2.2")*400 and
        F("1.5")*11*21 < F(".867")*400 and 2*20+35 < 4*20 and
        16*(F(".65")**2-F(".25")) > F("2.6"),"additive conversion")
a,b = numbers(".0013 .0093")
require(32*k*B < b and 4*M/d+F("2.2")*B < a and
        32*k/2**15 + 7*V**2/2**30 < F(".001") and
        4*V/2**15+F("2.2")*V**2 < 7*V**2,"wave and mass")
ratio,ceil = numbers("1.005 1.02")
require(1+1/(16*v)<ratio and ratio**2+1/v**2<ceil and
        ceil*V**2 < 690 and 4*ratio*V*690**2 < T and
        4*ratio*ceil < F("4.2"), "major partition")
require(ceil+20*P*ratio/v < 4 and 4*W < M and 4*V**2/T < F(".5")
        and 2*V/T < ge, "major extent")
require(F("4.5")*m < F(".87") and F("2.5")*F("4.2")*m**3 < F(".005"),
        "global cubic")
c2 = F("2.12")
lh, uh = lg(4*v*v)
require(lh>5 and uh<F("7.53") and k*(F("7.53")-c2)/v+a<F(".158")
        and F(".158")*J+b+ge<m and (k/2+a)*W*root(200)+b+ge<m,
        "major errors")
require(6**10>7**9 and 30**9 < 24**10 and 3**5 < F(".26")**5*v**4 and
        1/(4*p) < F(".08") and 78**10 < F(".022")**10*9268**9 and
        78**10 < F(".003")**10*92680**9, "minor principal")
require(lg(1/hi)[0] > F(".35"),"tangent")
print("global analytic allowances and scalings passed")

# Use the manuscript table directly. Refuse an unknown input.
src=Path("../windows/threshold.tex").read_bytes()
sha=hashlib.sha256(src).hexdigest()
require(sha in {"28b38f8a85e84628e271d908ec4afeb436007c933cf6a9d9d688d8b0b4cc8bbd",
                "82f3e847cdeb7fb569503ddf57061b9d5c217e755c6610ccb591c957a68b5d70"},
        "unrecognized source")
print("short-range manuscript",sha)
lines=re.findall(r"^(\d+\s*&.+?)\\\\$",src.decode(),flags=re.M)
table=[numbers(s.replace("&"," ")) for s in lines if s.count("&")==9]
require(len(table)==11 and table[-1][0]==16384,"expected eleven bands")
require(2*16384**2 < T and (1+2*ratio*V)*690*16384 < T and
        F("6.4")*16384 < M*d and 2310*13>16384 and 480*5>2310,
        "additional intervals and totients")
require(1+(p/2)**2 > F("1.86")**2 and 1+(P/2)**2 < 4 and
        1+4*P*P < F("6.4")**2, "window extents")
err=F(".011")
require(lg("6.4")[1]<2 and (k/v+a)*W*root("6.4")+b < err and
        lg("12.8")[1] < F("2.6") and
        (k*F("1.6")/v+a)*W*root("12.8")+b < F(".015"),"small denominators")
cost=err/v+16384*27/T
require(F("6.4")*cost<F(".005") and 2*cost<F(".002"),"Ramanujan offsets")
z,y=(p-2)/(p+2),(P-2)/(P+2)
require(F(1,4)+(z-z**3/3)/P > F(".319") and
        F(1,4)+(y-y**3/3+y**5/5)/p<F(".32") and
        F(1,2)-1/(2*p*p)>F(".449"), "integral lower bounds")
require(F(".995")**2*F(".319")>F(".315") and
        F(".998")**2*F(".319")>F(".3177") and
        F(".995")**2*(F(".449")-F(".320"))>F(".1277"), "energy savings")
require(F(".5")+lo/2+lg(3)[0]/6>F("1.02") and 5/v < F(".233"),
        "harmonic baseline and small principal")
prev=old=0
charges=[[],[]]
masses=[]
for row in table:
    x,h=row[:2]
    require(x.denominator==1 and x>prev and h>old and lg(x)[0]+F("1.02")-8/x>h,
            ("harmonic",x))
    masses.append(h-old)
    for j,(rlo,rhi,unit) in enumerate(((1,F(2),8),(F("1.86"),F("6.4"),2))):
        lam, ecost, pcost, reserve=row[2+j::2]
        require(lg(x*rhi)[1]<lam and lam>c2 and
                (k*(lam-c2)/v+a)*W*root(x*rhi)+b < ecost and
                (not charges[j] or charges[j][-1]<=reserve), ("wave",x,j))
        # Split q<=Q and q>Q. Check every possible combination on this band.
        if prev<690:
            require(F("4.5")*min(m,ecost+ge)<=reserve, ("major",x,j))
            if x>unit*v:
                require(pcost>=F(".08") and pcost+ecost<=reserve,
                        ("minor inside cut",x,j))
        if x>v*v:
            require(min(F(".233"),130/(prev+1))/rlo <= pcost and
                    pcost+ecost<=reserve, ("minor beyond cut",x,j))
        charges[j].append(reserve)
    prev,old=x,h
print("all 22 wave and headroom cells passed")
primes=[i for i in range(11,44) if all(i%j for j in range(2,isqrt(i)+1))]
require(sum(F(1,(i-1)**2) for i in primes)<F(".031") and
        v*v>461 and 230//43>=5 and 3*5*7<=230 and
        F(3*15,4*16)<F(".705") and
        F(3*15*35,4*16*36)-F(".705")*F(".031")-F(1,88)>F(".65"),
        "two singular factors")
require(2*ratio*V/T < F(".1") and 1-1/(2*T)>F(".99") and
        2*F(".99")*p*(1-P*P/600)>6 and 1-P*P/24>F(".5") and
        ceil/864+64*ceil*(V/T)**2 < F(".0012") and
        F("2.60")/E**2-F(".0012")>F(".3506"), "model")
require(sum(all(i%j for j in [2,3,5,7]) for i in range(210))==48 and
        F(48,210)+F(52,2**16)<F(".23") and F("1.415")**2>2 and
        3*F(".494")*F("1.415")*(1+F(".7")/21)*W*F(".23")<F(".0051"),
        "prime powers")

ranges=[
"21.7 4.61 3.53 1    .493 8.6400 7.5972 .01860 .646",
"22.5 4.31 3.42 .975 .493 8.3720 7.3292 .01962 .6612",
"26   3.34 3.01 .87  .494 7.2464 6.2316 .02900 .665"]
start=v
for j,s in enumerate(ranges):
    end,major,pmax,D,C,i,o,weight,crude=numbers(s)
    if j:
        require(lg(start**4/major)[1]<start/2,"decreasing A")
    require(pmax**2>major*M and F("1.001")*(1-F(".35")/end)/2<C,
            ("integral",j))
    rads=[F(".26")+b+(k/2+a)*root(major/5),
          F(".022")+b+(k/2+a)*root(major*2),
          F(".003")+b+(k/2+a-k*F("1.12")/end)*pmax]
    require(max(rads)<D,("global minor",j))
    # Direct forward weighted sums of increments are valid only because
    # reverse cumulative weights are nonnegative. Checked above.
    actual=[sum(max(0,D-x)*h for x,h in zip(coefs,masses))
            for coefs in charges]
    require(actual==[i,o],("cumulants",j))
    direct=F(".3506")-F(".005")-F(".0051")-D*C
    score=direct+(F(".315")*i+F(".125")*o)/end
    better=direct+(F(".3177")*i+F(".1277")*o)/end
    require(score>F(".0166") and better>weight,("lower score",j))
    if j==0:
        require((end+hi-F("1.09"))/33 < crude,"first count")
    else:
        cap=34 if j==1 else 38
        require((j!=1 or end+hi < cap*lo) and hi-F("1.09")/cap<crude,
                ("log ratio",j))
    require(8*weight*e*e > 4*crude**3, ("eight",j))
    print("range",1+j,"cumulants",i,o,"scores",score,better)
    start=end
require(hi-F("1.09")/38 < F(".665") and 10*F(".0166")*e*e>4*F(".665")**3,
        "ten")
require(9*F(".0166")*E*E<4*F(".665")**3,"negative control nine")
require(7*F(".0186")*E*E<4*F(".646")**3,"negative control seven")
require(2*(2+1)+3==9 and 1024*(1024+20)+3<=2*2**22+1 and
        1024*2**22+1==2**32+1,"finite endpoints")
print("short estimates for ten and eight passed, two negative controls passed")

