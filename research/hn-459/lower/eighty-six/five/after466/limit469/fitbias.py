"""Mesh study of additional positive definite kernels in the pair bound."""
import numpy as np
from scipy.special import j0
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from time import monotonic
def solve(K=10,S=2,h=.4,M=472,dist=6,T=(.7,3.8),L0=(6.5,16.),angles=(2,3,4,5),
          cov=(),more=(),lap=(),limit=1.5,gain=2/9,filename=None,verbose=1,N=86,prune=True):
    st=monotonic()
    T=np.array(T);k0=len(T)
    angles=np.array(angles,dtype=int)
    count=k0+len(angles)
    W=1/np.r_[np.full(k0,N),np.where(angles%2>0,N/2,N-1)]
    L0=np.r_[L0,np.zeros(len(angles))]
    cov=np.array(cov)
    more=np.array(more,dtype=int)
    nadd=len(cov)+len(more)+len(lap)
    def phi(r):
        g=T!=0
        out=np.full(k0,float(r*r))
        out[g]=(1-j0(T[g]*r))/(1-j0(T[g]))
        return out
    def cheb(x):return np.cos(angles*np.arccos(np.clip(x,-1,1)))
    def hv(r,s):return W*np.r_[1+phi(r)-phi(s),cheb((1+r*r-s*s)/(2*r))] if r>0 else np.zeros(count)
    D=2*K+1
    E=D+((dist-2)*K)//2+1
    one=E
    m=E+1
    z0=2*m*count
    more0=z0+count
    nr=more0+nadd+3
    gamma,beta,eta=nr-3,nr-2,nr-1
    def v(i,k):return i*count+k
    def z(i,k):return (i+m)*count+k
    I=[];J=[];V=[];rhs=[];tags=[]
    def row(coeff,r=0,tag=None):
        for k,w in coeff:
            if w:I.append(len(rhs));J.append(k);V.append(-w)
        rhs.append(-r)
        tags.append(tag)
    def loc(r,region=None):
        if region=='unit':return [(one,1)]
        u=D+(r-2)*K/2 if region=='far' or r>2 else K*r
        i=int(u+1.e-10)
        if abs(u-i)<1.e-9:return [(i,1.)]
        return [(i,1-u+i),(i+1,u-i)]
    def edge(r,s,region=None):
        return [(v(i,k),p*c)for i,p in loc(r,region)for k,c in enumerate(hv(r,s))]
    def unit(r):return edge(r,1)+edge(1,r,'unit')
    def penalty(r,s):return max(0,(1+abs(r*r-s*s))/2-limit)*gain/(N*limit)
    def pc(r,c,region=None):
        base=c+2*(region=='far')
        lin=np.r_[phi(r)-2,-cheb(1-r*r/2)]if c else None
        terms=[(beta,-1)]
        if c:terms.extend((z0+j,c*x)for j,x in enumerate(lin))
        if nadd:
            extra=list(-j0(cov*r))+list(-c*np.cos(more*np.arccos(np.clip(1-r*r/2,-1,1))))
            for w,l in lap:
                a=(1-j0(w*r))/(1-j0(w))
                extra.append(c*(a-2)-l*l/N*a)
            terms.extend((more0+j,x)for j,x in enumerate(extra))
        if region=='unit':terms.append((eta,-1))
        if region=='unit':
            if c:
                terms.append((gamma,-c))
                terms.extend((i,2*c*t)for i,t in edge(1.,1.,'unit'))
        elif c:
            terms.append((gamma,-2*c))
            terms.extend((i,2*c*t)for i,t in unit(r))
        w=W*np.r_[phi(r),np.ones(len(angles))]
        for i,p in loc(r,region):
            for k,y in enumerate(w):terms.append((z(i,k),-p*y))
        if c:base-=(1 if region=="unit" else 2)*c*penalty(r,1)
        return terms,base
    def pair(r,c,region=None):
        term,base=pc(r,c,region)
        if c==2:
            s=np.sqrt(max(0,4-r*r))
            extra,cost=pc(s,c,'unit'if region=='complement'else None)
            term+=extra;base+=cost
        row(term,-base,('p',r,c,region))
    radii=np.linspace(-8,8,round(16/h)+1)
    h=16./(len(radii)-1)
    for i in range(m):
        for k,start in enumerate(L0):
            for v0 in (-8,8):row([(v(i,k),np.sign(v0)),(z0+k,8)])
            for t in radii:
                row([(z(i,k),1),(v(i,k),-2*(start+t)),(z0+k,-start**2+t*t-h*h/4)])
    for j in range(2*S*K+1):
        r=j/(K*S)
        for c in (0,1,2):
            if c==2 and r>1.415:continue
            pair(r,c)
    for j in range((dist-2)*S*K+1):pair(2+j/(S*K),0,'far')
    pair(1,0,'unit')
    pair(1,1,'unit')
    pair(np.sqrt(3),2,'complement')
    grid=[(j/(S*K),None) for j in range(2*S*K+1)]
    grid+=[(2+j/(S*K),'far') for j in range((dist-2)*S*K+1)]
    for i,(r,typ) in enumerate(grid):
        for s,zone in grid[i:]:
            if s-r>1.0000001:break
            if r+s<.9999999:continue
            row(edge(r,s,typ)+edge(s,r,zone)+[(gamma,-1)],penalty(r,s),tag=('e',r,s))
    bounds=[(None,None)]*(count*m)+[(0,None)]*(count*m+count+nadd)+[(None,None)]*3
    for i in range(2):
        for k in range(k0,count):bounds[v(i,k)]=(0,0)
    O=np.zeros(nr)
    O[beta]=N*(N-1)/2;O[eta]=M
    O[z0:more0]=M*np.r_[2*(L0[:k0]-1),-np.ones(len(angles))]
    O[more0:gamma]=np.r_[-N/2*np.ones(len(cov)),-M*np.ones(len(more)),[2*M*(z-1)for w,z in lap]]
    O[gamma]=M*(N-2)
    for i,t in edge(1,0,'unit'):O[i]+=2*M*t
    R=coo_matrix((V,(I,J)),shape=(len(rhs),nr)).tocsr()
    if verbose>1:print(R.shape,R.nnz,flush=True)
    p=linprog(-O,A_ub=R,b_ub=np.array(rhs),bounds=bounds,method='highs-ipm')
    if not p.success:print(p.message);return
    benefit=(M-np.pi*.724612*N)*gain/limit
    bound=-p.fun+benefit
    cap=N*(N-1)-4*(37*M-155*(N-2))/9
    weights=p.x[z0:more0]
    y=p.x[:m*count].reshape(m,count)/np.maximum(weights,1.e-15)
    ex=p.x[more0:gamma]
    pairs=[(*tag[1:],-v)for tag,v in zip(tags,p.ineqlin.marginals)if tag and tag[0]=='p'and v<-1.e-6]
    if verbose:
        print('benefit',round(benefit,5),'limit',limit,flush=True)
        print('K S h',K,S,round(h,3),'bound',round(bound,4),'excess',round(bound-cap,4),'time',round(monotonic()-st,2),flush=True)
        print('sources',[(float(t),round(float(a),5))for t,a in zip((*T,*angles),weights)if a>1.e-6],
              [(str(t),round(float(a),5))for t,a in zip((*cov,*more,*lap),ex)if a>1.e-6],flush=True)
        print('profile',*[round(float(sum(amt*(1+(i==2))for r,c,t,amt in pairs if c==i)),1)for i in range(3)],'far',round(float(sum(amt for r,c,t,amt in pairs if t=='far')),2),flush=True)
    if filename:np.savetxt(filename,np.r_[p.x[z0:],y.flatten()],fmt='%.12f')
    return locals()
