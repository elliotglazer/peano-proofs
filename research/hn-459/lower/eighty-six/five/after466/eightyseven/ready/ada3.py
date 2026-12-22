"""Search scalar radial and Gram matrices for an all-triangle bound. Floating-point exploration."""
import numpy as np
from scipy.special import jv
import clarabel
from scipy import sparse as sp
from itertools import combinations_with_replacement
from time import perf_counter
from functools import lru_cache

class Shape:
    def __init__(self,B=6,K=8,J=32,H=12,mode='pow',N=86,M=468,g=0,R=1.5):
        self.B=B;self.K=K;self.J=J;self.N=N;self.M=M;self.g=g;self.R=R;self.mode=mode
        self.H=H
        self.kn=np.linspace(0.,2.,J+1)
        self.W=len(self.kn)+3
        self.beta=0;self.eta=1;self.Q=len(self.kn)+2
        self.modes=np.arange(K+1)
        self.factors=[];self.offsets=[self.W];self.sizes=[];self.basis=[]
        self.start=perf_counter()
        for k in self.modes:
            x=np.linspace(0,6,121)
            A=self.raw(x,k)
            U,d,V=np.linalg.svd(A,full_matrices=False)
            z=d>1.e-7*d[0]
            self.factors.append(V[z].T/d[z]*4)
            D=int(sum(z))+1
            self.sizes.append(D)
            self.offsets.append(self.offsets[-1]+D*(D+1)//2)
            j,i=np.tril_indices(D)
            self.basis.append((i,j,np.where(i==j,1.,np.sqrt(2))))
        self.n=self.offsets[-1]
        self.I=np.eye(self.W)
        self.c=np.zeros(self.n)
        self.c[0]=-1.
        self.c[1]=-2*M/(N*(N-1))
        self.cap=N*(N-1)-4*(37*M-155*(N-2))/9
        self.fixed=g/R*(M-22/7*.725*N)

    def raw(self,r,k):
        c=1 if self.mode=='raw' and k>0 else k
        a=r**c
        if self.mode=='decay':a=a/(1+r*r)**(c/2)
        if self.mode=='gauss':a=a*np.exp(-.5*r*r*k)
        return np.c_[a,jv(k,r[:,None]*np.arange(1,self.B)*.955)]

    def U(self,k,r):
        x=np.maximum(0,r)
        V=self.raw(x,k)@self.factors[k]
        return np.c_[V*(r>=0)[:,None],(r<0)]
    
    def q(self,r):
        # -1 indicates the exceptional row at unit distance.
        t=np.clip(r*self.J/2,0,self.J)
        i=np.minimum(np.floor(t).astype(int),self.J-1)
        T=(t-i)[:,None]
        return (r<0)[:,None]*self.I[self.Q]+((0<=r)&(r<=2))[:,None]*((1-T)*self.I[2+i]+T*self.I[3+i])

    def Krow(self,tri,full=True):
        # Constraint K + sum f + excess <=0
        n=len(tri)
        flat=tri.ravel()
        q=self.q(flat).reshape((n,3,self.W)).sum(axis=1)
        q[:,0]+=3
        q[:,1]+=(tri<0).sum(axis=1)
        rhs=2*(tri>2).sum(axis=1).astype(float)
        R0=np.abs(tri);a,b,c=R0.T
        ang=[]
        for i in range(3):
            B,C=R0[:,(i+1)%3],R0[:,(i+2)%3]
            u=np.clip((B*B+C*C-R0[:,i]**2)/np.maximum(1.e-20,2*B*C),-1,1)
            ang.append(np.arccos(u))
            if self.g:
                rhs-=(self.N-2)*(tri[:,i]<0)*(self.g/(self.N*self.R))*np.maximum(0.,(1+np.abs(B*B-C*C))/2-self.R)
        q/=self.N-2;rhs/=self.N-2
        blocks=[q]
        uni,ind=np.unique(flat,return_inverse=True)
        for k in self.modes:
            S=self.U(k,uni)
            v=S[ind].reshape((n,3,-1))
            i,j,l=self.basis[k]
            M=np.zeros((n,len(l)))
            for t in range(3):
                x=v[:,(t+1)%3]; y=v[:,(t+2)%3]
                M+=v[:,t,i]*v[:,t,j]/(self.N-2)
                M+=(x[:,i]*y[:,j]+x[:,j]*y[:,i])*(.5*np.cos(k*ang[t]))[:,None]
            blocks.append(M*l)
        return np.hstack(blocks),rhs

    def pair(self,r):
        n=len(r)
        tri=np.c_[r,-np.ones(n),-np.ones(n)]
        U,v=self.Krow(tri)
        # h=1-(K+inc+sum f)/(1 or 3)
        c=np.where(r<0,3,1)
        return U/c[:,None],1.+v/c
    
    def pairs(self,r):
        n=len(r)
        s=np.sqrt(np.maximum(0,4-r*r))
        z=np.r_[r,s,-1.,np.sqrt(3)]
        I=np.r_[np.arange(n),2*n]
        J=np.r_[np.arange(n)+n,2*n+1]
        P,v=self.pair(z)
        Q=self.q(z)
        B=P.copy();B[:,:self.W]-=Q
        C=2*P;C[:,:self.W]-=Q
        return np.vstack([B,C[I]+C[J]]),np.r_[v,2*(v[I]+v[J])]

    def solve(self,tri,pairs,verbose=False):
        QQ=np.zeros((self.W-2,self.n))
        QQ[:,2:self.W]=-np.eye(self.W-2)
        A,Y=self.pairs(pairs)
        blocks=[sp.csc_matrix(QQ),sp.csc_matrix(A)]
        RH=[np.zeros(len(QQ)),Y]
        for i in range(0,len(tri),1500):
            A,y=self.Krow(tri[i:i+1500])
            blocks.append(sp.csc_matrix(A))
            RH.append(y)
        n=self.n
        cones=[clarabel.NonnegativeConeT(sum(len(y)for y in RH))]+[clarabel.PSDTriangleConeT(d)for d in self.sizes]
        blocks.append(sp.hstack([sp.csc_matrix((n-self.W,self.W)),-sp.eye(n-self.W)]))
        X=sp.vstack(blocks).tocsc(); y=np.r_[np.concatenate(RH),np.zeros(n-self.W)]
        settings=clarabel.DefaultSettings()
        settings.verbose=bool(verbose);settings.max_threads=1;settings.max_iter=80
        settings.tol_gap_abs=1.e-8;settings.tol_gap_rel=1.e-8
        sdp=clarabel.DefaultSolver(sp.csc_matrix((n,n)),self.c,X,y,cones,settings)
        sol=sdp.solve()
        x=np.array(sol.x)
        margin=-x@self.c*(self.N*(self.N-1)/2)+self.fixed-self.cap
        slack=y-X@x
        print('sample',len(tri),len(pairs),'status',sol.status,sol.iterations,'margin',round(float(margin),4),'violation',round(float(max(-slack[:len(y)-n+self.W])),9),'time',round(perf_counter()-self.start,2),flush=True)
        self.x=x
        self.slack=slack[self.W-2+len(Y):self.W-2+len(Y)+len(tri)]
        self.gram=[]
        for k in self.modes:
            d=self.sizes[k];G=np.zeros((d,d));i,j,l=self.basis[k]
            G[i,j]=G[j,i]=x[self.offsets[k]:self.offsets[k+1]]/l
            self.gram.append(G)
        return x

    def initial(self):
        r=np.r_[0,2*np.sin(np.arange(1,self.H+1)*np.pi/(2*self.H)),np.linspace(2.000002,6,self.H//2+1)]
        T=[(x,y,z) for x,y,z in combinations_with_replacement(r,3)if x+y>=z-1.e-9]
        T.extend((x,y,-1.)for x,y in combinations_with_replacement(r,2)if x+y>=1-1.e-9 and y-x<=1+1.e-9)
        return np.asarray(T),np.r_[np.linspace(0,2**.5,3*self.J+1)]

    def scores(self,T,r):
        n=len(T)
        q=self.q(r)@self.x[:self.W]
        s=q+self.x[0]+(r<0)*self.x[1]-2.*(r>2)
        K=np.zeros(n)
        T0=T[:,:]
        for j in range(3):
            i=T0[:,j];u=T0[:,(j+1)%3];v=T0[:,(j+2)%3]
            a=r[u]**2;b=r[v]**2
            z=np.clip((a+b-r[i]**2)/np.maximum(1.e-20,2*np.sqrt(a*b)),-1,1)
            t0=np.ones(n);t1=z
            for k in self.modes:
                if j==0:
                    if k==0:G=[]
                    U=self.U(k,r)
                    W=U@self.gram[k]@U.T
                    G.append(W)
                    s+=np.diag(W)
                K+=G[k][u,v]*t0
                t0,t1=t1,2*z*t1-t0
            if self.g:
                K+=(r[i]<0)*(self.g/(self.N*self.R))*np.maximum(0.,(1+np.abs(a-b))/2-self.R)
        return K+s[T].sum(axis=1)/(self.N-2)

    def diagnose(self,D=16,add=180,gap=.15,pairs=600):
        r=np.r_[np.linspace(0,6,6*D+1),-1.]
        a=np.arange(6*D+1)
        j,z=np.triu_indices(6*D+1)
        T=[]
        for i in a:
            ok=(j>=i)&(z<=i+j)
            T.append(np.column_stack((np.full(ok.sum(),i),j[ok],z[ok])))
        ok=(z-j<=D)&(z+j>=D)
        T.append(np.column_stack((j[ok],z[ok],np.full(ok.sum(),len(r)-1))))
        T=np.vstack(T)
        s=self.scores(T,r)
        w=[]
        step=max(1,round(gap*D))
        cells=set()
        for i in np.argsort(-s):
            if s[i]<1.e-7 or len(w)>=add:break
            block=tuple(T[i]//step)
            if block not in cells:
                cells.add(block)
                w.append(i)
        t=np.linspace(0,np.pi/4,pairs+1)
        X=2*np.sin(t)
        A,b=self.pairs(X)
        e=A@self.x-b
        L=len(X)
        y=np.maximum.reduce([e[:L],e[L:2*L],e[2*L+2:3*L+2]])
        hit=np.where((y>1.e-7)&(y>=np.r_[-100,y[:-1]])&(y>=np.r_[y[1:],-100]))[0]
        print('probe',D,'triples',len(T),'hit',len(w),'max',round(max(s),7),'worst',r[T[np.argmax(s)]],'pairs',len(hit),round(max(e),7),flush=True)
        return r[T[w]],X[hit]

    def run(self,loops=5,mesh=16,add=180,filename=None):
        tri,pair=self.initial()
        seed=len(tri)
        for j in range(loops):
            x=self.solve(tri,pair)
            if filename:
                np.savez(filename,x=x,tri=tri,pair=pair)
            cut,X=self.diagnose(D=mesh,add=add,gap=.18 if j<2 else .08)
            if not len(cut)+len(X):break
            tri=np.vstack((tri[(self.slack<.00025)|(np.arange(len(tri))<seed)],cut))
            pair=np.unique(np.r_[pair,X])
        return x

    def reload(self,file):
        z=np.load(file)
        self.x=z['x'];self.gram=[]
        for k in self.modes:
            d=self.sizes[k];G=np.zeros((d,d));i,j,l=self.basis[k]
            G[i,j]=G[j,i]=self.x[self.offsets[k]:self.offsets[k+1]]/l
            self.gram.append(G)
        return z['tri'],z['pair']

    def run2(self,file,loops=11,mesh=32,add=450):
        tri,pair=self.initial()
        seed=len(tri)
        for j in range(loops):
            x=self.solve(tri,pair)
            np.savez(file,x=x,tri=tri,pair=pair)
            D=16 if j<=1 else (24 if j<=4 else mesh)
            cut,X=self.diagnose(D=D,add=add,gap=.22 if j<2 else .08,pairs=1800)
            if not len(cut)+len(X) and j>4:break
            keep=((self.slack<.00025)|(np.arange(len(tri))<seed)) if j<5 else ((self.slack<.0001)|(np.arange(len(tri))<seed))
            tri=np.vstack((tri[keep],cut))
            pair=np.unique(np.r_[pair,X])
        return x

    def separators(self,D=32,maxq=300,eps=1.e-6):
        j,z=np.triu_indices(6*D+1)
        T=[]
        for i in range(6*D+1):
            ok=(j>=i)&(z<=i+j)
            T.append(np.column_stack((np.full(ok.sum(),i),j[ok],z[ok])))
        ok=(z-j<=D)&(z+j>=D)
        T.append(np.column_stack((j[ok],z[ok],np.full(ok.sum(),-1))))
        T=np.vstack(T)
        for step in range(5):
            # Last grid includes all candidate offsets, not an exhaustive proof.
            U=np.unique(T)
            r=np.where(U<0,-1.,U/D)
            E=np.searchsorted(U,T)
            W=np.concatenate([self.scores(E[i:i+100000],r)for i in range(0,len(E),100000)])
            if step==4:break
            ix=np.argsort(-W)
            ix=ix[W[ix]>-.00015/(3**step)+.0000001][:1800]
            t=T[ix]
            opts=np.array([[i,j,k]for i in range(-2,3)for j in range(-2,3)for k in range(-2,3)])
            raw=2*t[:,None,:]+opts[None,:,:]
            raw[t[:,2]<0,:,2]=-1
            w=raw.reshape(-1,3)
            x,y,z=w.T
            D*=2
            ok=(x<=y)&(x>=0)&(y<=6*D)&(((z==-1)&(x+y>=D)&(y-x<=D))|((z>=y)&(z<=x+y)&(z<=6*D)))
            T=np.unique(w[ok],axis=0)
        best=[]
        blocked=set()
        for i in np.argsort(-W):
            if W[i]<=eps or len(best)>=maxq:break
            cl=tuple(T[i]//(D//32))
            if cl in blocked:continue
            blocked.add(cl);best.append(i)
        cut=r[E[best]]
        X=2*np.sin(np.linspace(0,np.pi/4,4001))
        a,b=self.pairs(X)
        err=a@self.x-b
        L=len(X)
        V=np.maximum.reduce([err[:L],err[L:2*L],err[2*L+2:3*L+2]])
        p=X[(V>eps)&(V>=np.r_[-100,V[:-1]])&(V>=np.r_[V[1:],-100])]
        print('fine probe',len(cut),round(max(W),8),r[E[np.argmax(W)]],len(p),round(max(err),8),flush=True)
        return cut,p

    def finish(self,source,name,loops=5):
        tri,pair=self.reload(source)
        for j in range(loops):
            cut,X=self.separators()
            tri=np.vstack([tri,cut]);pair=np.unique(np.r_[pair,X])
            x=self.solve(tri,pair)
            np.savez(name,x=x,tri=tri,pair=pair)
            tri=tri[self.slack<.00015]
        self.separators()
        return x
