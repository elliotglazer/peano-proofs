"""Exact finite controls for the frame densities on a hyperplane and a transverse plane."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from functools import lru_cache

if not __debug__:
    raise SystemExit("enable assertions")

def check(q,kind):
    # K = F_2 or F_4 = F_2[w]/(w*w+w+1). Write S=<e0,e1>, Gamma=<e0>,
    # E=<e1,e2>. Use one row per map, and c=0 in rectangular type.
    assert (kind=='hermitian')==(q==4)
    K=range(q)
    def mult(x,y):
        v=(x if y&1 else 0)^((x<<1) if y&2 else 0)
        return v ^ (7 if v&4 else 0)
    bar=lambda x: mult(x,x) if q==4 else x
    zero=(0,0,0)
    V=list(product(K,repeat=3))
    S=tuple(v for v in V if not v[2])
    e=(1,0,0)
    def dot(a,b):
        return mult(a[0],b[0])^mult(a[1],b[1])^mult(a[2],b[2])
    def add(a,b):
        return tuple(x^y for x,y in zip(a,b))
    def scale(k,a):
        return tuple(mult(k,x) for x in a)
    def basis(U):
        out=[]
        L={zero}
        for u in U:
            if u in L:continue
            out.append(u)
            L={add(x,scale(k,u)) for x,k in product(L,K)}
        assert L==set(U)
        return tuple(out)
    def allforms():
        if kind=='rectangular':
            for A in product(V,repeat=3): yield A
        else:
            D=[0] if kind=='alternating' else range(2)
            for a,b,c in product(D,repeat=3):
                for r,s,t in product(K,repeat=3):
                    yield ((a,r,s),(bar(r),b,t),(bar(s),bar(t),c))
    forms=tuple(allforms())
    @lru_cache(None)
    def P(A,x,y):
        return dot(tuple(map(bar,x)),tuple(dot(a,y) for a in A))
    @lru_cache(None)
    def periodic(A,U,W):
        assert e in U and e in W
        return all(P(A,e,y)==0 for y in W) and all(P(A,x,e)==0 for x in U)
    @lru_cache(None)
    def pi(U,W):
        return Fraction(sum(periodic(A,U,W) for A in forms),len(forms))
    ker={g:tuple(x for x in V if dot(g,x)==0) for g in V}
    S0={g:tuple(x for x in ker[g] if x in S) for g in V}
    own=defaultdict(int)
    protected=Counter()
    conditioned=defaultdict(int)
    raw=Counter()
    diag={}
    cost=q**(2 if kind=='rectangular' else 1)
    k=0
    for g,h in (product(V,repeat=2) if kind=='rectangular' else ((g,g) for g in V)):
        U,W=S0[g],S0[h]
        C,D=basis(ker[g]),basis(ker[h])
        ok=e in U and e in W
        for A in forms:
            k+=1
            d0=cost/pi(S,S) if ok and periodic(A,S,S) else 0
            d1=cost/pi(U,W) if ok and periodic(A,U,W) else 0
            # On the support of the field the scalar multiples in the
            # second argument recover the form, including over F_4.
            trace=lambda a:a if q==2 else a^bar(a)
            field=C,D,tuple(trace(P(A,x,scale(l,y))) for x,y,l in product(C,D,K))
            entry=d1,(ok and periodic(A,U,W))
            assert diag.setdefault(field,entry)==entry
            conditioned[field]+=d0
            own[field]+=1
            y=g[1:],h[1:],tuple(b[1:] for b in A[1:])
            raw[y]+=1
            protected[y]+=d0
    assert protected==raw
    assert all(diag[field][0]*own[field]==weight for field,weight in conditioned.items())
    wrong=sum((cost/pi(S,S) if diag[field][1] else 0)*own[field]!=weight
              for field,weight in conditioned.items())
    assert wrong
    print(q,kind,k,"samples",len(own),"field values",len(raw),"transverse values",
          wrong,"wrong denominator failures")

if __name__=='__main__':
    for kind in ('rectangular','alternating','symmetric','hermitian'):
        check(4 if kind=='hermitian' else 2,kind)

