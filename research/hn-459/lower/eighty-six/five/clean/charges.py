"""Pair scores including conflicts at either endpoint of a triangular base."""
from pathlib import Path
from itertools import combinations_with_replacement as groups
from fractions import Fraction as Q
from math import comb
import numpy as np
import endpoint
from endpoint import req,H
import chain
T=chain.T
def profiles(z,E):
 L=len(z);r=L//360;X=np.arange(L)
 req(E.shape==(3,L) and L==360*r and 0<r<=1000,'profiles')
 V=np.zeros((6,6,L),dtype=np.int64)
 D=np.zeros_like(V)
 for i in range(6):
  for j in range(6):
   for a in range(T[i]):
    for b in range(j+1):V[i,j]+=z[(X+60*r*(b-a-2))%L]
   if i==0:continue
   for a in range(i+1):
    mark=2 if i==5 or 0<a<i else (0 if a==0 else 1)
    for b in range(j+1):D[i,j]+=E[mark,(X+60*r*(b-a))%L]
 req(not any(V[v,v,0]for v in range(6)),'own-chain')
 return V+V.transpose(1,0,2)[:,:,::-1],D+D.transpose(1,0,2)[:,:,::-1]
def scores(V,D,k):
 # k=0 stands for the limiting case of zero discount.
 M=V-D//(2*(k-1))if k else V
 A=np.zeros((6,6,360),dtype=np.int64)
 for i,j in groups(range(6),2):
  A[i,j]=chain.majorant(M[i,j],M.shape[2]//360)
 req(np.abs(A).max()<=144*H,'score sizes')
 return A
def table(V,D,k):
 a=scores(V,D,k)
 if k in (2,3):
  X=np.arange(360);diff=X[None,:]-X[:,None]
  if k==2:return {ij:int(a[ij].max())for ij in groups(range(6),2)}
  return {(i,j,l):int((a[i,j,:,None]+a[i,l,None,:]+a[j,l][diff]).max())for i,j,l in groups(range(6),3)}
 return {L:u for L,u in chain.all_max(a).items()if len(L)==4}
def linear(k,size):
 # Express 1/(k-1) as a convex combination of knot values.
 if k in size:return [(k,Q(1))]
 x=Q(1,k-1)
 left=max(j for j in size if 0<j<k)
 right=min((j for j in size if j>k),default=0)
 l=Q(1,left-1);r=Q(1,right-1) if right else Q(0)
 u=(x-r)/(l-r)
 req(0<u<1 and x==l*u+r*(1-u),'linear interpolation')
 return [(left,u),(right,1-u)]
def extend(T,k):
 v=linear(k,T.keys())
 return {key:sum(a*T[j][key]for j,a in v)for key in T[v[0][0]]}
def run(z,E,ks=(2,3,4,6,9,15,0),verbose=False):
 V,D=profiles(z,E)
 t={}
 for k in ks:
  t[k]=table(V,D,k)
  if verbose:print(k,len(t[k]),max(t[k].values()),flush=True)
 return t
def save(t,f):
 with f.open('w',encoding='ascii',newline='\n')as out:
  for k,v in t.items():
   for L,m in sorted(v.items()):print(k,''.join(str(u+1)for u in L),m,file=out)
def load(f):
 t={}
 for row in f.read_text().splitlines():
  k,L,n=row.split();t.setdefault(int(k),{})[tuple(int(a)-1 for a in L)]=int(n)
 return t
