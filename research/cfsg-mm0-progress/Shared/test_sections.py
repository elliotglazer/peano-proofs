"""Replay the section induction and changes of indexing, without external packages."""
import json
from itertools import product

from cyclic import abelian, group, make_ranks
from catalogue import (Hit, cyclic_table as C, permutation_table as P, special_linear_2,
                       direct, finite_table, hit01, bijective_product)
from sections import Lattice, certify, solve_small, elements, mask, contained, order, pullback
from route import facts
from packed import relabel


def dihedral(n):
    points=list(product(range(2),range(n)))
    def op(g,h):
        a,x=g
        b,y=h
        return (a+b)%2,(x+(-1)**a*y)%n
    return finite_table(points,op)


def brute(T):
    """Compare the extension algorithm with every mask containing the identity."""
    labels=list(range(len(T)))
    subs={}
    for m in range(1,1<<len(T),2):
        row=[x for x in labels if (1<<x)&m]
        if all((1<<T[x][y])&m for x in row for y in row):
            subs[m]=row
    pairs=set()
    for U,row in subs.items():
        for V,part in subs.items():
            if V&U==V and all({T[x][v] for v in part}=={T[v][x] for v in part} for x in row):
                pairs.add((U,V))
    return set(subs),pairs


def must_reject(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("bad example was accepted")


def small():
    total=0
    for T in [C(i) for i in range(1,13)]+[P(3,False),P(4),dihedral(4),dihedral(5),
                                         direct(C(2),C(4)),direct(C(3),C(3))]:
        G=Lattice(T)
        subs,pairs=brute(T)
        assert set(G.generators)==subs and set(G.slots)==pairs
        assert all(G.generated(gs)==U for U,gs in G.generators.items())
        for p in pairs:
            A=G.check_table(p).table
            try:
                make_ranks(A)
                simple=True
            except ValueError:
                simple=False
            assert simple==(p in G.simple)
            total+=1
        certify(G,check_inactive=True)
        facts(G)
    print("Exhaustive masks and independently ranked sections",total)
    bad=[list(row) for row in C(5)]
    bad[4][2]=0
    must_reject(lambda:Lattice(bad))
    G=Lattice(C(5))
    must_reject(lambda:certify(G,lambda T:None))
    must_reject(lambda:certify(G,lambda T:Hit(0,5,(0,)*5)))
    must_reject(lambda:pullback(G,(31,1),G,(31,1)))
    must_reject(lambda:G.quotient((1,31)))
    H=solve_small(C(5))
    must_reject(lambda:H.transport(C(5),C(5),(0,1,2,4,3)))
    assert H.transport(C(5),C(5),(0,2,4,1,3)).matches(C(5))
    print("Six invalid inputs, producers and transports rejected.")


def large():
    A5=P(5)
    examples=[
        ("A5",A5,(59,153,68,1),[3]*5,"B2"),
        ("S5",P(5,False),(156,570,255,1),[25],None),
        ("A5 x C2",direct(A5,C(2)),None,[31],None),
        ("SL2(5) x C2",direct(special_linear_2(5),C(2)),(215,1264,450,2),[3],None),
        ("A6",P(6),(501,1672,680,13),[45],"B3"),
    ]
    for name,T,expected,components,row in examples:
        G=Lattice(T)
        h,counts=certify(G,check_inactive=True)
        if expected:
            assert tuple(counts[k] for k in ("subgroups","pairs","active","tag1"))==expected
        assert all(order(p)==len(hit.mapping) and hit.matches(G.quotient(p).table) for p,hit in h.items())
        assert all(j<=k for j,k in zip(map(order,G.slots),map(order,G.slots[1:])))
        report=facts(G)
        assert report["involution_components"]==components and report["route"]==row
        if name=="A6":
            assert counts["active_transports"]==counts["changed_indices"]==12
            # Verify the quotient correspondence independently at every simple
            # slot of order 60, including the empty list of requests.
            for p in G.simple:
                if order(p)==60:
                    B=Lattice(G.quotient(p).table)
                    assert B.nonabelian_simple=={(B.full,1)} and not G.required(p)
        if name=="SL2(5) x C2":
            assert counts["nontrivial_kernel"]==counts["stress_transports"]==2
            assert not report["characteristic_two_type"] and report["component_type"]
        if name=="S5":
            assert not report["odd_cores_trivial"] and not report["component_type"]
        if name=="A5":
            f=h[G.full,1]
            w=f.pack()
            assert hit01(T,w) and not hit01(T,w+1)
            shuffled=relabel(T,[0]+list(range(59,0,-1)))
            assert solve_small(shuffled).matches(shuffled)
            must_reject(lambda:f.transport(T,T,tuple([0]*len(T))))
            assert not Hit(1,5,tuple([0]*len(T))).matches(T)
            assert not Hit(1,4,f.mapping).matches(T)
        print(name,json.dumps({**counts,**report},sort_keys=True),flush=True)


if __name__=="__main__":
    if not __debug__: raise RuntimeError("enable assertions")
    small()
    large()
    print("Section checks passed.")
