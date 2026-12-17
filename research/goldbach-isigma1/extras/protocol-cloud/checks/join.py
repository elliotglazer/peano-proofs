"""TG-PC09. Re-evaluate printed v1.28 rows with rational bounds.
Usage: python3 -I -B checks/join.py /path/to/goldbach-isigma1.tex
"""
from argparse import ArgumentParser
from fractions import Fraction as R
from hashlib import sha256
from functools import lru_cache
from pathlib import Path
from math import isqrt, prod


def need(x, label):
    if not x:
        raise ArithmeticError(label)


def parse(text):
    return tuple(R(k) for k in text.split())


def root(x, high=True):
    x = R(x)
    n = 10**12
    m = isqrt(x.numerator*n*n//x.denominator)
    need(m*m <= x*n*n < (m+1)**2, "square root")
    return R(m+int(high), n)


def exp_lo(x):
    x = R(x)
    need(x>0,"exponential")
    ans = R(1)
    for i in range(40,0,-1):
        ans = 1 + ans*x/i
    return ans


@lru_cache(None)
def log(x, high=True):
    x = R(x)
    need(x>=1,("logarithm",x))
    k = 0
    while x>2:
        k += 1
        x /= 2
    h = (x-1)/(x+1)
    val = 2*sum(h**j/j for j in range(1,24,2))
    if high:
        val += 2*h**25/(25*(1-h*h))
    return val + (k*log(2,high) if k else 0)


def ninth(x):
    # Strict upper bound on x^(-.9), x>1, by exact tenth powers.
    x = R(x)
    n = 10**12
    a,b = 0,n
    while b-a>1:
        m = (a+b)//2
        if m**10*x**9>n**10:
            b=m
        else:
            a=m
    need(a**10*x**9<=n**10<b**10*x**9,"power")
    return R(b,n)


def rows(lines, start, size, drop):
    answer = []
    for u in lines[start-1:start-1+size]:
        cells = u.split(r"\\",1)[0].split("&")[drop:]
        answer.append(tuple(R(t.strip() if t.strip()!=r"\text{---}" else "0") for t in cells))
    return answer


def millionths(x,high=True):
    return int((10**6*x).__ceil__() if high else (10**6*x).__floor__())


def ceiling(h):
    return tuple(millionths(x) for x in h)


def floor(h):
    return tuple(millionths(x,False) for x in h)


parser = ArgumentParser(description=__doc__)
parser.add_argument("release",type=Path)
path = parser.parse_args().release
here = Path(__file__).resolve().parents[1]
doc = path.read_bytes()
key = sha256(doc).hexdigest()
need(key=="e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524","release digest")
print("release",key)
for file in ("primary.tex","lower.tex"):
    body = (here/file).read_bytes()
    need(doc.count(body)==1,("literal section",file))
    print(file,sha256(body).hexdigest())
lines = doc.decode("ascii").splitlines()
hit = ("\n".join(lines[211:224])+"\n").encode("ascii")
need(hit==(here.parent/"odd-finite/compact/certificate.hex").read_bytes(),"displayed word")
print("printed certificate",sha256(hit).hexdigest())
major = rows(lines,1646,5,1)
limits = rows(lines,2179,5,0)
middle = rows(lines,2761,2,1)
low_start = lines.index(r"\section{The final analytic interval}\label{n26:appendix}")+1
low = rows(lines,low_start+38,2,1)
need(len(major[0])==7 and len(limits[0])==5 and len(middle[0])==6 and len(low[0])==7,"tables")

z,w,c,pi,pihi,e,ehi = parse("1.65 5.19 .595 3.14159 3.14160 2.71828 2.71829")
b = R("3.142")
need(log(w)<R("1.648") and log(z)<R(".51") and log(R("1.5"))<R(".41"),"log caps")
need(z*z<2*b/root(3),"switch")
for s,t in [(z*z,z*z),(2*b/root(3),2*b/root(3,False))]:
    g = max(b*b/s+t,6+4*t-4*root(6*s-b*b,False))
    need(b*b/s+t/4<6 and t<6 and g<w*w/4,"even vector")
    print("upper even squared, millionths",millionths(4*g))
L = R("18.7")
need(2*(L/2+R("2.06"))*(L+1)+R("3.5")*L+23 < R("1.54")*L*L,"nonunit allowance")
need(R("1.54")*R(".00162")+4*w/11585<R(".0043"),"coefficient all")
need(R(".77")*R(".00162")+w/(2*11585)<R(".0015"),"coefficient even")
need((2*log(4)+35)*w/4<35*z,"vertical")
for l,t,v,a,j in [("18.02",8192,".0012",".00221",".00004"),
                  ("17.32",5792,".00172",".003",".00007")]:
    l,v,a,j = map(R,(l,v,a,j))
    f = (R("1.7")*(1+1/l)+R("3.5")+(23+35*z)/l)/t
    need(f<v and 7*a*a*(1+1/l)<j,"small-scale coefficients")
    print("restoration upper per 1e9", (f*10**9).__ceil__())
for r,j in [(18500,".02"),(13500,".022"),(9300,".032")]:
    need(R("2.2")*(9*log(r)+45)/r<R(j),("Euler",r))
for t in (1400,1000,700):
    need(15*c+R(35,t*t)+(7*log(t)+23)/t<10,("masses",t))

# Harmonic lower bound and its primitive.
a,A,b,B = parse("1.26 1.31 1.3 1")
for p in [3,5]:
    a,A = a+(a-A+log(p,False))/(p*(p-1)), A+(A-a+log(p))/(p*(p-1))
    b,B = b+(b+p*B)/(p-1), B+(B+p*b)/(p-1)
need(a>R("1.51") and b==R("8.625"),"harmonic")


def F(j,y,high=True):
    y=R(y)
    return 2*y*log(y/j,high)-R(".49")*y+R("8.7")*j*j/y


def Fprime(j,y):
    return 2*log(R(y,j),False)+R("1.51")-R("8.7")*j*j/(y*y)


def gain(d,j,n):
    y=76 if n==27 else 64
    r = Fprime(j,y)
    if n==25:
        k = max(R(4),R(5*j,2))
        return (d-R(".36"))*r+R(".26")/7*(2*(k-4)+F(j,11,False)-F(j,k))
    cc = R(".02")*(2*j+F(j,14,False)-F(j,2*j))
    if n==26:
        return (d-R(".84"))*r+cc+R(".48")/37*(F(j,64,False)-F(j,27))
    return (d-R(".36")*76/34)*r+cc+R(".36")/34*(F(j,76,False)-F(j,34))


# Read the rows off the actual release, checking each intermediate upward
# comparison. n denotes the exponent of the smallest T in the section.
spec = {
    27: ("11585 .0043 .0015 .0321 .0048 .50 .000004 1.0013 .992",
         "18.9 19.41 20.5 24 0","0 18.9 19.4 20.5 24",
         ".0258 .0266 .0327 .0441 .0412"),
    26: ("8192 .0012 .0006 .0422 .007 .50 .00004 1.0018 .99",
         "18.2 18.72","18.02 18.2",
         "71951/36400000 5029397/2340000000"),
    25: ("5792 .00172 .00086 .0573 .010 .488 .00007 1.0025 .985",
         "17.55 18.03","0 17.55",
         "12001/3900000 770629/225375000")
}
for n, section in [(27,major),(26,middle),(25,low)]:
    scale, full, half, small, polar, subtract, add, positive, negative = parse(spec[n][0])
    Uvalues, Lvalues, scores = [parse(t) for t in spec[n][1:]]
    need(len(Uvalues)==len(section),"range count")
    need((positive-1)**2*2**n>200 and (1-negative)**2*2**n>6600,"mass changes")
    need(scale**2<=2**n,"start")
    print("minimum T exponent",n)
    for idx,row in enumerate(section):
        U,A0,D,C,*g = row
        need(U==Uvalues[idx],"order")
        L = Lvalues[idx]
        need(A0 > (L**4/exp_lo(L/2) if L else (n*log(2))**4/scale),"A0")
        need(C > ((positive*(U+R(".347"))-negative*R("1.469"))/(2*U)
                  if U else positive/2),"C")
        tiny = R(".29")+(c/2+full)*root(A0/5)+small
        y2 = R(".2")
        def mid(x):
            ax = (R("1.5")*U*ninth(scale*x) if U else 36*ninth(160000*x))
            return ax+(c*(R(".5")-(R("1.66")/U if U else 0))+full)*root(A0*x)+polar
        last = (c/2*(R(".5")-(subtract/U if U else 0))+half)*root(w*A0)+add
        vals = [tiny,mid(y2),mid(z),last]
        if n==27:
            dl,*caps = limits[idx]
            need(D==dl,"D")
            J = g.pop()
            K,Q = 24,215
            price,powers = parse(".0021 .006")
            radial = parse(".316 .125")
        elif n==26:
            caps = parse((".812 .435 1.140 1.155",".800 .429 1.119 1.128")[idx])
            J,K,Q = R(".3569"),19,191
            price,powers = parse(".0044 .007")
            radial = parse(".315 .124")
        else:
            caps = parse((".88 .486 1.250 1.273",".88 .476 1.220 1.236")[idx])
            J,K,Q = R(".3557"),14,155
            price,powers = parse(".0041 .0095")
            radial = parse(".314 .125 .034")
        need(len(caps)==4 and all(e<a<=D for e,a in zip(vals,caps)),("minor",n,U,ceiling(vals)))
        need(len(g)==len(radial),"gain count")
        gains = [gain(D,j,n) for j in (1,2,4)[:len(g)]] if U else []
        if U:
            need(all(lb>a for lb,a in zip(gains,g)),("integrals",n,U,floor(gains)))
        else:
            need(not any(g),"last row")
        x = R(".664") if n<27 or idx<2 else R(".663") if U else R(".65")
        tail = R(".0018") if n==27 else R(Q+1,216*K*K)+R(64*(Q+1),4**n)
        need(4*x/ehi**2-tail>J,("model",n,U))
        score = J-price-D*C-powers+(sum(h*a for h,a in zip(radial,g))/U if U else 0)
        need(score>scores[idx] if n==27 else score==scores[idx],("score",n,U,score))
        top = R(".657") if n==27 and idx<2 else R(".6932") if n==27 else R(".7")
        need((6 if n==27 else 100)*e**2*score>4*top**3,("count",n,U))
        print("U",U,"maxima x 1e6",*ceiling(vals),"gains x 1e6",*floor(gains),"score",score)


# The major and local envelopes; test values affected by reuse on the shorter ranges.
def wave(X,coeff,g,pole,epsilon,adjust,l):
    x=R(X)
    return (R(coeff)*root(x)*(c/R(l)*max(0,log(x)-R(g))+R(epsilon))
            +R(pole)/root(x,False)+R(adjust))


def f27(x):
    return wave(x,".0303","2.12",".0375",".0054",".000004","18.7")


def f26(x):
    return wave(x,".0397","2.17",".051",".0012",".00004","18")


def f25(x,pole=".069",g="2.17"):
    return wave(x,".052",g,pole,".00172",".00007","17.32")


for n, f, lo,hi,center, radius, qmax, K, j2 in [
        (27,f27,".022",".0799",400,76,215,24,2),
        (26,f26,".03",".0899",324,64,191,19,2),
        (25,f25,".1",".09992",248,64,155,14,4)]:
    need(qmax**2+(2*pihi*K*35/16)**2<center**2,("major radius",n))
    need(f(3)<R(lo) and max(f(3),f(center))<R(hi),("major error",n))
    need(4*K*qmax*qmax < 2**n and 2*(j2*j2//4+K)*qmax*radius**2 < 2**n,
         ("separation major",n))
    need((4 if n==27 else 1)*radius**4 < 2**n and
         4*(radius*radius//4)*radius**2 < 2**n,("separation annuli",n))
    print("major upper x 1e6",n,*ceiling([f(3),f(center)]))
# s^2 = j^2 q on each portion. Additional checks of separation for the two-part cases.
need(4*76**4<2**27 and 4*64**4==2**26,"two-part separation")
need(R(".3029")*root(3)*24**3/exp_lo(12)+R(".0321")<R(".08"),"last major")
need(4*R("1.003")*R(".381")**2*24**5 < exp_lo(24),"last separation")
need(R(".381") + 4*pihi*R("1.003")*root(root(R(".381")))/root(24,False)<3,"major q")
need(3*24**2 < R("1.62")*exp_lo(12),"last X")

for s in [R("1.73205"),R(14)]:
    need(R("4.5")*(max(R(".022"),f27(2*s*s))+R(".000001"))<R(".08")+s/50,"major I")
for s in [R("1.73205"),R("12.25")]:
    need(R("3.6")*(max(R(".03"),f26(2*s*s))+R(".000001"))<R(".08")+s/50,"major II")
for j,q,start,fee,targets in [
        (1,2,"14.65",58,".355 .320 .778"),
        (2,R("1.6"),"29.3",125,".336 .341 .688")]:
    for s in [R(14),R("14.7")*j]:
        need(max(R(".022"),f27(q*s*s))+R(".16")<R(".36"),"old denominator")
    for s,val in zip([R(start),R(34),R(76)],parse(targets)):
        need(max(R(".022"),f27(q*s*s))+fee/(s*s)<val<=max(R(".36"),R(".36")*s/34),
             ("local I",j,s))
for u in [324,1223]:
    need(f26(u)+R(46,u)<R(".27"),"intermediate q")
for q,fee,points,targets in [(2,46,"13.7 14 27 64",".345 .338 .323 .829"),
                             (R("1.6"),98,"27 64",".357 .732")]:
    for s,val in zip(parse(points),parse(targets)):
        d = (R(".08")+s/50 if s<=14 else R(".36")+R(".48")*max(0,s-27)/37)
        need(max(R(".03"),f26(q*s*s))+fee/(s*s)<val<=d,("local II",q,s))

need(max(f25(x,".027","1") for x in (1,R("25.2")))<R(".0275"),"modulus one")
need(max(f25(x,".027","1") for x in (1,100))<R(".07"),"modulus one through 100")
need(max(f25(3,".043"),f25(7,".043"),f25(7))<R(".027"),"small pole")
for s,cap in [(4,".100"),(11,".337")]:
    need(R("3.6")*(max(R(".0275"),f25(R("1.87")*s*s))+R(".000002"))<R(cap),"local III")
need(max(f25(3),f25(156))+3*R(".205")<R("1.1"),"tangent small")
need(f25(156)+R(132,156)<R(".918") and f25(7660)+R(132,7660)<R("1.085"),"tangent large")
need(26*log(2)<R("18.03") and R("18.03")*R("2.41")<44,"tangent principal")
print("all local endpoint comparisons passed")

# Angular integral, truncations, translations and final costs.
x=(pi-2)/(pi+2)
y=(pihi-2)/(pihi+2)
need(R(1,4)+(x-x**3/3)/pihi>R(".319") and
     R(1,4)+(y-y**3/3+y**5/5)/pi<R(".32"),"inner integral")
need(R(1,2)-1/(2*pi**2)>R(".449") and
     (1/(2*pihi)-1/(24*pi**3)-1/(8*pi))/pihi>R(".0374"),"outer integrals")
for n,den,rho,err,l,bases in [
        (27,5800,25,".019","18.7",[".316",".125"]),
        (26,4100,20,".025","18",[".315",".124"]),
        (25,4096,20,".0275","17.32",[".314",".125",".034"])]:
    radii = parse("2 6.4") if n>25 else parse("1.87 6.4 25.2")
    for j,r,area,cap in zip((1,2,4),radii,parse(".319 .129 .0374"),bases):
        need(r*r>1+(2*pihi*j*j/4)**2,"radius")
        left=1-r*(R(err)/R(l)+R(den*rho,2**n*(j*j if n==25 else 1)))
        need(left>0 and left**2*area>R(cap),("window",n,j))
for n,K,Q,l,cost,e0,allow in [(27,24,215,"18.7","2.5",".08",".0021"),
        (26,19,191,"18","4.75",".09",".0044"),(25,14,155,"17.32","4.75",".10",".0041")]:
    need(R(cost)*R(e0)**3*2*K*(Q+1)<R(allow)*R(l)**3,("cubic",n))
need(R("2.5")*R(".08")**3*R(".77") < R(".0021"),"cubic large")
p = [11,13,17,19,23,29,31,37,41,43]
need(prod(p[:7])>2*ehi**19/R(".59") and prod(p[:9])>2*ehi**24,"factor count")
for k,h in [(6,".664"),(8,".663"),(10,".65")]:
    need(R(".68359375")-R(".705")*sum(R(1,(q-1)**2) for q in p[:k])
         -(R(1,88) if k==10 else 0)>R(h),("singular",k))
for n,lim in [(28,".4"),(27,".43"),(26,".46")]:
    u = {28:25,27:22,26:20}[n]
    need(u**6<2**n and (R(1,2*u)+1/root(2**n,False))*n*log(2)<R(lim),"higher powers")
for row in (".478 1.8 .00162 .006",".472 1.55 .00221 .007",".471 1.58 .003 .0095"):
    m,p,v,goal=parse(row)
    need(3*m*p*v*root(2)<goal,"prime powers")
need(3*R(".501")*R("1.8")*root(2)*24/exp_lo(12)<R(".006"),"last powers")
need(6*e**2*R(".0258")>4*R(".657")**3 and 6*e**2*R(".031")>4*R(".6932")**3,"six")
need(100*e**2*R(".0019")>4*R(".7")**3,"hundred")
print("all requested release comparisons passed")

