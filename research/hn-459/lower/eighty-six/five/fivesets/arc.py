"""Contract a cubic-coordinate box on the unit circle using its six monotone arcs."""
from itertools import permutations
from math import isqrt
def roots(R):
 P=[];Q=[];B=12*R*R
 for x in range(-2*R,2*R+1):
  z=B-3*x*x;t=isqrt(z)
  p=(t-x)//2;q=(-t-x+1)//2
  P.append((p,p+(4*p*p+4*p*x+x*x!=z)))
  Q.append((q-(4*q*q+4*q*x+x*x!=z),q))
 return tuple(P),tuple(Q)
class Arcs:
 def __init__(self,n):
  self.S=143*n;R=self.R=145*n
  self.p,self.q=roots(R)
  self.arcs=tuple(permutations(range(3)))
 def boxes(self,l,h,d):
  p,q=self.p,self.q;R=self.R;z=2*R
  for i,j,k in self.arcs:
   a,b,c=d+i,d+j,d+k
   L,H=max(R,l[a]),min(z,h[a])
   U,V=max(-z,l[b]),min(-R,h[b])
   if H<L or V<U:continue
   x=max(l[c],-R,p[H+z][0],q[V+z][0])
   y=min(h[c],R,p[L+z][1],q[U+z][1])
   if x>y:continue
   P=max(L,p[y+z][0]);M=min(H,p[x+z][1])
   Q=max(U,q[y+z][0]);N=min(V,q[x+z][1])
   if P>M or Q>N:continue
   yield ((a,P,M),(b,Q,N),(c,x,y))
 def reduce(self,l,h,d):
  b=list(self.boxes(l,h,d))
  if not b:return False
  if len(b)==1:
   for i,p,q in b[0]:l[i],h[i]=p,q
   return True
  L=[2*self.R]*3;H=[-2*self.R]*3
  for s in b:
   for i,p,q in s:
    t=i-d
    if p<L[t]:L[t]=p
    if q>H[t]:H[t]=q
  l[d:d+3]=L;h[d:d+3]=H
  return True
def controls():
 from fractions import Fraction as F
 from math import floor,ceil
 for n in (1,8,64):
  A=Arcs(n);R=A.R
  # Parametrize (2R,-R,-R) along (t-1,1,-t) and take its second intersection.
  for j in range(-200,201):
   t=F(j,32)
   d=[t-1,1,-t];w=F(6*R)*(1-t)/sum(z*z for z in d)
   q=[x+w*z for x,z in zip((2*R,-R,-R),d)]
   if sum(x*x for x in q)!=6*R*R or sum(q):raise ArithmeticError('parametrization')
   a=list(map(floor,q));b=list(map(ceil,q))
   if not A.reduce(a,b,0)or not all(lo<=u<=hi for u,lo,hi in zip(q,a,b)):raise ArithmeticError(('false rejection',t,q,a,b))
  if A.reduce([0]*3,[0]*3,0):raise ArithmeticError('zero displacement')
 print('arc controls passed on 1203 rational directions')
if __name__=='__main__':controls()
