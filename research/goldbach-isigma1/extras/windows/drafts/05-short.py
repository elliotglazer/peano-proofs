"""TG-W10. Exact rational endpoint test for threshold.tex.
All logarithm comparisons use positive exponential series.
No evaluation of the waves, L-functions or search hypotheses.
"""
from fractions import Fraction as F
from math import factorial


def ok(label, condition):
    if not condition:
        raise ArithmeticError(label)
    print("pass", label)


def elo(x):
    x = F(x)
    if not 0 <= x < 42:
        raise ValueError(x)
    return sum(x**k/factorial(k) for k in range(41))


def ehi(x):
    x = F(x)
    return elo(x) + x**41/(factorial(41)*(1-x/42))


def numbers(s):
    return list(map(F,s.split()))


pi0,pi1 = numbers("3.14159 3.14160")
e0,e1 = numbers("2.71828 2.71829")
t0,s0 = 2**31,46340
vmin,vmax = numbers("21.48 26")
lo,hi = numbers(".693 .6932")
A,V,U,Z = numbers("4.61 .01 .000465 .429")
k,pc,add = numbers(".62 .0013 .0093")
main0,small= numbers(".078 .0001")
xmax = F("2.7")
h = F(1,3)
ls = 2*sum(h**j/j for j in [1,3,5,7])
ok("log and scales", lo<ls and ls+2*h**9/(9*(1-h*h))<hi and
   30*lo>20 and vmin<31*lo and 37*hi<vmax and s0**2<t0 and
   (31*hi)**4 < A*s0 and (31*hi)**2 < V*s0 and
   31*hi < U*s0 and 2*(31*hi)**3 < Z*s0)
ok("small-log costs", F(3,2)*(F(1,2)+F(1,20))*(1+F(1,20))<F(".867") and
   2*F(".867")+F("3.5")/20+F(23,400)<F("2.2") and 2+F(35,20)<4)
ok("norm", k*32==F("19.84") and k*32*U<add and
   4*xmax/s0+F("2.2")*U<pc and k/2+pc==F(".3113") and xmax<e0)
ok("mass at two scales", F("19.84")/2**15+7*vmax**2/2**30<F(".001")
    and F(4,2**15)*vmax+F("2.2")*vmax**2<7*vmax**2)
ok("arc parameters", 1+1/(16*vmin)<F("1.005") and
   F("1.005")**2+1/vmin**2<F("1.02") and
   F("1.02")*vmax**2<690 and 4*F("1.005")*vmax*690**2<t0 and
   4*F("1.005")*F("1.02")<F("4.2") and
   1+2*F("1.005")*vmax<54 and 54*690*16384<t0 and
   2*16384**2<t0 and F("6.4")*16384<xmax*s0)
ok("totient and principal terms", 30030>16384 and 480*5>2310 and
    3**5<F(".26")**5*vmin**4 and 1/(4*pi0)<F(".08") and
    78**10<F(".022")**10*9268**9 and
    78**10<F(".003")**10*92680**9 and
    5/vmin<F(".233"))
ok("gamma for q=1,2", F(".665")*e1**2 < 2*pi0*F(".88"))
ok("major X", F("1.02")+20*pi1*F("1.005")/vmin<4 and
   4*V<xmax and 4*vmax**2/t0<F(".5") and 2*vmax/t0<small and
   elo("7.53")>4*vmin**2 and ehi("5")<4*vmin**2 and
   k*(F("7.53")-F("2.12"))/vmin+pc<F(".158") and
   F(".158")*Z+add+small<main0 and
   (main0-small-add)**2>F(".3113")**2*V**2*200)
ok("extra error", F("2.5")*main0**3*F("4.2")<F(".005") and
   F("4.5")*main0<F(".87"))

global_rows = [
    numbers("21.7 4.61 1 .493 3.53 8.6400 7.5972"),
    numbers("22.5 4.31 .975 .493 3.42 8.3720 7.3292"),
    numbers("26 3.34 .87 .494 3.01 7.2464 6.2316"),
]
for i,(end,maxA,D,C,P,_,__) in enumerate(global_rows):
    if i:
        start=global_rows[i-1][0]
        ok("further A "+str(i+1), start**4 < maxA*elo(start/2))
    ok("integrated upper "+str(i+1), F("1.001")*(1-F(".35")/end)<2*C)
    for j,(cut,pr) in enumerate(zip(numbers(".2 2"),numbers(".26 .022"))):
        ok("minor %d,%d"%(i+1,j+1),
           D>pr+add and (D-pr-add)**2 > F(".3113")**2*maxA*cut)
    ok("minor %d,3"%(i+1), P**2>maxA*xmax and
       (F(".3113")-k*F("1.12")/end)*P+add+F(".003")<D)

def atan_lo(x):
    return x-x**3/3


def atan_hi(x):
    return atan_lo(x)+x**5/5


ok("r ranges", 1+(pi0/2)**2>F("1.86")**2 and
   1+(pi1/2)**2<4 and 1+4*pi1**2<F("6.4")**2)
ok("one-center error", F("6.4")<elo(2) and
   (F(".011")-add)**2>(k/vmin+pc)**2*V**2*F("6.4") and
   F("6.4")*(F(".011")/vmin+F(16384*27,t0))<F(".005"))
