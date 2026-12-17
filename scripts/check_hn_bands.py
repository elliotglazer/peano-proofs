"""Exact scalar checks for the article on angular bands and the planar five-colouring obstruction.

No inputs. Standard-library Python 3.11 or later. The proof of the
operator estimates and the lower bound for all labellings are on paper.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt


counts = {}
rejected = []


def check(group, *claims):
    for index, claim in enumerate(claims, 1):
        if not claim:
            raise ArithmeticError(group, index)
    counts[group] = counts.get(group, 0) + len(claims)


def negative(name, false_claim):
    try:
        check("negative control " + name, false_claim)
    except ArithmeticError:
        rejected.append(name)
        return
    raise ArithmeticError("accepted negative control", name)


def q(k):
    return F(1, 1 << k)


def ceil_log(n):
    if not isinstance(n, int) or n <= 0:
        raise ArithmeticError("ceil_log domain")
    return (n-1).bit_length()


def atan_inverse(n, terms):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


def cos_lower(x):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(4))


def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(21))


def exp_upper(x):
    if not (0 <= x <= 2):
        raise ArithmeticError("Taylor bound domain")
    return exp_lower(x)+x**21/(factorial(21)*(1-x/22))


# Machin 4 atan(1/5)-atan(1/239)=pi/4. For ln 2 use 2 atanh(1/3).
lo, hi = F("3.14"), F(22, 7)
lnlo, lnhi = F(".693"), F(".694")
check("elementary", lo < 16*atan_inverse(5, 6)-4*atan_inverse(239, 5),
      16*atan_inverse(5, 5)-4*atan_inverse(239, 6) < hi,
      lnlo < 2*(F(1, 3)+F(1, 81)+F(1, 5*3**5)),
      2*(F(1, 3)+F(1, 81)+F(1, 5*3**5)/(1-F(1, 9))) < lnhi,
      F("1.73")**2 < 3 < F("1.733")**2)

# Harmonics at 3 and 9. The norm radius in d is 1/8.
d = q(12)
v = F(17, 64)
c = 2**10*d*d
check("harmonics", 4*(1-v)*(3-v)*F(".4")**2 > 1,
      F(1, 7)+F(".4")*v < q(2), F(1, 7)+F(".4")/4 < q(2),
      F("1.25")*exp_upper(q(1)) < 3,
      F("1.73")*d-3*(8*d)**2-3*(8*d)**5 > d,
      2*(8*d)**3 == c*d,
      (1+2*c)*(1+F("1.25")*8*d)-1 < F(".01"),
      2*8**9 + 6*2**10*8**7 < 2**34,
      2**34*d**8 == q(62))
negative("drop third harmonic", 2*(8*d)**3 <= q(62)*d)

# Actual partial moves, rejected inputs, weighted sign transport.
r_over_d = q(140)
q_over_d = q(35)
one = 1+4*d*(1+2*r_over_d)
low = 1-4*d*(1+2*r_over_d)
check("unit moves", d*(1+2*r_over_d) < q(10),
      one**10 < F("1.01"), low**10 > F(".99"),
      20*10*one**10 < 2**13,
      10*one**10*(20+2**13) < 2**24,
      2*128*(1+F(1, 1)/F(".99")) < 2**10,
      1+F(1, 1)/F(".99") < F("2.1"),
      (2**14+2**13+50)*r_over_d < q(118))
internal = F("2.1")/2+F(5, 2)*F(".01")*F("2.1")
check("short words", all(min((j-2)%6,(2-j)%6)+min(j%6,(-j)%6)+2<=6
                         for j in range(-2,4)))
check("sign comparisons", internal < F("1.11"),
      q(118)/2+F(5,2)*q(118)+hi*q(62)<q(59),
      2*q(59)+q(118)<q(57),
      2*F("1.11")/F(".99")<F("2.5"),
      (q(57)+2*F("1.01")*25*r_over_d)/F(".99")+2**10*r_over_d<q(56),
      F("2.1")*6*F("2.5")/F(".99")<32,
      F("2.1")*6*q(56)/F(".99")+4*hi*2**24*r_over_d<q(50),
      16+20+16*((1+2*d)**2+2*d)<56,
      F(2)/F("1.73")+56*d<F("1.2"),
      1-56*d>F(".986"))
negative("long compositions",F("2.1")*10*F("2.5")/F(".99")<32)
# The initial interval and inverse expansions.
lmin, lmax = 2*lo/26, 2*hi/26
reach = F("1.07")
check("interval coverage",
      hi/(3*F(".986"))+d < reach,
      exp_upper(reach*F("1.2")/(1-F("1.2")*d))*F(".27") < 1,
      exp_upper(reach*F("1.2")) < F("3.7"),
      F(".27")*lmin-2*F("1.2")*d > F(".26")*lmin,
      F("1.2")/(1-F("1.2")*d) < F("1.21"),
      4*2*hi*F("1.21")*reach < 512,
      reach*(4*(32*q_over_d+q(50))+2**24*r_over_d) < q(26),
      (F(".26")-F("4.7")/20)*lmin > q(25))
check("inverse expansions",
      2*cos_lower(hi/6+lmax/2)/F("1.733")-56*d > F(".9"),
      lnhi*(1+F(".9")*d)/F(".9")+d < F(".8"),
      (lnlo-F("1.2")*d)/F("1.2") > F(".57"),
      exp_lower(F(".57")*F(".9")/(1+F(".9")*d))*F(".61") > 1,
      F("1.21")*F(".8") < 1,
      exp_upper((1+F("1.2")*d)*lmax/(1-F(".61"))) < 2,
      2*26 == 52,
      F(".8")*(32*q_over_d+q(50)+2**20*r_over_d)<q(30),
      F(".61")**10<q(7),30000*7//10==21000>20500+30)
check("row comparison",
      F(".99")/(14*hi)-2*q(60)>F(".021"),
      2*lo*(F(".021")/40-q(28))-30000*104*q(30)>q(12),
      5*q(140)+10*2*hi*(q(60)+q(140))+q(35)<q(12))
negative("double tolerance",F(".8")*(32*q(34)+q(50))<q(30))

# The corrected-angle map on each strip.
bell = [1]
for n in range(6):
    bell.append(sum(comb(n, k)*bell[k] for k in range(n+1)))
a_min = q(11)
step = q(600)
check("implicit derivatives", bell == [1, 1, 2, 5, 15, 52, 203],
      8*(2+2*max(bell))/a_min < 2**26,
      26*(2*6-1) == 286, 2**286*step < q(300),
      step*(64/a_min**3+q(300)) < q(540),
      step*(2**80+q(300)) < q(500),
      8*2**80*q(500)+q(300) < q(200),
      8*2**70*q(200) < q(120),
      16*q(120) < q(40))
check("cofactor", hi**2+F(10,19) < F("10.5"),
      F("10.5")/F(".99")**2 < 11,
      2*q(540)*16/(a_min*a_min)*2/q(330) < 1,
      17+1+3+10 < 50,
      11*(50+2*50+4*50) < 2**12,
      2*(4*11+2*hi*4*11+2**12)<2**14,
      exp_lower(F("1.15"))>hi)

# Angular scale estimates. The last column is an upper bound for log2 of the count.
settings = [
    (10,F(".18"),86,45,12,4,F(".099"),F(".0105"),601),
    (5,q(13),126,75,12,2,F(".38"),F(".002"),281),
    (5,q(118),297,270,8,2,F(".499"),F(".13"),615)]
for ia,mass,ieta,ialpha,ib,levels,floor,coeff,icount in settings:
    a,eta,alpha=map(q,(ia,ieta,ialpha))
    L=2*hi*(F("1.15")+lnhi*ialpha)
    Q=q(500)+4*hi**3*alpha+2**14*a**(-2)*L**2*eta
    check("smoothing", ia<=11,ialpha<=330,4**4*Q<coeff**4*lo**2*mass**2,
          F("1.01")*2*(ia+1)*lnhi/lo<6,
          2**286*q(600)<F(".01"))
    root=F(isqrt((floor*10**12).__floor__())+1,10**6)
    sig=coeff*root+q(500)
    err=2*a+q(530)+6*q(ib)+2*eta*q(ib)
    loss=F(0)
    for step_index in range(levels):
        loss=((2+q(530))*loss+2**step_index*sig+err)/2
    bound=(q(levels)+(2**levels-1)*coeff*root/2
           +levels*(2*a+6*q(ib))/2+q(35))
    check("density caps", root**2>floor,
          q(levels)+loss<bound<floor,
          (4*2**(ieta+ib)+1)**(2*(levels-1))<2**icount)
    negative(f"remove one scale at exponent {ieta}",q(levels-1)<floor)
negative("keep the old strip displacement in row one",
         2*(4*q(12)/q(10))<F(".099"))
# Successful masks and ordered returns in every proper word.
labels = set(range(5))
states = {
    4: [{4}, {0, 2}, {1, 3}],
    5: [{j, (j+2) % 5} for j in range(5)],
}
masks = [set(x) for n in (1, 2) for x in combinations(range(5), n)]
readings = {}
for n in (3, 4, 5):
    edges = [{j, (j+1) % n} for j in range(n)]
    good = 0
    for word in product(range(5), repeat=n):
        if any(x in e for x,e in zip(word, edges, strict=True)):
            continue
        actual = set(word)
        if len(actual) > 2:
            continue
        good += 1
        for mask in masks:
            if not actual <= mask:
                continue
            if n == 3:
                check("triangles", len(mask & {0, 1, 2}) <= 1,
                      any(x in {3, 4} and e >= (mask & {0, 1, 2})
                          for x, e in zip(word, edges, strict=True)))
            else:
                chosen = [v for v in states[n] if v <= mask]
                check("masks", len(chosen) == 1 and chosen[0] <= actual)
                for x in chosen[0]:
                    check("prescription", any(y == x and mask-{x} <= e
                          for y,e in zip(word,edges,strict=True)))
    readings[n] = good
check("readings", readings == {3: 14, 4: 15, 5: 10})

words = {}
for n,S in states.items():
    pairs = [(a, b) for a in range(len(S)) for b in range(a+1, len(S))
             if S[a].isdisjoint(S[b])]
    W = [w for w in product(range(len(S)), repeat=6)
         if all(S[w[j]].isdisjoint(S[w[j-1]]) for j in range(6))]
    repeated = [w for w in W if w[:3] == w[3:]]
    words[n] = len(W),len(repeated)
    for p in repeated:
        for w in W:
            contact = any(p[j]!=0 and p[j] in (w[j-1],w[(j+1)%6]) for j in range(6))
            check("permutation persistence", w == p or contact)
    for w in W:
        if w not in repeated:
            check("opposite slots", sum(S[w[j]].isdisjoint(S[w[j-3]]) for j in range(6)) >= 4)
        for a,b in pairs:
            complement = labels-S[a]-S[b]
            hits = sum(complement <= S[t] for t in w)
            opposite = sum(w[j] == a and w[j-3] == b for j in range(6))
            check("ordered lower bound", 2*opposite >= 6-3*hits)
            if not hits:
                check("thin complement", all({w[j-1],w[j]} == {a,b} for j in range(6)),
                      sum(w[j] == a and w[j-3] == b for j in range(6)) == 3)
    for rare in range(len(S)):
        check("rare state", any(all(not m.isdisjoint(S[j]) for j in range(len(S)) if j!=rare)
                               for m in masks if len(m)==2))
check("words", words == {4:(66, 6), 5:(100, 0)})
negative("unordered return would preserve orientation", (1, 2)[0] != (2, 1)[1])

# Pentagonal rectangles. Every ordered pair of distinct states appears once.
S=states[5]
rects=[]
for i in range(5):
    for j in (-1,1):
        start=(i+j)%5
        ends={(i+2*j)%5,(i-j)%5}
        check("pentagonal rectangles",all(S[i]|S[start]|S[y]==labels for y in ends))
        rects.append((start,ends))
for a,b in product(range(5),repeat=2):
    check("pentagonal partition",sum(x==a and b in Y for x,Y in rects)==int(a!=b))
for w in W:
    counts_opp=[sum(w[t]==x and w[t-3] in Y for t in range(6)) for x,Y in rects]
    check("pentagonal coverage",sum(counts_opp)==6)
check("word thresholds",4*(F(".9")-q(35))/36>F(".099"),
      (1-q(35))/10>F(".099"),
      ((1-q(35))/3-F(".03"))/3>F(".099"),
      2*lo*F(".03")>F(".185"),
      (1-q(35))/2-3*F(".185")/(4*lo)>F(".38"),
      (1-q(35))/2-3*q(12)/(4*lo)>F(".499"))
negative("disjoint pairs only",4/ F(60)>F(".099"))
tol=q(8)
check("translation",2*128*q(9)==q(1),4*128**2*q(27)<F(".01"),
      q(7)+4*tol+(1+2/F(".99"))/512<F(1,30),
      2048*q(35)<q(9),q(35)<q(29))

# Counts and depths, expressed in binary exponents.
rho1=6+50+2*11
t1=rho1+1
D2=603
rho2=D2+1854+11*625
t2=rho2+9
m=t1+38
chi,lam=m+4,m+4
raw=chi+18+3
tau=raw+4
aprime=8+raw+15
u0=35+aprime+7
beta=11+u0+raw
Jaux=632+24+raw+167
J0,J=275+t2+6*60,275+t2+6*beta
nrow=26-raw+2*beta+ceil_log(7+beta)
r=12+chi+lam+t2+2+J
loc=56
Rv=loc-28
theta_max=5+loc+r
df=chi+3+J+9
classes=15*3+12*15
local_cycles=classes*(2**601+2**281+2**615)
check("family sizes",
      (rho1,t1,D2,rho2,t2)==(78,79,603,9332,9341),
      (m,chi,lam,raw,tau)==(117,121,121,142,146),
      (u0,beta,Jaux,J0,J,nrow)==(207,360,965,9976,11776,613),
      (r,Rv,df)==(21373,28,11909),
      2*45**2<64**2,2*(F(4004*2**18,45)+2)**2<2**50,
      8*q(54)**2<q(12)**2,
      (4004<<602)<2**614,8*q(D2)**2<q(600),
      classes==225,local_cycles<2**623,
      local_cycles+2**167+2**nrow<2**624,
      local_cycles*2**(614*2)+2**167+2**nrow<2**1854,
      max(Jaux,J0,J)<=20500,
      q(6+50-1)==q(55),2*q(55)==q(54),q(603+1854-624)<q(55))
negative("three local binary representatives",3<=2)
negative("omit one bit from the last regime", (4*2**305+1)**2 < 2**614)

# Enumerate every radius and the two groups in each chain.
area, v0, k0, gap = 22050, 39400, 9120, 44100
nr = 19*k0
starts = 41620, 105460
seen = set()
terminal_min = 0
for j in range(k0):
    previous = v0-1
    for width, first in zip((7,12), starts,strict=True):
        high = first + width*j
        low = high + width-1
        start = high-2220
        end = 1725+2*low
        check("chain groups", start >= v0, previous < start,
              width==7 or start-previous-1==18262-2*j>=24,
              high+13-start == 2233, low>=high, end>start,
              end-13-2*low == 1200+4*128,
              end-13-low >= 16, high>max(60,48+r))
        seen.update(range(high,low+1))
        terminal_min = max(terminal_min,end)
        previous = end
hstar = max(seen)
energy = hstar+gap
logu = energy+26
terminal = max(terminal_min,13+2*logu)
check("analytic mesh", len(seen)==nr==173280,
      starts[0]+7*k0==starts[1]>=2*starts[0]+3946,
      hstar==214899, energy==258999, logu==259025,
      terminal==518063>=terminal_min,
      len([u for u in seen if u > hstar-48])==48,
      2*(16+26+19000)<v0-13, 160**2<2**15,
      energy>19000+24, q(6)+q(D2)+q(Rv)<q(5))
negative("collision of radius lists", 105459 > 41620+7*k0-1)
negative("energy cut in each initial cell", 1010+2*(v0-13)-gap<=-8)
beta_cut = F(".672")
factor = (F(6,19)+6*q(14)+30*q(128)+q(16))/(1-beta_cut)
cost = 5*q(14)+40*k0*q(2233)+25*q(128)+factor+q(8)
check("binary estimate", F(12,19)>=F(7,19), F(12,38)>=F(7,152),
      cost < F(".9682") < F(31,32),
      1018-gap < -43000, F(".3295")+beta_cut-1-q(10)-17*q(16)>q(13),
      2**13*(q(1000)+16*q(600+2*128)) < q(580+2*128) < q(13+128))
negative("three significant labels in two groups", F(12*2,19*3)/(1-beta_cut) < 1)
negative("omit the factor two", F(12,19)/(1-beta_cut) < 1)


# Exact finite stress tests for the binary estimate. At the first endpoint take
# equally weighted cells with conditional probabilities 0,1/3,2/3,1 and an
# arbitrary word on these four values. Average at the second step inside the
# first endpoint. The first operator may be the periodic tent with weights
# (1/4,1/2,1/4), independent mixing, their blend, or the identity.
def binary_test():
    n=4
    zero=F(0)
    def avg(v):
        return sum(v,zero)/n
    def first(v,law):
        if law=="tent":
            return [(v[(j-1)%n]+2*v[j]+v[(j+1)%n])/4 for j in range(n)]
        if law=="uniform":
            return [avg(v)]*n
        if law=="identity":
            return list(v)
        if law=="swap":
            return [v[j^1] for j in range(n)]
        if law!="mix":
            raise ArithmeticError("unknown averaging law")
        return [(x+avg(v))/2 for x in first(v,"tent")]
    def test(v,law):
        u=first([F(x>0) for x in v],law)
        t=first([F(x<1) for x in v],law)
        a=avg([x*y+(1-x)*z for x,y,z in zip(v,u,t,strict=True)])
        b=avg([x*x+(1-x)**2 for x in v])
        r=avg([F(0<x<1) for x in v])
        e=avg([(2*x-1)**2*F(0<x<1) for x in v])
        return a,b,r,e
    for v in product((F(0),F(1,3),F(2,3),F(1)),repeat=n):
        for law in ("tent","uniform","identity","mix"):
            a,b,r,e=test(v,law)
            check("binary operators", a>=(1+r)/2-e/8, b==1-r/2+e/2,
                  a+b>=F(3,2), 7*a+12*b>=13)
    a,b,_,_=test([F(0),F(1)]*2,"swap")
    negative("drop positivity of the first average",7*a+12*b>=13)
binary_test()
negative("retain earlier inverse product for the new schedule",
         5*q(14)+40*k0*q(2233)+25*q(128)+2*(19*(beta_cut+q(12))/2)**2/84+q(8)<F(31,32))

# Exceptional initial cells and the binary comparison.
bc, ac = 19400, 9480
tube = (v0-13-bc)//2
box_law = 82+2*bc
box_count = 2*(12+bc)
Jbox = 6+261+200+bc+5*61+60
check("tube estimate",
      4032 < 2**12, v0-13>bc, hi < 4, v0-13-bc == 2*tube+1,
      tube == 9993,
      50*q(energy-2*bc)+2*q(tube)<q(90+9530+14),
      2*hi*q(9530)<q(ac+35),
      Jbox==20232<=20500, bc+200<2**36,
      36+2*60+ceil_log(7+60)<=167, hi*q(400-167)<q(230),
      q(80)-q(90)-q(230)>q(82),
      box_law==38882, box_count==38824)
negative("project against all of D", v0-13-2*(13+bc)>=2*9530)
negative("use the insufficient angular depth", Jbox<=20000)
check("heavy samples",
      10*hi*50*q(energy-box_count-box_law)
          +2*(2*hi)**3*50*q(energy-2*box_count-2*box_law)<q(9650),
      9650>ac+140, F("1.415")*q(bc)<q(ac),
      (4032<<16)<2**28, 2*2**(28*2)==2**57,
      q(80)*4032**2<q(54), hi*q(2*ac-2-57)<q(54),
      (4+2)**2*q(80)<q(74), 4032-4002>2*8)
negative("three separated complement pairs", 3*2<=5)

# Rational samples in the entropy tests.
pmax = 2*(21+r)+4
P = 10*(1+2**(20+r))**2
nominal = (1+2**(19+r))**2
witness = 42860
check("source", P < 2**pmax, pmax < 2*area, 20+theta_max < area,
      25<2**5, 10+theta_max-gap < -1,
      20+2*r<2*area, 21*nominal<P,
      4003*64<2**19,
      F("1.415")*q(7)+q(9)<q(5), F(1,4)+q(5)+q(9)<F(1,3),
      F(1,3)+F("1.415")*(q(5)+q(48))<F(1,2),
      (32*F(5,3)+2)**2 < 2**14,
      3+14+20+5+loc+2*r == 42844 < witness,
      3+14+4+5+loc+2*r<witness)
negative("use the unrestricted list count", 3+pmax+20+theta_max<witness)
# Markov at each individual law. The first event is checked after squaring.
ix, ic, trunc = 42900, 1024, 44000
check("single samples",
      witness==2*21430,
      (2*hi)**2*50*q(energy-witness-2*ix)<q(10),
      10*hi*50*q(gap-witness-ic)<q(5),
      4*hi*q(trunc-witness)<q(1136),
      2*q(5)+q(1136-1100)<q(2))
check("weighted pair truncation", 2*3*q(1100)<q(ic+1),
      8*(2*hi)**3*50*q(energy-2*pmax-2*trunc)<q(ic+1),
      12+pmax+2*area+6-energy<-2*ix)
negative("require self-collision below the disk tolerance",
         10*lo*50*q(gap-witness)<q(ix))
negative("union bound before retention", 4*lo*q(trunc-witness)<q(pmax+1100))
check("local mass", F("1.415")*(q(1)+q(48)) < F(".71"),
      F(".71")+F("1.415") < F("2.2"), F("1.415")**2>2,
      F("1.415")*q(2)*(1+2*q(48)) < 1,
      1+F("1.415") < 3, 4*4*4==64, lo**4*3 > 16**2,
      (32*hi + 1 + 64*lnhi*hstar)/16 < 2**20,
      F("8.8")*hi < 2**5, (8192*4)**2 == 2**30, Rv==28,
      25*q(5)<1)
negative("halve shell cost", (32*lo+1+64*lnlo*hstar)/16 < 2**19)


# Trigger thresholds and the matched quotient.
tests = [
    (2,F(".328"),150,F(".541"),F(".540")),
    (3,F(".257"),121,F(".404"),F(".4035")),
    (4,F(".0413"),4,F(".0526"),F(".0521"))]
pairs,triples,fours=([set(x) for x in combinations(range(5),n)] for n in (2,3,4))
check("trigger groups", [len(g) for g in (pairs,triples,fours)] == [10,10,5],
      all(labels-I in pairs for I in triples),all(len(labels-I)==1 for I in fours),
      q(tau)/10>q(150),4*q(119)/15>q(121),q(2)/4==q(4),
      2*hi*q(119)<2*q(m)==q(t1+2+35),
      F(".185")-8*q(lam)>F(".18"), q(12)-8*q(lam)>q(13),
      8*q(lam)==q(m+1))
last=(1-tests[1][1]-2*tests[2][1])/2
check("forest map", last==F(".3302"),last-q(12)>F(".3295")>tests[0][1]>tests[1][1])
negative("use the pair threshold to bound the support directly",3*tests[0][1]>1)
negative("raise the fourth threshold", (1-tests[1][1]-2*F(".042"))/2-q(12)>F(".3295"))
negative("omit the triple trigger", (1-2*tests[2][1])/3>F(".3295"))
negative("omit the four-label trigger", (1-3*tests[1][1])/2>F(".3295"))
reg=q(13)
check("quotient",39*q(60)+3*q(48)<q(46)<reg*q(24),2*F("1.415")<3,
      9*q(60)+2*q(48)<q(45)<reg,
      q(37)+4*hi*F("1.415")*(1+q(24))*reg<F(".00218"),
      F(4,9)*4*reg**(-2)<2**27)
negative("double the denominator regularizer",q(37)+4*lo*F("1.414")*2*reg<F(".00218"))
c=[5]
for j in range(28):
    c.append(c[-1]+(c[-1]+5)//6)
tails=[F(5,e) for e in c[:-1]]
weights=[a-b for a,b in zip([F(1)]+tails,tails+[F(0)],strict=True)]
check("weights", c[10]==32, c[-2:]==[478,558],min(weights)>=0,sum(weights)==1,
      all(sum(weights[j+1:])*c[j]==5 for j in range(28)))
depths=[]
for n,C,mn,left,right in tests:
    budget=5+20+5+loc+2*mn
    t0=42+mn
    levels=[t0+10+e+2*ceil_log(e) for e in c]
    depth=sum(x*w for x,w in zip(levels,weights,strict=True))
    bmean=C-F(48,nr)-F(".00218")-29*q(15)
    s=F(31,32)*(C-F(".0034"))-28*q(15)
    lb=(s+s*s/2+s**3/3+s**4/4)/lnhi
    ub=F((92+mn)*budget,nr)+5*q(50)
    for x in (2,3,100,3000,t2,r):
        check("mesh cancellation", 5-x+20+loc+5+x+2*mn==budget,20+loc+5+x<area)
    check("entropy",budget==86+2*mn,27-t0+mn==-15,
          levels[0]==63+mn,F("91.39")<depth-mn<F("91.40"),
          depth==levels[0]+sum(F(5*(b-a),e)
                    for a,b,e in zip(levels[:-1],levels[1:],c[:-1],strict=True)),
          all(e**2*q(v-t0+5-e)<=q(15) for v,e in zip(levels,c,strict=True)),
          levels[-1]-t0==588,budget+t0-levels[-1]<=-202,
          area+2*mn+19-gap<-104,2*q(52)<q(50),
          bmean>C-F(".0034"),0<s<1,lb>left>right>ub)
    depths.append((n,budget,92+mn))
    negative(f"unlocalized entropy {n}",30+20+theta_max+2*mn<=budget)
    if n==3:
        negative("drop the fourth logarithmic term",(s+s*s/2+s**3/3)/lnhi>ub)
coeffs=[F(0)]*len(c)
for i,wgt in enumerate(weights):
    coeffs[0]-=5*wgt
    for j in range(i):
        coeffs[j]+=c[j]*wgt
        coeffs[j+1]-=c[j]*wgt
    check("Taylor envelope",sum(c[j]-c[j-1] for j in range(1,i+1))==c[i]-5)
check("telescoping",coeffs==[0]*28+[-5])
negative("underweight difference",F(4,c[-2])*c[-2]>=5)
negative("omit quadratic weight", c[-2]**2*q(10+5)<=q(15))


check("masks",max(J,J0)+140+t1+3<r,max(t1+2,aprime)+141<ic,
      25*q(ic-chi)<q(100),2*q(m)==q(35+t1+2),
      2*hi*q(15)<q(12),r>=J-2,r>=J+41+chi+1,r>=max(t2+4,t1+4),
      q(21)+40*q(8)+2*hi*55/1024+5*hi*q(4)/2+q(100)<1,
      6*(3*q(3)+2+51*q(21)+q(100))<16,
      8*2**9*q(18)+q(100)<F(1,40),
      64*q(18)+q(100)<F(1,40),
      1-F(32,40)>F(".19"),F(5,40)<1,
      1+2*11-600 < -lam-1,
      2/tol==2**9,4*q(12)*8<1,
      3*df+20<energy,2*r+100<ix)
check("local square growth",16*2==32,32*q(loc)<q(6),64*q(loc)<q(1),
      q(D2)<q(t1+1),q(r)<q(t2),2*q(r+6)<q(r+2),
      64*q(loc)+q(D2-rho1)<F("1.01")*q(50),
      q(r+6)<q(rho2),q(D2)<q(rho1))
negative("unlocalized prior cost",q(Rv)<q(50+rho2))
for rho,n in [(rho1,1),(rho2,624)]:
    nub=80+2*(rho+11)+n+1
    check("annular scale",nub<=bc<area,nub+3<v0-13,2*(nub+190)<v0-13,
          energy>3*nub+200)
check("earlier predecessors",11+8==19,11*2>19,2*q(11)**2<F(".725")**2*q(10)**2)
ga,rr=q(10),q(55)
da=F(".725")*ga*rr
check("radial safety",4*F("1.415")<6,
      4*F("1.415")+3*da<7,2*7/F(".99")<16,2**30*16*rr<F(".01"),
      F(1,2)-F(".01")>F(".4"),2*F("1.415")/F(".4")<10,
      256*9*10<2**15,15+15==30,q(74)+q(43000-2*bc)<q(15)*lo,
      ac-rho2>=143,80+2*10+55==155,
      2**57*(2*q(143)+2*q(155))<q(84),
      4*F(".126")/16<F(".5"),
      F(".85")-F(".01")-6*da/16>F(".8"),
      (1/F(".8")+2/F(".8")+4/(3*F(".8")))<6)
negative("all disks safe from total cost",256*64*q(50)<lo*q(14+rho2+100+624))
check("motion costs",2*hi*3**2<64,
      1+8*q(60)+q(2)<2,2+q(2)<3,4*hi*F("1.415")<20,
      160**2*(50*q(200)+64*q(190))*2**60<q(100),
      q(14)+q(100)+q(50)<q(12),
      3*q(14)+4*q(100)<3*q(12),
      50*q(12)+3*q(14)+4*q(100)+q(50)<53*q(12),
      4*q(12)+2*q(50)+3*q(14)<5*q(12),
      21*(30*q(12)+q(50))+210*q(100)<1000*q(12)<1)
negative("global conflict on smallest disks",19000>3*bc+160)
check("bands",
      F("1.5")*ga-(F("1.5")*ga)**3/6>F("1.49")*ga,
      4*da+4*da**2+rr**2<F("2.98")*(1-2*da)*rr*ga,
      ((q(18)+q(84))*rr+q(79)*da**2+F("1.01")*q(50-30)*rr)*16<F(".126")*da,
      6*F(".126")<1,2*F(".126")/F(".8")<F(".34"),
      2**30*16*rr<F(".01"),2**30*2*da+100*da<ga/4,
      256*20*(q(6)+q(Rv)+q(D2))+q(53)+q(43000)<81,
      100585*81+2**34*q(19000)<lo*1800**2,
      1800+9+1<1900,
      2*(F(6*2**18,45)+2)**2<2**32,q(6+50)*2**32==q(24),
      7*256*64*q(6)*(q(24)+q(Rv)+q(D2))+7*(q(53)+q(43000))+2**34*q(19000)<lo/4096,
      2*F(2,1)**(-80)<F(".2")/16**2)
negative("halve the outer growth",2*q(10)**2<F(".725")**2*q(10)**2)
negative("only one generation of temporary fillings",2*q(11)*rr*16<F(".126")*da)
negative("global area for local spindle",7*81<lo/4096)
check("four-edge reach",
      F(".2")+F("1.01")*F("1.36")*F(".36")<F(".7"),
      F("1.25")-F(".36")==F(".89"),
      F("1.25")/F("1.01")/F("1.61")>F(".75"),
      F("1.01")*F("1.25")/F(".89")<F("1.5"),
      F("2.5")/16+2*q(80)<F(".2"),
      F(".34")+q(76)<F(".36"),
      q(72)+3*F(".17")*(q(76)+F(".34"))<F(".2"),
      4*hi*2*F("1.415")<64,
      F(".91")+q(6)+q(8)<F(".93"),
      F("1.95")-F(".93")==F("1.02"))



# Residue classes on the two annular bands. These checks use only
# consequences of the disk tests on paper. A nonsplit four-cycle position
# represents the extra label, coded by zero. A split has type 1 or 2,
# according to the parity of its two remaining cycle labels.
def band_lists(word):
    n=len(word)
    def allowed(sign):
        forbidden=set()
        for j,b in enumerate(word):
            if b==sign:
                forbidden.update([j,(j+1)%n])
        return labels-forbidden
    return [allowed(0),allowed(1)]

for word in product(range(2),repeat=3):
    check("triangle bands", band_lists(word)[int(sum(word)>=2)]=={3,4})
splits={1:[],2:[]}
for word in product(range(2),repeat=4):
    a,b=band_lists(word)
    if min(len(a),len(b))==1:
        check("nonsplit", {4} in [a,b])
    else:
        check("split lists",len(a)==len(b)==2, a&b=={4},
              a|b in [{0,2,4},{1,3,4}])
        splits[1+min(a|b)].append(word)
for a,b in product(splits[1],splits[2]):
    check("changed split type",sum(x!=y for x,y in zip(a,b,strict=True))==2)

# -1 marks a split where neither represented choice need be used.
def local_choices(v,w):
    for i in range(6):
        u,vv=w[i-1],w[i]
        if u==vv and u!=-1:
            return False
        if 0 in (u,vv) and -1 in (u,vv):
            return False
        if v[i]==v[i-1]!=0 and {u,vv}!={0,v[i]}:
            return False
    return True

descriptions=set()
for base in product(range(3),repeat=3):
    types=base+base
    for w in product(*[(-1,0,z) if z else (0,) for z in types]):
        if not local_choices(types,w):
            continue
        out=[]
        if w[:3]==w[3:] and set(w)=={0,1,2}:
            out.append(w)
        for j in (0,1):
            if all(types) and all(w[i]==types[i] for i in range(j,6,2)):
                out.append(tuple(w[i] if (i-j)%2==0 else -1 for i in range(6)))
        check("four-cycle descriptions",len(out)==1)
        descriptions.add(out[0])
check("four-cycle types",len(descriptions)==22)
for p,x in product(descriptions,repeat=2):
    shift=p[1:]+p[:1]
    check("cyclic covariance",shift in descriptions,shift!=p)
    adjacent=any(p[i]>0 and p[i] in (x[i-1],x[(i+1)%6]) for i in range(6))
    if adjacent:
        continue
    if -1 not in p or -1 not in x:
        check("permutation forced",p==x)
    elif (p[0]==-1)!=(x[0]==-1):
        pa=[max(p[i],p[i+3]) for i in range(3)]
        xa=[max(x[i],x[i+3]) for i in range(3)]
        check("parity transition",2*sum(a!=b for a,b in zip(pa,xa,strict=True))==6>4)
negative("close a cycle by retaining the same parity",0%2==1%2)

pentagon_rows={}
for word in product(range(2),repeat=5):
    a,b=sorted(band_lists(word),key=len)
    if not a:
        continue
    check("pentagon lists",len(a)==1,len(b)==2)
    j=min(a)
    check("pentagon neighbours",b=={(j-2)%5,(j+2)%5})
    pentagon_rows[j]=b
check("all singleton positions",len(pentagon_rows)==5)
for base in product(range(5),repeat=3):
    if len(set(base))<3:
        continue
    sets=[pentagon_rows[j].copy() for j in base]
    for step_index in range(2):
        forced=[{j}|(s if len(s)==1 else set()) for s,j in zip(sets,base,strict=True)]
        sets=[s-forced[j-1]-forced[(j+1)%3] for j,s in enumerate(sets)]
    check("pentagon exhaustion",min(map(len,sets))==0)

# Spindle placement by rational interval arithmetic. Every square root
# is enclosed by neighbouring multiples of 10**(-18), outward.
class Interval:
    def __init__(self,l,r=None):
        self.l,self.r=F(l),F(l if r is None else r)
        if self.l>self.r:
            raise ArithmeticError("inverted endpoint order")
    def __add__(self,x):
        x=coerce(x)
        return Interval(self.l+x.l,self.r+x.r)
    __radd__=__add__
    def __neg__(self):
        return Interval(-self.r,-self.l)
    def __sub__(self,x):
        return self+(-coerce(x))
    def __rsub__(self,x):
        return coerce(x)+(-self)
    def __mul__(self,x):
        x=coerce(x)
        vals=[i*j for i,j in product((self.l,self.r),(x.l,x.r))]
        return Interval(min(vals),max(vals))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=coerce(x)
        if x.l<=0:
            raise ArithmeticError("denominator is not strictly positive")
        return self*Interval(1/x.r,1/x.l)
    def sqrt(self):
        if self.l<0:
            raise ArithmeticError("negative interval")
        M=10**18
        l=isqrt((self.l*M*M).__floor__())
        r=isqrt((self.r*M*M).__floor__())+1
        check("isolated square root",F(l,M)**2<=self.l<=self.r<F(r,M)**2)
        return Interval(F(l,M),F(r,M))
    def off(self,t):
        return self.l>t or self.r < -t

def coerce(x):
    return x if isinstance(x,Interval) else Interval(x)

def plus(z,w):
    return z[0]+w[0],z[1]+w[1]

def times(z,w):
    a,b=z
    x,y=w
    return a*x-b*y,b*x+a*y

def norm2(z):
    x,y=z
    return x*x+y*y

def conjugate(z):
    return z[0],-z[1]

def cube(z):
    return times(times(z,z),z)

def spindle(translate,rot):
    root3,root11=Interval(3).sqrt(),Interval(11).sqrt()
    tips=[(root11/2,Interval(j)/2) for j in (-1,1)]
    initial=[(Interval(0),Interval(0)),*tips]
    initial.extend(times(z,(Interval(1)/2,Interval(j)/(2*root3)))
                   for z in tips for j in (-1,1))
    R=(F(1-rot**2,1+rot**2),F(2*rot,1+rot**2))
    check("rotation",norm2(R)==1)
    pts=[plus(translate,times(z,R)) for z in initial]
    cuts=[]
    for sign in (1,-1):
        for z in pts:
            d=norm2(z)
            check("spindle radii",d.l>q(4),d.r<3)
            c=((4-d)/d).sqrt()
            w=times(z,(Interval(1)/2,sign*c/2))
            check("unit summand",norm2(w).l<=1<=norm2(w).r)
            cuts.append(cube(w))
    return cuts

cuts=spindle((F("-1.24"),F(".157")),F(".34"))
check("opposite sectors",len(cuts)==14,
      all(z[1].off(F(".03")) for z in cuts),
      all((cuts[j][1]*cuts[j+7][1]).r<0 for j in range(7)))
near=[(i,j) for i,j in combinations(range(14),2)
      if not times(cuts[i],conjugate(cuts[j]))[1].off(F(".06"))]
check("isolated angular marker",near==[(4,8),(7,9),(10,13)],
      len(set(k for pair in near for k in pair))==2*len(near),
      F("5.75")*ga<F(".01"),
      F("3.75")*ga+F(".006")<F(".01"),
      3*(F(".012")+F("3.5")*ga)<F(".06"),
      2*F("3.5")*ga<F(".012"))
negative("charge every summand separately",14*F("3.5")*ga<F(".012"))
print("Unseparated spindle pairs, zero based",near)

def sin_lower(x):
    return x-x**3/6

check("equilateral phase",
      cos_lower(F(".585"))>F(5,6)>cos_lower(F(".586"))+F(".586")**8/factorial(8),
      0<2*F(".585")-hi/3<2*F(".586")-lo/3<F(".126"))
for k,w in enumerate(map(F,(".147",".21",".255",".29")),1):
    zeta=4*k*ga
    length=w-F(".018")
    x=length/4
    gain=2*(1-zeta)*sin_lower(3*x)*2*sin_lower(x)-(2*x)**2
    check("bridge",F(".009")-3*ga/8>F(".0082"),2*length<lo,
          2-2*(1-F(".0082")**2/8+F(".0082")**4/384)>q(16),
          2*sin_lower(F(".0082")/2)>q(16),
          length>0, 3*x<lo/2, gain>2*zeta+zeta*zeta,
          2*(5-k)*w+32*ga<2*lo/3)
    for g in range(1,6-k):
        check("long gaps",2*(5-k-g)*w+32*ga+g*F(".126")<lo/3)
negative("use one fixed long-gap threshold",2*3*F(".29")+32*ga+F(".126")<hi/3)
check("radial certificate", 31*3+1==94,94*q(22)<29*q(20),
      16*atan_inverse(5,8)-4*atan_inverse(239,9)>F(1-q(29),2*F(683565275,2**32)),
      16*atan_inverse(5,9)-4*atan_inverse(239,8)<F(1,2*F(683565275,2**32)),
      5*q(3)==F(5,8),2**25==8*2**22,20*(F(3,2)+q(25))<31,
      (F(3,4)-F(33,16)*q(20))**2>F(11,20),
      F(4*8192-1,2**26)/hi>162*q(20),
      F(5,8)-F(4,5)*F(3,4)==F(1,40),
      2*120**2>160**2, 120+30+1==151<162,
      38+2*logu==2*energy+90)
b = 66+4*logu
z_bound = 41+4*b+2*ceil_log(b)
check("transfer", b==1036166<2**20, z_bound==4144745<2**22,
      2*energy+90==518088,energy<262000)
negative("next tower",z_bound < 2**21)
print("Exact checks",sum(counts.values()),"groups",len(counts),
      "negative controls",len(rejected))
print("Successful readings",readings,"proper and repeated words",words)
print("Families",(rho1,t1,D2),(rho2,t2),"r and Rv",r,Rv)
print("Labels, entropy, mean depth upper bounds",depths)
print("Exponents",hstar,energy,logu,"strict upper bound for log2 Z",z_bound)
