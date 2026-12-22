"""Alternate checks of the single-hit and five-chain bounds."""
import numpy as np
from math import ceil,comb
from fractions import Fraction as Q
from itertools import combinations_with_replacement,combinations
from collections import Counter
from one import endpoint,root,req,H,B,S,W,R,strip,mul,grid,costs
import chain,charges,degrees
def reverse(eps):
    N,M,n=512,16,300
    # Independent angle sweep. For each row search both cutoffs by binary
    # subdivision using monotone endpoints of the angular intervals.
    p=strip.geometry(N,M,4,11)
    q=np.array(list(grid(4))).T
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
    mats,denom=costs(N,M,4,eps)
    # Direct, independently accumulated dynamic weights.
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
                order=np.argsort(cut.ravel())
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
    req(best==(3844406613496274 if eps==1 else 3118364832522938),'reverse path')
    print('reverse sweep',eps,best)
    return Q(H*best,B*denom)

def star():
    # Enumerate all angles satisfying only the first anchor-row filter.
    t,s,b,v=chain.data(root.parent/'bands/profile.dat')
    end=endpoint.load(root.parent/'clean/endpoint.dat')
    V,D=charges.profiles(v,end)
    A=charges.scores(V,D,9)[1,1]
    v=np.arange(360)
    R=A[v[:,None]-v[None,:]]
    J=np.argsort(-A,kind='stable')
    mx=-10**9
    hits=0
    for i,a in enumerate(J):
        cand=J[i:]
        for j in np.flatnonzero(5*(A[a]+3*A[cand])>112000000):
            q=cand[j]
            # The last angles may even precede the second. Restrict
            # to those not preceding it for a smaller enumeration.
            K=cand[j:]
            x=A[K]+R[a,K]+R[q,K]
            mx=max(mx,int(A[a]+A[q]+R[a,q]+(x[None,:]+x[:,None]+R[np.ix_(K,K)]).max()))
            hits+=len(K)**2
    req(mx==55997114,'angular maximum')
    print('filtered maximum, completing pairs',mx,hits,flush=True)

def table():
    # Generate sorted lists instead of partitions. The five-chain
    # improvement applies only to the sum over homogeneous four-subsets.
    x=charges.load(root.parent/'clean/maxima.txt')
    data={k:{a:ceil(z)for a,z in charges.extend(x,k).items()}for k in range(2,43)}
    counts=Counter()
    def grow(L,d):
        if d>=5:
            a=Counter(L)
            n=len(L)
            h=0
            if 1<n<=4:
                h=data[n][L]
            if n>4:
                for sub in combinations_with_replacement(a,4):
                    v=data[n][sub]
                    for i,j in Counter(sub).items():
                        v*=comb(a[i],j)
                    h+=v
                if n<=9 and a[1]>=5:
                    h-=comb(a[1],4)*max(0,data[n][(1,)*4]-33600000)
                h=Q(h,comb(n-2,2))
            v=d-a[0]
            t=sum(i if i<5 else 6 for i in L)
            cost=(v-t)*35545537+(t-Q(v,2))*38390315+min(h,25000000*t)
            counts[d]=max(counts[d],ceil(Q(cost,100000)))
        for j in range(L[-1]if L else 0,min(6,42-d)):
            grow(L+(j,),d+j+1)
    grow((),0)
    src=next(line for line in (root/'certificate.txt').read_text().splitlines()if line.startswith('prices'))
    req(list(map(int,src.split()[3:]))==[counts[i]for i in range(5,43)],'prices')
    counts.update({i:442*i for i in range(43,94)})
    # Positive excess prefix, dropping later checks for degree five.
    def solve(n):
        E=932-5*n
        L=(n-1)//2-5
        W=np.full((L+1,E+1),-10**9,dtype=np.int64)
        W[:,0]=0
        high=n*counts[5]
        for r in range(1,n+1):
            left=min(E,min((2*r*(r-1)+n*j*(j+1))//(2*j)for j in range(1,17))-5*r)
            U=min(L,left//r)
            if U<1:break
            X=np.full((U+1,E+1),-10**9,dtype=np.int64)
            for i in range(1,U+1):
                X[i,r*i:left+1]=W[i,(r-1)*i:left+1-i]+counts[5+i]
            W=np.maximum.accumulate(X[::-1],axis=0)[::-1]
            high=max(high,int(W[1].max())+(n-r)*counts[5])
        return high
    best=max((solve(n),n)for n in range(11,187))
    req(best==(238852,98),'positive prefix')
    print('positive prefix maximum',*best)
def main():
    req(reverse(-1)+reverse(1)<Q(1,4),'volume')
    star()
    table()
    print('PASS')
if __name__=='__main__':main()
