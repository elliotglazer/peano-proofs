"""Finite, exact controls of the predicted-label comparison for a noncyclic C."""
from collections import Counter
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction
from random import Random
if not __debug__:
    raise SystemExit("enable assertions")

# E=C=F_2^2, H=C+E hyperbolic. Pack the three sites as consecutive pairs
# of bits, Q and P always initial segments of V. V precedes J.
n=3
Z=range(1<<(2*n))
def sign(a,b):
    return (-1)**(bin(a&b).count("1")%2)
def word(xs):
    return sum(x<<(2*i) for i,x in enumerate(xs))
def at(x,i):
    return (x>>(2*i))&3
def packet(R,q):
    return [word(x) for x in product(R,repeat=q)]
def rms(a,b):
    return sum(x*x for x in a)*Fraction(1,b)
def Xr(X,r):
    v=0
    for i,j in X:
        v ^= (at(r,i)<<(2*j)) ^ (at(r,j)<<(2*i))
    return v
prng=Random(40783)
# Arbitrary integer amplitudes on each r-fiber and z. These give
# a valid wave by inverse Walsh transform on z.
amp=tuple(tuple(prng.randrange(-7,8) for z in Z) for r in Z)
Fset=[(0,1),(0,2),(0,3),(0,1,2,3)]
counts=Counter()

def direct(X):
    # Direct squared norms after averaging the character projection;
    # g(t,z) = sum_r amp_r(z+Xr) (-1)^(r.t).
    Y=[Xr(X,r) for r in Z]
    h=[[sum(amp[r][z^Y[r]]*sign(r,t) for r in Z) for t in Z] for z in Z]
    @lru_cache(None)
    def reference(F,q):
        cq=4**q
        keepfull=(len(F)==4)
        cprime=(0,1,2,3) if keepfull else tuple(a for a in range(4) if sign(a,F[1])==1)
        D=packet(cprime,q)
        Fin=packet(F,q)
        labels=list(range(cq)) if keepfull else [r for r in range(cq) if all(r<=r^u for u in Fin)]
        low=0
        total=0
        for z in Z:
            if any(z>z^v for v in Fin): continue
            vals={r:0 for r in labels}
            for t in Z[::cq]:
                for r in labels:
                    score=0
                    for v in Fin:
                        row=h[z^v]
                        for u in range(cq):
                            # Projection is taken on shifted t.
                            k=sum(sign(d,r)*row[t+u ^ d] for d in D)
                            score += k*k
                    w=Fraction(score,len(Fin)*cq*len(D)**2)
                    vals[r]+=w
                    total+=w*w
            for r in labels:
                w=sum(amp[b][(z^v)^Y[b]]**2 for b in Z for v in Fin
                      if (b%cq)^r in (Fin if not keepfull else [0]))
                assert Fraction(w,len(Fin))==vals[r]/(64//cq)
                low+=Fraction(w,len(Fin))**2
        low*=Fraction(len(Fin),64)
        total*=Fraction(cq*len(Fin),64**2)
        counts["strict_Jensen"]+=int(low<total)
        counts["coarse_labels"]+=1
        assert low<=total
        return total
    return reference

def check(X,v):
    ref=direct(X)
    N=4**v
    V=range(N)
    J=range(64//N)
    Xv=[(i,j) for i,j in X if j<v]
    xr=[Xr(Xv,r) for r in V]
    for p in range(1,v+1):
        qmax=4**p
        for F in Fset:
            for K in ([F,(0,)] if len(F)<4 else [(0,)]):
                codes=packet(K,p)
                a=[min((r%qmax)^u for u in codes) for r in V]
                for rJ in J:
                    # Compute F_a in the comparison. No V,J bits occur.
                    stat={d:[0]*N for d in set(a)}
                    for r in V:
                        row=amp[rJ*N+r]
                        for z in V:
                            stat[a[r]][z]+=sum(row[(z^xr[r])+w*N]**2 for w in J)
                    for q in range(1,p+1):
                        Fs=packet(F,q)
                        lowfreq=[s for s in V if all(sign(u,s)==1 for u in Fs)]
                        for row in stat.values():
                            left=rms((sum(row[z^u] for u in Fs) for z in V),len(Fs)**2*N)
                            right=rms((sum(row[z]*sign(s,z) for z in V) for s in lowfreq),N*N)
                            assert left==right
                        coeff=rms((sum(row[z^u] for u in Fs) for row in stat.values() for z in V),
                                  len(J)**2*len(Fs)**2*N)
                        assert coeff<=ref(F,q)
                        counts["spectral"]+=1
                    # Flags on the one mask J. Reveal nonconstant bits,
                    # average common value when all |J| bits agree.
                    hsize=n-v
                    b=0
                    for z in range(hsize): b ^= at(rJ,z)
                    if F!=(0,b) or not b:continue
                    lines=tuple(range(2**hsize))
                    contributions=0
                    for x in product(lines,repeat=p):
                        bins=[[0,2**hsize-1] if j in (0,2**hsize-1) else [j] for j in x]
                        shifts=tuple(Xr([(i,v+j) for i,l in enumerate(xx) for j in range(hsize)
                                         if (l>>j)&1],rJ*N) for xx in product(*bins))
                        contributions += rms((sum(row[z^u] for u in shifts) for row in stat.values()
                                              for z in V),len(shifts)**2*N*len(lines)**p)
                    cost=0
                    for row in stat.values():
                        for s in V:
                            weight=Fraction(len(lines)-2,len(lines))**sum(
                                sign(at(s,i),b)==-1 for i in range(p))
                            cost+=weight*sum(row[z]*sign(s,z) for z in V)**2
                    assert cost/N**2==contributions
                    counts["hidden"]+=1
    counts["experiments"]+=1
if __name__=="__main__":
    edges=list(combinations(range(n),2))
    for j in range(8):
        X=[e for i,e in enumerate(edges) if (j>>i)&1]
        for v in [1,2]:
            check(X,v)
    print("C=F2^2, three sites",sorted(counts.items()))

