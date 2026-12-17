"""Independent finite verifier for an eight-chromatic graph in three dimensions.

The sole input is K. T. Wong's unmodified eight.json from arXiv:2612.19123v2.
See SOURCES.md for attribution and notes on how the bounds are proved.
Only standard library integer and rational arithmetic is used.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
from pathlib import Path
import json

PIN = "9973c2746544f640ddfa32d7ad7e22c0cdd6e5406407a961da947af81b47204b"


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def psd(matrix):
    """Eliminate one index at a time by exact rational congruences."""
    a = [[Q(x) for x in row] for row in matrix]
    check(a == [list(r) for r in zip(*a)], "asymmetry")
    while a:
        row = a.pop()
        p, v = row[-1], row[:-1]
        check(p >= 0 and (p or not any(v)), "PSD pivot")
        a = [[x-(u*y/p if p else 0) for x, y in zip(r[:-1], v)]
             for u, r in zip(v, a)]


def ceil_rational(q):
    return -((-q.numerator)//q.denominator)


def sqrt_lower(x, unit):
    return isqrt((x.numerator*unit**2)//x.denominator)


def rows(data):
    """All masks, with no distance restrictions. Charge the single bad edge."""
    coef = Counter()
    mass, cost, masks = Q(0), Q(0), 0
    for j,row in enumerate(data):
        sites = [[Q(x) for x in p] for p in row['vertices']]
        n = len(sites)
        pairs = list(combinations(range(n),2))
        A, B, w = row["A"], row["B"], Q(row["w"])
        check(w >= 0 and len(A)==n and len(B)==len(pairs), "mask format")
        check(all(len(p)==3 for p in sites) and row.get('scale2',1)==1, "coordinates")
        dist = [sum((x-y)**2 for x,y in zip(sites[i],sites[h])) for i,h in pairs]
        check(min(dist)>0, "distinct sites")
        for d,c in zip(dist,B):
            coef[d] -= w*c
        mass += w*sum(A)
        for mask in product((0,1),repeat=n):
            masks += 1
            val = sum(a*v for a,v in zip(A,mask))
            val += sum(c*mask[i]*mask[h] for (i,h),c in zip(pairs,B))
            if val < 0:
                check(j==0 and n==2 and dist[0]==1 and mask==(1,1) and val==-1,
                      "unpaid Boolean deficit")
                cost += w
    print("Boolean tables",len(data),"masks",masks,"unit cost",cost)
    return coef,mass,cost


def legendre(t, stop):
    """Return P_0,...,P_24, then bounds at 25,...,stop and all later orders."""
    check(abs(t)<1, "interior angle")
    v = [Q(1), t]
    for n in range(1,stop):
        v.append(((2*n+1)*t*v[-1]-n*v[-2])/(n+1))
    energy = v[-1]**2+(v[-2]-t*v[-1])**2/(1-t*t)
    grid = 2**40
    cap = [Q(ceil_rational(abs(x)*grid),grid) for x in v[25:]]
    cap.append(Q(sqrt_lower(energy,grid)+1,grid))
    return v[:25]+cap


def beta(a, m):
    """Integral of P_m against the a-th Bernstein density of degree 3.
    Expand Rodrigues' formula after t = 2x - 1."""
    return sum((-1)**(m-i)*comb(m,i)*comb(m+i,i)*
               Q(factorial(a+i)*factorial(4),factorial(a)*factorial(i+4))
               for i in range(m+1))


