"""Odd Sylow subgroups for the presentation at index 16."""
from pathlib import Path
from hashlib import sha256
from sylow import matrices,mul,inv,ident,conj,ROOT
from tails import Lifts,relations
import json

I=ident(22)


def power(a,n):
    w=I
    for i in range(n):
        w=mul(w,a)
    return w


def by_digits(G,w):
    a=I
    for i in w:
        a=mul(a,G[int(i)])
    return a


def closure(G,cap):
    L=[I]
    seen=set(L)
    for x in L:
        for g in G:
            y=mul(x,g)
            if y not in seen:
                assert len(L)<cap
                L.append(y)
                seen.add(y)
    return L


def pc(S,p):
    assert S[0]==I and len(set(S))==len(S)
    H={I:()}
    B=[]
    # Use coordinates of the suffix in the final basis, reversing the indices at the end.
    while len(H)<len(S):
        for x in S:
            if x not in H and power(x,p) in H and all(
                mul(inv(mul(x,y)),mul(y,x)) in H for y in S):
                break
        else:
            raise ValueError('no next generator')
        old=list(H.items())
        v=I
        for k in range(1,p):
            v=mul(x,v)
            for z,w in old:
                y=mul(v,z)
                assert y not in H
                H[y]=(len(B),)*k+w
        B.append(x)
        assert len(H)<=len(S)
    assert set(H)==set(S)
    ind={x:tuple(len(B)-1-j for j in w) for x,w in H.items()}
    return list(relations(p,len(B),ind.__getitem__,mul,B[::-1],I)),ind,B[::-1]


def verify(p,S,candidates):
    L,words,B=pc(S,p)
    E=Lifts(p,len(B),L)
    print(p,'Sylow basis',*[S.index(x) for x in B],'initial',*E.counts())
    used=[]
    for i,g in enumerate(candidates):
        H=[x for x in S if conj(x,g) in words]
        T,_,X=pc(H,p)
        k=len(E.F)
        E.fuse(T,[words[x] for x in X],[words[conj(x,g)] for x in X])
        print(p,'fusion',i,'generators',len(X),'counts',*E.counts())
        if len(E.F)>k:
            used.append(g)
        if E.done():
            break
    return used,E.done()


def check():
    raw=Path(__file__).with_name('odd.json').read_bytes()
    assert sha256(raw).hexdigest()=='0889e0c6417473722fa1370f207d0358961ea41add837fb8fd55bbfbfca9ad03'
    G=matrices()
    Q=json.loads((ROOT/'B7/data/sporadic.json').read_bytes())['Co2']['q']
    extra=json.loads(raw)
    for p,n,d in [(3,729,5),(5,125,1)]:
        e=extra[str(p)]
        gens=[by_digits(G,w) for w in Q] if p==3 else list(map(tuple,e['s']))
        S=closure(gens,n)
        assert len(S)==n
        candidates=list(map(tuple,e['f']))
        assert len(candidates)==d
        used,ok=verify(p,S,candidates)
        assert ok and used==candidates
        print(p,'split')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    check()
