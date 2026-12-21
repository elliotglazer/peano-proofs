"""Independent control for the angular maximum and the star sums."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement,combinations
from math import comb
from pathlib import Path
import numpy as np
import chain
root=Path(__file__).resolve().parent
def req(a,msg):
 if not a:raise ArithmeticError(msg)
def cont(A,z):
 # Independently form the interval scores from an ordered pair of chains.
 g=z.reshape(360,60)
 X=np.arange(360)
 total=0
 for i in range(1,7):
  for j in range(i,7):
   Q0=np.zeros_like(g)
   for n,m,rev in ((i,j,False),(j,i,True)):
    for I in range(n-1 if n<6 else 6):
     for J in range(m):
      t=(J-I)*60-120
      Q0+=g[(X+t)%360]if not rev else g[(t-1-X)%360,::-1]
   x=A[i-1,j-1]
   k=np.arange(61)
   y=x[:,None]*(60-k)+x[(X+1)%360,None]*k
   req(np.all(np.minimum(y[:,:60],y[:,1:])>=60*Q0),'interpolation')
   total+=Q0.size
 req(not any(g[i,0] for i in range(0,360,60)),'own')
 print('linear interpolation controls',total,flush=True)
def brute(A):
 # Fix the first angle at zero. For each row u evaluate every pair v,w.
 # No skipping by previously computed upper bounds.
 X=np.arange(360)
 steps=(X[None,:]-X[:,None])%360
 pair=lambda i,j:A[i-1,j-1]
 m={}
 for i,j in combinations_with_replacement(range(1,7),2):
  m[i,j]=int(np.max(pair(i,j)))
 for i,j,k in combinations_with_replacement(range(1,7),3):
  m[i,j,k]=int(np.max(pair(i,j)[:,None]+pair(i,k)[None,:]+pair(j,k)[steps]))
 Q=np.empty((360,360),dtype=np.int64)
 for i,j,k,l in combinations_with_replacement(range(1,7),4):
  left=pair(i,j)[:,None]+pair(i,k)[None,:]+pair(j,k)[steps]
  right=pair(i,l)[None,:]+pair(j,l)[steps]
  common=pair(k,l)[steps]
  maximum=-1
  for u in range(360):
   np.add(common,left[u,:,None],out=Q)
   Q+=right[u]
   maximum=max(maximum,int(Q.max()))
  m[i,j,k,l]=maximum
 return m
def counts(m,s,d):
 # Generate nondecreasing lists of chain lengths directly. Precompute each
 # short group's available total by adding its next final chain.
 total=0;least=Q(1<<50)
 def visit(P,size):
  nonlocal total,least
  if size>=5:
   total+=1
   r=len(P)
   n=Counter(P)
   if r==1:value=Q(0)
   elif r<=4:value=Q(m[P])
   else:
    value=0
    for I in combinations_with_replacement(n,4):
     w=m[I]
     for u,v in Counter(I).items():w*=comb(n[u],v)
     value+=w
    value=Q(value,comb(r-2,2))
   # A non-isolated ray contributes 1/2 to the edge mass. Its neighbours
   # at angle 60 contribute the incident triangle count at the vertex.
   t=sum((x-1 if x<6 else 6)for x in P)
   e=Q(size-n[1],2)
   value+=s*(2*e-t)+d*(t-e)
   rhs=1060000*size**2+14210000*size+11600000
   req(value<=rhs,'star '+str(P))
   least=min(least,rhs-value)
  for i in range(P[-1] if P else 1,min(6,42-size)+1):visit(P+(i,),size+i)
 visit((),0)
 print('independent stars',total,'least slack',least,flush=True)
 req(total==41011 and least==Q(112221,2),'star ledger')
def main():
 par,s,d,z=chain.data(root/'profile.dat')
 own,A=chain.costs(z)
 cont(A,z)
 out=brute(A)
 records=(root/'maxima.txt').read_text().splitlines()
 m={tuple(map(int,p)):int(v)for row in records[1:]for p,v in [row.split()]}
 req(len(m)==203 and out==m,'direct maxima')
 print('all maxima matched',len(m),'quartet angle triples',126*360**3,flush=True)
 counts(out,s,d)
 print('PASS')
if __name__=='__main__':main()