def blocks(s, coef, mass, cost, stop=128):
    r = tuple(Q(t) for t in s['R'])
    n = len(r)
    ids = range(n)
    d = s['scale']
    w = Q(s['w'])
    check(n==11 and len(set(r))==11 and min(r)>0 and 1 not in r, "shell radii")
    check(s['degree']==3 and d>0 and w>0, "shell scale")
    U = s['upper']
    V = s['lower']
    F = s['occ_single']
    X = s['vac_mixed']
    Y = s['occ_empty']
    for family in (U,V,F,X,Y):
        check(len(family)==4, "degree")
        for mat in family:
            check(len(mat)==n and all(len(row)==n and min(row)>=0 for row in mat),
                  "Boolean multiplier")
    check(len(s['tau'])==n and max(s['tau'])<0, "trace multiplier")
    check(len(s['joint0'])==n+1, "tangent size")
    W = {int(k):v for k,v in s['jointW'].items()}
    penalty = 0
    for m,A in W.items():
        check(1<=m<=7 and len(A)==n+1, "unit shell")
        psd(A)
        penalty += 2*(2*m+1)*sum(abs(v) for v in A[-1][:-1])
    # Store each chord and role as a signed atom before collecting modes.
    terms = [[[] for j in ids] for i in ids]
    def angle(i,j,k):
        return (r[i]**2+r[j]**2-k**2)/(2*r[i]*r[j])
    T = s['T']
    for i,j in product(ids, repeat=2):
        check(T[i][j]==T[j][i], "unit chord symmetry")
        if T[i][j]:
            terms[i][j].append((Q(T[i][j]),angle(i,j,Q(1))))
            penalty += abs(T[i][j])
    # sigma is the amount actually supplied at each shell.
    sigma = [0]*n
    demand = Counter()
    for i,j,h,b in s['triplets']:
        check(i in ids and j in ids and h in ids, "role index")
        demand[tuple(sorted((i,j,h)))] += b
        for u,v in [(i,j),(j,i)]:
            terms[u][v].append((Q(b,2),angle(i,j,r[h])))
    for i,j,h,b,c,z in s['trifund']:
        check(i in ids and j in ids and h in ids and min(b,c,z)>=0, "supply index")
        demand[tuple(sorted((i,j,h)))] -= b+c+z
        sigma[i] += b
        sigma[j] += c
        sigma[h] += z
    check(max(demand.values())<=0, "triangle supplies")
    lookup = {t:None for row in terms for entries in row for _,t in entries}
    for t in lookup:
        lookup[t]=legendre(t,stop)
    for i in ids:
        for m in range(25,stop+2):
            cap = sum(abs(c)*lookup[t][m] for L in terms[i] for c,t in L)
            check(cap<=-s['tau'][i], ("mode dominance",m,i,cap))
    # Work in units 1/d, forming the signed moment matrix before symmetrizing.
    rho = w/d
    prods = Counter()
    for m in range(25):
        raw = [[sum(c*lookup[t][m] for c,t in terms[i][j]) for j in ids] for i in ids]
        for i in ids:
            raw[i][i] -= s['tau'][i]
        if m<=3:
            for a in range(4):
                factor = beta(a,m)
                for i,j in product(ids,repeat=2):
                    h = U[a][i][j]-X[a][i][j]
                    raw[i][j] += factor*(h-V[a][i][j]+F[a][i][j]-Y[a][i][j])
                    prods[(m,)+tuple(sorted((r[i],r[j])))] -= rho*(2*m+1)*factor*h
        if m in W:
            radii=r+(Q(1),)
            for i,j in product(range(n+1),repeat=2):
                if i<n and j<n:
                    raw[i][j] += W[m][i][j]
                prods[(m,)+tuple(sorted((radii[i],radii[j])))] -= rho*(2*m+1)*W[m][i][j]
        mat=[[Q(raw[i][j]+raw[j][i],2) for j in ids] for i in ids]
        if m==0:
            a,*z=s['joint0']
            mat = [[a]+z]+[[q]+v for q,v in zip(z,mat)]
        psd(mat)
    mass += rho*s['joint0'][0]
    lin = [2*s['joint0'][i+1]+s['tau'][i]-sigma[i] for i in ids]
    for a,i,j in product(range(4),ids,ids):
        both = X[a][i][j]+Y[a][i][j]
        mass += rho*both
        lin[i] += both-F[a][i][j]
        lin[j] += Y[a][i][j]
    for t,c in zip(r,lin):
        coef[t*t] += rho*c
    cost += rho*penalty
    print("Legendre arguments",len(lookup),"PSD orders 0..24, dominance through",stop,"and energy tail")
    print("raw unit debit",Q(penalty,d),"weighted total",cost)
    return {k:c for k,c in coef.items() if c},{k:c for k,c in prods.items() if c},mass,cost


def read(path):
    raw=path.read_bytes()
    check(sha256(raw).hexdigest()==PIN, "certificate hash")
    data=json.loads(raw)
    check(len(data["harmonics"])==1 and len(data["rows"])==17,"blocks")
    a,p,B,C=blocks(data["harmonics"][0],*rows(data["rows"]))
    phi=sum(a.values())+sum(c for (m,u,v),c in p.items() if m==0)
    lam=Q(data["lam"])
    print("profile",len(a),len(p),"B",B,"Phi",phi,"lambda",lam)
    check(phi+lam>1 and (B+lam)/(phi+lam)==Q(57,400) and 0<C<90,"density inversion")
    check((phi+lam)/2800>C*Q(1,252000) and 252000<2**18,"periodic gap")
    return a,p,lam


# Work in radians. Every profile coefficient is accumulated at its exact
# squared distance first. These fixed-point calculations are enclosed in the note.
BITS = 160
SCALE = 1 << BITS
ROOT = 13
NODE = 1 << 20


def oddfactor(x):
    return prod(range(1,x+1,2))


