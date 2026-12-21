"""Certified endpoint discounts for one or two equilateral completions."""
from pathlib import Path
import sys
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'bands'))
import strip
from strip import S,W,H,R,B,mul,up,down,req
def raw(spec=(2048,64,60,4,11),verbose=False):
 n,m,r,p,q=spec
 z=strip.geometry(n,m,p,q)
 cl,cu,sl,su,dl,du,Ll,Lu,ilo,ihi,lo,hi,wl,denom=(z[k]for k in
    ('cl','cu','sl','su','dl','du','Ll','Lu','ilo','ihi','lo','hi','wl','denom'))
 # Relative horizontal coordinate of the initial endpoint.
 xl=W+dl-up(cu,2);xu=W+du-down(cl,2)
 # Outer intervals for the two apices and their simultaneous region.
 l2=-hi[:,::-1];u2=-lo[:,::-1]
 region=((lo,hi),(l2,u2),(np.maximum(lo,l2),np.minimum(hi,u2)))
 # For the right endpoint of the new spoke, test the original cell or
 # the other endpoint's cell. Their interiors are disjoint.
 xmin=xl.min(axis=1,keepdims=True);xmax=xu.max(axis=1,keepdims=True)
 values=[]
 for j,(a,b,c,d) in enumerate(zip(*strip.cosine_grid(r))):
  ex,ey=mul(cl,cu,a,b);fx,fy=mul(sl,su,c,d)
  hx,hy=ex-fy,ey-fx
  ex,ey=mul(sl,su,a,b);fx,fy=mul(cl,cu,c,d)
  vx,vy=mul(ex+fx,ey+fy,R,R+1)
  # The height coordinate is Y - L/2 + sqrt(3) sin(theta+beta).
  l0=down(Ll,2)-vy;u0=up(Lu,2)-vx
  cost=[0,0,0]
  for off in (0,2*W):
   ix=np.flatnonzero((xmin+hx<=off+W//2)&(xmax+hy>=off-W//2))
   if not len(ix):continue
   absolute=np.maximum(off-xl[ix]-hx[ix],xu[ix]+hy[ix]-off)
   left=np.maximum(ilo[ix],u0[ix]-W+absolute)
   right=np.minimum(ihi[ix],l0[ix]+W-absolute)
   full=np.where(absolute<=W//2,np.maximum(0,right-left),0)
   if not full.any():continue
   for i,(x,y) in enumerate(region):
    inside=np.maximum(0,np.minimum(right,y[ix])-np.maximum(left,x[ix]))
    delta=np.maximum(0,full-inside)
    cost[i]+=int(np.sum(wl[ix]*delta,dtype=np.int64))
  values.append(cost)
  if verbose and j%(30*r)==0:print('endpoint',j//r,flush=True)
 # For signed angle reversal reflect across the x-axis. A left apex
 # moves to the right and the spoke angle changes sign.
 scale=denom*B*2
 E=np.array([[(x+u)*H*H//scale for x,u in zip(a,(b[1],b[0],b[2]))]
             for a,b in zip(values,reversed(values))],dtype=np.int64).T
 req(0<=E.min()<=E.max()<=H,'endpoint range')
 req((E[0]==E[1,::-1]).all()and(E[2]==E[2,::-1]).all(),'symmetry')
 req((E[2]>=E[:2]).all(),'two possible apices')
 return E
def save(E,file):
 with file.open('w',encoding='ascii',newline='\n')as w:
  print('left right both',file=w)
  for q in E.T:print(*q,file=w)
def load(file):
 with file.open()as f:
  req(f.readline().split()==['left','right','both'],'endpoint header')
  return np.array([list(map(int,row.split()))for row in f],dtype=np.int64).T
if __name__=='__main__':
 a=raw(verbose=True)
 save(a,root/'endpoint.dat')
 print(a.shape,a.max(axis=1))
