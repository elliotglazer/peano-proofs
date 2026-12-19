"""Remaining eight-translation action in row III at nine.
Run python -B -X utf8 hs_pure.py from balance with NumPy.
No external group data. Uses the table and fusion routines in hs_fusion.
"""

import hs_fusion as f
from hs_fusion import extend, check
from itertools import product
from collections import Counter
import numpy as np

z, v, x, y, s, d, t, h, b = (1 << i for i in range(9))


def base(e):
    R = np.zeros((1,1),np.int32)
    for sq in (0,0,e*z,e*v,0):
        R = extend(R,[1<<i for i in range(len(R).bit_length()-1)],sq)
    R = extend(R,[z,v,x,y,s|z],0)
    R = extend(R,[z,v,x|z,y|v,s,d],0)
    check(R is not None)
    return R


def eps1():
    R = base(1)
    for r in [0,1]:
        al = [z,v|z,x|v*r,x|y|v,d,s|z,t]
        sq = s|d|r*t
        for q in range(4):
            K = extend(R,[z,v,x,y,d|r*v,s|z|r*v,t|x|z],x|s|d|q)
            check(K is not None)
            for u in range(64):
                P = extend(K,[*al,K[h,u]],sq)
                if P is not None:
                    yield (r,q,u),P


def eps0():
    # Here h,g denote the two extra translations f and f^b.
    R = base(0)
    g, b = 256,512
    U = extend(R,[z,v,x,y,s,d|x,t|s],0)
    for r,nu in product([0,1],repeat=2):
        w = r*v|nu
        al = [z,z|v,x|w,x|y|v*nu,d,s|z,t]
        sq = s|d|r*t
        for comm in range(16):
            V = extend(U,[z,v,x,y,s|x|w,d,t|d,h|comm],0)
            if V is None:
                continue
            hg = V[V[int(np.where(V[sq]==0)[0][0]),h],sq]
            P = extend(V,[*al,g,hg],sq)
            if P is not None:
                yield (r,nu,comm),P


def ctype(M,Q):
    return sorted((int(f.ordr[u]),sum(int(f.C[k,u])==u for k in Q),
                   sum(int(M[k,k])==u for k in Q)) for u in Q)


def colors(tlist):
    a = np.zeros(len(f.M0),np.int64)
    for g in tlist:
        a[f.C[:,g]] = 1
    check(max(f.ordr)<=32)
    for n in [4,8,16,32]:
        I = np.where(f.ordr==n)[0]
        a[I] = a[f.M0.diagonal()[I]]
    return a


def classes(M):
    f.arrays(M)
    P = list(range(len(M)))
    S = np.flatnonzero(f.C[:,t]==t)
    check(len(S)==64)
    cp = ctype(M,S)
    small, full = [],[]
    for g,r in f.orbits(P):
        if f.ordr[g]!=2:
            continue
        if f.fi[g]<64:
            small.append(g)
        if f.fi[g]==64 and f.roots[g]==f.roots[t] and ctype(M,np.flatnonzero(f.C[:,g]==g))==cp:
            full.append(g)
    check(t in full)
    return P,small,full


def detect(r,M):
    P,small,full = classes(M)
    if r:
        bs = M[len(M)//2,s]
        check(M[bs,bs]==t)
        marks = {int(u) for j in small+full for u in f.C[:,j]}
        check(all(u<len(M)//2 for u in marks))
        check(all(u>=len(M)//2 for u in P if M[u,u] in marks))
        return 'root'
    ph = f.phif(P)
    choices = []
    for vals in product([0,1],repeat=len(full)):
        part = [g for g,a in zip(full,vals) if a]
        if t not in part or not len(part)%2:
            continue
        u = 0
        for i in part:
            u = M[u,i]
        if u in ph:
            choices.append(part)
    if not choices:
        return 'transfer'
    check(full==[64,272,336] and choices==[full] and small==[80,208,216])
    possible = []
    for bits in product([0,1],repeat=len(small)):
        part = full+[g for g,u in zip(small,bits) if u]
        if 80 not in part:
            continue
        l = colors(part)
        counts = {sum(l[f.C[:,u]==u]*(f.ordr[f.C[:,u]==u]==2)) for u in full}
        if len(counts)==1:
            possible.append(part)
    check(possible==[full+small])
    return 'fusion'


def main():
    need = {}
    for e,rows in [(0,eps0()),(1,eps1())]:
        counts = Counter()
        for key,M in rows:
            ans = detect(key[0],M)
            counts[ans]+=1
            if ans=='fusion':
                need[(e,*key)]=M
        check(counts==({'root':4,'transfer':4} if e==0 else {'root':4,'transfer':2,'fusion':2}))
        print('case',e,counts,flush=True)
    check(set(need)=={(1,0,0,0),(1,0,0,1)})
    M = need[(1,0,0,0)]
    f.change_basis(need[(1,0,0,1)],M,[z,v,x,y,s,d,t,M[h,v],b])
    f.arrays(M)
    pool = list(f.listcentr())
    l = colors([64,272,336,80,208,216])
    _,good = f.survivors(pool,l)
    sizes = Counter()
    for D,cl in good:
        Q = D[0]
        meets = any(l[g] and f.ordr[g]==2 for g in Q)
        sizes[(len(Q),meets)]+=1
        if meets:
            check(f.cn(Q)==[0,z])
    print('centric',len(pool),'retained',sizes)
    print('pure translation exclusion OK')


if __name__=='__main__':
    main()
