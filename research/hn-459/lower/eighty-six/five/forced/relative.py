from collections import Counter
from math import isqrt
from itertools import combinations
def boost(sol):
 v,g,S=sol.v,sol.g,sol.S
 K=24*sol.A.R**2
 class Relative(g.Support):
  def __init__(self,a):
   super().__init__(a)
   self.a=a
   self.paths={}
   for i in range(len(a)):
    D={i:()}
    loc=[i]
    for s in loc:
     for t in v.bits(a[s]):
      if t in D:continue
      D[t]=D[s]+(self.delta[s,t],)
      loc.append(t)
    for j in D:
     if j>i:self.paths[i,j]=D[j]
  def coherent(self,l,h):
   self.rel={}
   return super().coherent(l,h)
  def cut_check(self,l,h):
   self.rel={}
   return super().cut_check(l,h)
  def possible(self,t,l,h):
   i,j,k,d=t
   if k>=0 or (i,j)in self.delta or (i,j)not in self.paths:
    return super().possible(t,l,h)
   # Values used repeatedly inside this one pass do not stale because
   # the coordinate intervals are fixed until the final forced-point update.
   if (i,j)not in self.rel:self.rel[i,j]=self.compute(i,j,l,h)
   for lo,hi in self.rel[i,j]:
    for q in self.cells[i][d]:
     if lo[0]-S<=q[0]<=hi[0]+S and lo[1]-S<=q[1]<=hi[1]+S and lo[2]-S<=q[2]<=hi[2]+S:
      if sum(max(lo[r],q[r]-S)for r in range(3))<=0<=sum(min(hi[r],q[r]+S)for r in range(3)):
       return True
   return False
  def compute(self,i,j,l,h):
   a,b=3*i,3*j
   L=[l[a+r]-h[b+r]for r in range(3)]
   H=[h[a+r]-l[b+r]for r in range(3)]
   for r in range(3):
    x=y=0
    for d,s in self.paths[i,j]:
     if s==1:x+=l[d+r];y+=h[d+r]
     else:x-=h[d+r];y-=l[d+r]
    L[r]=max(L[r],x);H[r]=min(H[r],y)
   for r in range(3):
    x,y=(r+1)%3,(r+2)%3
    L[r]=max(L[r],-H[x]-H[y]);H[r]=min(H[r],-L[x]-L[y])
    if L[r]>H[r]:return ()
   low=sum(max(0,x,-y)**2 for x,y in zip(L,H));high=sum(max(-x,y)**2 for x,y in zip(L,H))
   for r in range(3):
    x,y=(r+1)%3,(r+2)%3
    low=max(low,(3*max(0,L[r],-H[r])**2+max(0,L[x]-H[y],L[y]-H[x])**2)//2)
    high=min(high,(3*max(-L[r],H[r])**2+max(H[x]-L[y],H[y]-L[x])**2+1)//2)
   if low>K or low>high:return ()
   if not low:
    return (([max(l[a+r],l[b+r])-self.dmax for r in range(3)],[min(h[a+r],h[b+r])+self.dmax for r in range(3)]),)
   p=isqrt(max(0,(K-high)*S*S//(3*high)));q=isqrt((K-low)*S*S//(3*low))+1
   out=[]
   for s in (1,2):
    lo=[];hi=[]
    for r in range(3):
     x,y=(r+s)%3,(r-s)%3
     m,n=L[x]-H[y],H[x]-L[y]
     left=max(max(l[a+r],l[b+r])-self.dmax,((l[a+r]+l[b+r])*S+min(m*p,m*q))//(2*S))
     right=min(min(h[a+r],h[b+r])+self.dmax,((h[a+r]+h[b+r])*S+max(n*p,n*q)+2*S-1)//(2*S))
     if left>right:break
     lo.append(left);hi.append(right)
    else:
     if sum(lo)<=0<=sum(hi):out.append((lo,hi))
   return tuple(out)
 return Relative
