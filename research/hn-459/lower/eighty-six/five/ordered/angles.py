"""Endpoint choices in three-, four- and five-chain angle bounds."""
from itertools import combinations,combinations_with_replacement
from pathlib import Path
import sys
import numpy as np
where=Path(__file__).resolve().parent
base=where.parent
sys.path.insert(0,str(base/'singlehit'))
from one import req,H,endpoint
import chain,charges

def initial():
    _,s,b,v=chain.data(base/'bands/profile.dat')
    req((s,b)==(35545537,38390315),'width')
    E=endpoint.load(base/'clean/endpoint.dat')
    V,D=charges.profiles(v,E)
    P=charges.scores(V,D,0)
    C=np.zeros((6,6,6,360),np.int64)
    X=np.arange(21600)
    for i in range(6):
        for j in range(6):
            if i>j:P[i,j]=P[j,i,(-np.arange(360))%360]
            if i==0:continue
            for a in range(i+1):
                mark=2 if i==5 or 0<a<i else 0 if a==0 else 1
                y=sum(E[mark,(X+3600*(b-a))%21600]for b in range(j+1))
                # Either adjacent degree may contain the unrounded angle.
                u=y.reshape(360,60).min(axis=1)
                C[i,j,a]=np.minimum(u,np.roll(u,1))
    req(C.min()>=0 and C.max()<=6*H,'loss ranges')
    return P,C,V,D,E

def exact(P,C,I,x):
    # Each row of x gives a complete choice of angles.
    a=np.zeros(len(x),np.int64)
    d=np.zeros(len(x),np.int64)
    for i,j in combinations(range(len(I)),2):
        a+=P[I[i],I[j],(x[:,j]-x[:,i])%360]
    for i,u in enumerate(I):
        if u==0:continue
        scores=[C[u,v,:u+1,(x[:,j]-x[:,i])%360] for j,v in enumerate(I)if j!=i]
        d+=np.maximum.reduce(scores).sum(axis=1)
    return a,d

def three(P,C,I,target):
    g=np.indices((360,360)).reshape(2,-1).T
    x=np.c_[g[:,0]*0,g]
    a,d=exact(P,C,I,x)
    req((2*a-d).max()<=2*target,'triple')

def four(P,C,I,targets):
    i,j,k,l=I
    f=2*(np.array(tuple(targets))-1)
    goal=f*np.array(tuple(targets.values()))
    J=np.arange(360)
    u=P[k,l]
    pairs=0
    for y in range(360):
        a=P[i,j,y]
        b=P[i,k]+P[j,k,J-y]
        c=P[i,l]+P[j,l,J-y]
        # Fixing the first two angles, use the mean of two lower
        # bounds for each of their losses. For a free angle retain
        # just the two fixed competitors.
        def low(h):
            X=np.maximum(C[i,j,:i+1,y],C[i,h,:i+1,J]).sum(axis=1)
            Y=np.maximum(C[j,i,:j+1,-y],C[j,h,:j+1,J-y]).sum(axis=1)
            Z=np.maximum(C[h,i,:h+1,-J],C[h,j,:h+1,y-J]).sum(axis=1)
            return X+Y+2*Z
        z=low(k)
        w=low(l)
        B=2*f[:,None]*b-3*z
        D=2*f[:,None]*c-3*w
        T=2*(goal-f*(a+u.max()))
        ix=np.flatnonzero((B+D.max(axis=1)[:,None]>T[:,None]).any(axis=0))
        if not len(ix):continue
        jx=np.flatnonzero((D+B.max(axis=1)[:,None]>T[:,None]).any(axis=0))
        if not len(jx):continue
        S=a+b[ix,None]+c[jx][None,:]+u[(jx[None,:]-ix[:,None])%360]
        L=z[ix,None]+w[jx][None,:]
        active=np.zeros_like(S,dtype=bool)
        for p,g in zip(f,goal):
            active|=2*p*S-3*L>2*g
        r,s=np.nonzero(active)
        if not len(r):continue
        pairs+=len(r)
        x=np.stack((r*0,r*0+y,ix[r],jx[s]),axis=1)
        A,R=exact(P,C,I,x)
        for p,g in zip(f,goal):
            req((p*A-3*R).max()<=g,('quartet',I,y,p))
    return pairs

