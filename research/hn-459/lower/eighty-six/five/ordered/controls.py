"""Alternate cap, packing, price, and degree checks for 468."""
from collections import Counter
from fractions import Fraction as Q
from math import ceil,comb
from itertools import combinations_with_replacement,combinations
import numpy as np
import angles
from angles import where,base,chain,charges,req,H
import one
from one import B,S,W,R,strip,mul,grid,costs
def reverse(eps):
    N,M,n=1024,32,600
    # Independent angle sweep. For each row search both cutoffs by binary
    # subdivision using monotone endpoints of the angular intervals.
    p=strip.geometry(N,M,4,11)
    q=np.array(list(grid(8))).T
    xl,xu,lo,hi,hl,hu,wl,cl,cu,sl,su=(p[j]for j in
        ('xl','xu','lo','hi','h3l','h3u','wu','cl','cu','sl','su'))
    if eps<0:
        sl,su=-su,-sl
    left=lo+hl if eps>0 else -hi-hu
    width=np.where(hi>lo,hi+hu-lo-hl,0)
    def angles(i):
        a,b,c,d=q[:,i]
        ex,ey=mul(cl,cu,a,b)
        gx,gy=mul(sl,su,c,d)
        x,y=ex-gy,ey-gx
        ex,ey=mul(sl,su,a,b)
        gx,gy=mul(cl,cu,c,d)
        sl0,su0=mul(ex+gx,ey+gy,R,R+1)
        return x,y,sl0,su0
    cuts=[]
    for j in range(2):
        L=np.full_like(xl,0)
        U=np.full_like(xl,n)
        while (U-L).max()>1:
            i=(L+U)//2
            v=angles(i)[j]-(xl if j else xu)-W//2
            U=np.where(v<=0,i,U)
            L=np.where(v<=0,L,i)
        cuts.append(U)
    mats,denom=costs(N,M,8,eps)
    # Direct, independently accumulated dynamic weights.
    orders=[np.argsort(c.ravel())for c in cuts]
    for k in range(n+2):
        x,y,sl0,su0=angles(min(k,n))
        for b in range(2):
            if k==n+1:
                cap=width
            else:
                u=np.where(x<=S//2,2*S,y+su0)-xl if b else np.where(y<=S//2,2*S,x+sl0)-xu
                cap=np.minimum(width,np.maximum(0,u-W-left))
            coeff=(cap*wl).ravel()
            for j,cut in enumerate(cuts):
                order=orders[j]
                mass=np.cumsum(coeff[order])
                where=np.searchsorted(cut.ravel()[order],np.arange(n+2),side='right')
                req(np.array_equal(np.r_[0,mass][where],mats[j,b,:,k]),'cumulative mass')
    # Determine optimal chains in the opposite direction, one terminal
    # choice j at a time, without the outer sentinel of the primary DP.
    val=np.zeros((n+1,n+2),dtype=np.int64)
    ((A,B0),(C,D))=mats
    for j in range(n,0,-1):
        i=np.maximum(0,np.arange(j)-1)
        U=B0[j,j+1:]-D[i,j+1:]
        L=(A[j,j-1]-C[i,j-1])[:,None]
        val[:j,j]=(U-L+val[j,j+1:]).max(axis=1)
    best=int(val[0].max())
    req(best==(14571058536414060 if eps==1 else 11738396099721859),'reverse path')
    print('reverse sweep',eps,best)
    return Q(H*best,B*denom)


def pack(E):
    z=np.array([min(int(E[m,j])for m in range(3)for j in (i,21599-i))for i in range(10800)])
    counts=[]
    for t in range(1,170):
        mask=z>=100000*t
        h=int(np.flatnonzero(~mask)[0])
        req(0<h<3600,'width')
        ext=np.flatnonzero(~mask[7200:])+7200
        req(ext[0]==7200 and ext[-1]==10799,'boundaries')
        v=min(h,(int(np.diff(ext).max())-1)//2)
        counts.append(min(21600//h,10800//v if v else 21600))
    a=next(x for x in (where/'vertex.txt').read_text().splitlines()if x.startswith('packing'))
    req(list(map(int,a.split()[2:]))==counts,'separations')
    return [sum(max(v-c,0)for c in counts)for v in range(94)]

def raychecks():
    P,C,V,D,E=angles.initial()
    G=E.reshape(3,360,60)
    cases=0
    for i in range(1,6):
        for j in range(6):
            for a in range(i+1):
                m=2 if i==5 or 0<a<i else 0 if a==0 else 1
                t=sum(np.roll(G[m],60*(a-b),axis=0)for b in range(j+1))
                R=np.concatenate((np.roll(t,1,axis=0),t),axis=1)
                req(np.array_equal(R.min(axis=1),C[i,j,a]),'directed minimum')
                cases+=360
    print('directed knot minima',cases)
    return pack(E)

def mix(data,k,key):
    if k in data:return data[k][key]
    L=max(x for x in data if 0<x<k)
    U=min((x for x in data if k<x),default=0)
    w=Q((U-k)*(L-1),(k-1)*(U-L))if U else Q(L-1,k-1)
    return ceil(w*data[L][key]+(1-w)*data[U][key])

def prices(cuts):
    old=charges.load(base/'clean/maxima.txt')
    short=angles.checked_tables()
    short[0]={i:old[0][i]for i in short[4]}
    five=angles.five_bounds()
    # Sum the five-subset estimates directly. A factor three clears
    # the quartet average within each subset.
    terms={}
    for k in range(2,43):
        bound={J:mix(old,k,J)for J in old[min(k,4)]}
        if k>2:
            for J in short[min(k,4)]:
                bound[J]=min(bound[J],mix(short,k,J))
        if k<=4:
            terms[k]=bound
        else:
            values={}
            for J in combinations_with_replacement(range(6),5):
                z=sum(bound[I]for I in combinations(J,4))
                if J in five[6] and k<=15:
                    z=min(z,3*mix(five,max(k,6),J))
                values[J]=z
            terms[k]=values
    result=Counter()
    visits=0
    def grow(L,d):
        nonlocal visits
        if d>=5:
            visits+=1
            k=len(L)
            t=sum(j if j<5 else 6 for j in L)
            c=Counter(L)
            v=d-c[0]
            if k<=4:
                score=terms[k][L]if k>1 else 0
            else:
                tot=0
                for J in combinations_with_replacement(c,5):
                    n=terms[k][J]
                    for j,h in Counter(J).items():
                        n*=comb(c[j],h)
                    tot+=n
                score=Q(tot,3*comb(k-2,3))
            u=35545537*(v-t)+38390315*(t-Q(v,2))
            best=u+min(score,23500000*t-50000*cuts[v])
            result[d]=max(result[d],ceil(Q(best,100000)))
        for j in range(L[-1]if L else 0,min(6,42-d)):
            grow(L+(j,),d+j+1)
    grow((),0)
    for d in range(43,94):
        result[d]=ceil(Q(38390315*d,200000)+235*d-Q(cuts[d],2))
    a=next(s for s in (where/'vertex.txt').read_text().splitlines()if s.startswith('prices'))
    req(list(map(int,a.split()[1:]))==[result[d] for d in range(5,94)],'vertex prices')
    print('direct five-subset aggregate',visits,'lists')
    return result
def degrees(q):
    def positive(n):
        E=934-5*n
        L=(n-1)//2-5
        W=np.full((L+1,E+1),-10**9,dtype=np.int64)
        W[:,0]=0
        high=n*q[5]
        for r in range(1,n+1):
            left=min(E,min((2*r*(r-1)+n*j*(j+1))//(2*j)for j in range(1,17))-5*r)
            U=min(L,left//r)
            if U<1:break
            X=np.full((U+1,E+1),-10**9,dtype=np.int64)
            for i in range(1,U+1):
                X[i,r*i:left+1]=W[i,(r-1)*i:left+1-i]+q[5+i]
            W=np.maximum.accumulate(X[::-1],axis=0)[::-1]
            high=max(high,int(W[1].max())+(n-r)*q[5])
        return high
    best=max((positive(n),n)for n in range(11,187))
    req(best==(228807,87),'positive prefix')
    print('positive prefix maximum',*best)
def main():
    req(reverse(1)+reverse(-1)<Q(235,1000),'volume')
    degrees(prices(raychecks()))
    print('PASS')
if __name__=='__main__':main()
