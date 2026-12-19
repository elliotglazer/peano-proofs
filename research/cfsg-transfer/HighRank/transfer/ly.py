"""Lyons centralizer, orders and degrees. No table or ambient order input.
The forty-two directions are indexed by class labels. A prime on a label
denotes the second integer coordinate of a quadratic value.
"""
from pathlib import Path
import json
from math import prod
from itertools import combinations_with_replacement
from placements import (Q, require, reject, integral, tr, dot, mul, inverse,
                        null, check_basis, placements)

# label, centralizer order, coordinate of the involution product count.
LOCAL = [
    ("2", 39916800, 34650),
    ("3A", 2694384000, 340200),
    ("3B", 174960, 2970),
    ("4", 20160, 840),
    ("5A", 2250000, 11250),
    ("5B", 3750, 500),
    ("6A", 120960, 2520),
    ("6B", 2160, 330),
    ("6C", 324, 108),
    ("7", 168, 84),
    ("8A", 480, 120),
    ("8B", 96, 48),
    ("9", 54, 36),
    ("10A", 3600, 450),
    ("10B", 50, 50),
    ("11", 66, 0),
    ("11'", 66, 0),
    ("12A", 288, 108),
    ("12B", 72, 48),
    ("14", 168, 84),
    ("15A", 2250, 450),
    ("15B", 90, 90),
    ("15C", 75, 75),
    ("18", 18, 18),
    ("20", 40, 40),
    ("21", 42, 42),
    ("21'", 42, 0),
    ("22", 22, 0),
    ("22'", 22, 0),
    ("24A", 24, 24),
    ("24B", 24, 24),
    ("24B'", 24, 0),
    ("25", 25, 25),
    ("28", 28, 28),
    ("30A", 90, 90),
    ("30B", 90, 90),
    ("33", 33, 0),
    ("33'", 33, 0),
    ("40", 40, 40),
    ("40'", 40, 0),
    ("42", 42, 42),
    ("42'", 42, 0),
]
NAMES = [x[0] for x in LOCAL]
COUNT = [x[2] for x in LOCAL]
H = LOCAL[0][1]
QUADRATIC = {"11":(-11,-1), "21":(21,1), "22":(-11,-1), "24B":(24,0),
             "33":(-11,-1), "40":(40,0), "42":(21,1)}
ORDER = [j-1 for j in [1,9,10,2,3,4,5,6,7,11,12,13,8,14,15,16,19,17,32,18,20,21,22,27,23,24,26,29,30,25,28,31,33,34,35,36,37,38,39,40,41,42]]
N = 42


def gram():
    G = [[0]*N for _ in range(N)]
    for i,(name,h,t) in enumerate(LOCAL):
        if name.endswith("'"):
            require(name[:-1] in QUADRATIC and t==0, "second coordinate")
        elif name in QUADRATIC:
            disc,s = QUADRATIC[name]
            m = abs(disc)
            require(LOCAL[i+1]==(name+"'",h,0), "quadratic pair")
            G[i][i] = Q(h*(m+s*s),2*m)
            G[i+1][i+1] = Q(2*h,m)
            G[i][i+1] = G[i+1][i] = Q(-s*h,m)
        else:
            G[i][i] = h
    return [integral(r) for r in G]


