"""Index 9 image utilities. Methods and conventions in HSInputs.md.
Run from balance with python -B -X utf8 hs_image.py ../../B5/eights.json
"""

import small_images as sm
from collections import Counter
from itertools import product,combinations
from functools import lru_cache
a=bytes.fromhex('0203000107080b0405090a061215141318160c0f0e0d111f10232425271d1e172b2c2e191a1b261c28293520212d223a373d393f342a36303b322f383c3149334b4c4a474f504643543e424041585a444551525348555e5c4d594e5d575b565f60636261')
b=bytes.fromhex('04050602090a0c0d0e100f11131617191a1b1c031d1e2021220100261428292a2d232f0830313233123436383707393b3c3e0b404142434445464748494a3a2b4b154d4e5152532518554f5657591f505b5c3f585d24275f2e604c3d2c616263355e545a')
gens=(a,b)
one=sm.one=bytes(range(100))
def m(x,y):return y.translate(x+bytes(156))
sm.mul=m
def prod(*ops):
    y=one
    for g in ops:y=m(y,g)
    return y
@lru_cache(maxsize=50000)
def inv(x):
    return bytes(sorted(one,key=x.__getitem__))
sm.inv=inv
def c(x,y): return m(m(x,y),inv(x))
def com(x,y):return m(c(x,y),inv(y))
def cen(x,bs):return all(m(h,x)==m(x,h) for h in bs)
def nor(x,B,b):return all(c(x,h) in B for h in b)
def clos(*x):return sm.closure(x)[1]
def orbit(x,bs):return sm.orbit(x,bs)[0]
def classes(pool,bs=None):
    if bs is None:bs=sm.closure(pool)[0]
    return list(sm.classes(pool,bs))
def syl(P,T0={one}):
    T=set(T0)
    while len(P)//len(T)%2==0:
        u=sm.closure(T)[0]
        for g in sorted(P):
            if g not in T and m(g,g) in T and nor(g,T,u):
                T|={m(g,v) for v in T}
                break
        else:raise RuntimeError()
    return T
def fp(x):return sum(i==y for i,y in enumerate(x))
def orders(P):return Counter(sm.order(h) for h in P)
def invol(P):return {h for h in P if h!=one and m(h,h)==one}
def central(P,*b):return {x for x in P if cen(x,b)}
def center(P):return central(P,*sm.closure(P)[0])
def derived(P):
  v=sm.closure(P)[0]
  D=clos(*(com(x,y) for x in v for y in v))
  while True:
    u=sm.closure(D)[0]
    if all(nor(x,D,u) for x in v):return D
    D=clos(*(c(x,h) for x in v+[one] for h in u))
total,data=sm.cover_involutions(a,gens)
Z,kg,K=data[0]
T,hg,H=data[1]
z0,t=Z[0],T[0]
Z,T=set(Z),set(T)
L=derived(derived(H))
S=syl(H);D=L&S
z,=center(D)-{one}
k=sm.orbit(z0,gens,True)[1][z][0]
K={c(k,x) for x in K}
kg=[c(k,x) for x in kg]
sm.require(t in K and S<=K, "wrong Sylow marks")
P=syl(K,S)
h=min((S&T)-{t} & {x for x in S if len(central(L,x))==24} & central(S,*D))
v=m(t,h)
J=clos(*D,h,t)
A=center(J)
s=min(invol(D)-{z})
z4=next(x for x in sorted(D) if m(x,x)==z)
E=clos(s,*A)
E1=clos(m(s,z4),*A)
U=D&E
def normal(P,J):
    u=sm.closure(J)[0]
    return {x for x in P if nor(x,J,u)}
P1=normal(P,J)
R=normal(P,E)
R0=P1&R
W=center(R)
# Find the full normalizer of W. Its stabilizer at z is P.
tr=sm.orbit(z,gens,True)[1]
U0=central(K,v)
u=next(m(tr[v][0],x) for x in sorted(K)
       if c(m(tr[v][0],x),v) in W)
