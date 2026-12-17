"""HJ-JT01: test only the finite count comparison in 3493--3797.
All cyclic group coordinates are residues. CPython 3.9+, no dependencies.
"""
from itertools import product
from math import comb
from collections import Counter

def require(cond):
    if not cond:
        raise ArithmeticError("count comparison")

def run(e,D,refinements):
    # One loop type and two contact colors, old L_c(i,j)=i*j+c mod e.
    # sigma=0, K_c=0, mixed K*=Z/e since the two rows differ by 1.
    # q_i lives in (Z/e)^2. pi(A)=(2*A,0) and A_ii=q_{i,0}.
    # Levels of the second unary coordinate are varied independently.
    a=2*e
    V=[]
    for tail in product(range(a),repeat=D-1):
        V.append(((-sum(tail))%a,)+tail)
    def table(z,h,t,Q,L):
        rows=tuple(sum(z[i]*L[i][j] for i in range(D))%e for j in range(D))
        first=sum(z[i]*Q[i] for i in range(D))%e
        second=sum(z[i]*t[i] for i in range(D))%e
        off=sum(z[i]*z[j]*L[i][j] for i in range(D) for j in range(i))
        diagonal=sum(comb(z[i],2)*L[i][i] for i in range(D))
        unary=(first+2*(off+diagonal))%e
        return rows,unary,second,(first+2*off)%e
    stats=Counter()
    first_drop=None
    first_incomparable=None
    for h,t,C in refinements:
        # h indicates the original color, t its additional unary bit.
        # C is the contact column in the refinement, not random here.
        L=tuple(tuple(i*j%e for j in h) for i in h)
        Q=tuple(i*i%e for i in h)
        Cz={z:sum(z[i]*C[i] for i in range(D))%e for z in V}
        old={z:table(z,h,t,Q,L) for z in V}
        V2={z for z,(row,u,v,err) in old.items() if not(any(row) or u or v)}
        onto=len({Cz[z] for z in V2})==e
        # Corrected table by F(x,y)=d*x*y, G(x)=(d*x*x,g*x).
        for d,g in product(range(e),repeat=2):
            M=tuple(tuple((L[i][j]+d*C[i]*C[j])%e for j in range(D)) for i in range(D))
            q=tuple((Q[i]+d*C[i]**2)%e for i in range(D))
            w=tuple((t[i]+g*C[i])%e for i in range(D))
            new={z:table(z,h,w,q,M) for z in V}
            Vp=set()
            for z,(row,u,v,err) in new.items():
                x=Cz[z]
                oldrow,oldu,oldv,_=old[z]
                require(row==tuple((oldrow[j]+d*x*C[j])%e for j in range(D)))
                require((u-oldu-d*x*x)%e==0 and (v-oldv-g*x)%e==0)
                # The other bit adds a constant row to L,M.  This adds
                # sum z to each row and 2*binom(sum z,2) to Q.
                require(sum(z)%e==0 and 2*comb(sum(z),2)%e==0)
                stats['updated']+=1
                stats['missing_binomial']+=(err!=u)
                if not (any(row) or u or v):
                    Vp.add(z)
                    if onto:
                        require(not any(oldrow))
            if onto:
                stats['onto']+=1
                require(len(Vp)<=len(V2))
                stats['strict']+=len(Vp)<len(V2)
                if Vp-V2:
                    stats['noninclusion']+=1
                    if first_incomparable is None:
                        first_incomparable=(h,t,C,d,g,len(V2),len(Vp))
                cap=len([z for z in V2 if not Cz[z]])
                require(all(sum(Cz[z]==x for z in Vp)<=cap for x in range(e)))
            elif len(Vp)>len(V2):
                stats['fails_without_onto']+=1
                if first_drop is None:
                    first_drop=(h,t,C,d,g,len(V2),len(Vp))
    require(all(stats[t]>0 for t in ('onto','strict','noninclusion','fails_without_onto')))
    if e==4:
        require(stats['missing_binomial']>0)
    print("e",e,*[k+"="+str(stats[k]) for k in sorted(stats)])
    print("omitted onto",first_drop)
    print("failure of subgroup inclusion",first_incomparable)

def samples(e):
    yield (0,0,0),(0,1,0),(0,0,1)
    for t1,t2,c1,c2 in product(range(e),repeat=4):
        yield (0,1,0),(0,t1,t2),(0,c1,c2)
    for h1,t1,t2 in product(range(e),repeat=3):
        yield (0,h1,1),(0,t1,t2),(0,h1,1)

for e in (2,4):
    run(e,3,samples(e))
