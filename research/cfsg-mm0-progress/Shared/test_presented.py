"""Literal certificates, transport, comparison and failures for tag 3."""
from dataclasses import replace
from itertools import product, permutations
from catalogue import cyclic_table, permutation_table
from cyclic import triple
from presented import (Presentation, Paths, inverse, catalogue, hit3, compare, signed,
                       evaluate, decode_list, encode_list)

if not __debug__: raise RuntimeError("enable assertions")
def table_certificate(T):
    # Present T on its nonidentity elements, without assuming commutativity.
    n=len(T)
    u=((),)+tuple((2*(i-1),) for i in range(1,n))
    rel=tuple(u[i]+u[j]+inverse(u[T[i][j]]) for i in range(1,n) for j in range(1,n))
    P=Presentation(n-1,rel)
    images=tuple(range(1,n))
    def path(i,a,j):
        start=u[i]+(a,)
        target=u[T[i][j]]
        if start==target: return (start,)
        if not target: return (start,())
        return (start,start+inverse(target)+target,target)
    r=tuple(path(i,a,j) for i in range(n) for a,j in enumerate(signed(T,images)))
    p=Paths(images,u,r)
    assert p.accepts(T,P)
    return P,p

def direct_step(P,u,v):
    if len(u)>len(v): return direct_step(P,v,u)
    return any(u[:i]+a+u[i:]==v for i in range(len(u)+1) for a in P.moves)
def test_moves():
    catalog=catalogue()
    assert sum(len(P.relators) for P in catalog)==707
    assert sum(sum(map(len,P.relators)) for P in catalog)==8422
    for P in catalog:
        for r in P.relators:
            for w in r,inverse(r):
                u=(0,1,0)
                v=u[:2]+w+u[2:]
                assert P.step(u,v) and P.step(v,u)
                assert not P.step((),w+(0,)*2000)
    P=Presentation(2,((0,0,1),(0,2,0,2)))
    words=[v for i in range(4) for v in product(range(4),repeat=i)]
    for u,v in product(words,repeat=2): assert P.step(u,v)==direct_step(P,u,v)
    print("All signed catalogue moves checked, small move pairs",len(words)**2)
def test_cyclic():
    T=cyclic_table(2)
    P=Presentation(1,((0,0),))
    lifts=((),(0,))
    paths=(((0,),),((1,),(1,0,0),(0,)),((0,0),()),((0,1),()))
    c=Paths((1,),lifts,paths)
    assert c.accepts(T,P)
    # A relation-preserving surjection from <x|x^4> to C2 is insufficient.
    larger=Presentation(1,((0,0,0,0),))
    assert evaluate(T,signed(T,c.images),larger.relators[0])==0
    assert not c.accepts(T,larger)
    bad=[replace(c,images=(0,)),replace(c,images=(2,)),replace(c,images=(True,)),
         replace(c,lifts=((0,0),(0,))),replace(c,lifts=((),(1,))),
         replace(c,lifts=((),(2,))),replace(c,lifts=((),())),replace(c,transitions=paths[:-1])]
    for i,p in enumerate(paths):
        for q in ((),p+(p[-1],),((3,),)+p,((2,),)):
            bad.append(replace(c,transitions=paths[:i]+(q,)+paths[i+1:]))
    assert not any(p.accepts(T,P) for p in bad)
    payload=c.payload()
    assert Paths.unpack(2,P,payload)==c
    for tag,i in [(3,j) for j in range(27)]+[(0,0),(1,0),(2,0)]:
        assert not hit3(T,triple(tag,i,payload))
    assert not any(hit3(T,j) for j in (False,None,-1,*range(65)))
    assert decode_list(encode_list(()))==()
    assert decode_list(triple(0,160,1))==()
    try: decode_list(triple(0,0,0))
    except ValueError: pass
    else: raise AssertionError("zero stride")
    print("C2 three-list payload bits",payload.bit_length(),"corrupt path records",len(bad))
def test_change():
    T=permutation_table(3,False)
    P,c=table_certificate(T)
    tested=0
    for p in permutations(range(1,len(T))):
        pi=(0,)+p
        back=tuple(pi.index(i) for i in range(len(T)))
        Y=tuple(tuple(pi[T[i][j]] for j in back) for i in back)
        q=c.transport(T,Y,pi,P)
        assert compare(T,c,Y,q,P)==(pi,back)
        tested+=1
    print("S3 presentations transported and compared in both directions",tested)
if __name__=="__main__":
    test_cyclic()
    test_change()
    test_moves()