N=clos(*P,u)
# Y is the normal two-core of K, computed as the intersection of P^K.
def normal_core(J,B):
    gs=sm.closure(B)[0]
    M=set(J)
    while True:
        old=len(M)
        M=M.intersection(*({c(g,x) for x in M} for g in gs))
        if len(M)==old:return M
Y=normal_core(P,K)


def stars(path):
    import numpy as np
    mats=sm.matrix_data(sm.load(path,sm.DIGESTS[0])['HS'])[2]
    def linear(m):
        seq=np.array([0],np.int32)
        for row in m.T:
            mask=sum(int(k)<<i for i,k in enumerate(row))
            seq=np.concatenate([seq,seq^mask])
        return seq
    pair=list(map(linear,mats))
    def vect(x):
        v0=[x]
        seen={x}
        for y in v0:
            for g in pair:
                pt=int(g[y])
                if pt not in seen:
                    v0.append(pt)
                    seen.add(pt)
        return v0
    e,d=vect(243),vect(3)
    check(len(e)==1100 and len(d)==3850)
    ix={x:i for i,x in enumerate(e)}
    M=np.isin(np.array(e)[:,None]^np.array(e),d)
    V=[]
    for i in range(len(e)):
        def star(j):
            return frozenset({i,j}|set(np.where(M[i]&M[j])[0]))
        first=star(np.where(M[i])[0][0])
        second=star(min(set(np.where(M[i])[0])-first))
        for x in (first,second):
            if x not in V:V.append(x)
    check(len(V)==100 and all(len(q)==22 for q in V))
    for g,h in zip(pair,gens):
        check(h==bytes(V.index(frozenset(ix[g[e[j]]] for j in q)) for q in V))
    print("matrix orbits",len(e),len(d),"permutation degree",len(V))


def check(cond):
    sm.require(cond,'HS image test')


def local():
    check(total==44352000 and sorted(a)==list(one) and sorted(b)==list(one))
    check(len(H)==2880 and len(K)==7680 and H&K==S and len(S)==64)
    check(len(T)==15400 and len(Z)==5775)
    check({fp(x) for x in T}=={0} and {fp(x) for x in Z}=={20})
    check(all(x in T|Z for x in invol(P)))
    check(derived(H)==L and len(L)==360 and derived(L)==L)
    check(central(H,*sm.closure(L)[0])=={one,t})
    check(all(m(x,x) in L for x in H))
    # Find an index-six subgroup with trivial core.
    x0=min(invol(L))
    x1=next(x for x in sorted(L) if sm.order(x)==3 and len(clos(x0,x))==60)
    A5=clos(x0,x1)
    check(normal_core(A5,L)=={one})
    check(len(S)==64 and len(P)==512 and S<=P)
    check(len(R)==128 and R0==R and len(W)==4 and W==clos(v,z))
    check(normal(K,W)==P and len(U0)==256)
    check(len(N)==1536 and N&K==P and normal(N,W)==N and normal(N,R)==N)
    check(len(Y)==64 and len(center(Y))==4 and orders(center(Y))[4]==2)
    check(derived(Y)=={one,z} and all(m(x,x) in {one,z} for x in Y))
    check(len(central(K,*sm.closure(Y)[0]))==4)
    print('order',total,'T,Z',len(T),len(Z),'S',len(S))
    print('H,K,P,N,Y',len(H),len(K),len(P),len(N),len(Y))
    for label,B in [('H',H),('K',K),('P',P),('N',N),('S',S),('Y',Y)]:
        print(label,'counts T,Z',len(B&T),len(B&Z))
    check(sm.cover_involutions(z,sm.closure(H)[0]+sm.closure(K)[0])[0]==total)
    check(sm.cover_involutions(z,sm.closure(N)[0]+sm.closure(K)[0])[0]==total)
    print('generation H,K and N,K')


if __name__=='__main__':
    import sys
    stars(sys.argv[1])
    local()