def congruences():
    out = []

    def block(labels,*tests):
        indices = [NAMES.index(s) for s in labels.split()]
        for m,*r in tests:
            a = [0]*N
            for j,x in zip(indices,r,strict=True):
                a[j] = x
            out.append((m,a))

    # Prime two.
    block("2 4 8A 8B", (4,-1,1,0,0), (8,1,1,-2,0), (16,1,-1,-1,1))
    block("3A 6A 12A 24A", (16,-1,1,0,0), (64,3,1,-4,0), (128,11,1,4,-16))
    block("3B 6B 6C 12B 24B 24B'", (4,-1,1,0,0,0,0), (2,0,1,1,0,0,0),
          (8,1,1,0,-2,0,0), (16,1,1,4,6,4,0), (8,-1,1,0,0,0,-4))
    block("5A 10A 20 40 40'", (4,-1,1,0,0,0), (8,1,1,-2,0,0),
          (16,1,1,2,-4,0), (8,-1,1,0,0,-4))
    block("7 14 28", (4,-1,1,0), (8,1,1,-2))
    for t in ("5B 10B","9 18","11 22","11' 22'","15A 30A","15B 30B",
              "21 42","21' 42'"):
        block(t,(2,1,-1))

    # Prime three.
    block("3A 3B 9", (27,-1,1,0), (81,-37,1,36))
    for t in ("2 6A 6B","4 12A 12B","5A 15A 15B","10A 30A 30B"):
        block(t,(3,-1,1,0),(9,1,-2,1))
    block("2 6A 6B 6C 18", (27,8,-6,-3,1,0), (81,8,3,-3,1,-9))
    for t in ("5B 15C","8A 24A","8B 24B","11 33","11' 33'"):
        block(t,(3,-1,1))
    for t in ("7 21 21'","14 42 42'"):
        block(t,(3,-2,2,1))

    # Prime five.
    block("5A 5B 25", (25,-1,1,0), (5,-1,0,1))
    block("2 10A 10B", (5,-1,1,0), (25,1,-2,1))
    block("3A 15A 15C", (25,-1,1,0), (125,-31,1,30))
    for t in ("3B 15B","4 20","6A 30A","6B 30B","8A 40"):
        block(t,(5,-1,1))

    # Seven and eleven.
    for t in ("2 14","4 28"):
        block(t,(7,-1,1))
    for t in ("3A 21 21'","6A 42 42'"):
        block(t,(7,-2,2,1))
    for t in ("2 22 22'","3A 33 33'"):
        block(t,(11,-2,2,-1))
    return out


def compute(raw):
    G = gram()
    first = [int(not x.endswith("'")) for x in NAMES]
    rules = congruences()
    F,b,U,index = check_basis(raw,G,first,rules)
    require(index==2**46*3**29*5**15*7**4*11**2, "index checksum")
    print("conditions",len(rules),"index",index)
    print("norms",*(r[i] for i,r in enumerate(F)))
    sizes,ans = placements(F,b,ORDER)
    require(len(ans)>0, "no placements")
    print("placements",*sizes)
    return G,U,ans


def read():
    return json.loads((Path(__file__).parent/"ly-basis.json").read_text(encoding="utf8"))


def degree_columns(A):
    return [[v[j] for v in A] for j in range(N)]


def min_norm(cols,forced):
    # A basis of the homogenized solutions has the constant variable
    # last. It projects nontrivially if and only if the system is consistent.
    n = len(cols[0])
    rows = [v+[0] for v in cols]
    rows += [[int(i==j) for i in range(n)]+[-d] for j,d in forced.items()]
    R = null(rows)
    if not any(R[-1]):
        return None
    i = next(i for i,x in enumerate(R[-1]) if x)
    b = [r[i]/R[-1][i] for r in R[:-1]]
    ker = [[x-b[j]*t for x,t in zip(r,R[-1])][:i]+
           [x-b[j]*t for x,t in zip(r,R[-1])][i+1:] for j,r in enumerate(R[:-1])]
    if not ker[0]:
        return b
    KT = tr(ker)
    inv,_ = inverse(mul(KT,ker))
    coef = [dot(r,b) for r in mul(inv,KT)]
    z = [x-dot(r,coef) for x,r in zip(b,ker)]
    require(all(dot(r,z)==0 for r in KT), "minimum")
    require(all(dot(r,z+[1])==0 for r in rows), "degree equations")
    return z


def valid_degree(order,x):
    return bool(x and x==int(x) and order%int(x)==0)


