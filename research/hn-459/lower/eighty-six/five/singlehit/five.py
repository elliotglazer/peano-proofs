"""A five-chain angular bound and the 467-pair certificate."""
from fractions import Fraction as Q
from collections import Counter
from math import ceil,comb
import numpy as np
from one import req,root,endpoint,check,H
import chain,charges,degrees

def five():
    _,s,b2,v=chain.data(root.parent/'bands/profile.dat')
    tab=endpoint.load(root.parent/'clean/endpoint.dat')
    V,D=charges.profiles(v,tab)
    A=charges.scores(V,D,9)[1,1]
    # The 360 angles describe relative rotations, with repetitions allowed.
    req(A.shape==(360,) and np.array_equal(A,A[-np.arange(360)]),'reflection')
    req(np.abs(A).max()<100*H,'signed sums')
    I=np.argsort(-A,kind='stable')
    W=A[I]
    P=A[(I[None,:]-I[:,None])%360]
    goal=56*H//100
    visits=terms=0
    # An anchor of maximal incidence sum has at least 2/5 of the score.
    for a in range(360):
        if 5*4*W[a]<=2*goal:break
        for b in range(a,360):
            if 5*(W[a]+3*W[b])<=2*goal:break
            visits+=1
            start=W[a]+W[b]+P[a,b]
            C=W+P[a]+P[b]
            bound=W[0]+2*C[b:].max()
            if start+bound<=goal:continue
            # A completing index must beat the limit even allowing the
            # unrestricted maxima of the other row and the pair.
            J=np.flatnonzero(start+C+C[b:].max()+W[0]>goal)
            J=J[J>=b]
            if J.size:
                terms+=J.size*J.size
                req(start+(C[J,None]+C[None,J]+P[np.ix_(J,J)]).max()<=goal,'five-chain bound')
    print('five-chain upper',goal,'triples',visits,'final pairs',terms,flush=True)
    return s,b2

def prices(s,b):
    req((s,b)==(35545537,38390315),'band complement')
    M=charges.load(root.parent/'clean/maxima.txt')
    dic={}
    for k in range(2,43):
        dic[k]=[(tuple(Counter(g).items()),ceil(z))for g,z in charges.extend(M,k).items()]
    result={}
    stars=changes=0
    for d in range(5,43):
        best=Q(0)
        for n in degrees.partitions(d):
            stars+=1
            t=sum(a*b for a,b in zip(n,chain.T))
            k=sum(n)
            v=d-n[0]
            cost=Q(2*s*(v-t)+b*(2*t-v),2)
            subtotal=0
            for cnt,val in dic.get(k,()):
                l=1
                for j,w in cnt:
                    if w>n[j]:
                        l=0
                        break
                    l*=comb(n[j],w)
                if 5<=k<=9 and n[1]>=5 and cnt==((1,4),):
                    changes+=1
                    val=min(val,33600000)
                subtotal+=l*val
            price=Q(subtotal,comb(k-2,2)if k>4 else 1)
            best=max(best,cost+min(price,25000000*t))
        result[d]=ceil(best/100000)
    req(stars==41011 and 2*s>=b and b+H//2<=88400000,'large degrees')
    print('stars',stars,'replacements attempted',changes)
    print('prices in thousandths',*result.values(),flush=True)
    for d in range(43,94):
        result[d]=442*d
    return result

def solve(n,q):
    # Keep the full degree sequence, enforcing every prefix.
    M=932-5*n
    L=min((n-1)//2-5,M)
    table=np.full((L+1,M+1),-10**9,dtype=np.int64)
    table[L,0]=0
    for r in range(1,n+1):
        B=np.maximum.accumulate(table[::-1],axis=0)[::-1]
        upper=min(M,degrees.total(n,r)-5*r)
        table=np.full_like(B,-10**9)
        for i in range(min(upper//r,L)+1):
            table[i,i:upper+1]=B[i,:upper+1-i]+q[5+i]
    return int(table.max())

def main():
    req(check()<=Q(1,4),'single-hit bound')
    q=prices(*five())
    best,n=max((solve(n,q),n)for n in range(11,187))
    mean=Q(10270161*466,10**9)+Q(1779531*best,2*10**12)
    print('maximum',best,'at',n)
    print('mean at most',mean,'margin',5-mean)
    req(best<=240000 and mean<5,'insufficient slack')
    print('PASS')

if __name__=='__main__':
    main()
