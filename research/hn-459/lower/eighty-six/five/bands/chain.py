"""Integral angle and chain estimates in units of 10^-8."""
from pathlib import Path
from itertools import combinations_with_replacement as groups
import numpy as np

T=(0,1,2,3,4,6)
H=100000000
def req(z,s):
 if not z:raise ArithmeticError(s)
def data(p):
 with Path(p).open()as f:
  n,m,r,b,s,A,B=map(int,f.readline().split())
  Z=np.array([list(map(int,x.split()))for x in f],dtype=np.int64)
 req(Z.shape==(360,r)and 0<=Z.min()<=Z.max()<=H and 0<=A<=B<=H,'dimensions')
 return (n,m,r,b,s),A,B,Z.flatten()
def majorant(v,width):
 piece=v.reshape(-1,width)
 left=np.maximum(piece[:,0],np.roll(piece[:,-1],1))
 right=np.roll(left,-1)
 k=np.arange(width)
 cand=left[:,None]*(width-k)+right[:,None]*k
 e=piece*width-cand-np.minimum(0,(right-left)[:,None])
 d=np.maximum(0,(e.max(axis=1)+width-1)//width)
 nodes=left+np.maximum(d,np.roll(d,1))
 delta=np.roll(nodes,-1)-nodes
 low=nodes[:,None]*width+delta[:,None]*k+np.minimum(0,delta[:,None])
 req((low>=piece*width).all(),'linear majorant')
 return nodes
def costs(z,scale=1):
 L=len(z);r=L//360
 req(L==360*r and r%scale==0 and 1<=r<=1000,'grid')
 W=r//scale;N=360*scale
 G=np.arange(L)
 F=np.zeros((6,6,L),dtype=np.int64)
 for i in range(6):
  for j in range(6):
   for a in range(T[i]):
    for b in range(j+1):
     F[i,j]+=z[(G+60*r*(b-a-2))%L]
 own=[int(min(F[i,i,0],F[i,i,-1]))for i in range(6)]
 A=np.zeros((6,6,N),dtype=np.int64)
 for i,j in groups(range(6),2):
  R=F[i,j]+F[j,i,::-1]
  A[i,j]=majorant(R,W)
  req(A[i,j].max()<=144*H,'node size')
 return own,A
def all_max(A):
 N=A.shape[2]
 G=np.arange(N)
 D=G[None,:]-G[:,None]
 out={}
 for i,j in groups(range(6),2):
  out[i,j]=int(A[i,j].max())
 for i,j,k in groups(range(6),3):
  out[i,j,k]=int((A[i,j,:,None]+A[i,k,None,:]+A[j,k][D]).max())
 for i,j,k,l in groups(range(6),4):
  # Fix angles 0,u,v,w. Maximize over v,w after pruning by upper sums.
  a=A[i,j];b=A[i,k];c=A[i,l];d=A[j,k];e=A[j,l]
  h=A[k,l][D]
  x=int((b[:,None]+c[None,:]+h).max())
  y=int((d[:,None]+e[None,:]+h).max())
  bound=np.minimum(x+a+d.max()+e.max(),y+a+b.max()+c.max())
  best=0
  for u in np.argsort(bound)[::-1]:
   if bound[u]<=best:break
   p=b+d[G-u];q=c+e[G-u]
   if p.max()+q.max()+a[u]+h.max()<=best:continue
   best=max(best,int(a[u]+(p[:,None]+q[None,:]+h).max()))
  out[i,j,k,l]=best
 return out
