"""Exhaustive checks of single-site extension on small groups, and negative controls."""
from itertools import product, combinations
from collections import Counter
from math import lcm

if not __debug__:
    raise SystemExit("enable assertions")

# G is the product of cyclic groups of orders e_i.
# A character r=(a,b) on two reservoir sites is a concatenation
# of the dual coordinates. A pair of such characters defines a map
# G^2 -> (Z/m)^2, m the exponent of G.
def table(orders):
    m = lcm(*orders)
    G = tuple(product(*(range(d) for d in orders)))
    R = tuple(a+b for a,b in product(G,repeat=2))
    Phi = lambda a,x: sum((m//d)*u*v for d,u,v in zip(orders*2,a,x)) % m
    Z = tuple(product(range(m),repeat=2))
    stats=Counter()
    for r,s in product(R,repeat=2):
        im=Counter((Phi(r,x),Phi(s,x)) for x in R)
        assert len(set(im.values()))==1
        # Coefficients of every formal relation on r,s.
        relations=[(a,b) for a,b in Z if all((a*u+b*v)%d==0
                   for d,u,v in zip(orders*2,r,s))]
        assert len(im)*len(relations)==m*m
        for u,v in product(G,repeat=2):
            bad = any(any((a*y+b*z)%d for d,y,z in zip(orders,u,v))
                      for a,b in relations)
            # With uniform t_O, evaluation at each fixed t_I simply shifts
            # the phase pair. Check that every such shift preserves the law
            # exactly when every relation lifts.
            shifts = {(Phi(u,t),Phi(v,t)) for t in G}
            stable = shifts.issubset(im)
            assert stable != bad
            stats['assignments']+=1
            if stable: stats['all_shifts']+=1
            if bad and r!=s and any(r) and any(s):
                stats['distinct_nonzero_not_enough']+=1
    # The single-coordinate relation argument must also work with noncyclic G.
    assert stats['all_shifts']
    # Two distinct nonzero vectors over the two-element field are independent.
    assert bool(stats['distinct_nonzero_not_enough'])==(m>2)
    print("dual",orders,sorted(stats.items()))

def exchange(q):
    # All two-generator subgroups of (Z/q)^3.
    A=tuple(product(range(q),repeat=3))
    sub=set()
    for r,s in combinations(A,2):
        sub.add(frozenset(tuple((a*x+b*y)%q for x,y in zip(r,s))
                 for a,b in product(range(q),repeat=2)))
    sites=0
    for D in sub:
        bad={i for i in range(3) if any(x[i] and sum(bool(z) for z in x)==1 for x in D)}
        assert len(bad)<=len(D)-1
        # In particular, at each nonexceptional site, projection away
        # from that site is injective on D.
        for i in range(3):
            assert (len({x[:i]+x[i+1:] for x in D})<len(D)) == (i in bad)
        sites+=len(bad)
    print("sparse",q,len(sub),"subgroups",sites,"exceptional sites")

def simultaneous():
    # The sign (-1)^(xy) has a unique heavy label at each single-site
    # projection with the other input pinned, yet joint Fourier projection
    # has four nonzero amplitudes. Thus commonality across settings matters.
    single={(x,s):sum((-1)**((x+s)*y) for y in range(2))
            for x,s in product(range(2),repeat=2)}
    joint={(r,s):sum((-1)**(x*y+r*x+s*y) for x,y in product(range(2),repeat=2))
           for r,s in product(range(2),repeat=2)}
    assert single=={(0,0):2,(0,1):0,(1,0):0,(1,1):2}
    assert all(abs(x)==2 for x in joint.values())
    print("pointwise sign",list(single.values()),"joint",list(joint.values()))

if __name__=='__main__':
    for orders in ((2,),(3,),(4,),(2,2),(2,3)):
        table(orders)
    for q in (2,3,4,6):
        exchange(q)
    simultaneous()
