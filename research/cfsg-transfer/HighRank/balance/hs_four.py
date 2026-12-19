"""The four-label branch at q=9 with full outer image.
Run python -B -X utf8 hs_four.py with NumPy, hs_fusion and hs_pure.
"""

from itertools import product
from collections import Counter
import numpy as np
import hs_fusion as f
from hs_fusion import extend, check
from hs_pure import ctype

z,v,x,s,d,t,h,b = (1<<i for i in range(8))


def base(e):
    R = np.zeros((1,1),np.int32)
    for sq in (0,0,e*z,0):
        R = extend(R,[1<<i for i in range(len(R).bit_length()-1)],sq)
    R = extend(R,[z,v,x,s|z],0)
    R = extend(R,[z,v,x|z,s,d],0)
    check(R is not None)
    return R


def eps1():
    R = base(1)
    for nu in [0,1]:
        al = [z,v|z,x|nu,d,s|z,t]
        sq = s|d
        for q in range(4):
            K = extend(R,[z,v,x,d,s|z,t|x|z],x|s|d|q)
            check(K is not None)
            for u in range(32):
                P = extend(K,[*al,K[h,u]],sq)
                if P is not None:
                    yield (nu,q,u),P


def eps0():
    # Here h and g are the two extra translations.
    R = base(0)
    g,b = 128,256
    U = extend(R,[z,v,x,s,d|x,t|s],0)
    for r,nu in product([0,1],repeat=2):
        w = r*v|nu
        al = [z,z|v,x|w,d,s|z,t]
        sq = s|d|r*t
        for comm in range(8):
            V = extend(U,[z,v,x,s|x|w,d,t|d,h|comm],0)
            if V is None:
                continue
            hg = V[V[int(np.where(V[sq]==0)[0][0]),h],sq]
            P = extend(V,[*al,g,hg],sq)
            if P is not None:
                yield (r,nu,comm),P


def full(M,e,nu):
    f.arrays(M)
    P = np.arange(len(M))
    S = np.flatnonzero(f.C[:,t]==t)
    check(len(S)==64)
    cp = ctype(M,S)
    mask = t + nu*(len(M)//2) + e*(s+d)
    form = np.array([(i&mask).bit_count()%2 for i in range(len(M))])
    check(np.array_equal(form[M],form^form[:,None]))
    full = []
    for j in P:
        if f.ordr[j]==2 and f.fi[j]==64:
            if e or ctype(M,np.flatnonzero(f.C[:,j]==j))==cp:
                full.append(int(j))
    check(t in full and all(form[j] for j in full))
    return len(full)


def main():
    for e,rows in [(0,eps0()),(1,eps1())]:
        out = Counter()
        for key,M in rows:
            if e==0:
                check(key[0]==0)
            nu = key[1-e]
            out[full(M,e,nu)]+=1
        check(sum(out.values())==(4 if e==0 else 8))
        print('case',e,'full counts',sorted(out.items()))
    print('four-label exclusion OK')


if __name__=='__main__':
    main()
