"""Small exact controls for LG-05 through LG-08. Requires no packages."""
from itertools import product
from functools import lru_cache
from collections import Counter

if not __debug__:
    raise SystemExit("enable assertions")

def add(u,v,q):
    return tuple((x+y)%q for x,y in zip(u,v))

def mul(a,u,q):
    return tuple((a*x)%q for x in u)

def dot(u,v):
    return sum(x*y for x,y in zip(u,v))

def points(q,d):
    return tuple(product(range(q), repeat=d))

def subgroups(q,d):
    allv = points(q,d)
    zero = frozenset([(0,)*d])
    pending, found = [zero], {zero}
    while pending:
        s = pending.pop()
        taken = set(s)
        for v in allv:
            if v in taken:
                continue
            z=frozenset(add(x,mul(k,v,q),q) for x in s for k in range(q))
            if z not in found:
                pending.append(z)
                found.add(z)
            if q in (2,3):
                taken.update(z)
    return tuple(found)

def compress(V):
    # Delete the second position, requiring its horizontal entry to vanish.
    return frozenset((a,c) for a,b,c,d in V if not b)

def projected(q):
    p = {4:2,9:3}[q]
    stats=Counter()
    A=points(q,2)
    for S in subgroups(q,2):
        T=tuple(x for x in A if all(dot(x,z)%q==0 for z in S))
        onto={s[1] for s in S}==set(range(q))
        assert len(T)*len(S)==q*q
        for a,b,c in points(q,3):
            R=frozenset((x,y,(a*x+b*y+u)%q,(b*x+c*y+v)%q) for x,y in S for u,v in T)
            # Coordinates on pH are given by pz -> z mod p.
            R1=frozenset(tuple(x%p for x in z) for z in R)
            R2=frozenset(tuple(x%p for x in z) for z in compress(R))
            stats["tested"]+=1
            if onto:
                stats["onto"]+=1
                assert R2==compress(R1)
            elif R2 != compress(R1):
                stats["fails_without_onto"]+=1
            if len(R1)<p*p:
                stats["strict_vertical"]+=1
            # In the original and compressed spaces compare vertical size
            # and effective codimension after the one possible match.
            shear=lambda x,y,u,v: ((x-v)%p,(y-u)%p,u,v)
            after=frozenset(shear(*z) for z in R1)
            before2=frozenset(((x-v)%q,(y-u)%q,u,v) for x,y,u,v in R)
            assert after==frozenset(tuple(x%p for x in z) for z in before2)
            for R0,Rp in [(R,R1),(before2,after)]:
                D=sum(1 for x,y,u,v in R0 if (x,y)==(0,0))
                B={z[:2] for z in Rp}
                U={z[2:] for z in Rp if z[:2]==(0,0)}
                assert all(dot(x,y)%p==0 for x in B for y in U)
                assert len(U)*len(B) <= p*p <= D*len(B)
    assert stats['fails_without_onto']>0 and stats['strict_vertical']>0
    print("projection", q, sorted(stats.items()))

def diagram(p):
    A=subgroups(p,4)
    assert len(A)=={2:67,3:212}[p]
    def vert(U):
        return sum(1 for x in U if not any(x[:len(x)//2]))
    @lru_cache(None)
    def perp(U):
        n=len(next(iter(U)))//2
        return frozenset(x for x in points(p,2*n) if all(
            (dot(x[:n],y[n:])-dot(x[n:],y[:n]))%p==0 for y in U))
    @lru_cache(None)
    def plus(U,V):
        return frozenset(add(x,y,p) for x in U for y in V)
    C={U:compress(U) for U in A}
    stats=Counter()
    for U in A:
        assert C[perp(U)]==perp(C[U])
        onto=any(x[1] for x in U)
        for V in A:
            if not U<=V:continue
            inj=(0,0,0,1) not in V
            goodsize=len(C[V])*len(U)==len(C[U])*len(V)
            if not (inj and onto):
                if not goodsize:
                    stats["wrong_without_inj" if not inj else "wrong_without_onto"]+=1
                continue
            stats["quotients"]+=1
            assert goodsize
            mid=[W for W in A if U<=W<=V]
            for W in mid:
                assert vert(W)==vert(C[W]) and len(W)==p*len(C[W])
                # Every representative with horizontal zero there
                # preserves its split quadratic value upon deletion.
                for x,y,u,v in W:
                    if y==0:
                        assert (x,u) in C[W] and x*u+y*v==x*u
                for T in mid:
                    assert C[W&T]==(C[W]&C[T])
                    assert C[plus(W,T)]==plus(C[W],C[T])
                    stats["intermediate_pairs"]+=1
    assert stats["wrong_without_inj"] and stats["wrong_without_onto"]
    print("diagram",p,sorted(stats.items()))

if __name__=='__main__':
    for q in (4,9):
        projected(q)
    for p in (2,3):
        diagram(p)