ok("integral shapes",
   F(".25")+atan_lo((pi0-2)/(pi0+2))/pi1>F(".319") and
   F(".25")+atan_hi((pi1-2)/(pi1+2))/pi0<F(".32") and
   F(".5")-1/(2*pi0**2)>F(".449") and
   F(".995")**2*F(".319")>F(".315") and
   F(".995")**2*(F(".449")-F(".32"))>F(".125"))
ok("harmonic correction",  F(".5")+lo/2+F("1.09")/6>F("1.02")
   and ehi("1.09")<3 and 2+F(9,6)+F(18+36,12)==8)
ok("small q in first row", elo("2.6")>F("12.8") and
   (F(".015")-add)**2>(k*F("1.6")/vmin+pc)**2*V**2*F("12.8"))


rows=list(map(numbers,[
# q H* log_i log_o E_i E_o B_i B_o d_i d_o
"32    4.23  4.2  5.4 .015 .024    0    0 .07 .11",
"64    5.05  4.9  6.1 .019 .033    0  .08 .09 .15",
"128   5.80  5.6  6.8 .026 .049    0  .08 .12 .23",
"256   6.53  6.3  7.5 .037 .073  .08  .08 .17 .33",
"450   7.11  6.9  8.0 .052 .102  .08  .08 .24 .36",
"625   7.44  7.2  8.3 .062 .123 .233 .126 .30 .36",
"1024  7.94  7.7  8.8 .083 .167 .208 .112 .36 .36",
"2048  8.64  8.4  9.5 .127 .255 .127 .069 .36 .36",
"4096  9.33  9.1 10.2 .193 .390 .064 .035 .36 .43",
"8192 10.02  9.8 10.9 .295 .593 .032 .018 .36 .62",
"16384 10.72 10.4 11.6 .445 .900 .016 .009 .47 .91",
]))
last=0
prev=[0,0]
for q,H,li,lo0,ei,eo,bi,bo,di,do in rows:
    ok("H "+str(q), ehi(H-F("1.02")+8/q)<q)
    for i,(m,M,l,err,head,c) in enumerate([(1,2,li,ei,bi,di),
                (F("1.86"),F("6.4"),lo0,eo,bo,do)]):
        wave = ((k*(l-F("2.12"))/vmin+pc)*V)**2*(M*q)
        major_ok = (last>690 or F("4.5")*min(main0,err+small)<=c)
        minor_ok = (q<=(32 if i else 128)) and q<(2 if i else 8)*vmin
        if not minor_ok:
            inner = F(".08") if last<690 else 0
            outer = 0 if q<vmin**2 else min(F(".233"),130/(last+1))/m
            minor_ok = max(inner,outer)<=head and head+err<=c
        ok("local band %s %d"%(q,i), last<q and prev[i]<=c and
           elo(l)>M*q and err>add and wave<(err-add)**2 and major_ok and minor_ok)
        prev[i]=c
    last=q

eta = sum(F(1,(p-1)**2) for p in [11,13,17,19,23,29,31,37,41,43])
base = F(3,4)*F(15,16)*F(35,36)
ok("singular and model", vmin**2>461 and 230//43>=5 and 3*5*7<=230 and
   eta<F(".031") and F(3,4)*F(15,16)<F(".705") and
   base-eta*F(".705")-F(1,88)>F(".65") and
   base-F(".031")*F(".705")-F(1,88)>F(".65") and
   F("1.02")/864+64*F("1.02")*(vmax/t0)**2<F(".0012") and
   F("2.60")/e1**2-F(".0012")>F(".3506"))
ok("proper powers", F(48,210)+F(52,2**16)<F(".23") and
   F("1.415")**2>2 and 3*F(".494")*F("1.415")*(1+F(".7")/21)*V*F(".23")<F(".0051"))
for i,(end,maxA,D,C,P,gi,go) in enumerate(global_rows):
    for j,target in enumerate([gi,go]):
        a=[max(0,D-x[8+j]) for x in rows]+[0]
        value=sum((a[n]-a[n+1])*rows[n][1] for n in range(len(rows)))
        ok("cumulative %d,%d"%(i+1,j),value==target)
    val=F(".3506")-F(".005")-F(".0051")-D*C+(F(".315")*gi+F(".125")*go)/end
    ok("normalized remainder "+str(i+1), val>F(".0166"))
    print("lower bound",val)
ok("count", hi-F("1.09")/38<F(".665") and
   10*e0**2*F(".0166")>4*F(".665")**3)
ok("finite coverage", 2*(2+1)+3==9 and 1024*(1024+20)+3<2*2**22+1 and
   1024*2**22+1==2**32+1)
# Three intentionally false targets to test sensitivity.
ok("control: coarsest global D", global_rows[0][4]*(F(".3113")-k*F("1.12")/F("21.7"))
   +add+F(".003")>F(".998"))
ok("control: too high harmonic credit", elo(F("4.24")-F("1.02")+F(8,32))>32)
ok("control: nine by rounded final step", 9*e1**2*F(".0166")<4*F(".665")**3)

