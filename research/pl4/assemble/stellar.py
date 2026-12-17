from itertools import combinations, permutations
F=frozenset
def simplex(t):
    return {F(g) for k in range(len(t)+1) for g in combinations(t,k)}

def split(K,e,j):
    w=F([j])
    assert w not in K
    return {f for f in K if not e<=f} | {f|w for f in K if not e<=f and f|e in K}

def cancel(K,a,b):
    assert a and a in K and {f for f in K if a<f}=={b} and len(b)==len(a)+1
    return K-{a,b}

def pairs(a,b,e,j):
    w=F([j])
    if not e<=b:
        yield a,b
    elif e<=a:
        for x in e:
            yield a-{x}|w,b-{x}|w
        yield a-e|w,b-e|w
    else:
        yield a,a|w
        yield b-e|w,b-(e&a)|w

count=[0]*3
for n in range(2,6):
    b=F(range(n)); a=b-{0}
    K={f for f in simplex(range(n+3)) if not a<=f and len(f)<=5}|simplex(b)
    L=cancel(K,a,b)
    for e in K:
        if len(e)!=2: continue
        count[0 if not e<=b else 1 if e<=a else 2]+=1
        H=split(K,e,-1)
        for u,v in pairs(a,b,e,-1):
            H=cancel(H,u,v)
        assert H==split(L,e,-1)
print("maximal outside",count)
def walk(K,T,seq,depth):
    H=K-{T}
    for u,v in seq:
        H=cancel(H,u,v)
    assert len(H)==2 and F([4]) in H
    V=F([-1]); W=K|{f|{-2} for f in K}
    Y=W|{f|V for f in K if f!=T}
    for u,v in seq: Y=cancel(Y,u|V,v|V)
    assert cancel(Y,V,V|{4})==W
    counts[depth]+=1
    if depth==3: return
    for e in K:
        if len(e)!=2: continue
        j=5+depth; w=F([j])
        A=split(K,e,j)
        seq1=[p for u,v in seq for p in pairs(u,v,e,j)]
        if e<=T:
            for x in e:
                y,=e-{x}
                walk(A,T-{x}|w,[(T-e|w,T-{y}|w)]+seq1,depth+1)
        else:
            walk(A,T,seq1,depth+1)
counts=[0]*4
T=F(range(4)); K=simplex(range(5))-{F(range(5))}
seq=[(f,f|{4}) for f in sorted(simplex(T)-{T,F()},key=len,reverse=True)]
walk(K,T,seq,0)
print("punctures and relative cones",counts)

e=F([0,1]); w=F([5])
A=split(K,e,5)
team=[T-{x}|w for x in e]
# Losing both top faces while retaining their shared face is wrong.
assert (A-set(team))-split(K-{T},e,5)=={T-e|w}
# A free pair in a smaller U need not be free in K.
u=F([0,1]); v=F([0,1,2])
try:
    cancel(K,u,v)
except AssertionError:
    pass
else:
    raise ValueError("nonfree ambient pair")
print("negative cases distinguished")
