"""Exact coefficient tests for AxiomMath/CFSG's adjoint E7 in odd characteristic.
Matrices act on columns. Sparse keys are (row, column, exponent) in one parameter.
Reads the proposed intertwiner without importing any code from its generator."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import permutations, product
from math import comb, prod
from pathlib import Path
import json

R = 7
N = 133
Z = (0,)*R
E = [tuple(int(i == j) for j in range(R)) for i in range(R)]
I = {(c,c,0):1 for c in range(N)}
SOURCE = '71fcf7d9d9c36d2a944d5d576d15154c3a8585eca7bade0e419da4cc1fb65b3c'
C = (( 2, 0,-1, 0, 0, 0, 0),
     ( 0, 2, 0,-1, 0, 0, 0),
     (-1, 0, 2,-1, 0, 0, 0),
     ( 0,-1,-1, 2,-1, 0, 0),
     ( 0, 0, 0,-1, 2,-1, 0),
     ( 0, 0, 0, 0,-1, 2,-1),
     ( 0, 0, 0, 0, 0,-1, 2))


def need(test, msg):
    if not test:
        raise ValueError(msg)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def step(v,i,n):
    return v[:i] + (v[i]+n,) + v[i+1:]


def verify_roots(roots):
    S = set(roots)
    need(len(roots)==len(S)==126 and Z not in S and set(E)<=S,"root set")
    for v in S:
        need(len(v)==R and all(type(x) is int for x in v),"root coordinates")
        need(min(v)>=0 or max(v)<=0,"mixed signs")
        need(any(w!=0 for w in v),"zero root")
        if sum(map(abs,v)) > 1:
            s = 1 if sum(v)>0 else -1
            need(any(step(v,i,-s) in S for i in range(R)), "adjacent predecessor")
    reached = set(E)
    for i in range(126):
        nxt = {step(v,i,-dot(v,C[i])) for v in reached for i in range(R)}
        need(nxt<=S, "missing reflection")
        if nxt<=reached:
            break
        reached |= nxt
    need(reached==S, "extra root")
    def sign(t):
        return (-1)**sum(a>b for i,a in enumerate(t) for b in t[i+1:])
    det = sum(sign(P)*prod(C[i][j] for i,j in enumerate(P))
              for P in permutations(range(R)))
    need(det==2, "Cartan determinant")
    return S


def letter(i,s,index):
    # Direct translation of CFSG/Blueprint/Chevalley.lean 89--121.
    a = step(Z,i,s)
    opp = step(Z,i,-s)
    A = dict(I)
    for j in range(R):
        if C[j][i]:
            A[index[a],j,1] = abs(C[j][i])
    for v,j in index.items():
        if v==a:
            continue
        if v==opp:
            A[i,j,1] = 1
            A[index[a],j,2] = 1
            continue
        string = [s*(w[i]-v[i]) for w in index if step(v,i,w[i]-v[i])==w]
        for h in range(1,max(string)+1):
            w = step(v,i,s*h)
            if w in index:
                A[index[w],j,h] = comb(-min(string)+h,h)
    return A


def mul(A,B):
    rows = defaultdict(list)
    for (i,j,d),z in B.items():
        rows[i].append((j,d,z))
    out = defaultdict(int)
    for (i,k,d),x in A.items():
        for j,h,y in rows[k]:
            out[i,j,d+h] += x*y
    return {k:v for k,v in out.items() if v}


def times(A, s, degree=0):
    return {(i,j,d+degree):s*x for (i,j,d),x in A.items() if s*x}


def subst(A, sign, exp):
    need(type(sign) is int and sign in (-1,1), 'unit sign')
    out = defaultdict(int)
    for (i,j,d),x in A.items():
        need(type(x) is int, 'integer Laurent coefficient')
        out[i,j,d*exp] += x*(sign if d%2 else 1)
    return {k:v for k,v in out.items() if v}


def coeff(A,h):
    return {(i,j,0):x for (i,j,d),x in A.items() if d==h}


def matrices(records):
    need(len(records)==N, "operator count")
    def read(record):
        mat = {}
        for i,j,x in record:
            need(all(type(z) is int for z in (i,j,x)) and
                 0<=i<N and 0<=j<N and x and (i,j,0) not in mat,"entry")
            mat[i,j,0] = x
        return mat
    return list(map(read,records))

def check_action(D,G):
    # g D(v) = D(g v) g for every basis vector v, as polynomial matrices.
    for j in range(N):
        rhs = defaultdict(int)
        for (i,k,h),x in G.items():
            if k == j:
                for (r,c,d),y in D[i].items():
                    rhs[r,c,d+h] += x*y
        expected = mul({k:v for k,v in rhs.items() if v},G)
        need(mul(G,D[j]) == expected, f'equivariance at column {j}')


def series(X):
    need(set(d for i,j,d in X)=={0,1,2} and coeff(X,0)==I,'letter degrees')
    B = coeff(X,1)
    need(mul(B,B)==times(coeff(X,2),2) and not mul(mul(B,B),B),'divided powers')
    need(mul(X,subst(X,-1,1))==I, 'inverse')


def check_torus(X,Y,i,weights):
    n = mul(mul(X,subst(Y,-1,-1)),X)
    r = subst(n,1,0)
    for (j,k,d),v in r.items():
        need((j<R)==(k<R),'weight block')
        if k>=R:
            need(abs(v)==1 and weights[j]==step(weights[k],i,-dot(C[i],weights[k])),
                 'signed root reflection')
    need(sum(k>=R for j,k,d in r)==126, 'reflection column count')
    h = mul(n,subst(n,-1,0))
    need(all(type(x) is int for x in h.values()), 'torus coefficient type')
    need(h=={(j,j,dot(C[i],v)):1 for j,v in enumerate(weights)}, 'torus word')


def reject(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError("altered data accepted")


def verify(data):
    roots = list(map(tuple,data['roots']))
    check = verify_roots(roots)
    index = {v:i+R for i,v in enumerate(roots)}
    weights = [Z]*R + roots
    D = matrices(data['matrices'])
    for a,j in index.items():
        need(1 in {abs(x) for x in D[j].values()}, 'unit support')
        need(all(tuple(t-u for t,u in zip(weights[i],weights[c]))==a
                 for i,c,d in D[j]), 'root displacement')
    operators = 0
    for i in range(R):
        X,Y = (letter(i,s,index) for s in (1,-1))
        H = {(j,j,0):dot(v,C[i]) for j,v in enumerate(weights) if dot(v,C[i])}
        Epos = D[index[E[i]]]
        Eneg = D[index[step(Z,i,-1)]]
        need(any(Epos==times(coeff(X,1),s) and Eneg==times(coeff(Y,1),-s)
                 and D[i]==times(H,-s) for s in (1,-1)), 'simple signs')
        check_torus(X,Y,i,weights)
        for G in (X,Y):
            series(G)
            check_action(D,G)
            operators += len(D)
    hist = Counter(sum(dot(v,bits)%2 for v in weights) for bits in product([0,1],repeat=R))
    need(hist==Counter({0:1,54:28,64:63,70:36}), 'involution histogram')
    lower = min(N-(a+b+c)//2 for a,b,c in product(hist,repeat=3))
    need(lower==28,'fixed dimension')
    reject(verify_roots, roots[:-1])
    bad = dict(X)
    bad[index[E[i]],i,1] *= -1
    reject(series,bad)
    reject(check_torus,X,X,i,weights)
    badD = list(D)
    badD[i] = times(D[i],-1)
    reject(check_action,badD,X)
    print(f"reflection closure {len(check)} roots, {len(weights)} labels, det 2")
    print("14 signed simple letters, divided powers and inverses, 7 Laurent torus identities")
    print("882 signed root images, preserved zero block, integer Laurent coefficients")
    print(f"{len(roots)} distinct root displacements with unit entries, 7 diagonal signs")
    print(f"{operators} intertwining identities as full integer polynomial matrices of degree <=4")
    print("minus multiplicity and number of signs",sorted(hist.items()))
    print("common fixed dimension at least",lower)
    print("rejected missing root, flipped letter coefficient, false torus word, flipped intertwiner")


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--source',type=Path)
    parser.add_argument('--data',type=Path, default=Path(__file__).with_name("e7.json"))
    args = parser.parse_args()
    if args.source:
        source = args.source/'CFSG/Blueprint/Chevalley.lean'
        need(sha256(source.read_bytes()).hexdigest()==SOURCE,"Chevalley source")
    verify(json.loads(args.data.read_text()))
