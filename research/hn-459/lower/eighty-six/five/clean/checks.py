"""Additional angular, degree and manuscript controls. Integer computations."""
from pathlib import Path
from collections import Counter
from itertools import combinations_with_replacement
from fractions import Fraction
from math import comb
import numpy as np
import endpoint, charges, degrees
from endpoint import req,root
import chain,exhaustive
def angular(t,z,E):
 # Reindex by degree first, then by angular microinterval.
 G=z.reshape(360,60)
 P=E.reshape(3,360,60)
 X=np.arange(360)
 Z,D=charges.profiles(z,E)
 for i,j in combinations_with_replacement(range(1,7),2):
  u=np.zeros((360,60),dtype=np.int64)
  w=np.zeros_like(u)
  for n,m,rev in ((i,j,False),(j,i,True)):
   def shift(table,offset):
    return table[(X+offset)%360] if not rev else table[(offset-1-X)%360,::-1]
   for a in range(n if n==6 else n-1):
    for b in range(m):u+=shift(G,(b-a-2)*60)
   if n>1:
    for a in range(n):
     tag=2 if n==6 or 0<a<n-1 else 0 if a==0 else 1
     for b in range(m):w+=shift(P[tag],(b-a)*60)
  req(np.array_equal(Z[i-1,j-1],u.ravel()),'apex shifts')
  req(np.array_equal(D[i-1,j-1],w.ravel()),'base shifts')
 print('checked both angular arrays on 453600 intervals',flush=True)
 for k,row in t.items():
  A=charges.scores(Z,D,k)
  x=np.arange(61)
  for i,j in combinations_with_replacement(range(6),2):
   L=A[i,j]
   B=L[:,None]*(60-x)+np.roll(L,-1)[:,None]*x
   U=np.minimum(B[:,:-1],B[:,1:]).ravel()
   target=Z[i,j] if k==0 else Z[i,j]-D[i,j]//(2*(k-1))
   req(np.all(U>=60*target),'majorant endpoints')
  if k==2:ref={(i,j):int(A[i,j].max())for i,j in combinations_with_replacement(range(6),2)}
  elif k==3:
   T=(X[None,:]-X[:,None])%360
   ref={(i,j,l):int((A[i,j,:,None]+A[i,l,None,:]+A[j,l][T]).max())for i,j,l in combinations_with_replacement(range(6),3)}
  else:
   ref={tuple(a-1 for a in K):max(0,z)for K,z in exhaustive.brute(A).items()if len(K)==4}
  req(ref==row,('unpruned maxima',k))
  print('unpruned angular check',k,len(ref),min(ref.values()),max(ref.values()),flush=True)

def stars(tab):
 # Compute the knot combination directly in terms of k and the adjacent
 # chain counts. Use fractions throughout and enumerate nondecreasing lists.
 from math import ceil
 values={}
 for r in range(2,43):
  if r in tab:values[r]=tab[r]
  else:
   i,j=next((x,y)for x,y in ((4,6),(6,9),(9,15),(15,0))if x<r and (y==0 or r<y))
   # Weight assigned to the left knot.
   c=Fraction(i-1,r-1)if not j else Fraction((i-1)*(j-r),(r-1)*(j-i))
   values[r]={K:ceil(c*tab[i][K]+(1-c)*tab[j][K])for K in tab[i]}
 grades=Counter();visits=0
 def recursive(L,total):
  nonlocal visits
  if total>=5:
   visits+=1
   n=Counter(L);k=len(L);I=0
   if k<=4:
    if k>1:I=values[k][L]
   else:
    for sub in combinations_with_replacement(n,4):
     v=values[k][sub]
     for a,b in Counter(sub).items():v*=comb(n[a],b)
     I+=v
    I=Fraction(I,comb(k-2,2))
   t=sum(6 if x==5 else x for x in L)
   u=Fraction(total-n[0],2)
   p=(2*u-t)*35545537+(t-u)*38390315+min(I,34500000*t)
   grades[total]=max(grades[total],ceil(p/100000))
  for i in range(L[-1]if L else 0,min(6,42-total)):recursive(L+(i,),total+i+1)
 recursive((),0)
 req(visits==41011,'list count')
 for d in range(43,93):grades[d]=537*d
 print('nondecreasing lists',visits,flush=True)
 return grades

def dp(q):
 # Check the integer recursion by extending full rows, including degree five.
 # dp[i,e] has last excess exactly i and total excess e.
 best=0;winner=0;data=None
 for n in range(11,187):
  M=930-5*n
  L=min((n-1)//2-5,M)
  table=np.full((L+1,M+1),-10**9,dtype=np.int64)
  table[L,0]=0
  I=np.arange(L+1)[:,None];J=np.arange(M+1)[None,:]
  for r in range(1,n+1):
   B=np.maximum.accumulate(table[::-1],axis=0)[::-1]
   upper=min(M,min((2*r*(r-1)+n*a*(a+1))//(2*a)for a in range(1,17))-5*r)
   table=np.full_like(B,-10**9)
   for i in range(min(upper//r,L)+1):
    table[i,i:upper+1]=B[i,:upper+1-i]+q[5+i]
  value=int(table.max())
  if value>best:best=value;winner=n;data=np.unravel_index(table.argmax(),table.shape)
 req((best,winner)==(250786,98),'full degree table')
 print('full degree recurrence',best,winner,'total degree',int(data[1]+5*winner),flush=True)
def main():
 spec,s,b,z=chain.data(root.parent/'bands'/'profile.dat')
 E=endpoint.load(root/'endpoint.dat')
 t=charges.load(root/'maxima.txt')
 angular(t,z,E)
 q=stars(t)
 prices=next(line for line in (root/'degrees.txt').read_text().splitlines()if line.startswith('degree prices'))
 req(list(map(int,prices.split()[4:]))==[q[d]for d in range(5,43)],'degree prices')
 dp(q)
 print('PASS')
if __name__=='__main__':main()
