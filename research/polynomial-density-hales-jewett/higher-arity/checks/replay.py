"""Finite tests of HA-C.  Use built-in arithmetic and a fixed generator."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from math import comb
from random import Random
random = Random(261202600)

def cells(xs, d):
    xs = sorted(xs)
    for h in range(1, min(len(xs),d)+1):
        yield from combinations(xs,h)

def entry(i):
    return (random.randrange(d+3-i), *(random.randrange(j+2) for j in range(i,d)))

def word(xs, d):
    return {D:entry(len(D)) for D in cells(xs,d)}

def project(c, i, j, shifts=()):
    a = c[0]
    for t in range(i,j):
        a = a*(d+2-t)//(d+3-t)
    offsets=shifts or (0,)*(d-j)
    return (a,*((u+v)%(j+2+l) for l,(u,v) in enumerate(zip(c[1+j-i:],offsets))))

def join(old,tail):
    return {D:old.get(D,tail.get(D,(0,)*(1+d-len(D)))) for D in cells(set(i for X in [old,tail] for C in X for i in C),d)}

def lift(old,tail,mask,offset,exterior):
    out={}
    for D in cells(set(mask)|{x[0] for x in old if len(x)==1},d):
        usable=set(D).issubset(mask)
        mixed=any(i in mask for i in D) and not usable
        if mixed:out[D]=(0,)*(1+d-len(D))
        elif not usable:out[D]=old[D]
        elif any(mask[i] is None for i in D):out[D]=exterior[D]
        else:
            C=tuple(sorted({mask[i] for i in D}))
            out[D]=project(tail[C],len(C),len(D),offset[D][1:])
    return out

def sig(D,split):return tuple(sorted(set(split[i] for i in D)))

count=Counter()
for d in (2,3,4):
    for _ in range(40):
        base=word(range(2),d)
        final=word(range(2,4),d)
        v=word(range(2,6),d)
        e=word(range(2,10),d)
        mask={2:2,3:3,4:None,5:3}
        ext={2:2,3:5,4:None,5:2,6:3,7:4,8:4,9:5}
        coarse=lift({},final,mask,v,v)
        A=lift(base,coarse,ext,e,e)
        assert A==join(base,lift({},coarse,ext,e,e))
        composite={k:mask.get(t) for k,t in ext.items()}
        for F in cells(range(2,10),d):
            h=len(F)
            if None in (ext[i] for i in F): assert A[F]==e[F]
            else:
                D=sig(F,ext)
                if any(mask[i] is None for i in D):
                    assert A[F]==project(v[D],len(D),h,e[F][1:])
                else:
                    B=sig(D,mask)
                    shifts=tuple(u+w for u,w in zip(v[D][1+h-len(D):],e[F][1:]))
                    assert A[F]==project(final[B],len(B),h,shifts)
                    if len(B)<len(F)<d:count['offset with collapsed support']+=1
            count['composed cells']+=1
        logical=word(range(3),d)
        # Nonconsecutive sites in each physical pool
        active={0:0,1:0,3:1,5:1,6:2,7:2,8:2}
        # repeated support in earlier sites, and any number in current pool
        for F in cells(active,d):
            j=max(active[x] for x in F)
            J=tuple(x for x in F if active[x]!=j)
            D=sig(F,active)
            x=logical[D]
            if len(F)==d and not J:
                assert project(x,len(D),d)[0] in range(3)
                continue
            leaf=project(x,len(D),1+len(J))
            assert project(leaf,1+len(J),len(F))==project(x,len(D),len(F))
            count['lower height pool cells']+=1
        q=3
        rows=range(4)
        allcells=list(cells(product(range(q),rows),d))
        for F in allcells:
            R=sorted({i for j,i in F})
            Q={(j,R.index(i)) for j,i in F}
            C=tuple(sorted({j for j,h in Q}))
            assert {j for j,i in F}==set(C)
            assert {(j,R[h]) for j,h in Q}==set(F)
            assert project(logical[C],len(C),len(Q))==project(logical[C],len(C),len(F))
            count['profile addresses']+=1
        E=range(3)
        now=range(3,6)
        for j in range(1,d+1):
            vecs=list(product(range(6),repeat=j))
            seen=set()
            for t in vecs:
                if not any(i in now for i in t):continue
                I=tuple(i for i in range(j) if t[i] in now)
                a=tuple(i for i in t if i in E)
                w=tuple(i for i in t if i in now)
                token=(I,a,w)
                assert token not in seen
                seen.add(token)
                count['ordered assignment']+=1
            assert len(seen)==6**j-3**j

# Exact projection increases of a nonsymmetric finite law
states=[(tuple((x>>i)&1 for i in range(5)),(x*x+11*x+17)%37+1) for x in range(32)]
def proj(T):
    mass,ones=Counter(),Counter()
    for x,c in states:
        key=tuple(x[i] for i in range(4) if T>>i&1)
        mass[key]+=c;ones[key]+=x[4]*c
    return sum(Fraction(ones[k]**2,w) for k,w in mass.items())/sum(mass.values())
u=[proj(t) for t in range(16)]
for i in range(3,12):
    p=Fraction(1,i)
    w=[p**bin(t).count('1')*(1-p)**(4-bin(t).count('1')) for t in range(16)]
    increments=sum(w[t]*(u[t|D]-u[t]) for t in range(16) for D in [0b0101,0b1010])
    derivative=sum(w[t]*(u[t|D]-u[t&~D]) for t in range(16) for D in [1,2,4,8])
    assert 0<=increments<=derivative/p
    count['projection increments']+=1
for name,amount in sorted(count.items()):print(name,amount)
