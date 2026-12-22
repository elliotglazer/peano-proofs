"""Integer verification of an upper bound for the number of unit distances.

Python 3.12 and NumPy. All analytic inequalities and scaling bounds are
in the paper. The default input is the pinned rational file witness.txt.
"""
from pathlib import Path
from math import isqrt,comb
from hashlib import sha256
import numpy as np

def check(ok):
    if not np.all(ok):raise ArithmeticError("failed verification")

def ceildiv(a,b):
    return -((-a)//b)

Q=10**8
P=10**17
L=100*Q
EPS=3000
pin='58d08a73215461c86e35fbc51704297349df007e3702f9654f08b6157b2c1bea'

def norm(rows):
    return 1+isqrt(max(sum(x*x for x in row)for row in rows))

def diff(rows):
    return [[y-x for x,y in zip(a,b)]for a,b in zip(rows,rows[1:])]

class Verify:
 def __init__(self,path):
    raw=Path(path).read_bytes().replace(b'\r\n',b'\n')
    check(sha256(raw).hexdigest()==pin)
    lines=iter(raw.splitlines())
    def read():return list(map(int,next(lines).split()))
    check(read()==[10,16,96,P])
    check(read()==[10000,-39422,423526])
    self.beta=-39422*(Q//10000)
    self.eta=423526*(Q//10000)
    q=read()
    check(q[0]==10**9 and len(q)==35 and 0<=min(q[1:]) and max(q[1:])<4*10**9)
    self.q=np.array(q[1:],dtype=np.int64)
    self.B=[];self.U=[];self.E=[]
    for k in range(11):
        j,m=read();check(j==k and 1<=m<=5)
        u=read();check(len(u)==m)
        chunks=[];est=[]
        for i in range(96):
            row=read();check(len(row)==6*m)
            b=[row[z*m:(z+1)*m]for z in range(6)]
            if i:check(chunks[-1][-1]==b[0])
            chunks.append(b)
            est.append((norm(b),5*norm(diff(b)),20*norm(diff(diff(b)))))
        self.B.append(chunks);self.U.append(u)
        self.E.append(est+[(norm([u]),0,0)])
    check(next(lines,None)==None)
    self.derivatives()
    
 def derivatives(self):
    # Distances in this routine are in units of 1/16.
    R=list(range(1,97))+[16]
    low=list(range(96))+[16]
    i=np.array(R,np.int64)
    x=i[:,None,None];y=i[None,:,None];z=i[None,None,:]
    t=np.array(low,np.int64)
    a=t[:,None,None];b=t[None,:,None];c=t[None,None,:]
    area=(a+b+c)*np.maximum(0,a+b-z)*np.maximum(0,b+c-x)*np.maximum(0,a+c-y)
    den=(2*x*y)**2
    area=np.minimum(area,den)
    self.H=np.zeros((97,97),np.int64)
    self.J=np.zeros(97,np.int64)
    PH=np.zeros((97,97,97),np.int64)
    for k,est in enumerate(self.E):
        # "up" applies to nonnegative Python integers alone.
        def up(m):return ceildiv(m*256*L,P**2*16**(2*k))
        A=np.zeros((4,97,97),np.int64)
        for d,r in enumerate(R):
            e,f,g=est[d]
            u=2*k*(2*k-1)*r**max(2*k-2,0)*e*e+8*k*r**max(2*k-1,0)*e*f+2*r**(2*k)*(e*g+f*f)
            dj=ceildiv(up(u),8400)
            check(0<=dj<=100000*Q)
            self.J[d]+=dj
            for j in range(d,97):
                s=R[j]
                E,F,G=est[j]
                p=r*s;z0=p**k
                v1=p**max(k-1,0);v2=p**max(k-2,0)
                l=2*(r+s);v=2*p*(r+s)
                m=e*E;n=e*F+f*E;o=e*G+g*E
                L1=k*k*v1;V1=k*(k-1)//2*v2
                L2=(k**4-k*k)//3*v2
                LV=k*k*(k-1)*(k-2)//6*p**max(k-3,0)
                V2=k*(k-1)*(k-2)*(k-3)//12*p**max(k-4,0)
                h=z0*(o+2*f*F)+2*(L1*l+V1*v)*n
                h+=(3*L1+2*V1*(r*r+4*r*s+s*s)+L2*l*l+2*LV*l*v+V2*v*v)*m
                h=ceildiv(up(h),100)
                check(0<=h<=100000*Q)
                self.H[d,j]+=h
                if d!=j:self.H[j,d]+=h
                if not k:pars=(o,0,0,0)
                elif k==1:pars=(p*o+2*(r*f*E+s*e*F)+3*m,0,0,0)
                else:pars=(z0*o+2*k*v1*(s*f*E+r*e*F)+k*(k-1)*(r*r+s*s)*v2*m,
                    2*v1*n+(2*k+2)*(r+s)*v2*m,3*v1*m,3*v2*m)
                q=list(map(up,pars))
                check(max(q)<2**60 and min(q)>=0)
                A[:,d,j]=A[:,j,d]=q
        D1=np.full_like(area,k*k)
        for u in range(1,k*k):
            D1=np.where((D1==k*k)&(area*(u*u)>=den*(k*k)),u,D1)
        D2=np.where(area==0,(k**4-k*k)//3,np.minimum((k**4-k*k)//3,ceildiv((k*k+D1)*den,np.maximum(1,area))))
        A0,B0,C0,D0=[ar[:,:,None]for ar in A]
        # Scalar checks on the worst possible products before int64 evaluation.
        limit=int(A0.max())+(int(B0.max())*96+int(C0.max()))*k*k+int(D0.max())*96**2*((k**4-k*k)//3)
        check(limit<2**62)
        V=A0+(B0*z+C0)*D1+D0*z*z*D2
        check(int(V.max())<100000*L)
        PH+=ceildiv(V,100)
    self.PH=PH
    print('derivative controls',self.H.max(),self.PH.max(),self.J.max(),flush=True)

 def points(self,indices,D):
    check(16<=D<=8192 and D%16==0)
    h=D//16
    chk=indices>=0
    check((indices==-1)|(chk&(indices<=6*D)))
    I=np.maximum(0,indices)
    j=np.minimum(31,I//h)
    t=I-j*h
    q=np.where(chk,np.where(I<=2*D,(self.q[j]*(h-t)+self.q[j+1]*t)//(10*h),0),self.q[-1]//10)
    V=[[]for _ in self.B]
    for i in indices.tolist():
        if i<0:
            for v,u in zip(V,self.U):v.append([a*Q//P for a in u])
            continue
        l=min(95,i//h)
        r=i-l*h
        b=[comb(5,z)*r**z*(h-r)**(5-z)for z in range(6)]
        num=Q;den=P*h**5
        for v,R in zip(V,self.B):
            v.append([sum(a*c for a,c in zip(b,col))*num//den for col in zip(*R[l])])
            num*=i;den*=D
    check(max(abs(y)for v in V for x in v for y in x)<=2*Q)
    V=[np.asarray(t,np.int64)for t in V]
    A=sum((v*v).sum(axis=1)for v in V)
    check(A<=5*Q*Q)
    f=(self.beta+(~chk)*self.eta+q-2*Q*(I>2*D)+A//Q)//84
    return V,f,q

 def grid(self,D):
    check(D<=2048)
    self.D=D
    self.dist=np.r_[np.arange(6*D+1,dtype=np.int64),np.int64(D)]
    self.v,self.f,self.qv=self.points(np.r_[self.dist[:-1],np.int64(-1)],D)
    self.Z=[(x@x.T)//Q for x in self.v] if D<=128 else None

 def term(self,a,b,c):
    r,s,t=self.dist[a],self.dist[b],self.dist[c]
    z=((r*r+s*s-t*t)*Q)//np.maximum(1,2*r*s)
    check(np.abs(z)<=Q)
    u=np.full_like(z,Q);v=z
    out=0
    for k,R in enumerate(self.v):
        if self.Z is not None:w=self.Z[k][a,b]
        else:w=np.einsum('ij,ij->i',R[a],R[b])//Q
        out+=u*w
        u,v=v,(2*z*v)//Q-u
    return out//Q
 def val(self,T):
    a,b,c=T.T
    return self.term(a,b,c)+self.term(b,c,a)+self.term(c,a,b)+self.f[a]+self.f[b]+self.f[c]

 def box(self,T,D):
    # Boxes are canonical up to coordinate permutations. Their intersections
    # with the triangle cone have vertices among feasible grid corners.
    a,b,c=(T//(D//16)).T
    i,j,k=T.T
    full=i+j>=k+1
    flat=self.PH[a,b,c]+self.PH[b,c,a]+self.PH[c,a,b]
    edge=self.H[a,b]+self.H[b,c]+self.H[c,a]
    err=ceildiv(np.where(full,flat,edge)+self.J[a]+self.J[b]+self.J[c],8*D*D)
    u=T[:,None,:]+self.corners[None,:,:]
    r,s,t=u.transpose(2,0,1)
    ok=(r+s>=t)&(r+t>=s)&(s+t>=r)
    check(ok.any(axis=1))
    M=6*D+1
    ids,index=np.unique(((r*M+s)*M+t)[ok],return_inverse=True)
    grid=np.column_stack((ids//(M*M),(ids//M)%M,ids%M))
    W=np.concatenate([self.val(grid[l:l+90000])for l in range(0,len(ids),90000)])
    if W.max()>=-EPS:
        print('corner failure',D,W.max(),grid[np.argmax(W)],flush=True)
        raise ArithmeticError('unresolved vertex')
    z=np.full(ok.shape,-1000*Q,np.int64)
    z[ok]=W[index]
    return T[z.max(axis=1)+err>=-EPS],W.max()

 def initial(self):
    D=16
    j,k=np.triu_indices(6*D)
    out=[]
    for i in range(6*D):
        ok=(j>=i)&(k<=i+j+2)
        out.append(np.column_stack((np.full(ok.sum(),i),j[ok],k[ok])))
    self.corners=np.array([[a,b,c]for a in range(2)for b in range(2)for c in range(2)],dtype=np.int64)
    return np.vstack(out)
 def ordinary(self,maxD=2048):
    T=self.initial()
    D=16
    while len(T):
        check(D<=maxD)
        self.grid(D)
        count=0;fine=[]
        worst=-1000*Q
        for i in range(0,len(T),16000):
            A=T[i:i+16000]
            if D>16:
                A=(2*A[:,None,:]+self.corners[None,:,:]).reshape(-1,3)
                r,s,t=A.T
                A=A[(r<=s)&(s<=t)&(r+s+2>=t)]
            count+=len(A)
            if not len(A):continue
            bad,w=self.box(A,D)
            worst=max(w,worst)
            fine.append(bad)
        T=np.vstack(fine)if fine else []
        print('grid',D,'checked',count,'children needed',len(T),'largest',worst,flush=True)
        D*=2
 def unit(self):
    D=16
    i,j=np.triu_indices(6*D)
    ok=(i+j+2>=D)&(j<=i+D+1)
    T=np.column_stack((i[ok],j[ok]))
    while len(T):
        check(D<=2048);self.grid(D)
        bad=[]
        worst=-1000*Q
        off=np.array([[0,0],[0,1],[1,0],[1,1]])
        for l in range(0,len(T),100000):
            t=T[l:l+100000]
            i,j=t.T;full=(i+j>=D)&(j+1<=i+D)
            a,b=(t//(D//16)).T
            z=96
            E=self.H[a,b]+self.H[b,z]+self.H[z,a]
            F=self.PH[a,b,z]+self.PH[b,z,a]+self.PH[z,a,b]
            err=ceildiv(np.where(full,F,E)+self.J[a]+self.J[b],8*D*D)
            c=t[:,None,:]+off[None,:,:]
            x,y=c.transpose(2,0,1)
            ok=(x+y>=D)&(abs(x-y)<=D)
            ids,ix=np.unique((x*(6*D+1)+y)[ok],return_inverse=True)
            check(ok.any(axis=1))
            grid=np.column_stack((ids//(6*D+1),ids%(6*D+1),np.full(len(ids),6*D+1)))
            W=self.val(grid);worst=max(worst,W.max())
            check(W.max()<-EPS)
            V=np.full(ok.shape,-1000*Q,np.int64)
            V[ok]=W[ix]
            bad.append(t[V.max(axis=1)+err>=-EPS])
        C=np.vstack(bad)
        print('unit grid',D,'tested',len(T),'unresolved',len(C),'max',worst,flush=True)
        D*=2
        T=(C[:,None,:]*2+off[None,:,:]).reshape(-1,2)
        i,j=T.T
        T=T[(i<=j)&(i+j+2>=D)&(j<=i+D+1)]

 def pairdata(self,I,D):
    # Scores q+h and q+2h. The final index denotes the exceptional row.
    r=np.r_[I,np.int64(-1)]
    V,f,q=self.points(r,D)
    a=np.where(r<0,D,r)
    Z=np.array([(int(i)*Q//(2*D),Q-(int(i)**2*Q//(2*D**2))) for i in a],np.int64)
    u=np.full_like(Z,Q)
    v=Z
    B=f+2*f[-1]
    for k,R in enumerate(V):
        y=R[-1]
        w=(R@y)//Q
        B+=(2*u[:,0]*w+u[:,1]*w[-1])//Q
        u,v=v,(2*Z*v)//Q-u
    B[-1]//=3
    return q+Q-B,q+2*Q-2*B

 def pairs(self,D=8192):
    check(D==8192)
    # Subtract a common multiple of the squared side on each interval.
    # The square sum is four. Choose the multiple from the longer side.
    X=np.arange(2*D+1,dtype=np.int64)
    J=X[:-1]//(D//16)
    H=2*self.H[J,96]+self.H[96,96]+self.J[J]
    W,B=self.pairdata(X,D)
    E=ceildiv(H,8*D*D)
    a=np.minimum(W[:-2],W[1:-1])-E
    print('one neighbour',D,a.min(),'unit',W[-1],flush=True)
    check(a>EPS)
    check(W[-1]>EPS)
    check(np.abs(B)<100*Q)
    i=np.arange(isqrt(2*D*D)+1,dtype=np.int64)
    x=np.array([isqrt(4*D**2-(int(j)+1)**2) for j in i],np.int64)
    y=np.array([isqrt(4*D**2-int(j)**2) for j in i],np.int64)
    y=np.minimum(y,2*D-1)
    check((x>=0)&(x<=y)&(y<=x+2))
    def enclosure(j):
        d=B[j+1]-B[j]
        H=2*j+1
        def endpoint(p):
            r=4*D*D-p*p-j*j
            check(np.abs(r)<=10*D)
            return B[p]+B[j]+(d*r)//H
        return np.minimum(endpoint(i),endpoint(i+1))-2*(E[i]+E[j])-ceildiv(abs(d),2*H)
    bound=np.minimum.reduce([enclosure(j)for j in (x,y,(x+y)//2)])
    j=isqrt(3*D**2)
    d=B[j+1]-B[j]
    H=2*j+1
    special=B[-1]+B[j]+d*(3*D*D-j*j)//H-2*E[j]-ceildiv(abs(d),4*H)
    print('two neighbours',D,bound.min(),'unit',special,flush=True)
    check(bound>4*EPS)
    check(special>4*EPS)

 def counts(self):
    from fractions import Fraction as F
    b=F(-39422,10000)
    e=F(423526,10000)
    A0=F(sum(t*t for t in self.B[0][0][0]),P**2)
    Astar=F(sum(t*t for row in self.U for t in row),P**2)
    f0=(b+F(int(self.q[0]),10**9)+A0)/84
    fstar=(b+e+F(int(self.q[-1]),10**9)+Astar)/84
    check(0 < A0-f0 < F(2,1000))
    check(0<fstar<F(55,100))
    print("origin and unit bounds",A0-f0,fstar)
    def U(n,m):return n*(n-1)-F(2*(73*m-305*(n-2)),9)
    def lower(n,m):
        pairs=n*(n-1)//2
        return pairs*b+m*e-(86-n)*(m*F(55,100)+(pairs-m)*F(1,1000))
    small=[];large=[];margins=[]
    for n in range(3,87):
        m=5*n+38
        base=20*m-55*n-U(n,m)
        if n<=78:
            small.append(base)
        else:
            large.append(base+14*(n-7))
            check(lower(n,m+1)>lower(n,m))
            margins.append(lower(n,m)-U(n,m))
    print('elementary margins',min(small),min(large),'distance margins',margins)
    check(min(small)>0 and min(large)>0 and min(margins)==F(14137,15000))
    # The comparison alone cannot exclude 467 even against the journal line.
    neg=lower(86,467)-(86*85-F(4*(37*467-155*84),9))
    check(neg<0)
    print('negative control at 467',neg)

if __name__=='__main__':
    check(np.dtype(np.intp).itemsize==8)
    v=Verify(Path(__file__).with_name('witness.txt'))
    v.ordinary()
    v.unit()
    v.pairs()
    v.counts()
    print("PASS")
