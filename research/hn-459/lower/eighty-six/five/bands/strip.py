"""Integer quadrature for the near-facet band. All interval quantities use scale S."""
from fractions import Fraction as Q
from math import ceil,floor,isqrt
from pathlib import Path
import numpy as np

S=14500000
W=S*143//145
R=isqrt(3*S*S)
H=100000000
B=135935
def req(z,s):
 if not z:raise ArithmeticError(s)
def down(a,b):return a//b
def up(a,b):return -((-a)//b)
def mul(a,b,c,d):
 l=np.minimum(np.minimum(a*c,a*d),np.minimum(b*c,b*d))
 u=np.maximum(np.maximum(a*c,a*d),np.maximum(b*c,b*d))
 return down(l,S),up(u,S)
def absmin(a,b):return np.maximum(0,np.maximum(a,-b))

def cosine_grid(r):
 # Unit r is the number of equal intervals in one degree.
 req(1<=r<=1000,'angular grid')
 half=Q(31415926535,10**10)/(360*r)
 radius=ceil(S*half)+2
 c=[]
 s=[]
 for j in range(45*r):
  t=(2*j+1)*half
  a=Q(1);b=t;u=a;v=b
  for k in range(1,8):
   a*=-t*t/((2*k)*(2*k-1));b*=-t*t/((2*k)*(2*k+1))
   u+=a;v+=b
  c.append(floor(u*S));s.append(floor(v*S))
 x=c+s[::-1];y=s+c[::-1]
 C=np.array(x+[-z for z in y]+[-z for z in x]+y,dtype=np.int64)
 T=np.array(y+x+[-z for z in y]+[-z for z in x],dtype=np.int64)
 return C-radius,C+radius,T-radius,T+radius

def geometry(N,M,intercept=8,slope=9):
 req(1<=N<=8192 and 1<=M<=512 and N*M<=1048576,'quadrature grid')
 req(0<=intercept<=30 and 0<=slope<=20,'band')
 # Coordinates refer to z=j/(12N), with z=tan(theta/2).
 j=np.arange(N+1,dtype=np.int64)[:,None]
 D=12*N
 den=D*D+j*j
 cl=down(S*(D*D-j*j),den)[1:];cu=up(S*(D*D-j*j),den)[:-1]
 sl=down(S*(2*D*j),den)[:-1];su=up(S*(2*D*j),den)[1:]
 hl=cl-W;hu=cu-W
 req(hl.min()>=0 and hu.max()<=S//70 and su.max()<S//5,'first intervals')
 Ll=down(sl*R,S);Lu=up(su*(R+1),S)
 P0=down(S*(intercept*D+100*slope*j[:-1]),100*D)
 P1=up(S*(intercept*D+100*slope*j[1:]),100*D)
 A=np.arange(M,dtype=np.int64)[None,:]*2-M
 dl=down(np.minimum(A*hl,A*hu),2*M)
 du=up(np.maximum((A+2)*hl,(A+2)*hu),2*M)
 wl=down(hl*(S+cl),S);wu=up(hu*(S+cu),S)
 # Enclose the base interval for Y from outside, and from inside.
 ylo=np.maximum(dl-down((cu-Ll)+1,2),-du-down((cu+Lu)+1,2))
 yhi=np.minimum(du+up(cu-Ll,2),-dl+up(cu+Lu,2))
 ilo=np.maximum(du-down(cl-Lu,2),-dl-down(cl+Ll,2))
 ihi=np.minimum(dl+down(cl-Lu,2),-du+down(cl+Ll,2))
 h3l=down(3*hl,2);h3u=up(3*hu,2)
 # X relative to the working cell for the upper apex.
 xl=W//2-up(Lu,2)+dl;xu=W//2-down(Ll,2)+du
 req(xl.min()>0,'positive offset')
 outer=np.minimum(P1,3*W-2*S-xl)
 lo=np.maximum(ylo,-outer-h3u)
 hi=np.minimum(yhi,outer-h3l)
 hi=np.where(xl<3*W//2-S,hi,lo)
 inner=np.minimum(P0,3*W-2*S-xu)
 left=np.maximum(ilo,-inner-h3l)
 right=np.minimum(ihi,inner-h3u)
 right=np.where(xu<3*W//2-S,right,left)
 # Lower apex in the reversed orientation has delta,Y replaced by -delta,-Y.
 xu2=W//2-down(Ll,2)-dl
 other=np.minimum(P0,3*W-2*S-xu2)
 bothlo=np.maximum(left,-other+h3u)
 bothhi=np.minimum(right,other+h3l)
 bothhi=np.where(xu2<3*W//2-S,bothhi,bothlo)
 denom=12*N*M*S*S
 # wl <= wu <= S/35 and any length is at most 6S/5.
 req(wu.max()<=S//35 and max((yhi-ylo).max(),(ihi-ilo).max())<=6*S//5,'weight limits')
 req(N*M*(S//35)*(6*S//5)<2**63,'signed integer sum')
 def total(a,b):return int(np.sum(wl*np.maximum(0,b-a),dtype=np.int64))
 def discount(a,b):return H-down(total(a,b)*H*H,denom*B)
 single=discount(left,right)
 double=discount(bothlo,bothhi)
 req(0<single<=double<H,'discount bounds')
 return locals()
def generate(N,M,r,intercept=8,slope=9,verbose=False):
 g=geometry(N,M,intercept,slope)
 cl,cu,sl,su,lo,hi,xl,xu,h3l,h3u,wu,denom=(g[key]for key in
    ('cl','cu','sl','su','lo','hi','xl','xu','h3l','h3u','wu','denom'))
 # Coarse vertical and horizontal enclosures prune whole rows.
 rowleft=lo.min(axis=1,keepdims=True);rowright=hi.max(axis=1,keepdims=True)
 rowxl=xl.min(axis=1,keepdims=True);rowxu=xu.max(axis=1,keepdims=True)
 ans=[]
 for i,(a,b,c,d) in enumerate(zip(*cosine_grid(r))):
  # cos(theta+beta), sqrt(3)*sin(theta+beta)
  ex,ey=mul(cl,cu,a,b);gx,gy=mul(sl,su,c,d)
  ux,uy=ex-gy,ey-gx
  ex,ey=mul(sl,su,a,b);gx,gy=mul(cl,cu,c,d)
  vx,vy=mul(ex+gx,ey+gy,R,R+1)
  vl=vx+h3l;vu=vy+h3u
  u=absmin(rowxl+ux,rowxu+uy)
  ok=(u<=W//2)&(rowleft<rowright)&(rowleft<W-u-vl)&(rowright>-W+u-vu)
  rows=np.flatnonzero(ok[:,0])
  if rows.size:
   u=absmin(xl[rows]+ux[rows],xu[rows]+uy[rows])
   x=np.maximum(lo[rows],-W+u-vu[rows])
   y=np.minimum(hi[rows], W-u-vl[rows])
   ans.append(int(np.sum(np.where(u<=W//2,np.maximum(0,y-x),0)*wu[rows],dtype=np.int64)))
  else:ans.append(0)
  if verbose and i%(30*r)==0:print('degrees',i//r,flush=True)
 scale=denom*B*2
 bounds=np.array([up((v+ans[(180*r-i-1)%(360*r)])*H*H,scale) for i,v in enumerate(ans)],dtype=np.int64)
 return g['single'],g['double'],bounds
def save(p,N,M,r,intercept=8,slope=9):
 x,y,z=generate(N,M,r,intercept,slope,True)
 print('band',N,M,r,intercept,slope,'single',x,'double',y,'max',z.max(),flush=True)
 with Path(p).open('w',encoding='ascii',newline='\n')as f:
  print(N,M,r,intercept,slope,x,y,file=f)
  for j in range(360):print(*map(int,z[j*r:(j+1)*r]),file=f)
if __name__=='__main__':
 import sys
 save(sys.argv[1],*map(int,sys.argv[2:]))
