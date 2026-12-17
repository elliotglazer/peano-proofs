"""Exact arithmetic for the averaging and latitude argument (Python 3.9+).
Run with the original record.json. The linked Stage 2 review checks
the input certificate; this program checks the further constants only.
"""

import collections
from fractions import Fraction as F
from hashlib import sha256
import json
from math import factorial, isqrt
from pathlib import Path
import sys

PIN = "7eb5fea24aa9d011316a80be6042d9242eff58a803b859dba8fe5a98a7434abb"


def check(condition, label):
    if not condition:
        raise ValueError(label)


def upper_sqrt(q):
    """Strict upper bound with denominator 10^10."""
    check(q >= 0, "square root")
    return F(1 + isqrt((q * 10**20) // 1), 10**10)


def scale_leg(m, a, L):
    """Return (2m)^L P_l(a/m), l=0,...,L, using only integers."""
    y = [1, 2*a]
    for l in range(1, L):
        num = 2*(2*l+1)*a*y[-1] - 4*l*m*m*y[-2]
        check(num % (l+1) == 0, "Legendre integrality")
        y.append(num//(l+1))
    return [v*(2*m)**(L-l) for l, v in enumerate(y)]


def latitude(obj, gamma, m=128):
    D = obj["den"]
    bd = obj["background"][1][0]
    radii = obj["radii"]
    n = len(radii)
    q = obj["deriv"]
    L = len(q)-1
    check(all(len(x) == n+2 for x in q) and len(bd) == n+3, "columns")
    base = (2*m)**(L+1)
    grid = []
    for a in range(-m, m+1):
        p = scale_leg(m, a, L+1)
        grid.append([p[1]] + [u-v for u,v in zip(p[2:],p)])
    check(all(len(t) == L+1 for t in grid), "primitive lengths")
    A = C = B = ordinary = unrestricted = F(0)
    uncentred = F(2*bd[-2],D) - gamma
    for i, r in enumerate(radii):
        sq = F(sum((2*l+1)*v[i]**2 for l,v in enumerate(q)), D*D)
        ordinary += upper_sqrt(sq)
        h = [sum(v[i]*y for v,y in zip(q,t)) for t in grid]
        values = [m*(b-a) for a,b in zip(h, h[1:])]
        check(sum(values) == 2*m*base*q[0][i], "mean telescoping")
        beta = [1 if 4*r*r*(m*m-max(a*a,(a+1)**2)) >= 10**6*m*m else 2
                for a in range(-m,m)]
        A += F(sum((s*t) for s,t in zip(beta,values)), 4*m*base*D)
        C += F(sum(s*abs(t) for s,t in zip(beta,values)), 4*m*base*D)
        res = sq - F(sum(x*x for x in values), 2*m*(base*D)**2)
        B += upper_sqrt(F(sum(s*s for s in beta),8*m)*res)
        unrestricted += F(sum(abs(t) for t in values), 2*m*base*D)
        uncentred += F(q[0][i],D)
    displacement = abs(A + F(2*bd[-2],D) - gamma)
    rate = C + B + displacement
    # The same estimate without the latitude pairs would fail.
    check(unrestricted + abs(uncentred) > F(".37"), "control without chords")
    check(ordinary < F(".481") and rate < F(".28"), "chord bound")
    check(C+B+ordinary+abs(A + F(2*bd[-2],D)) < 2, "unit remainder")
    for name, x in (("ordinary L2", ordinary), ("centred residual", displacement),
                    ("mean absolute", C), ("variation", B), ("complete rate", rate),
                    ("control lower",unrestricted + abs(uncentred))):
        print(name, "floor billionths", x*10**9//1)


def data(obj):
    D = obj["den"]
    radii = obj["radii"]
    n = len(radii)
    V, tail, v = obj["V"], obj["tailV"], obj["deriv"]
    w = obj["background"][1][0]
    B, G = obj["B"], obj["G"]
    gamma = F(obj["cosine"], D)
    check(n==18 and D==10**12 and len(V)==len(v)==135 and len(tail)==2, "format")
    check(not any(obj["z"]) and not obj["lower"], "Stage 2")
    check(obj["background"][0]==123400, "background")
    check(0<obj["lam"]<4*D and 0<gamma<F(".004"), "unit and cosine")
    u = sum(max(abs(M[i][n]) for M in V+tail) for i in range(n))
    check(2*(u+abs(w[n]))<80*D, "unit Gram cross entries")
    latitude(obj, gamma)
    # Scalar coefficients in stored integer units.
    d = collections.defaultdict(int)
    d[1000] = obj["lam"]
    K = 1241*(D//10000) - B[n][n]
    K -= 2*sum(w[:n+1]) - w[-1] + (5000*w[-1]+616)//617
    for i,r in enumerate(radii):
        d[r] += 2*w[i] - 2*B[i][n] - G[i]
    for *triangle,s,c in obj["upper"]:
        d[s] -= c
    for typ,sites,edges,c in obj["cuts"]:
        check(typ in (1,3),"cut")
        if typ==1:
            d[sites[0]] -= c
        else:
            K -= c
            d[sites[0]] += c
            for j,a in enumerate(edges):
                d[a] += (-c if j==2 else c)
    for typ,s,c in obj["linear"]:
        check(typ in (1,2),"linear")
        d[s] -= c if typ==1 else -2*c
        if typ==2:
            K -= c
            d[2*s] -= c
    R = radii + [1000]
    check(len(set(R))==19 and min(R)==48, "radii")
    even,odd = tail
    for i,r in enumerate(R):
        for j,s in enumerate(R):
            plus, minus = even[i][j]+odd[i][j], even[i][j]-odd[i][j]
            check(plus%2==minus%2==0,"even parity")
            d[abs(r-s)] -= plus//2
            d[r+s] -= minus//2
    K += d.pop(0)
    check(K==48250630394 and min(d)>0, "constant term")
    excess = K + obj["cosine"] + sum(d.values()) - D
    excess -= sum(map(sum,V[0])) - sum(map(sum,even))
    check(excess==10479265, "origin")
    print("constant and origin excess", K, excess)
    scalar = sum(F(1000*abs(c), s*D) for s,c in d.items())
    square = sum(F((2*l+1)*abs(c-tail[l%2][i][j])*10**6,D*R[i]*R[j])
                 for l,M in enumerate(V) for i,row in enumerate(M) for j,c in enumerate(row))
    cross = sum(F((2*l+1)*abs(c)*1000,D*r)
                for l,q in enumerate(v) for c,r in zip(q,R))
    angle = F(sum((2*l+1)*q[-1]*(1+l*(l+1)//2) for l,q in enumerate(v)),D)
    low = 0
    for l,q in enumerate(v):
        b = 1+l*(l+1)//2
        low += F((2*l+1)*b*(sum(map(abs,q[:-1])) + (1+b)*q[-1]), D)
    small = F(sum((2*l+1)*(sum(map(abs,q[:-1]))+2*q[-1]) for l,q in enumerate(v)),D)
    E,O = (F(sum((2*l+1)*v[l][-1] for l in range(i,len(v),2)),D) for i in (0,1))
    check(E==F(".038777820464") and O==F(".045687400404"), "parity")
    check(F(K,D)-O-gamma**2/(4*(O-E))>F(".0022"), "phase reserve")
    for name,x,r in zip(("scalar","square","cross","angle","low","small"),
                        (scalar,square,cross,angle,low,small),
                        (6,52015,F(31,4),F(7,4),2671,4)):
        print(name,"floor millionths",x*10**6//1)
        check(x<r,name)



def margins():
    a = F(2,25)
    w0 = a/10
    wmax = 11*w0
    H = 2**21
    T = 2**15
    M = 134*135
    small = F(1,H)
    eta = F(1,2**64)
    check(sum(F(2,(2*i+1)*3**(2*i+1)) for i in range(2)) > F(".69"), "log 2")
    check(F("1.048")**2 < F("1.1") and 33*a*F("1.048")*F(".69")>F("1.9"), "length")
    check(sum(F("1.9")**i/factorial(i) for i in range(6))>F("6.5") and
          F("6.5")**2 > 42, "support")
    check(F(11,7)+a/(1-2*a)==F(5,3), "log tangent")
    check(F(".28")*F(5,3)+2*F(".0456") < F(".0456")/a, "absorption")
    check(F(".22")**2<2*wmax,"negative sinc")
    r=F("4.45")
    check(4*sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(4) for k in (2,3)) >
          F("3.14"), "pi lower")
    check(1 < r*(3*F("3.14")/2-r) and 1 < F(".22")**2*(1+r*r), "first minimum")
    check((F(7,8)*F(".22")-F(1,8)+eta)/(F(".22")-small)<F(".31"), "high mass")
    hh = small**2*w0/(2-2*a)
    r0 = T*F(48,1000)
    check(1-M/r0**2>1/F("1.01")**2 and 1-M/F(511)**2>1/F("1.04")**2,
          "wave amplitudes")
    check(2*M*F("1.04")/511**3 < F(".001"), "third derivative")
    check(1+F("1.04")/512 < F("1.01"),"middle amplitude")
    check(1+F("1.01")/T < F("1.001") and F("1.01")/(1-small)<F("1.02"),
          "high amplitude")
    low = hh*512**2*(2*2671+F(".004"))/6
    mid = hh*T**2*(2*F("1.001")*4+F(".004"))/6
    check(max(low,mid) < F(".000002"),"low correction")
    check(6+2*F("1.01")*F("1.001")*F(31,4)+F("2.001")*F("1.02")*F(7,4)<26,
          "high cross terms")
    check(F("1.01")**2*52015<54000, "high square terms")
    def loss(t):
        return F(26,t)+F(54000,t*t)
    near = F(".28")*w0*small/(2*(1-2*a))
    check(near*T+F(".000002")<F(".000023"), "small net")
    check(near*H+loss(T)<F(".0022"), "medium net")
    check(F(".00456")-F(".0022")+loss(H)<F(".00238"), "large net")
    debit = F(".761")*eta*2**54*wmax + 80*upper_sqrt(eta)+6*eta
    final = F(".1241")+F(".000023")+F(".31")*F(".00238")+debit
    print("ceil billionths for direct error and final bound",
          -((-debit*10**9)//1), -((-final*10**9)//1))
    check(final < F(1,8), "density contradiction")
    check(8*F(1,2**67)==eta and F(1,2**67)>F(1,32*2**63), "transfer accuracy")
    check((63+10)*14==1022<2**10,"graph size")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 -I -B check_latitude.py PATH_TO_RECORD_JSON")
    raw = Path(sys.argv[1]).read_bytes()
    check(sha256(raw).hexdigest() == PIN,"data hash")
    data(json.loads(raw))
    margins()
    print("latitude stability checks passed")

