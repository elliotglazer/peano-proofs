"""Trust-region maximization near a sampled line-power certificate. Exploratory."""
import numpy as np
from scipy.special import j0
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from time import monotonic
N=86
D=np.array([86,86,43,85,43,85,43])
L=np.array([6.2,16,0,0,0,0,0])
def make(file,scale=10**7,t=3.82,M=470,R=1.5,gain=2/9,delta=.04):
 v=np.round(np.loadtxt(file)*scale)/scale
 w=v[:7]
 W=w/D
 y=v[10:].reshape(-1,7)
 K=(len(y)-3)//4
 assert len(y)==4*K+3
 g,b,e=v[7:10]
 def penalty(r,s):return np.maximum(0,(np.abs(r*r-s*s)+1)/2-R)*gain/(N*R)
 def table(r,unit=False):
  if unit:return y[-1]
  a=np.where(r>2,2*K+1+K*(r-2)/2,r*K)
  i=np.floor(a).astype(int)
  return y[i]+(a-i)[...,None]*(y[i+1]-y[i])
 def cheb(a):
  return np.stack([a,2*a*a-1,4*a**3-3*a,8*a**4-8*a*a+1,16*a**5-20*a**3+5*a],axis=-1)
 def phi(r):
  return np.stack([r*r,(1-j0(t*r))/(1-j0(t))],axis=-1)
 def pc(r,c,unit=False):
  V=table(r,unit)
  rad=phi(r)
  tri=cheb(1-r*r/2)
  h= c+(r>2)*2-unit*e
  h=h+c*((rad-2)@w[:2]-tri@w[2:])-rad[...,0]*W[0]*(V[...,0]+L[0])**2-rad[...,1]*W[1]*(V[...,1]+L[1])**2-(V[...,2:]**2@W[2:])
  if c:
   bonus=(V[...,:2]*rad+y[-1,:2]*(2-rad))@W[:2]+(V[...,2:]*cheb(r/2)+y[-1,2:]*tri)@W[2:]
   h=h+c*(1 if unit else 2)*(bonus-g-penalty(r,1))
  return h-b
 def terms(v,r,s,x,y):
  c=(1+r*r-s*s)/np.maximum(1.e-16,2*r)
  return (v[...,:2]*(1+x-y))@W[:2]+(v[...,2:]*cheb(c))@W[2:]
 O=np.zeros(y.size+3)
 O[-3:]=[M*(N-2),N*(N-1)/2,M]
 O[-10:-3]=2*M*W*np.array([2,2,1,1,1,1,1])
 x0=np.r_[y.ravel(),g,b,e]
 margin=O@x0+M*(2*w[:2]@(L[:2]-1)-w[2:].sum())-7310+4*(37*M-155*84)/9+(M-22/7*.725*N)*gain/R
 print('initial',margin,flush=True)
 I=[];J=[];V=[];rhs=[];seen=set()
 def row(coeff,cost):
  for k,x in coeff:
   if x:I.append(len(rhs));J.append(k);V.append(-x)
  rhs.append(cost)
 def loc(r,unit=False):
  if unit:return [(len(y)-1,1)]
  a=(2*K+1+K*(r-2)/2)if r>2 else r*K
  i=int(a)
  return [(i,1-a+i),(i+1,a-i)]if a>i else [(i,1)]
 def contribution(r,s,unit=False):
  c=(1+r*r-s*s)/(2*r)if r else 0
  hv=W*np.r_[1+phi(r)-phi(s),cheb(c)] if r else np.zeros(7)
  return [(i*7+j,p*x)for i,p in loc(r,unit)for j,x in enumerate(hv)]
 def pairgrad(r,c,unit=False):
  coef=[(y.size+1,-1)]
  if unit:coef.append((y.size+2,-1))
  p=pc(np.array(r),c,unit)
  if c:
   times=c*(1 if unit else 2)
   coef.append((y.size,-times))
   for j,z in contribution(r,1.,unit)+contribution(1.,r,True):coef.append((j,times*z))
  wq=W*np.r_[phi(r),np.ones(5)]
  grad=-2*wq*(table(np.array(r),unit)+L)
  for i,q in loc(r,unit):
   for j,x in enumerate(grad):coef.append((i*7+j,q*x))
  return coef,p-wq.sum()*delta*delta
 def pair(r,c,unit=False):
  key=('p',r,c,unit)
  if key in seen:return
  seen.add(key)
  C,p=pairgrad(r,c,unit)
  if c==2:
   q=np.sqrt(max(0,4-r*r))
   A,f=pairgrad(q,c)
   C+=A;p+=f
  row(C,p)
 def triangle(r,s):
  key=(r,s)
  if key in seen:return
  seen.add(key)
  C=contribution(r,s)+contribution(s,r)+[(y.size,-1)]
  row(C,sum(x0[j]*z for j,z in C)-penalty(r,s))
 def detect(new,eps=0,J=512,first=False):
  nonlocal y,g,b,e
  oy,og,ob,oe=y,g,b,e
  y=new[:-3].reshape(-1,7)
  g,b,e=new[-3:]
  pairs=[];triangles=[]
  res=[]
  for c in range(4):
   x=np.linspace(0,2,J*32+1)
   if c==2:x=x[x<=np.sqrt(2)]
   if c==3:x=np.linspace(2.0000000001,6,J*64+1)
   z=pc(x,c%3)
   if c==2:z+=pc(np.sqrt(4-x*x),2)
   res.append(z.min())
   for k in np.arange(0,len(z),J//16):
    l=k+z[k:k+J//16].argmin()
    if z[l]<eps or first and z[l]<.003:pairs.append((float(x[l]),c%3))
  low=1;pt=None
  r=np.r_[np.arange(0,6*J+1)/J]
  vr=table(r);rr=phi(r)
  for k in range(J+1):
   i=max(0,(J-k+1)//2);j=len(r)-k
   x=r[i:j];z=r[i+k:]
   a=terms(vr[i:j],x,z,rr[i:j],rr[i+k:])+terms(vr[i+k:],z,x,rr[i+k:],rr[i:j])-g-penalty(x,z)
   if a.min()<low:low=a.min();pt=(x[a.argmin()],z[a.argmin()])
   a0=np.flatnonzero(a<eps)
   if len(a0):
    for ix in np.split(a0,np.flatnonzero(np.diff(a0)>1)+1):
     l=ix[a[ix].argmin()]
     triangles.append((float(x[l]),float(z[l])))
  y,g,b,e=oy,og,ob,oe
  print('mesh',np.round(res,8),'triangle',low,'at',pt,'cuts',len(pairs),len(triangles),flush=True)
  q=len(rhs)
  for r,c in pairs:pair(r,c)
  for r,s in triangles:triangle(r,s)
  return len(rhs)-q
 for c in range(3):
  pair(1.,c,True)
 for r in np.arange(0,6+1/(4*K),1/(2*K)):
  for c in range(3 if r<=np.sqrt(2)else 2 if r<=2 else 1):
   pair(r,c)
  for s in np.arange(max(r,1-r),min(6,1+r)+1/(4*K),1/(2*K)):
   triangle(r,s)
 pair(2.0000000001,0)
 bounds=[(-delta,delta)]*y.size+[(None,None)]*3
 for i in range(2):
  for j in range(2,7):bounds[7*i+j]=(0,0)
 return locals()

def run(file,out,delta=.02,loops=10,M=470,R=1.5,gain=2/9):
 a=make(file,delta=delta,M=M,R=R,gain=gain)
 rhs=a['rhs']
 O=a['O']
 x=a['x0']
 margin=a['margin']
 detect=a['detect']
 def it():
  A=coo_matrix((a['V'],(a['I'],a['J'])),shape=(len(rhs),len(x))).tocsr()
  res=linprog(-O,A_ub=A,b_ub=rhs,bounds=a['bounds'],method='highs-ipm')
  if not res.success:raise ValueError(res.message)
  return res.x
 detect(x,eps=-.000003,J=256,first=True)
 for i in range(loops):
  now=monotonic()
  X=it()
  print(i,len(rhs),'margin',round(margin+O@X,8),'s',round(monotonic()-now,2),flush=True)
  y=x+X
  np.savetxt(out,np.r_[a['w'],y[-3:],y[:-3]],fmt='%.12f')
  added=detect(y,eps=-1.e-6 if i>1 else -.000015,J=512 if i>1 else 256)
  if not added:break
