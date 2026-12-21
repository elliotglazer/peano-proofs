"""Independent replay with uniform angles, centre-radius boxes and full enumeration."""
from pathlib import Path
from math import isqrt,ceil,factorial
from fractions import Fraction as Q
from itertools import combinations_with_replacement,combinations
import numpy as np
ROOT=Path(__file__).resolve().parent
S=14500000;w=143*S//145;R=isqrt(3*S*S)
H=100000000;B=Q(135935,H)
def check(x,key):
 if not x:raise ArithmeticError(key)
def atan(x,n):
 return sum((-1)**i*x**(2*i+1)/(2*i+1)for i in range(n))
t=2*atan(Q(1,12),12)
pi=16*atan(Q(1,5),18)-4*atan(Q(1,239),15)
def trig(q):
 # Reciprocal power series floor recurrence. Work at 10^24 times the radian.
 K=10**24
 y=int(q*K)
 term=K;a=K;b=0
 for i in range(1,50):
  term=term*y//(K*i)
  if i%2:b+=term if i%4==1 else -term
  else:a+=term if i%4==0 else -term
 return a*S//K,b*S//K
def alternative(N=4096,M=128,r=120):
 check(2*atan(Q(1,12),13)-t<Q(1,10**20),'angle')
 check(16*atan(Q(1,5),19)-4*atan(Q(1,239),16)-pi<Q(1,10**20),'pi')
 check(7**50*10**18<factorial(50),'Taylor')
 check(0<N*M<=524288 and 100<=r<=500,'mesh')
 C,T=np.array([trig(t*(2*j+1)/(2*N))for j in range(N)],dtype=np.int64).T[:,:,None]
 e=ceil(t*S/(2*N))+1
 f=(e+4)//5+2
 h=C-w
 h0=np.maximum(0,h-f);h1=h+f
 L=T*R//S
 g=2*e+5
 z=T*S//(S+C)
 zerr=(51*e+99)//100+5
 u=(2*np.arange(M,dtype=np.int64)[None,:]+1-M)*h//(2*M)
 a=(h+2*M-1)//(2*M)+(f+1)//2+2
 # Y values at the two ends are Y-L/2 and Y+L/2.
 # Horizontal offsets are w+delta-C/2 and -w+delta+C/2.
 # Both still refer to the original centres of these two cells.
 radius=a+(f+g+1)//2+4
 ka=w-np.abs(w+u-C//2)
 kb=w-np.abs(-w+u+C//2)
 low=np.maximum(L//2-ka,-L//2-kb);high=np.minimum(L//2+ka,-L//2+kb)
 X=w//2+u-L//2;ex=a+(g+1)//2+2
 Y=(3*h)//2;ey=(3*f+1)//2+1
 Z=S//25+11*z;ez=11*zerr
 outer=np.minimum(3*w-2*S-X+ex,Z+ez)
 inner=np.minimum(3*w-2*S-X-ex,Z-ez)
 check(X.min()>ex.max(),'offset')
 i0=np.maximum(low+radius,-Y-inner+ey)
 i1=np.minimum(high-radius,-Y+inner-ey)
 i1=np.where(X+ex<3*w//2-S,i1,i0)
 l=np.maximum(low-radius,-Y-outer-ey)
 u=np.minimum(high+radius,-Y+outer+ey)
 u=np.where(X-ex<3*w//2-S,u,l)
 check(h1.max()<S//60 and (u-l).max()<2*S,'sum sizes')
 check(N*M*(S//60)*2*S<2**63,'no overflow')
 def area(p,q):
  return t*int(np.sum(np.maximum(0,q-p)*h0,dtype=np.int64))/(N*M*S*S*B)
 one=H-int(area(i0,i1)*H)
 # Rotate through pi by reversing the two base endpoints.
 two=H-int(area(np.maximum(i0,-i1[:,::-1]),np.minimum(i1,-i0[:,::-1]))*H)
 print('alternative constants',one,two,flush=True)
 lo=l.min(axis=1,keepdims=True);hi=u.max(axis=1,keepdims=True)
 xmax=X.max(axis=1,keepdims=True);xmin=X.min(axis=1,keepdims=True)
 beta=ceil(pi*S/(360*r))+1
 s=[]
 for j in range(360*r):
  c,d=trig(pi*(2*j+1)/(360*r))
  hor=(C*c-T*d)//S
  ver=((T*c+C*d)//S)*R//S+Y
  rh=ex+beta+e+12
  rv=ey+2*(beta+e)+24
  mx=w-np.maximum(0,np.maximum(xmin+hor,-xmax-hor)-rh)
  sel=np.flatnonzero((mx>=w//2)&(lo<=hi)&(lo<=mx-ver+rv)&(hi>=-mx-ver-rv))
  if not len(sel):
   s.append(0);continue
  b=w-np.maximum(0,np.abs(X[sel]+hor[sel])-rh[sel])
  q=np.minimum(u[sel],-ver[sel]+rv+b)
  p=np.maximum(l[sel],-ver[sel]-rv-b)
  s.append(int(np.sum(np.where(b>=w//2,np.maximum(0,q-p),0)*h1[sel],dtype=np.int64)))
 weight=(t+Q(1,10**20))*H/(2*N*M*S*S*B)
 V=np.array([ceil(weight*(v+s[(180*r-1-j)%(360*r)])) for j,v in enumerate(s)],dtype=np.int64)
 return one,two,V
def compare():
 s,d,v=alternative()
 with (ROOT/'profile.dat').open()as f:
  n,m,r,b,c,x,y=map(int,f.readline().split())
  W=np.array([list(map(int,row.split()))for row in f],dtype=np.int64).flatten()
 check(s<=x and d<=y,'alternative discounts')
 D=v.reshape(len(W),-1).max(axis=1)-W
 print('subinterval excess',int(D.max()),'positive count',int((D>0).sum()),flush=True)
 check(D.max()<=0,'alternate enclosure exceeded primary')
 print('PASS')
 return v
if __name__=='__main__':compare()