def series_table(n):
    return [(-1)**j*SCALE//(factorial(j)*2**j*oddfactor(2*j+2*n+1))
            for j in reversed(range(25))]


JTABLE = [series_table(n) for n in range(8)]
COSTABLE = [(-1)**j*SCALE//factorial(2*j) for j in reversed(range(25))]


def poly(c,z,b):
    value = c[0]
    for y in c[1:]:
        value = y+((value*z)>>b)
    return value


def multipliers(t, m):
    """SCALE times the approximations to j_0(t/SCALE),...,j_m(t/SCALE)."""
    z=t*t
    if t<SCALE:
        vals=[]
        for i in range(m+1):
            g=poly(JTABLE[i],z,2*BITS)
            for j in range(i):
                g=g*t >> BITS
            vals.append(g)
        return vals
    check(t<=SCALE<<ROOT, "trigonometric reduction")
    s=poly(JTABLE[0],z,2*(BITS+ROOT))*t >> (BITS+ROOT)
    c=poly(COSTABLE,z,2*(BITS+ROOT))
    for _ in range(ROOT):
        s,c=(s*c)>>(BITS-1),(c*c-s*s)>>BITS
    vals=[s*SCALE//t]
    if m:
        vals.append((vals[0]-c)*SCALE//t)
    for l in range(1,m):
        vals.append((2*l+1)*vals[-1]*SCALE//t - vals[-2])
    return vals


def profile(a,p,lam):
    check(max(a)<=4 and min(a)>0 and max(m for m,r,s in p)<=7,"radial range")
    Y=4096
    index={}
    order=[]
    def slot(t2,m):
        if t2 not in index:
            index[t2]=len(order)
            order.append(m)
        j=index[t2]
        order[j]=max(order[j],m)
        return j
    direct=[(slot(t,0),int(c*SCALE)) for t,c in a.items()]
    paired=[(slot(r*r,m),slot(s*s,m),m,int(c*SCALE)) for (m,r,s),c in p.items()]
    # D2 is the global curvature bound. For positive x the second
    # bound is (A x^2 + B x + C)/x^3.
    d2=A=B=C=tail=Q(0)
    for t,c in a.items():
        v=abs(c)
        low=Q(sqrt_lower(t,2**30),2**30)
        d2+=v*t/3
        A+=v*(low+Q(1,2**30))
        B+=2*v
        C+=2*v/low
        tail+=v/(low*Y)
    for (m,r,s),c in p.items():
        check(600<=min(r,s)*Y and max(r,s)<=2,"large-argument threshold")
        v=abs(c)
        d2+=v*(r*r+s*s)/3
        A+=v*(r+s)
        B+=2*v
        C+=2*v/max(r,s)
        tail+=4*v/(r*s*Y**2)
    check((1+Q(13,600))**7<2 and tail<lam,"far tail")
    check(sum(map(abs,a.values()))+sum(map(abs,p.values()))<256
          and len(a)+len(p)<1024,"node error budget")
    print("radial tail after",Y,"<",ceil_rational(tail*10**9),"/ 10^9")
    print("ceilings of D2, A, B, C",list(map(ceil_rational,(d2,A,B,C))))
    lengths=[sqrt_lower(t,SCALE) for t in index]
    def evaluate(i):
        ys=[multipliers(i*t//NODE,m) for t,m in zip(lengths,order)]
        direct_sum=sum(ys[j][0]*c for j,c in direct)
        pair_sum=sum(ys[j][m]*ys[k][m]*c for j,k,m,c in paired)
        return (direct_sum*SCALE+pair_sum)//(SCALE*SCALE) - (1<<(BITS-64))
    # Round upper bounds for curvature only, retaining a 32-bit fractional part.
    unit=1<<32
    L,M,N,Z=[ceil_rational(unit*c) for c in (A,B,C,d2)]
    lo=int(lam*SCALE)
    def fit(i,h,y,z):
        x=i//NODE
        cap=Z if not x else min(Z,((L*x+M)*x+N+x**3-1)//x**3)
        return (min(y,z)+lo)*8*NODE**2*unit >= cap*h*h*SCALE
    pending=[(0,Y*NODE,evaluate(0),evaluate(Y*NODE))]
    count=0
    while pending:
        i,j,y,z=pending.pop()
        if fit(i,j-i,y,z):
            count+=1
        else:
            check(j-i>1,"radial subdivision")
            mid=(i+j)//2
            value=evaluate(mid)
            pending.extend([(mid,j,value,z),(i,mid,y,value)])
    print("exact radial covering intervals",count)


if __name__=="__main__":
    profile(*read(Path(__file__).with_name("eight.json")))
    print("Periodic seven-label agreement > 1/252000. Order and heights <= 2^(2^448).")
