"""Packing of rays with small endpoint losses and certified degree estimates."""
import numpy as np
from collections import Counter
from itertools import combinations
from fractions import Fraction as Q
from math import ceil,comb
import angles
from angles import endpoint,base,req,chain,charges,H
import one, degrees

def packing(E):
    # Integer angular coordinates in sixtieths of a degree.
    g=E.min(axis=0)
    w=np.minimum(g,g[::-1])[:10800]
    costs=[]
    for i in range(1,170):
        yes=w>=100000*i
        req(yes[0],'zero')
        blocks=np.flatnonzero(np.diff(np.r_[False,yes,False])).reshape(-1,2)
        width=int(blocks[0,1])
        req(width<3600,'different chains')
        cap=21600//width
        for a,b in blocks[1:]:
            if 7200<a<b<10800:
                r=min(width,(int(b-a))//2)
                if r:cap=min(cap,10800//r)
        costs.append(cap)
    print('packing bounds',*costs)
    return [100000*sum(max(v-h,0)for h in costs)for v in range(94)]

def subgroups():
    M=angles.checked_tables()
    T=charges.load(base/'clean/maxima.txt')
    M[0]={I:T[0][I]for I in M[4]}
    F=angles.five_bounds()
    data={}
    for k in range(2,43):
        q={I:ceil(u)for I,u in charges.extend(T,k).items()}
        if k>=3:
            for I,u in charges.extend(M,k).items():
                q[I]=min(q[I],ceil(u))
        records=[]
        def entry(I,r):
            records.append((tuple(Counter(I).items()),r))
        denom=comb(k-2,2)if k>=4 else 1
        # Multiply by 3*(k-4) when applying the five-chain improvements.
        scale=3*(k-4)if 5<=k<=15 else 1
        for I,z in q.items():entry(I,z*scale)
        if 5<=k<=15:
            for I,z in (F[6]if k==5 else charges.extend(F,k)).items():
                delta=3*ceil(z)-sum(q[L]for L in combinations(I,4))
                entry(I,min(delta,0)*3)
        data[k]=records,denom*scale
    return data

def prices(cuts):
    s,b,c=35545537,38390315,23500000
    req(2*s>=b and b+2*c>16900000,'monotonicity')
    data=subgroups()
    visits=0
    q={}
    for d in range(5,43):
        best=Q(0)
        for n in degrees.partitions(d):
            visits+=1
            k=sum(n)
            t=sum(x*y for x,y in zip(n,chain.T))
            v=d-n[0]
            subtotal=0
            terms,denom=data.get(k,([],1))
            for bins,z in terms:
                mult=1
                for i,u in bins:
                    if n[i]<u:
                        mult=0
                        break
                    mult*=comb(n[i],u)
                subtotal+=mult*z
            outside=Q(2*s*(v-t)+b*(2*t-v),2)
            best=max(best,outside+min(Q(subtotal,denom),c*t-Q(cuts[v],2)))
        q[d]=ceil(best/100000)
    for d in range(43,94):
        q[d]=ceil(Q((b+2*c)*d-cuts[d],200000))
    print('stars',visits)
    print('prices',*q.values())
    return q

def solve(n,q):
    M=934-5*n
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
    req(one.check(1024,32,8)<=Q(235,1000),'one-hit cap')
    E=endpoint.load(base/'clean/endpoint.dat')
    q=prices(packing(E))
    best,n=max((solve(n,q),n)for n in range(11,187))
    mean=Q(10270161*467,10**9)+Q(1779531*best,2*10**12)
    print('maximum',best,'at',n,'mean',mean,'margin',5-mean)
    req(best<=229000 and mean<5,'margin')
    print('PASS')
if __name__=='__main__':main()