def homogeneous(P,C,k,limit):
    # Anchor of maximal contribution and four ordered neighbours.
    d=k-1
    cap=2*d*limit
    A=P[1,1]
    E=C[1,1,:2]
    v=np.arange(360)
    req(np.array_equal(A,A[-v]),'even majorant')
    perm=np.argsort(-A,kind='stable')
    p=A[perm]
    D=E[:,perm].T
    W=A[perm[None,:]-perm[:,None]]
    pairs=0
    for i in range(360):
        if 20*d*p[i]<=cap:break
        for j in range(i,360):
            if 5*d*(p[i]+3*p[j])<=cap:break
            h=np.maximum(D[i],D[j])
            base=d*(p[i]+p[j])-4*h.sum()
            if 5*(base+2*d*p[j])<=cap:continue
            J=np.flatnonzero(5*(d*(p[i]+p[j]+p[j]+p)-4*np.maximum(D,h).sum(axis=1))>cap)
            J=J[J>=j]
            if not len(J):continue
            a=perm[i];b=perm[j];c=perm[J]
            u=p[i]+p[j]+W[i,j]
            T=p[J]+W[i,J]+W[j,J]
            S=u+T[:,None]+T[None,:]+W[np.ix_(J,J)]
            z=np.zeros(len(c),dtype=np.int64)
            for x,y,v0 in ((0,a,b),(a,0,b),(b,0,a)):
                z+=np.maximum(np.maximum(E[:,y-x],E[:,v0-x])[:,None],E[:,c-x]).sum(axis=0)
            z+=2*np.maximum.reduce([E[:,x-c]for x in (0,a,b)]).sum(axis=0)
            r,s=np.nonzero(np.triu((2*d*S-2*(z[:,None]+z[None,:])>cap)&
                (5*(base+d*(p[J,None]+p[J][None,:]))>cap)))
            if not len(r):continue
            pairs+=len(r)
            X=np.stack((r*0,r*0+a,r*0+b,c[r],c[s]),axis=1)
            score,g=exact(P,C,(1,)*5,X)
            req((2*d*score-4*g).max()<=cap,('five',k,a,b))
    print('22222',k,limit,'final pairs',pairs,flush=True)

def mixed(V,D,k,limit):
    # Mean subtraction suffices here. Take the singleton first and
    # the remaining chains in their given order.
    P=charges.scores(V,D,k)
    A=P[0,1]
    B=P[1,1]
    X=np.arange(360)
    W=B[X[None,:]-X[:,None]]
    third=(B[:,None]+B[None,:]+W).max()
    cells=0
    for y in range(360):
        u=A+W[y]
        start=A[y]+u
        idx=np.flatnonzero(start+2*u.max()+third>limit)
        if not len(idx):continue
        H=u[None,:]+W[idx]
        for j in np.flatnonzero(start[idx]+2*H.max(axis=1)+B.max()>limit):
            v=H[j]
            S=start[idx[j]]
            J=np.flatnonzero(S+v+v.max()+B.max()>limit)
            if not len(J):continue
            cells+=len(J)**2
            req(S+(v[J,None]+v[J][None,:]+W[np.ix_(J,J)]).max()<=limit,('mixed',k,y,j))
    print('12222',k,limit,'final pairs',cells,flush=True)

def five_bounds():
    return {6:{(1,)*5:37500000,(0,1,1,1,1):44000000},
            9:{(1,)*5:42000000,(0,1,1,1,1):49500000},
           15:{(1,)*5:47000000,(0,1,1,1,1):54500000}}

def checked_tables():
    M=charges.load(where/'bounds.txt')
    knots=(4,5,6,8,12,15)
    req(set(M)==set(knots+(3,)),'knots')
    for k in M:
        need={L for L in combinations_with_replacement(range(6),min(k,4))if L.count(1)>=2}
        req(set(M[k])==need and max(abs(t)for t in M[k].values())<144*H,'lists')
    return M

def main():
    P,C,V,D,E=initial()
    F=five_bounds()
    for k in F:
        homogeneous(P,C,k,F[k][(1,)*5])
        mixed(V,D,k,F[k][0,1,1,1,1])
    M=checked_tables()
    for I,z in M[3].items():
        three(P,C,I,z)
    n=sum(four(P,C,I,{k:M[k][I]for k in M if k>3})for I in M[4])
    print('directed lists',sum(map(len,M.values())),'final quartet pairs',n)
    print('PASS')
if __name__=='__main__':main()
