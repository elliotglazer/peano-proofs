"""Exactly one same-cell hit, using only integer interval enclosures."""
import sys
from fractions import Fraction as Q
from math import ceil,floor
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'clean'))
import endpoint
from endpoint import S,W,R,H,B,req,mul,strip

def grid(r):
    # Endpoints of the 75*r arcs, including zero.
    assert 1<=r<=32
    p=Q(31415926535,10**10)
    for j in range(75*r+1):
        t=p*j/(180*r)
        a=x=Q(1)
        b=y=t
        for k in range(1,10):
            a*=-t*t/((2*k)*(2*k-1))
            b*=-t*t/((2*k)*(2*k+1))
            x+=a
            y+=b
        yield floor(S*x)-1,ceil(S*x)+1,floor(S*y)-1,ceil(S*y)+1

def costs(N,M,r,eps):
    g=strip.geometry(N,M,4,11)
    n=75*r
    cl,cu,sl,su,xl,xu,lo,hi,h3l,h3u,wu=(g[t]for t in
        ('cl','cu','sl','su','xl','xu','lo','hi','h3l','h3u','wu'))
    left=lo+h3l
    right=hi+h3u
    if eps<0:
        sl,su=-su,-sl
        left,right=-right,-left
    m=np.where(hi>lo,right-left,0)
    req(m.min()>=0 and m.max()<=S and wu.max()<=S//35,'row weights')
    req(5*N*M*S*S//35<2**63,'integer sizes')
    possible=np.full_like(xl,n+1)
    certain=np.full_like(xl,n+1)
    levels=[]
    for j,(a,b,c,d) in enumerate(grid(r)):
        ex,ey=mul(cl,cu,a,b)
        gx,gy=mul(sl,su,c,d)
        hx,hy=ex-gy,ey-gx
        ex,ey=mul(sl,su,a,b)
        gx,gy=mul(cl,cu,c,d)
        vx,vy=mul(ex+gx,ey+gy,R,R+1)
        # cos(psi)+rho sin(psi), held constant at 2 past pi/3.
        dl=np.where(hy<=S//2,2*S,hx+vx)
        du=np.where(hx<=S//2,2*S,hy+vy)
        levels.append((dl,du))
        possible=np.where((possible>j)&(hx<=xu+W//2),j,possible)
        certain=np.where((certain>j)&(hy<=xl+W//2),j,certain)
    req(np.all((possible>0)&(certain<=n)&(possible<=certain)),'lower cutoff order')
    # Each row is indexed by its first possible or first certain endpoint.
    idx=np.stack((possible.ravel(),certain.ravel()))
    out=np.zeros((2,2,n+2,n+2),np.int64)
    for k,(dl,du) in enumerate(levels+[(4*S,4*S)]):
        bottom=np.clip(dl-W-xu-left,0,m)
        top=np.clip(du-W-xl-left,0,m)
        req(np.all(bottom<=top),'threshold order')
        if k==n+1:req(np.all(bottom==m),'right sentinel')
        for l,v in enumerate((bottom,top)):
            vals=(v*wu).ravel()
            for j,x in enumerate(idx):
                np.add.at(out[j,l,:,k],x,vals)
    out=np.cumsum(out,axis=2,dtype=np.int64)
    return out,g['denom']

def solve(out,denom,verbose=False):
    n=out.shape[-1]-2
    ((ld,lu),(rd,ru))=out
    # Nodes are adjacent occupied bins or sentinels. The value is
    # the sum through the first bin of the current pair.
    mx=(int(lu.max())+1)*2
    req(5*mx<2**63,'integer limits')
    dp=np.zeros((n+1,n+2),dtype=np.int64)
    pred=np.zeros_like(dp)
    for j in range(1,n+1):
        # i=0 means no predecessor. i>0 uses its LEFT endpoint i-1.
        ix=np.maximum(0,np.arange(j)-1)
        upper=lu[j,j+1:]-ru[ix,j+1:]
        lower=ld[j,j-1]-rd[ix,j-1]
        shift=upper-lower[:,None]
        req(shift.min()>=0,'nonnegative weight')
        step=dp[:j,j,None]+shift
        dp[j,j+1:]=step.max(axis=0)
        pred[j,j+1:]=step.argmax(axis=0)
        req(int(dp[j].max())<mx,'path range')
    j=n+1
    i=int(dp[:,j].argmax())
    a=int(dp[i,j])
    path=[]
    while i:
        path.append(i)
        i,j=int(pred[i,j]),i
    value=Q(H*a,B*denom)
    if verbose:print('path',path[::-1],'raw',a,'upper',value)
    return value

def check(N=512,M=16,r=4,verbose=True):
    z=sum(solve(*costs(N,M,r,sign),verbose)for sign in (1,-1))
    print('one-hit cap',N,M,r,z,'upper in millionths',ceil(10**6*z),flush=True)
    return z

if __name__=='__main__':
    req(check()<=Q(1,4),'single-hit cap failed')
    print('PASS')
