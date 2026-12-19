from itertools import permutations, product, combinations
from collections import Counter, defaultdict

def parity(t):
    return sum(b<a for i,a in enumerate(t) for b in t[i+1:])%2

all_perms=list(permutations(range(5)))
even=[p for p in all_perms if not parity(p)]
assert len(even)==60
def pull(z,s,a):
    return ''.join(z[(s*b+a)%3] for b in range(3))
def rep(z):
    return min(pull(z,1,a) for a in range(3))
def label(z):
    return next(a for a in range(3) if pull(rep(z),1,a)==z)
def rotated(z):
    return set(pull(z,1,a) for a in range(3))
domain=sorted({''.join(t) for t in product('012',repeat=3)})
C={z:rep(z) for z in domain}
L={z:label(z) for z in domain}
A={z:rotated(z) for z in domain}
F={z:pull(z,-1,0) for z in domain}
def rowtest(X,lift):
    X=tuple(pull(z,1,a) for z,a in zip(X,[0,1,2,1,1]))
    T=tuple(C[z] for z in X)
    total=sum(L[z] for z in X)%3
    distinct=len(set(T))==5
    fixed=any(len(A[t])==1 for t in T)
    result=Counter()
    candidates=no_parity=no_sum=0
    accepted=set()
    for e in range(2):
        s=1-2*e
        direct=Counter()
        for a in product(range(3),repeat=5):
            if sum(a)%3!=e*lift: continue
            Z=[pull(z,s,b) for z,b in zip(X,a)]
            for tau in even:
                Y=[None]*5
                for i in range(5): Y[tau[i]]=Z[i]
                direct[tuple(Y)]+=1
        result.update(direct)
        moved=tuple(t if e==0 else C[F[t]] for t in T)
        delta=sum((L[F[t]] if e else 0) for t in T)+s*e*lift
        predicted=(s*total+delta)%3
        accept=set()
        for M in set(permutations(moved)):
            ok_sign=not distinct or not parity(tuple(M.index(t) for t in moved))
            for Y in product(*(A[t] for t in M)):
                ok_sum=fixed or sum(L[z] for z in Y)%3==predicted
                candidates+=1
                if ok_sign and ok_sum: accept.add(Y)
                elif ok_sum: no_parity += 1
                elif ok_sign: no_sum += 1
        assert set(direct)==accept, (X,lift,e)
        accepted.update(accept)
    assert set(result)==accepted and sum(result.values())==9720
    assert len(set(result.values()))==1
    return len(accepted),min(result.values()),candidates,no_parity,no_sum
rows=[
    "012 021 001 002 011","012 001 002 011 022","012 021 001 002 000",
    "012 021 001 001 002","012 012 001 001 000","000 000 001 001 002",
    "000 000 000 000 000"]
for row in rows:
    print("ROW", row, [rowtest(row.split(),l) for l in range(3)])

def affine():
    masks=list(range(16))
    elements={m:{i for i in range(4) if m>>i&1} for m in masks}
    move={(m,s,a):sum(1<<((s*v+a)%4) for v in elements[m]) for m,s,a in product(masks,[1,-1],range(4))}
    W={(m,n,s):{a for a in range(4) if move[m,s,a]==n} for m,n,s in product(masks,masks,[1,-1])}
    B={m:W[m,m,1] for m in masks}
    count=Counter()
    for X in product(masks,repeat=2):
        direct=defaultdict(set)
        for e,s,a in product(range(2),[1,-1],range(4)):
            direct[(move[X[e],s,a],move[X[1-e],s,a])].add((e,s,a))
        for Y in product(masks,repeat=2):
            good=set()
            prof=False
            for e,s in product(range(2),[1,-1]):
                W0,W1=W[X[e],Y[0],s],W[X[1-e],Y[1],s]
                if not W0 or not W1: continue
                prof=True
                count["profile signs"]+=1
                w0=min(W0)
                w1=min(W1)
                B0,B1=B[Y[0]],B[Y[1]]
                assert W0=={(a+w0)%4 for a in B0}
                assert W1=={(a+w1)%4 for a in B1}
                if (w0-w1)%4 not in {(a+b)%4 for a in B0 for b in B1}: continue
                count["corrected signs"]+=1
                a0=min(W0&W1)
                good.update((e,s,(a0+b)%4) for b in B0&B1)
            assert direct.get(Y,set())==good
            count["pairs"]+=1
            count["profile pairs"]+=int(prof)
            count["true pairs"]+=bool(good)
            count["true maps"]+=len(good)
    print("AFFINE",dict(count))
affine()

def triangle(m):
    C=list(map(frozenset,combinations(range(m),2)))
    x=C[0]
    def color(x,y):return len(x&y)
    W=[a for a in C if color(a,x)==0]
    R=[a for a in C if color(a,x)==1]
    M=[[color(w,r) for r in R] for w in W]
    rowvals=set(map(sum,M))
    colvals=set(map(sum,zip(*M)))
    classes=Counter(map(tuple,M))
    q=len(C)
    assert 4*len(W)>3*q and 16*len(W)*len(R)<=3*q*q
    assert len(rowvals)==len(colvals)==1 and max(classes.values())*2<=len(W)
    print("RECT",m,q,len(W),len(R),rowvals,colvals,max(classes.values()),len(W)*len(R))
triangle(16)
triangle(65)
