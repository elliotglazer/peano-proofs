"""HJ-M18. Small finite diagnostics of (W6)-(W9), with deliberate controls.

Pairs (x,y) below mean x+y*omega with omega^2+omega+1=0.
No numerical roots, floating comparisons, random samples or external modules.
"""
from itertools import product, combinations
from functools import lru_cache


def add(a,b):
    return (a[0]+b[0], a[1]+b[1])


def conj(a):
    return (a[0]-a[1], -a[1])


def mul(a,b):
    t = a[1]*b[1]
    return (a[0]*b[0]-t, a[0]*b[1]+a[1]*b[0]-t)


def sq(a):
    u = mul(a,conj(a))
    assert u[1]==0 and u[0]>=0
    return u[0]


def total(xs):
    z=(0,0)
    for x in xs: z=add(z,x)
    return z


def prod(xs):
    z=(1,0)
    for x in xs: z=mul(z,x)
    return z


def check(name,p,dim,signs,L,polar,refinement,minimum):
    k = len(signs)
    I = tuple(range(k))
    A = tuple(product(range(p),repeat=dim))
    zero = (0,)*dim
    def plus(x,y): return tuple((v+w)%p for v,w in zip(x,y))
    def phase(v):
        if p==2: return ((1,0),(-1,0))[v%2]
        return ((1,0),(0,1),(-1,-1))[v%3]
    for x,y in product(A,repeat=2):
        assert (refinement(plus(x,y))-refinement(x)-refinement(y)-polar(x,y))%p==0
    assert len(set(L))**2==len(A)**k
    assert all(len(a)==k for a in L)
    for a in L:
        assert sum(s*refinement(x) for s,x in zip(signs,a))%p==0
        assert all(sum(s*x[t] for s,x in zip(signs,a))%p==0 for t in range(dim))
        assert all(sum(s*polar(x,y) for s,x,y in zip(signs,a,h))%p==0 for h in L)
    assert min(sum(x!=zero for x in a) for a in L if any(x!=zero for x in a))==minimum
    def coeff(i,x):
        h=A.index(x)+1
        return ((3+h+2*i+i*h*h)%7-3, (5+h*h+3*i*h)%11-5)
    @lru_cache(None)
    def entry(i,y,z,sgn):
        return total(mul(mul(conj(coeff(i,x)),coeff(i,plus(x,y))),
                         phase(sgn*polar(x,z))) for x in A)
    whole=sq(total(prod(coeff(i,a[i]) for i in I) for a in L))
    groups={}
    mismatch=0
    for m in range(k+1):
        for S in combinations(I,m):
            T=[tuple(a[i] for i in S) for a in L if all(a[i]==zero for i in I if i not in S)]
            projected={tuple(a[i] for i in S) for a in L}
            assert len(T)*len(projected)==len(A)**len(S)
            R=0
            while projected:
                v=min(projected)
                Y={tuple(plus(x,y) for x,y in zip(v,r)) for r in T}
                assert len(Y)==len(T) and Y<=projected
                projected-=Y
                R+=sq(total(prod(coeff(i,x) for i,x in zip(S,a)) for a in Y))
            groups[S]=R
            def byweyl(wrong):
                return total(prod(entry(i,y,z,signs[i]*(-1 if wrong and i==S[0] else 1))
                                  for i,y,z in zip(S,r,t)) for r,t in product(T,repeat=2))
            assert byweyl(False)==(R*len(T),0)
            if p==3 and byweyl(True)!=(R*len(T),0): mismatch+=1
    assert all(whole<=groups[S]*groups[tuple(i for i in I if i not in S)] for S in groups)
    if p==3: assert mismatch>0
    print(name, "order",len(L),"minimum support",minimum,"cuts",len(groups),
          "contraction square",whole,"sign controls rejected",mismatch)


def main():
    L=[]
    for x in product(range(3),repeat=4):
        y=tuple((-z-sum(x))%3 for z in x)
        L.append(tuple((z,) for z in x+y))
    check("dense",3,1,(1,1,1,1,-1,-1,-1,-1),L,lambda x,y:x[0]*y[0],
          lambda x:2*x[0]**2+x[0],4)
    L=[((a,b),(c,d),(a,d),(c,b)) for a,b,c,d in product(range(3),repeat=4)]
    check("proper",3,2,(1,1,-1,-1),L,lambda x,y:sum(v*w for v,w in zip(x,y)),
          lambda x:2*sum(v*v for v in x)+x[0],2)
    A=tuple(product(range(2),repeat=2))
    L=[(x,y,x,y) for x,y in product(A,repeat=2)]
    check("same-sign",2,2,(1,1,1,1),L,lambda x,y:x[0]*y[1]+x[1]*y[0],
          lambda x:x[0]*x[1]+x[0],2)


if __name__=="__main__":
    main()
