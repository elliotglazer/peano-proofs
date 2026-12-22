"""Reconstruction of the exploratory 86-point mesh search. No proof uses its output."""
from cap86 import load
import numpy as np
from fractions import Fraction as F
from pathlib import Path
import sys
def objective(d,step=512,m=473):
 vs=[];hs=[];rows=[]
 scalar=d.S
 def block(c,x,f=False,u=False):
  vals=[(a+b)/2/d.P for (a,b) in d.phi(x)]
  v=[t/d.Y for t in (d.U if u else d.table(x,f))]
  tri=d.cheb(2*scalar**2-x*x,2*scalar**2) if c else (0,)*4
  a=[86*c*(p-2)for p in vals]+[-(43. if i%2 else 85)*c*z/d.P for i,z in enumerate(tri)]
  q=2*c if not u else c
  K=0
  if c:
   half=d.cheb(x,2*scalar)
   K=sum(float(d.W[j])*(v[j]*vals[j]+d.U[j]/d.Y*(2-vals[j]))for j in range(2))
   K+=sum(float(d.W[j])*(v[j]*half[j-2]+d.U[j]/d.Y*tri[j-2])/d.P for j in range(2,6))
  n=c+2*f+q*(K-float(d.G))
  b=[*(vals),1,1,1,1];
  return np.array([n,-float(u),*a,*(p*r**2 for p,r in zip(b,v)),*(2*p*r for p,r in zip(vals,v)),*vals])
 for c in range(3):
  for i in list(range(2*step+1))+[-1]:
   x=i*scalar//step if i>=0 else scalar
   v=block(c,x,False,i<0)
   if c==2:
    y=d.reflect(x,x)[0]; v=(v+block(c,y))/2.
   rows.append((c,i/step));vs.append(v)
 for i in range(2*step,6*step+1):
  vs.append(block(0,i*scalar//step,True));rows.append(('far',i/step))
 vs=np.array(vs)
 w=np.array([float(k)for k in d.W])
 h=2*sum(w[:2]*d.U[:2])/d.Y+sum(w[2:]*d.U[2:])/d.Y
 J=2*h+84*float(d.G)
 vs[:,0]+=J*m/3655
 vs[:,1]+=m/3655
 vs[:,2:8]-=m/3655*np.array([172,172,85,43.,85,43.])
 vs[:,2:8]*=w;vs[:,8:14]*=w;vs[:,14:16]*=w[:2];vs[:,16:18]*=w[:2]
 def model(x,grad=False):
  eta=x[-1]
  t=x[:6];u=x[6:8]
  L=vs[:,0]+vs[:,1]*eta+vs[:,2:8]@t-vs[:,8:14]@(1/t)-vs[:,14:16]@(u/t[:2])-vs[:,16:18]@(u*u/t[:2])+m/3655*172*(w[:2]@u)
  if not grad:return L
  G=np.zeros((len(L),9))
  G[:,:6]=vs[:,2:8]+vs[:,8:14]/(t*t)
  G[:,:2]+=(vs[:,14:16]*u+vs[:,16:18]*u*u)/(t[:2]**2)
  G[:,6:8]=m/3655*172*w[:2]-(vs[:,14:16]+2*vs[:,16:18]*u)/t[:2]
  G[:,-1]=vs[:,1]
  return L,G
 return model,rows

def optimize(model,rows,m=473):
 x=np.array([1]*6+[6.5,16,-.033])
 for j in range(0,22):
  delta=.03*2**-j
  for iterations in range(50):
   L,G=model(x,True)
   p=np.exp((L.min()-L)/delta);p/=p.sum()
   grad=p@G
   H=((G.T*p)@G-np.outer(grad,grad))/delta+np.eye(9)*.9

   d=np.linalg.solve(H,grad)
   n=min(1,.25/np.linalg.norm(d))
   objective=L.min()-np.log(np.exp((L.min()-L)/delta).sum())*delta
   while n>1e-12:
    LL=model(x+n*d)
    obj=LL.min()-np.log(np.exp((LL.min()-LL)/delta).sum())*delta
    if obj>=objective+1e-4*n*(d@grad):
     break
    n/=2
   x+=n*d
   if (d@grad)*n<1e-12:break
  if j in [0,5,10,21]:print(j,iterations,x,L.min()*3655,7310-4*(37*m-155*84)/9)
 return x

if __name__=='__main__':
 d=load(Path(sys.argv[1]).resolve())
 model,rows=objective(d,128)
 x=optimize(model,rows)
 model,rows=objective(d,512)
 for y in [x,np.array([.9775]*6+[6.4257,15.8205,-.0337])]:
  v=model(y)
  print('Mesh minimum',v.min()*3655,'attained near',rows[v.argmin()])