def assess(G,U,B):
    X = mul(B,tr(U))
    require(mul(tr(X),X)==G,"untransformed Gram")
    active = [i for i,v in enumerate(X) if v[0]]
    cols = degree_columns(X)
    R = null([[r[i] for i in active]+[-t] for r,t in zip(cols,COUNT,strict=True)])
    require(len(R[0])==3,"dimension")
    L = R[-1]
    T = {i:X[i][0]**2 for i in active}
    C = dict(zip(active,R[:-1],strict=True))

    def product(a,b):
        return [a[i]*b[j]+(a[j]*b[i] if i!=j else 0)
                for i,j in combinations_with_replacement(range(len(a)),2)]

    # Coefficients on products of the three homogeneous parameters.
    equations = []
    for v in tr(B):
        I = [i for i,x in enumerate(v) if x]
        if len(I)!=3 or any(i not in C for i in I):
            continue
        row = [Q(0)]*6
        for i in I:
            a,b = [C[j] for j in I if j!=i]
            row = [x+v[i]*T[i]*y for x,y in zip(row,product(a,b))]
        equations.append(row)
    Z = null(equations)
    ll = [dot(product(L,L),v) for v in tr(Z)]
    info = (len(B),len(active),len(equations),len(ll))
    if not any(ll):
        return info+("zero scale",),None
    pivot = next(i for i,w in enumerate(ll) if w)
    ratios = {}
    for i in active:
        h = [dot(product(C[i],L),v) for v in tr(Z)]
        q = h[pivot]/ll[pivot]
        if all(x==q*y for x,y in zip(h,ll)):
            ratios[i] = q
    require(0 in ratios and ratios[0]>0,"unforced order")
    size = H**2*ratios[0]
    require(size==int(size),"nonintegral order")
    size = int(size)
    info += (size,len(ratios))
    if any(not q for q in ratios.values()):
        return info+("forced zero",),None
    forced = {i:T[i]*ratios[0]/q for i,q in ratios.items()}
    for x in forced.values():
        if not valid_degree(size,x):
            return info+("degree",str(x)),None
    d = min_norm(cols,forced)
    if d is None:
        return info+("inconsistent degrees",),None
    slack = size-dot(d,d)
    if slack<0:
        return info+("excess",str(-slack)),None
    require(slack==0,"unresolved positive remainder")
    for x in d:
        if not valid_degree(size,x):
            return info+("minimal degree",str(x)),None
    require(all(dot(v,d)==0 for v in cols),"degree column")
    require(d[0]==1,"principal")
    result = sorted([[abs(int(x))]+[y if x>0 else -y for y in r]
                     for x,r in zip(d,X,strict=True)])
    return info+("survives",),result


def residual(rows):
    size = sum(row[0]**2 for row in rows)
    require(size==2**8*3**7*5**6*7*11*31*37*67, "factorization")
    primes = (31,37,67)
    for r in primes:
        a,b = [j for j in primes if j!=r]
        options = [(m,d) for m in (1,a,b,a*b) for d in range(1,r)
                   if (r-1)%d==0 and size%(r*m*d)==0 and size//(r*m*d)%r==1]
        print("Sylow",r,options)
        require(options=={31:[(1,6),(37,1)],37:[(1,18)],67:[(1,22)]}[r],
                "normalizer options")
        e = options[0][1]
        residue = [row[0]%r for row in rows]
        cost = sum(s*(r-s) for s in residue)
        require(cost==r*(r-1),"Fourier bound")
        require(set(residue)<={0,1,r-1,r-e},"residues")
        special = [v for v,x in zip(rows,residue) if x==r-e]
        require(len(special)==(r-1)//e and all(v==special[0] for v in special),
                "period rows")
        print("Fourier",r,cost,"exceptional degrees",*(v[0] for v in special))


def main():
    raw = read()
    G,U,S = compute(raw)
    answers = []
    for i,B in enumerate(S,1):
        result,table = assess(G,U,B)
        print(i,*result)
        if table:
            answers.append(table)
    require(len(answers)==1, "survivors")
    rows = answers[0]
    print("degree norm",sum(v[0]**2 for v in rows),"rows",len(rows))
    residual(rows)
    bad = [r[:] for r in raw]
    bad[0][0] *= 2
    reject(compute,bad)
    bad = [r[:] for r in S[0]]
    bad[0][0] += 1
    reject(assess,G,U,bad)
    reject(residual,rows[:-1])
    reject(placements,[[1]],[2],[0])
    print("negative checks 4")
    print("degree",*NAMES)
    for row in rows:
        print(*row)


if __name__ == "__main__":
    main()
