"""Finite sampling, contact coefficients and palette checks for PAL-05."""
from itertools import combinations, product
from math import comb
from units import Q, ONE, I, bar, check, mul, plus, powu, scale, sqerr, unit


def samples():
    tests=flat_checks=0
    for k in range(4,11):
        N=k**4
        r=N//k
        count=[0]*(k+1)
        weighted=[[0]*(k+1) for _ in range(k//4+1)]
        with_repl=[[0]*(k+1) for _ in range(k//4+1)]
        for s in range(N+1):
            for h in range(k+1):
                mass=comb(s,h)*comb(N-s,k-h)
                count[h]+=mass
                for A in range(1,k//4+1):
                    if A*r<=s<2*A*r:
                        weighted[A][h]+=mass
                        with_repl[A][h]+=comb(k,h)*s**h*(N-s)**(k-h)
        for h in range(k+1):
            check(count[h]*(k+1)==(N+1)*comb(N,k))
            flat_checks+=1
        for A in range(1,k//4+1):
            ms=[Q(w,A*r*comb(N,k)) for w in weighted[A]]
            os=[Q(w,A*r*N**k) for w in with_repl[A]]
            check(sum(ms)==sum(os)==1 and max(ms)<=Q(1,A))
            check(sum(abs(w-t) for w,t in zip(ms,os))<=Q(k*(k-1),N))
            leak=sum(w for h,w in enumerate(ms) if h<A or h>2*A)
            gap=sum(abs(w-Q(int(A<=h<=2*A),A)) for h,w in enumerate(ms))
            check(gap==Q(1,A)+2*leak)
            for L in [1,2,4]:
                if A%L:
                    continue
                t=A//L
                phase=powu(I,4//L)
                for h in range(k+1):
                    val=plus(*(powu(phase,h*j) for j in range(L)))
                    check(val==(L*int(h%L==0),0))
                check(sum(abs(w*L-Q(int(A<=h<=2*A),t+1))
                          for h,w in enumerate(ms) if h%L==0)
                      <= Q(2,t)+2*L*leak)
                tests+=1
    check(plus(*[ONE for _ in range(2)])!=(0,0))
    print("uniform separator counts",flat_checks,"truncated mixtures",tests)


def palette():
    tests=0
    for k,m in [(3,5),(9,4),(33,6)]:
        grid=[scale(s,unit(Q(r,2*k))) for r,s in
              product(range(-2*k,2*k+1),[1,-1])]
        cells={}
        for w in grid:
            cells.setdefault(tuple(int((x+1)*2*m) for x in w),[]).append(w)
        for ell,target in product(range(1,m+1),(ONE,I,unit(Q(3,10)))):
            for members in cells.values():
                v=min(members,key=lambda x:sqerr(powu(x,ell),target))
                for w in members:
                    check(sqerr(v,w)<Q(1,ell**2))
                    check(sqerr(powu(v,ell),powu(w,ell))>=Q(ell*ell,4)*sqerr(v,w))
                    check(sqerr(v,w)<=Q(16,ell*ell)*sqerr(powu(w,ell),target))
                    tests+=1
    # A single cell spanning two different square roots fails.
    check(sqerr(ONE,scale(-1,ONE))>0)
    check(sqerr(powu(ONE,2),powu(scale(-1,ONE),2))==0)
    print("rational palette tests",tests,"single global cell rejected")


def ordered_subsets(items):
    for l in range(len(items)+1):
        for sub in combinations(items,l):
            yield frozenset(sub)


def contacts():
    tests=oriented=0
    V=list(range(6))
    I=V[:3]
    J=V[3:]
    for d in [2,3,4]:
        z={S:unit(Q(1+sum(i*i for i in S),17)) for S in ordered_subsets(V)
           if S and len(S)<=d}
        def value(S):
            return mul(*(w for T,w in z.items() if T<=S))
        for X,Xp in product(ordered_subsets(I),repeat=2):
            if len(X)<=len(Xp):
                continue
            signed={i:int(i in X)-int(i in Xp) for i in I}
            core=mul(value(X),bar(value(Xp)))
            F={Y:mul(value(Y|X),bar(value(Y|Xp)),bar(core))
               for Y in ordered_subsets(J)}
            for A in ordered_subsets(J):
                top=mul(*(powu(F[T], (-1)**(len(A)-len(T)))
                          for T in ordered_subsets(A)))
                if len(A)>=d:
                    check(top==ONE)
                if len(A)==d-1:
                    row=mul(*(powu(z[A|{i}],signed[i]) for i in I))
                    check(top==row)
                    oriented+=1
                tests+=1
    print("normalized derivatives",tests,"signed top coefficients",oriented)


if __name__=="__main__":
    samples()
    palette()
    contacts()
