"""Upper bounds by integer partition of degrees and of chain lengths."""
from math import comb,isqrt
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations_with_replacement as groups
import numpy as np
from pathlib import Path
import endpoint,charges
from endpoint import req,H,S,W
import chain
root=Path(__file__).resolve().parent
def cap():
 h=endpoint.strip.geometry(2048,64,4,11)
 u=h['xu']+W//2
 a=3*(S*S-u*u)
 req(a.min()>0,'horizontal')
 v=np.array([isqrt(int(x))for x in a.ravel()],dtype=np.int64).reshape(a.shape)-W//2
 left=np.maximum(h['left'],-v-h['h3l'])
 right=np.minimum(h['right'],v-h['h3u'])
 small=int(np.sum(h['wl']*np.maximum(0,right-left),dtype=np.int64))
 large=int(np.sum(h['wu']*np.maximum(0,h['hi']-h['lo']),dtype=np.int64))
 V=Q((large-small)*H,endpoint.B*h['denom'])
 req(0<V<Q(345,1000),'single-apex usable volume')
 print('active volume at one apex <=',V,'< 345/1000',flush=True)
def partitions(d,k=6):
 if k==1:
  yield (d,)
  return
 for i in range(d//k+1):
  for r in partitions(d-i*k,k-1):yield r+(i,)
def local(s,b,M,dmax=42):
 req(s==35545537 and b==38390315,'strip parameters')
 req(2*s-b>=0 and b+2*34500000<=107400000,'high degree cap')
 base=100000 # units in 1/H per 1/1000
 result={};stars=0
 # Each interpolated bound is rounded upwards to a unit of 1/H.
 dic={}
 for k in range(2,dmax+1):
  A=charges.extend(M,k)
  dic[k]=[(tuple(Counter(g).items()),-(-z.numerator//z.denominator))for g,z in A.items()]
 for d in range(5,dmax+1):
  best=Q(0)
  for n in partitions(d):
   stars+=1
   t=sum(a*b for a,b in zip(n,chain.T))
   k=sum(n);v=d-n[0]
   cost=Q(s*2*(v-t)+b*(2*t-v),2)
   subtotal=0
   for cnt,val in dic.get(k,()):
    l=1
    for j,w in cnt:
     if w>n[j]:l=0;break
     l*=comb(n[j],w)
    subtotal+=l*val
   price=Q(subtotal,comb(k-2,2)if k>4 else 1)
   price=min(price,34500000*t)
   best=max(best,cost+price)
  result[d]=-(-best.numerator//(best.denominator*base))
 print('checked',stars,'stars')
 print('degree prices in thousandths',*result.values())
 for d in range(dmax+1,93):result[d]=537*d
 return result
def total(n,r):
 # For every positive j use j z - j(j+1)/2 <= binom(z,2).
 # The first 16 values are sufficient for our bounds.
 return min((r*(r-1)+n*j*(j+1)//2)//j for j in range(1,17))
def solve(n,q):
 # Total degree <=930, minimum 5, degree <= floor((n-1)/2).
 # A nonincreasing positive excess prefix is followed by zeroes.
 E=930-5*n;L=(n-1)//2-5
 req(E>=0 and L>=0,'size')
 negative=-10**10
 W=np.full((L+1,E+1),negative,dtype=np.int64)
 W[:,0]=0
 best=0
 # Empty positive prefix.
 if 5*n<=total(n,n):best=n*q[5]
 for k in range(1,n+1):
  left=min(E,total(n,k)-5*k)
  B=min(L,left//k)
  if B<1:break
  V=np.full((B+1,E+1),negative,dtype=np.int64)
  for i in range(1,B+1):
   V[i,i*k:left+1]=W[i,(k-1)*i:left+1-i]+q[i+5]
  W=np.maximum.accumulate(V[::-1],axis=0)[::-1]
  # Dropping later prefix checks on rows of degree five is safe.
  best=max(best,int(W[1].max())+(n-k)*q[5])
 return best
def conclude(q):
 row=[(solve(n,q),n)for n in range(11,187)]
 high,n=max(row)
 u=Q(10270161*465,10**9)+Q(1779531*high,2*10**12)
 print('sizes',len(row),'maximum',high,'at',n)
 print('mean <=',u,'margin >=',5-u)
 req(high<=251000 and u<5,'not enough slack')
 print('PASS')
 return row
def main():
 cap()
 spec,s,b,z=chain.data(root.parent/'bands'/'profile.dat')
 M=charges.load(root/'maxima.txt')
 q=local(s,b,M)
 return conclude(q)
if __name__=='__main__':main()
