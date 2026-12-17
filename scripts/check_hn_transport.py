"""Exact scalar and finite-word diagnostics for Angular transport and monochromatic unit pairs.

No inputs. Standard-library Python 3.11 or later. The proof of the
operator estimates and the lower bound for all labellings are on paper.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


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
d = q(14)
v = F(17, 64)
c = 2**10*d*d
check("harmonics", 4*(1-v)*(3-v)*F(".4")**2 > 1,
      F(1, 7)+F(".4")*v < q(2), F(1, 7)+F(".4")/4 < q(2),
      F("1.25")*exp_upper(q(1)) < 3,
      F("1.73")*d-3*(8*d)**2-3*(8*d)**5 > d,
      2*(8*d)**3 == c*d,
      (1+2*c)*(1+F("1.25")*8*d)-1 < F(".01"),
      2*8**9 + 6*2**10*8**7 < 2**34,
      2**34*d**8 == q(78))
negative("drop third harmonic", 2*(8*d)**3 <= q(78)*d)

# Actual partial moves, rejected inputs, weighted sign transport.
r_over_d = q(140)
q_over_d = q(42)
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
check("sign comparisons", internal < 2,
      (q(118)/2+F(5, 2)*q(118)+hi*q(78)) < q(75),
      2*q(75)+q(118) < q(73),
      4/F(".99") < 16,
      (q(73)+2*F("1.01")*25*r_over_d)/F(".99")+2**10*r_over_d < q(70),
      F("2.1")*10*16/F(".99") < 2**9,
      F("2.1")*10*q(70)/F(".99")+4*hi*2**24*r_over_d < q(64),
      16+20+16*((1+2*d)**2+2*d) < 128,
      F(2)/F("1.73")+128*d < F("1.2"),
      1-128*d > F(".99"))

# The initial interval and inverse expansions.
lmin, lmax = 2*lo/26, 2*hi/26
reach = F("1.06")
check("interval coverage",
      hi/(3*F(".99"))+d < reach,
      exp_upper(reach*F("1.2")/(1-F("1.2")*d))*F(".27") < 1,
      exp_upper(reach*F("1.2")) < F("3.7"),
      F(".27")*lmin-2*F("1.2")*d > F(".26")*lmin,
      F("1.2")/(1-F("1.2")*d) < F("1.21"),
      4*2*hi*F("1.21")*reach < 512,
      reach*(4*(2**9*q_over_d+q(64))+2**24*r_over_d) < q(26),
      (F(".26")-F("4.7")/20)*lmin > q(25))
check("inverse expansions",
      2*cos_lower(hi/6+lmax/2)/F("1.733")-128*d > F(".9"),
      lnhi*(1+F(".9")*d)/F(".9")+d < F(".8"),
      (lnlo-F("1.2")*d)/F("1.2") > F(".57"),
      exp_lower(F(".57")*F(".9")/(1+F(".9")*d))*F(".61") > 1,
      F("1.21")*F(".8") < 1,
      exp_upper((1+F("1.2")*d)*lmax/(1-F(".61"))) < 2,
      2*26 == 52,
      F(".8")*(2**9*q_over_d+q(64)+2**20*r_over_d) < q(32),
      F(".61")**10 < q(7), 44000*7 // 10 == 30800 > 30000+30)
check("row comparison",
      F(".99")/(14*hi)-2*q(60) > F(".021"),
      2*lo*(F(".021")/40-q(28))-44000*104*q(32) > F(".002"),
      5*q(140)+10*2*hi*(q(60)+q(140))+q(42) < F(".002"))
negative("fourfold angular tolerance",
         F(".8")*(2**9*q(40)+q(64)) < q(32))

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
negative("uncancelled row I diagonal bound",
         2**14*a_min**(-2)*2**8*q(102)/q(57) < q(48))

# Smoothing and the density argument. L_alpha uses ln(pi/alpha).
settings = [
    (11, F(".49"), 102, 57, 8, 48, 26, 4, F(".0666"), 781),
    (5, q(143), 365, 330, 11, 318, 14, 2, F(".38"), 763),
]
for ia, mass, ieta, ialpha, ilog, iq, ib, levels, floor, icount in settings:
    a, eta, alpha = map(q, (ia, ieta, ialpha))
    if ia == 11:
        # Probabilities are at least floor. The RHS / probability is decreasing.
        check("density threshold", F(".259")**2 > floor)
        sigma = 7*q(13)*F(".259")+q(500)
        coeff = 7*q(13)
    else:
        sigma = q(5)
        coeff = sigma-q(500)
    Qbound = q(500)+4*hi**3*alpha + 2**14*a**(-2)*2**(2*ilog)*eta
    check("smoothing", 2*hi*(F("1.15")+lnhi*ialpha) < 2**ilog, Qbound < q(iq),
           4**4*q(iq) < coeff**4*lo**2*mass**2)
    loss = F(0)
    for power in range(levels):
        loss = ((2+q(530))*loss + 2**power*sigma +
                2*a + q(530)+4*q(ib)/a+2*eta*q(ib))/2
    check("density caps", q(levels)+loss < floor,
           (4*2**(ieta+ib)+1)**(2*(levels-1)) < 2**icount)
    bound = (q(4)+F(15,2)*7*q(13)*F(".259")+2*(q(10)+q(13))+q(50)
             if ia == 11 else q(2)+F(3,2)*q(5)+q(4)+q(7)+q(50))
    check("density caps", q(levels)+loss <= bound < floor)
    negative(f"remove a density step for row {ia}", q(levels-1) < floor)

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

tol = q(9)
check("translation", 2*64*q(8) == q(1), 4*64**2*q(24) < F(".01"),
      q(6)+4*tol+(1+2/F(".99"))/256 < F(1,24),
      1024*q(30) < q(8),
      4*(F(7,8)-q(30))/36 > F(".09"),
      4*(1-q(30))/60 > F(".0666"),
      (1-q(30))/2-F(3,8)/lo > F(".38"))

# Counts and depths. All integers in each family row are binary exponents.
def family(D, growth, N, n, shift):
    rho = D+N+growth*(1+n)
    return rho, rho+shift, 420+2*rho+n


rho1, t1, D2 = family(6, 14, 57, 1, 6)
rho2, t2, _ = family(D2, 14, 2020, 790, 9)
m = 45+t1
chi, lam = m+6, m+4
raw = chi+20+3
tau = raw+5
aprime = 8+raw+20
u0 = 42+aprime+7
beta = 11+u0+raw
Jaux = 632+24+raw+167
J0, J = 275+t2+6*60, 275+t2+6*beta
nrow = 26-raw+2*beta+ceil_log(7+beta)
r = 12+chi+lam+t2+2+J
loc = 64
Rv = loc-28
theta_max = 5+loc+r
df = chi+3+J+10
check("family sizes",
      (rho1, t1, D2, rho2, t2) == (91,97,603,13697,13706),
      (m,chi,lam,raw,tau) == (142,148,146,171,176),
      (u0,beta,Jaux,J0,J,nrow) == (248,430,994,14341,16561,724),
      (r,Rv,df) == (30575,36,16722),
      (4004 << 16) < 2**28, 8*q(61)**2 < q(14)**2,
      (4004 << 602) < 2**614, 8*q(D2)**2 < q(600)**2,
      2*(15*3+12*5)*2**781 < 2**789,
      2**789+2**167+2**724 < 2**790,
      2**(789+2*614)+2**167+2**724 < 2**2020,
      max(Jaux,J0,J) <= 30000, q(6+57-1)==q(62),
      q(6+57-1)*2 == q(61), q(603+2020-790)<q(62))
negative("three local binary representatives", 3 <= 2)
negative("one fewer distance cutoff exponent", family(D2, 14, 2020, 789, 9)[0] == rho2)

# Enumerate every radius and the two groups in each chain.
area, v0, k0, gap = 32000, 58000, 87382, 64000
nr = 3*k0
starts = 60220, 147602
seen = set()
terminal_min = 0
for j in range(k0):
    previous = v0-1
    for width, first in enumerate(starts, 1):
        high = first + width*j
        low = high + width-1
        start = high-2220
        end = 1725+2*low
        check("chain groups", start >= v0, previous < start,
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
check("analytic mesh", len(seen)==nr==262146,
      starts[0]+k0==starts[1]>=2*starts[0]+3946,
      hstar==322365, energy==386365, logu==386391,
      terminal==772795>=terminal_min,
      len([u for u in seen if u > hstar-48])==48,
      2*(16+26+28000)<v0-13, 160**2<2**15,
      energy>28000+24, q(6)+q(D2)+q(Rv)<q(5))
negative("collision of radius lists", 147601 > 60220+k0-1)
negative("energy cut in each initial cell", 1010+2*(v0-13)-gap<=-8)
beta_cut = F(".6525")
factor = (3*(beta_cut+q(12))/2)**2/2
cost = 5*q(14)+40*k0*q(2233)+25*q(128)+2*factor+q(8)
check("inverse estimate", q(13)+q(16)<q(12), cost < F(31,32),
      1018-gap < -62000, F(".349")+beta_cut-1-q(10)-17*q(16)>q(13),
      2**13*(q(1000)+16*q(600+2*128)) < q(580+2*128) < q(13+128))
negative("three significant labels in two groups", 3*factor < 1)

# Exceptional initial cells and the binary comparison.
bc, ac = 28293, 13840
tube = (v0-13-bc)//2
box_law = 82+2*bc
box_count = 2*(12+bc)
Jbox = 6+261+200+bc+5*61+60
check("tube estimate",
      4032 < 2**12, v0-13>bc, hi < 4, v0-13-bc == 2*tube,
      tube == 14847,
      50*q(energy-2*bc)+2*q(tube)<q(90+13900+14),
      2*hi*q(13900)<q(ac+42),
      Jbox==29125<=30000, bc+200<2**36,
      36+2*60+ceil_log(7+60)<=167, hi*q(400-167)<q(230),
      q(80)-q(90)-q(230)>q(82),
      box_law==56668, box_count==56610)
negative("project against all of D", v0-13-2*(13+bc)>=2*13900)
negative("use the old angular depth", Jbox<=26000)
check("heavy samples",
      10*hi*50*q(energy-box_count-box_law)
          +2*(2*hi)**3*50*q(energy-2*box_count-2*box_law)<q(14000),
      14000>ac+140, F("1.415")*q(bc)<q(ac),
      (4032<<16)<2**28, 2*2**(28*2)==2**57,
      q(80)*4032**2<q(54), hi*q(2*ac-2-57)<q(54),
      (4+2)**2*q(80)<q(74), 4032-4002>2*8)
negative("three separated complement pairs", 3*2<=5)

# Rational samples in the entropy tests.
pmax = 2*(21+r)+4
P = 10*(1+2**(20+r))**2
nominal = (1+2**(19+r))**2
witness = 61300
check("source", P < 2**pmax, pmax < 2*area, 22+theta_max < area,
      25<2**5, 10+theta_max-gap < -1,
      20+2*r<2*area, 21*nominal<P,
      4003*64<2**19,
      F("1.415")*q(7)+q(9)<q(5), F(1,4)+q(5)+q(9)<F(1,3),
      F(1,3)+F("1.415")*(q(5)+q(48))<F(1,2),
      (32*F(5,3)+2)**2 < 2**14,
      3+14+22+5+loc+2*r == 61258 < witness,
      3+14+4+5+loc+2*r<witness)
negative("use the unrestricted list count", 3+pmax+22+theta_max<witness)
# Markov at each individual law. The first event is checked after squaring.
ix, ic, trunc = 64000, 1024, 63000
check("single samples",
      witness==2*30650,
      (2*hi)**2*50*q(energy-witness-2*ix)<q(10),
      10*hi*50*q(gap-witness-ic)<q(5),
      4*hi*q(trunc-witness)<q(1690),
      2*q(5)+q(1690-1100)<q(2))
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
      (32*hi + 1 + 64*lnhi*hstar)/16 < 2**22,
      F("8.8")*hi < 2**5, (8192*4)**2 == 2**30, Rv==36,
      25*q(5)<1)
negative("divide shell cost by eight", (32*lo+1+64*lnlo*hstar)/16 < 2**19)

# n, C_n, m_n, lower bound for the left and upper bound for the right.
tests = [
    (2, F(".34"), 180, F(".578"), F(".498")),
    (3, F(".234"), 146, F(".374"), F(".373")),
    (4, F(".0335"), 4, F(".046"), F(".044")),
]
pairs, triples, fours = ([set(x) for x in combinations(range(5), n)]
                         for n in (2, 3, 4))
check("trigger groups", [len(g) for g in (pairs,triples,fours)] == [10,10,5],
      all(labels-I in pairs for I in triples),
      all(len(labels-I)==1 for I in fours),
      q(tau)/10 > q(180), 4*q(144)/15 > q(146),
      q(2)/4 == q(4), 2*hi*q(144)<2*q(m)==q(t1+2+42))
last = (1-tests[1][1]-2*tests[2][1])/2
check("forest map", last == F(".3495"),
      last-q(12)>F(".349")>tests[0][1], 3*tests[0][1] > 1)
negative("raise the fourth threshold", (1-tests[1][1]-2*F(".034"))/2 > F(".349"))
negative("replace the triple quotient by the pair quotient", 4*q(144)/15>q(145))
negative("ignore the triple trigger", (1-2*tests[2][1])/3 > F(".349"))
negative("ignore the four-label trigger", (1-3*tests[1][1])/2 > F(".349"))

# Integral of the tent along the tangent, then the common depth recursion.
reg = q(15)
check("quotient", q(46)<reg/8, 2*F("1.415") < 3,
      9*q(60)+2*q(48)<q(45)<reg,
      q(37)+4*hi*F("1.415")*F(9,8)*reg < F(".00062"),
      F(4,9)*4*reg**(-2)<2**31)
negative("remove the scale factor", q(37)+4*lo*F(9,8)*q(14) < F(".00062"))
c = [6]
for j in range(19):
    c.append(c[-1]+(c[-1]+3)//4)
tails = [F(6,e) for e in c[:-1]]
weights = [a-b for a,b in zip([F(1)]+tails, tails+[F(0)],strict=True)]
check("weights", c[10]==69, c[-2:]==[422,528], min(weights)>=0,
      sum(weights)==1, all(sum(weights[j+1:])*c[j]==6 for j in range(19)))
depths = []
for n,C,mn,left,right in tests:
    budget = 5+22+5+loc+2*mn
    t0 = 48+mn
    levels = [t0+12+e+2*ceil_log(e) for e in c]
    depth = sum(x*w for x,w in zip(levels,weights,strict=True))
    bmean = C-F(48,nr)-F(".00062")-20*q(17)
    s = F(63,64)*(C-F(".001"))-19*q(18)
    lb = (s+s*s/2+s**3/3)/lnhi
    ub = F((106+mn)*budget,nr)+6*q(50)
    for e in (2, 3, 100, 3000, t2, r):
        check("initial mesh cancellation", 5-e+22+loc+5+e+2*mn == budget,
              22+loc+5+e < area)
    check("entropy weighting", budget==96+2*mn, 31-t0+mn==-17,
          levels[0]==72+mn, F("105.58") < depth-mn < F("105.59"),
          depth==levels[0]+sum(F(6*(b-a),e)
                  for a,b,e in zip(levels[:-1],levels[1:],c[:-1],strict=True)),
          all(e**2*q(v-t0+6-e) <= q(18) for v,e in zip(levels,c,strict=True)),
          levels[-1]-t0==560, budget+t0-levels[-1] <= -104,
          area+2*mn+19-gap < -104, 2*q(52)<q(50),
          bmean>C-F(".001"), 0<s<1, lb>left>right>ub)
    depths.append((n,budget,106+mn))
    negative(f"unlocalized entropy estimate {n}", 30+22+theta_max+2*mn<=budget)
    if n == 3:
        negative("reduce the number of radii by one percent",
                 lb>F((106+mn)*budget,nr*99//100))
# Coefficients of the weighted sum of tests in the H_0,...,H_19 basis.
coeffs = [F(0)]*len(c)
for i,wgt in enumerate(weights):
    coeffs[0] -= 6*wgt
    for j in range(i):
        coeffs[j] += c[j]*wgt
        coeffs[j+1] -= c[j]*wgt
    check("Taylor envelope", sum(c[j]-c[j-1] for j in range(1,i+1)) == c[i]-6)
check("telescoping", coeffs==[0]*19+[-6])
negative("underweight martingale difference", F(5,c[-2])*c[-2] >= 6)
negative("discard Taylor quadratic weight", c[-2]**2*q(12+6)<=q(18))

check("masks",
      max(J,J0)+140+t1+3 < r, max(t1+2,aprime)+141 < ic, 25*q(ic-chi)<q(100),
      F(5,4)*q(m)<q(42+t1+2), 8*q(lam)==q(m+1),
      2*hi*q(20)<q(14),
      r>=J-2, r>=J+41+chi+1, r>=max(t2+4,t1+4),
      q(21)+40*q(8)+2*hi*55/1024+5*hi*q(5)/2+q(100)<1,
      6*(3*q(3)+2+51*q(23)+q(100))<16,
      8*2**10*q(20)+q(100)<q(6),
      64*q(20)+q(100)<q(6),
      1-32*q(6)>q(2), 5*q(6)<1,
      1+2*11-600 < -lam-1,
      2/tol == 2**10, 4*q(12)*8 < 1,
      3*df+20<energy, 2*r+100<ix)
check("local square growth", 16*2==32, 32*q(loc)<q(6), 64*q(loc)<q(1),
      q(D2)<q(t1+1), q(r)<q(t2), 2*q(r+6)<q(r+2),
      64*q(loc)+q(D2-rho1) < F("1.01")*q(58),
      q(r+6)<q(rho2), q(D2)<q(rho1))
negative("unlocalized prior cost", q(Rv) < q(58+rho2))
for rho,n in [(rho1,1),(rho2,790)]:
    nub = 80+2*(rho+14)+n+1
    check("annular growth", nub<=28293<area,
          nub+3<v0-13, 2*(nub+190)<v0-13, energy>3*nub+200)
check("earlier predecessors", 14+8==22, 14*2>22,
      2*q(14)**2 < F(".725")**2*q(13)**2)
ga, rr = q(13), q(62)
da = F(".725")*ga*rr
check("radial safety", 4*F("1.415") < 6,
      4*F("1.415")+3*da<7, 2*7/F(".99")<16, 2**30*16*rr<F(".01"),
      F(1,2)-F(".01")>F(".4"), 2*F("1.415")/F(".4")<10,
      256*9*10<2**15, 15+20==35, q(74)+q(62000-2*bc)<q(20)*lo,
      ac-rho2==143, 80+2*13+62==168,
      2**57*(2*q(143)+2*q(168))<q(84),
      F(4,1)*F(".126")/16<F(".5"),
      F(".85")-F(".01")-6*da/16 > F(".8"),
      (1/F(".8")+2/F(".8")+4/(3*F(".8")))<6)
negative("all disks safe by total annular area",
         256*64*q(58) < lo*q(19)*q(rho2+100+790))
check("motion costs", 2*hi*3**2 < 64,
      1+8*q(60)+q(2) < 2, 2+q(2) < 3, 4*hi*F("1.415")<20,
      160**2*(50*q(200)+64*q(190))*2**60 < q(100),
      q(19)+q(100)+q(50)<q(17),
      3*q(19)+4*q(100)<3*q(17),
      50*q(17)+3*q(19)+4*q(100)+q(50)<53*q(17),
      4*q(17)+2*q(50)+3*q(19)<5*q(17),
      21*(30*q(17)+q(50))+210*q(100)<1000*q(17)<1)
negative("use global conflict bound on smallest disks", 28000 > 3*28293+160)
check("bands",
      F("1.5")*ga-(F("1.5")*ga)**3/6 > F("1.49")*ga,
      4*da+4*da**2+rr**2 < F("2.98")*(1-2*da)*rr*ga,
      ((q(21)+q(84))*rr+q(79)*da**2+F("1.01")*q(58-35)*rr)*16 < F(".126")*da,
      6*F(".126")<1, 2*F(".126")/F(".8")<F(".34"),
      2**30*16*rr<F(".01"), 2**30*2*da+100*da<ga/4,
      256*20*(q(6)+q(Rv)+q(D2))+q(53)+q(62000)<81,
      100585*81+2**34*q(28000)<lo*1800**2,
      1800+9+1<1900,
      2*(6*2**16+2)**2 < 2**39, q(6+57)*2**39==q(24),
      7*256*64*q(6)*(q(24)+q(Rv)+q(D2))+7*(q(53)+q(62000))+2**34*q(28000)<lo/4096,
      2*F(2,1)**(-80)<F(".2")/16**2)
negative("halve the outer growth in family one", 2*q(13)**2 < F(".725")**2*q(13)**2)
negative("only one generation of temporary fillings", 2*q(14)*rr*16<F(".126")*da)
negative("global area for local spindle", 7*81 < lo/4096)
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
check("column enumeration", F("1.415")*F(5, 8) < 1-q(24),
      1/F("1.414")+q(25)<F(3, 4), 1-F(3, 4)**2>F(5,8)**2,
      2*F("1.415")+q(24)<3, 3*F(4,5)+F(1,2)<3,
      20*(F(3,2)+q(25))<31, 2*(4+4)==16)
negative("insufficient slot count", 20*F(3,2)+20*q(25) <= 30)
check("radial certificate", 12*hi<38,94*q(22)<29*q(20),
      (F(3,4)-F(33,16)*q(20))**2>F(11,20),
      F(4*8192-1,2**26)/hi>162*q(20),
      F(5,8)-F(4,5)*F(3,4)==F(1,40),
      2*120**2>160**2, 120+30+1==151<162,
      38+2*logu==2*energy+90)
b = 66+4*logu
z_bound = 41+4*b+2*ceil_log(b)
check("transfer", b==1545630<2**21, z_bound==6182603<2**23)
negative("next tower",z_bound < 2**22)
print("Exact checks",sum(counts.values()),"groups",len(counts),
      "negative controls",len(rejected))
print("Successful readings",readings,"proper and repeated words",words)
print("Families",(rho1,t1,D2),(rho2,t2),"r and Rv",r,Rv)
print("Labels, entropy, mean depth upper bounds",depths)
print("Exponents",hstar,energy,logu,"strict upper bound for log2 Z",z_bound)
