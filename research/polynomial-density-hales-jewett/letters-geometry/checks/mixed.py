"""Compression before and after projection to tau H for groups of mixed order."""
from itertools import product
from math import lcm
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise SystemExit("enable assertions")

def test(orders,p):
    e=lcm(*orders)
    t=e//p
    G=tuple(product(*(range(n) for n in orders)))
    Y=tuple(product(G,repeat=2))
    z=G[0]
    @lru_cache(None)
    def dot(x,y):
        return sum(a*b*(e//n) for a,b,n in zip(x,y,orders))%e
    @lru_cache(None)
    def mult(k,x):
        return tuple(k*a%n for a,n in zip(x,orders))
    @lru_cache(None)
    def plus(x,y):
        return tuple((a+b)%n for a,b,n in zip(x,y,orders))
    K={a for a in G if mult(t,a)==z}
    H={mult(t,a) for a in G}
    B={(mult(t,x),mult(t,y),t*dot(x,y)%e) for x,y in Y}
    assert len(B)==len(H)**2
    assert {x for x,y,b in B if b}==H-{z}
    def project(R):
        return frozenset(tuple(mult(t,a) for a in r) for r in R)
    def compress(R):
        return frozenset((x,u) for x,y,u,v in R if y==z)
    counts=Counter()
    def check(S):
        ann=[(u,v) for u,v in Y if all((dot(x,u)+dot(y,v))%e==0 for x,y in S)]
        assert len(ann)*len(S)==len(Y)
        onto=({y for x,y in S}==set(G))
        good=({y for x,y in S if x in K and y in K}==K)
        R={(x,y,plus(y,u),plus(x,v)) for x,y in S for u,v in ann}
        P=project(R)
        SP=set(r[:2] for r in P)
        VP={r[2:] for r in P if r[:2]==(z,z)}
        assert len(VP)*len(SP)<=len(H)**2<=len(ann)*len(SP)
        assert all(t*(dot(x,u)+dot(y,v))%e==0 for x,y in S for a,b,u,v in R if a in K and b in K)
        counts["tested"]+=1
        same=project(compress(R))==compress(P)
        if good:
            counts["ker_onto"]+=1
            assert same
        elif not same:
            counts["failed"]+=1
            if onto: counts["failed_even_onto"]+=1
    start=frozenset([Y[0]])
    done,pending={start},[start]
    while pending:
        S=pending.pop()
        check(S)
        for a,b in Y:
            if (a,b) in S: continue
            T=frozenset((plus(x,mult(i,a)),plus(y,mult(i,b)))
                      for x,y in S for i in range(e))
            if T not in done:
                pending.append(T)
                done.add(T)
    print(orders,p,t,sorted(counts.items()))
    return counts

if __name__=='__main__':
    total=Counter()
    for g,p in [((4,2),2),((6,2),2),((6,2),3),((8,),2),((12,),3),((12,),2)]:
        total.update(test(g,p))
    assert total['failed_even_onto']

