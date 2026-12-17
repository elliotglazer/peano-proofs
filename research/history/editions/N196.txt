"""Scalar and configuration diagnostics for short-arc obstructions.

Uses the Python 3.11+ standard library, without inputs or files.
The finite calculations do not verify the analytic or geometric theorems.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

checks = Counter()


def check(group, name, condition):
    if not condition:
        raise ValueError(group + " -- " + name)
    checks[group] += 1


def dy(k):
    return F(2) ** k


def root_test(group, name, p, multiplier, offset):
    # At every x >= sqrt(p), x^2 > multiplier*x + offset.
    check(group, name + " positive", p > offset >= 0 and multiplier >= 0)
    check(group, name + " squared", (p-offset)**2 > multiplier**2*p)


def arcs():
    a = "arcs"
    g = lambda name, ok:check(a, name, ok)
    pi_hi, pi_lo = F(22, 7), F(31, 10)
    g("arc multiplier amplitude", pi_hi + 4 < 8)
    g("Lipschitz quarter", F(1,4)-F(1,4)**3/6 > F(1,5))
    g("multiplier defect, short", 27*pi_hi**2 < 270)
    g("multiplier defect, long", (1-4/pi_lo**2)/9 > pi_hi**2/270)
    g("large frequency defect", pi_lo**2/270 >= F(1,30))
    g("small frequency charge", F(2,3)*270*400 == 72000 and 72000//16 == 4500)
    g("frequency interpolation", 8*F(2,3) <= 9)
    g("large frequency charge", 3*64*30 == 5760 < dy(13))
    g("orthogonal splitting", 2*dy(13) == 128**2)
    g("half-period pairing", F(1,4)*F(11,8)<F(1,2))
    g("endpoint lower constant", F(15,16)*3/(16*pi_hi)**2 > F(1,32)**2)
    g("coarsening", 128 * dy(-9) == F(1,4))
    g("affine full tent mean", F(2,128) - 16*dy(-16)>F(1,80))
    g("affine signed tent mean", 32*dy(-16)+2*128*F(3,2)*dy(16-38)+4*dy(-54)<F(1,800))
    g("affine interval mismatch", dy(-10)+F(3,2)*dy(-12)<F(1,128))
    g("phase residue", 12*dy(-12)+dy(-16)<F(1,128))
    g("box residue classes", 2*5*F(1,1280) <= F(1,128))
    g("binary output", F(31,32)-2*(F(1,3)+F(1,16)+F(4,128))>F(1,10))
    g("constant Y", F(1,4)+F(1,64)+F(2,128)+2*dy(-28)/1280+F(1,32)<F(1,3))
    g("five labels cells", 512*(7*386391+202)<dy(31))
    g("coarse transfer loss", F(31,64)-2*F(1,128)-F(1,128)>F(1,3))
    g("sharp transfer loss", F(31,32)-2*F(1,128)-F(1,128)>F(7,8))


def first_bound():
    a = "arbitrary-width"
    g = lambda name, ok:check(a, name, ok)
    m, ratio, eps, b = dy(11),dy(-38),dy(-24),dy(-28)
    g("grid ratio", dy(-19+30)==m)
    g("source range", 3+F(71,100)+1/m<4)
    g("target range", 3+2/m<4)
    g("normal range", F(3,2)+F(9,2)*ratio<2)
    g("cell counts", (8+2/m)**2<128 and (4+2)*(8+2/m)<64)
    g("linear support", F(3,2)+128*ratio<2)
    g("linearization", 4*F(3,2)*128*ratio<=b)
    g("kept tent", eps-9*b>=eps/4)
    g("group count", (8+2*b/m)*(4+3*b)<64)
    g("worst slope", dy(-90)*(dy(19)+16)<=dy(-70))
    g("allowance", dy(-61)*dy(19)==dy(-42))
    g("product cutoff", 8*dy(-70)/eps*(dy(-42)+dy(-42))==dy(-84))
    g("carrier failure", dy(13)*(eps+b)+(dy(6)/b**2)*4*dy(-76)<dy(-10))
    g("pendant endpoint", 21*dy(-10)+24*ratio<F(1,32))
    g("independent points", 1-4*F(1,32)==F(7,8))
    g("local contradiction", F(1,2)*(F(1,2)-dy(-49)-F(1,4))>dy(-10))
    g("heavy estimate", (1-F(1,4))*(1-72*dy(-8)-F(1,2))*F(4,27)>dy(-8))
    g("cut to defect", 4+F(27,4)<256)


def strips():
    a = "strips"
    g = lambda name, ok:check(a, name, ok)
    k,delta=F(56,125),F(1,50)
    pi=F(22,7)
    sw, lt, h, r = dy(32), dy(-468), dy(-32), dy(-40)
    g("scales", sw*lt<=dy(-436))
    g("shift multiplier", 4*pi<=16)
    g("angular dyadic sum", 1+F(4,9)<=4)
    g("error budget", 64*sw + 2*64*k + 16*pi*dy(21)<dy(41))
    g("exception exponent", 41+44+44==129)
    g("thin strip supports", k+F(3,2)*dy(-10)<F(".45"))
    g("sine upper bound", 2*F(".708")**2>1)
    g("tent expectation", F(".45")+F(".258")**3/(3*F(".708")**2)<F(".462"))
    g("tent quadratic", 1-F(".462")>F(".49") and (F(".49")+2*F(".462"))**2<2)
    g("support length", F(3,2)+5*r<2)
    g("tent area loss", 4*F(3,2)*5*r<F(".001"))
    g("active narrow arcs", 1+6*lt+2*h<=F("1.001") and 2+8*lt+2*h<3)
    v=F(".093")
    g("narrow link", F(".489")*k*v**2>F("1.001")*delta*v+3*dy(-40)/k)
    g("normalized link", v/(1-dy(-22))<F(3,32))
    sigma, p=F(3,32),F(1,6)
    g("atom contradiction", (1-p)*(1-64*sigma**2-2*p)*F(4,27)>sigma**2)
    g("atom floor", p*(1-dy(-22))-dy(-21)>=F(".16"))
    jump=dy(-29)
    g("large rectangle", (1+3/sw)*(1+3*lt)<1+jump)
    g("arc expansion", 2*lt+2*h<=jump)
    g("strip boundary", 40*r*(1+3/sw)*(1+3*lt)<dy(-34))
    g("square-root error", 2*jump+jump*jump<dy(-26))
    g("wide cut", delta*(jump+(1+jump)*dy(-13))+3*dy(-40)/sw+dy(-34)<dy(-18))


def selection():
    a = "circle"
    g = lambda name, ok:check(a, name, ok)
    delta,pi=F(1,50),F(22,7)
    n,z=F(1,320),F(1,500)
    root_test(a,"circle tail", F(".16")*n,delta,dy(-18)+dy(-22))
    root_test(a,"centred selection", z,delta,dy(-18)+dy(-22)+n/3)
    g("hit probability", F(1,3)*(1-F(1,3))**2==F(4,27))
    g("edge failure", (F(4,27)*(F(".01")-n)-dy(-18))**2>delta**2*z)
    g("small rotation error", 8*dy(-64)<dy(-35))
    g("rotation box volume", (1+dy(-12))*(1+16*dy(-12))**2<F("1.01"))
    g("exception factor", 4*pi*F("1.01")<16)
    g("bad point cutoff", 21*(F(".0101")+dy(-35))+F(1,32)<F(1,4))
    g("bad point exponent", 32*21*16*dy(129)<dy(144))
    g("overlap", 1-F(3,2)*(F(1,8)+dy(-56))>F(".8"))
    g("large atom cut", delta*(1+2*dy(-492))**2+dy(-84+40)*dy(-512)<F(".3"))
    g("last rod", 4*dy(10)+1<=dy(13) and 1<F(16,4))
    g("area exclusion", 12*dy(13+144-256)<F(1,4))


# Coordinates in Q(sqrt(3),sqrt(11)), with basis indexed by bit masks.
def val(x):
    if isinstance(x,tuple): return x
    return (F(x),F(0),F(0),F(0))


def add(a,b):
    return tuple(x+y for x,y in zip(val(a),val(b)))


def mul(a,b):
    c=[F(0)]*4
    for i,x in enumerate(val(a)):
        for j,y in enumerate(val(b)):
            c[i^j]+=x*y*(1,3,11,33)[i&j]
    return tuple(c)


def sub(a,b):
    return add(a,mul(-1,b))


def dist2(p,q):
    x,y=(sub(v,w) for v,w in zip(p,q))
    return add(mul(x,x),mul(y,y))


def rotate(p,o):
    c,t=F(5,6),(0,0,F(1,6),0)
    x,y=(sub(v,w) for v,w in zip(p,o))
    return (add(o[0],sub(mul(c,x),mul(t,y))),
            add(o[1],add(mul(t,x),mul(c,y))))


def rod():
    g = lambda name, ok:check("rod", name, ok)
    u=(0,F(1,2),0,0)
    v={"P":(0,0),"M":(0,0),"A":(1,0),"B":(-1,0),
       "C":(F(1,2),u),"D":(F(-1,2),u)}
    edges=[("P",t) for t in "ACDB"]+list(zip("ACD","CDB"))+[("M",t) for t in "AB"]
    for o,tip,third in [("A","D","C"),("B","C","D")]:
        a,b,c=(o+t for t in (tip,"P",third))
        for i,t in zip((a,b,c),(tip,"P",third)):
            v[i]=rotate(v[t],v[o])
        edges.extend([(o,b),(o,c),(b,c),(b,a),(c,a),(a,tip)])
        g("fixed tip separation",dist2(v[o],v[tip])==val(3))
        g("turned tip separation",dist2(v[o],v[a])==val(3))
    g("shape", len(v)==12 and len({frozenset(e) for e in edges})==len(edges)==21)
    for x,y in edges:
        g(x+y,dist2(v[x],v[y])==val(1))
    turns=list(product((-1,1),repeat=3))
    kept=[t for t in turns if t[0]+t[1] and t[1]+t[2]]
    g("unfold",len(kept)==2 and all(abs(sum(t))==3 for t in kept))
    check("negative","deleting an arm", any(t[0]+t[1] and abs(sum(t))==1 for t in turns))


def covariance():
    # Two equally likely normal slices, with the final column outside C0.
    p=[[F(4,10),F(5,10),F(1,10)],[F(4,10),F(2,10),F(4,10)]]
    q=[[F(6,10),F(1,10),F(1,10),F(2,10)],[F(1,10),F(6,10),F(3,10),F(0,10)]]
    av=lambda r: [(x+y)/2 for x,y in zip(*r)]
    P,Q=av(p),av(q)
    neighbors=[{0,1,2},{0,1},{1,2}]
    bad=sum(p[i][j]*q[i][k]/2 for i in range(2) for j in range(3)
            for k in range(3) if k not in neighbors[j])
    z=eg=noise=F(0)
    for bits in product((0,1),repeat=3):
        C={i for i,v in enumerate(bits) if v}
        A={j for j in (1,2) if not neighbors[j] & C}
        wt=F(1,3)**len(C)*F(2,3)**(3-len(C))
        prob=lambda r,I:sum((r[i] for i in I),F(0))
        z+=wt*prob(P,A)*prob(Q,C)
        for i in range(2):
            eg+=wt*prob(p[i],A)*prob(q[i],C)/2
            noise+=wt*abs(sum((bits[k]-F(1,3))*(Q[k]-q[i][k]) for k in range(3)))/2
    check("circle","two-neighbor probability", eg==F(4,27)*bad)
    check("circle","empirical covariance",z<=eg+Q[-1]/3+noise)
    check("circle","empirical noise", noise*noise<=sum((u-v)**2/2 for row in q for u,v in zip(row,Q)))
    check("negative","product substitution", z!=eg)


def negative():
    g = lambda name, ok:check("negative", name, ok)
    k=F(56,125)
    v=F(3,32)
    g("omitting active restriction",F(".489")*k*v < 2*F(1,50))
    g("larger tolerance", F(".489")*k*v < F(1,32))
    g("heavy bound without 1/8", F(5,6)*(1-72*v*v-F(1,3))*F(4,27)<v*v)
    g("undiscounted angular enlargement",21*2*F(1,100)>F(1,4))
    g("larger curvature budget",40*dy(-20)>dy(-18))


# The wider schedule is used in the proof. The earlier narrow schedule
# is included in the regression tests above and in both dimensions below.

D = dy
PI = F(22,7)


def verify(d, wide):
    count = 0

    def test(name, value):
        nonlocal count
        if not value:
            raise ValueError((d,wide,name))
        count += 1

    def cross(name, X, M, C):
        # Conclusion x² < X from x² ≤ M x + C.
        test(name, X>C>=0 and M>=0 and (X-C)**2>M**2*X)

    s, a, ell, h = (13,10,7,8) if wide else (20,12,12,32)
    # s0 = 2^-s sqrt(tau), D1/s0 = 2^-a, L/D1 = 2^-ell, H/L ≤ 2^-h.
    l = s + a + ell
    y = D(-512)
    r = D(l)*y # tau/L at the largest allowed mesh
    t = D(-2*s)
    W = D(32)
    m = F("1.008") if wide else F("1.001")
    delta = F(1,50)
    adjusted = delta*(F("1.016") if wide else 1)
    payment = D(-17) if wide else D(-18)
    step = D(-21) if wide else D(-35)
    tariff = F(".0094") if wide else F(".01")
    volume = F("1.04") if wide else F("1.01")
    tail, Z = F(1,320), F(1,500)
    test("scale ratios", W*r <= D(-436) and l<=44)
    test("mean variation", 128*W+2*64+16*PI*D(21) < D(41))
    test("endpoint bound", 41+44+l<=129)
    test("support", 2*F(3,2)+1<5 and 2*F(10,7)<3)
    test("projection integration", 4*F(3,2)*5*t<step<F(".001"))
    test("active narrow", 1+6*r+2*D(-h)<=m)
    test("all narrow", 2+8*r+2*D(-h)<=3)
    test("active wide", (1+2*r+2*D(-h))**d<=adjusted/delta*(1+D(-29)))
    test("all wide", (2+2*D(-h))**d<=3**d)
    test("cell increase", ((1+3/W)*(1+3*r))**d<=1+D(-29))
    if d==1:
        b=F(56,125)
        z=F(".093")
        test("narrow",F(".489")*b*z**2>m*delta*z+3*D(-40)/b)
    else:
        z=F(".082") if wide else F(".081")
        test("count",4*(1+3*r)<5 and 25*4==100)
        test("angular integration product", 81*16==1296)
        test("narrow",z**2>(4*delta*m**2+600*step)*z+1296*D(-40))
    test("normalized threshold", z/(1-D(-22))<F(3,32))
    j=D(-29)
    test("angular boundary", 2**d*20*d*t*(1+j)<(D(-18) if wide else D(-32)))
    test("wide", adjusted*(j+(1+j)*D(-13))+3**d*D(-40)/W**d+
         (D(-18) if wide else D(-32))<payment)
    cross("circle", F(".16")*tail,adjusted,payment+D(-22))
    cross("centred selection",Z,adjusted,payment+D(-22)+tail/3)
    test("pair failure", (F(4,27)*(tariff-tail)-payment)**2>adjusted**2*Z)
    test("rotation",4**d*2*d*D(-2*a)*t<D(-35))
    test("box volume", (1+D(-ell))*(1+16*D(-a))**2<volume)
    phase=16 if d==1 else 128
    test("direction integration",2*(2*PI*volume)**d<phase)
    test("bad mass",21*(volume**d*tariff+D(-35))+F(1,32)<F(1,4))
    exponent=144 if d==1 else 146
    test("bad fraction",32*21*phase*D(129)<D(exponent))
    test("centres overlap",1-F(3,2)*(F(1,8)+D(s-l-h))>F(".8"))
    test("final cut", F(".8")**d-F(1,2)>delta*(1+2*D(s)*y)**(2*d)+D(-40)*(D(2*s-l)*y)**d)
    test("chain", 4*D((s+1)//2)+1<=D(13) and 12*D(13+exponent-256)<F(1,4**d))
    print("d", d, "H exponent", l+h, "additive exponent", 40+d*l, "checks", count)
    return count


if __name__=="__main__":
    arcs()
    first_bound()
    strips()
    selection()
    rod()
    covariance()
    negative()
    for name,count in checks.items():
        print(name,count)
    print("checks",sum(checks.values()))
    print("scale checks",sum(verify(d,wide) for wide in (False,True) for d in (1,2)))
