"""Exact independent checks for the Stage 1 application and Corollary 18.
Use Python 3.9+ and the indicated preprint source directory. No packages.
"""
from collections import Counter
from contextlib import redirect_stdout
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from io import StringIO
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path
import json
import runpy
import sys


def require(ok, name):
    if not ok:
        raise ValueError(name)


def positive(A):
    """Check exact Sylvester pivots without entry rounding."""
    n=len(A)
    require(n>0 and all(len(a)==n for a in A) and
            all(A[i][j]==A[j][i] for i in range(n) for j in range(i)), "shape")
    den=lcm(*(v.denominator for row in A for v in row))
    M=[[v.numerator*(den//v.denominator) for v in row] for row in A]
    old=1
    for i in range(n):
        p=M[i][i]
        require(p>0,"principal minor")
        for j in range(i+1,n):
            for k in range(i+1,n):
                x,r=divmod(p*M[j][k]-M[j][i]*M[i][k],old)
                require(r==0,"exact determinant")
                M[j][k]=x
        old=p


def legendre(a,b):
    """Low exposed degrees by Rodrigues, then an exact two-term tail estimate."""
    require(-b<=a<=b and b>0,"angle")
    first=[1]
    second=[1]
    for k in range(60):
        first.append(first[-1]*(a-b))
        second.append(second[-1]*(a+b))
    L=[sum(comb(k,j)**2 * first[k-j] * second[j] for j in range(k+1))
       for k in range(61)]
    t=2*b
    for k in range(1,256):
        v,r=divmod(2*(2*k+1)*a*L[k]-k*t*t*L[k-1],k+1)
        require(r==0,"Legendre divisibility")
        if k<60:
            require(v==L[k+1],"Rodrigues check")
        else:
            L.append(v)
    # max_{61<=k<=256} |P_k| rounded up at scale 10^32
    peak=max(abs(L[k])*t**(256-k) for k in range(61,257))
    scale=10**32
    top=t**256
    cap=(peak*scale+top-1)//top
    if abs(a)<b:
        x=L[255]*t
        y=L[256]
        # P_255^2 + (P_256-z P_255)^2/(1-z^2)
        c=(b*b-a*a)*x*x+(b*y-a*x)**2
        tail=isqrt(c*scale**2//((b*b-a*a)*top*top))+1
        cap=min(scale,max(cap,tail))
    else:
        cap=scale
    return L[:61],Q(cap,scale)


def assemble(o):
    require(set(o)==set("den lam radii B G V angular linear z".split()),"schema")
    D=o["den"]
    R=o["radii"]
    require(D==10**11 and R==[250,370,480,560,675,830],"radii")
    n=len(R)
    V=o["V"]
    B=o["B"]
    G=o["G"]
    Z=o["z"]
    require(len(V)==61 and len(G)==len(Z)==n and min(Z)>=0,"dimensions")
    for M in [B]+V:
        require(len(M)==n+1,"matrix size")
        positive(M)
    C=Counter({1000:o["lam"]})
    K=7*D//50-B[n][n]-sum(Z)
    H=deepcopy(V)
    for l in range(61):
        H[l]=[row[:n] for row in V[l][:n]]
        for i in range(n):
            H[l][i][i]+=G[i]
            if l==0:
                for j in range(n):
                    H[l][i][j]-=B[i][j]
                C[R[i]]-=2*B[i][n]+G[i]
    slack=[G[i]+Z[i] for i in range(n)]
    for i,j,d,p,m in o["angular"]:
        require(min(p,m)>=0 and 0<=i<n and 0<=j<n and d>0,"angular inputs")
        a=R[i]**2+R[j]**2-d*d
        b=2*R[i]*R[j]
        e,tail=legendre(a,b)
        for u,v in ((i,j),(j,i)):
            slack[u]-=tail*(p+m)/2
            for l,z in enumerate(e):
                H[l][u][v]+=Q((p-m)*z,2*(2*b)**l)
        C[d]-=p
    require(min(slack)>=0,"tail signs")
    for M in H:
        positive(M)
    for code,d,v in o["linear"]:
        require(code in (1,2) and d>0 and v>=0,"linear")
        if code==2:
            K-=v
            C[d]+=2*v
            C[2*d]-=v
        else:
            C[d]-=v
    M=deepcopy(V)
    for row in M:
        for i in range(n):
            row[i][i]-=Z[i]
    require(K+sum(C.values())-sum(map(sum,M[0]))-D==13184352,"origin")
    cost=o["lam"]+sum(2*(2*l+1)*abs(M[i][n]) for l,M in enumerate(V)
                       for i in range(n))
    require(cost==1269759383943 and 0<cost<13*D,"cost")
    require(Q(1,7)-Q(7,50)==Q(13,4550),"agreement")
    require(4550*1024<2**32 and 14*32==448,"graph order")
    print("ordinary tests and full matrices",len(H),len(V)+1)
    print("Rodrigues values",len(o["angular"])*61,
          "minimum scaled tail slack floor",min(slack)*10**18//1)
    print("K and cross cost in denominator",K,cost,D)
    return K,{k:v for k,v in C.items() if v},R+[1000],M,D,[],0


def compare(path):
    raw=(path/"harmonics.json").read_bytes()
    require(sha256(raw).hexdigest()=="f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e",
            "stage 1 hash")
    src=path/"independent.py"
    require(sha256(src.read_bytes()).hexdigest()=="1e430eaecf5802c9ab729d3695bad84ad5e2e1db02b56ab66305005cefd5ed39",
            "source hash")
    data=json.loads(raw)
    setup=assemble(data)
    ref=runpy.run_path(str(src))
    values=ref["read"](path/"harmonics.json",Q(7,50))
    require(setup==values,"profile")
    print("matched independent profile,",len(setup[1]),"sinc terms,",len(setup[3]),"matrix blocks")
    def reject(label,fn,*args):
        try:
            with redirect_stdout(StringIO()):
                fn(*args)
        except ValueError as err:
            require(str(err)==label,"unexpected rejection")
        else:
            raise ArithmeticError("bad case accepted")
    reject("principal minor",positive,[[2,3],[3,4]])
    reject("angle",legendre,13,12)
    bad=deepcopy(data)
    bad["G"][0]=-10**13
    reject("tail signs",assemble,bad)
    bad=deepcopy(data)
    # Positive alteration of the unit diagonal preserves original PSD.
    bad["V"][0][-1][-1]+=1
    reject("origin",assemble,bad)
    print("rejected indefinite pivot, infeasible chord, deficient slack, wrong origin")


def dimensions():
    # Check d=4 and the exact polynomial assertions by homogeneous Horner.
    r=Q(19,14)
    for d in range(2,7):
        m=2*d+5
        require((m-1)**2 < 81*r**(d-2)<=m*m,"first counts")
    require(81*r**5>(9*r*r+2)**2 and r*r<2,"growth")
    require(Q(6,100)*9*r*r<1 and 81*r**5<400 and Q(9,100)*11<1,"starts")
    require(2*r<sum(Q(1,factorial(j)) for j in range(7)),"e bound")
    radius=Q(2,5)
    require(Q(7,5)-Q(20,50)==1 and Q(10,50)==Q(1,5),"arcs")
    H0=Q(1,20)+1+Q(1,5)-Q(7,16)
    g=H0/9-Q(1,20)-Q(1,25)
    require(g==Q(1,3600) and g/Q(7,5)==Q(1,5040),"gap")
    require(Q(289*6*16,48*50*5*9)<1,"alternating")
    def coeff(n,j):
        return Q((-1)**j,2**j*factorial(j)*prod(n+2*k for k in range(j)))
    floors=[]
    normalized=[]
    for n,c,a,b in ((4,5,0,29),(4,5,29,48),(4,5,48,289),
                     (5,9,0,36),(6,6,0,36),(7,5,0,49)):
        w=[coeff(n,j)*(1+radius**j/5-Q(7,16)*Q(9,10)**j if n==4 else 1)
           for j in range(24)]
        w[0]+=Q(c,100)
        h=[w[-1]]
        for j,d in enumerate(reversed(w[:-1]),1):
            h=[a*x+b*y+comb(j,k)*d for k,(x,y) in enumerate(zip(h+[0],[0]+h))]
        require(min(h)>Q(1,10**5),"polynomial")
        floors.append(min(h)*10**6//1)
        normalized.append(min(x/comb(23,i) for i,x in enumerate(h))*10**6//1)
    print("144 coefficient checks, minimum floors in millionths",floors)
    print("normalized minimum floors in millionths",normalized)
    edges=[]
    for n,x,t in ((4,10,52),(4,16,26),(5,6,90),(6,6,60),(7,7,50)):
        def upper(k):
            return max(abs(sum(coeff(k,j)*x**(2*j) for j in range(N))) for N in (23,24))
        wave=upper(n)**2+(x*upper(n+2)/n)**2
        require(wave<Q(t,1000)**2,"energy")
        edges.append(wave*10**9//1)
    print("energy upper floors in billionths",edges)
    require(17**2*radius>10**2 and 17**2*Q(9,10)>16**2,"tail starts")
    require(Q(23,16)*Q(26,1000)+Q(52,5000)<Q(1,20),"H tail")
    require(96*2**27*29<2**39 and 81<128 and 7+64+38<128,"bounds")


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: python3 -I -B support.py PINNED_UYAR_DIRECTORY")
    compare(Path(sys.argv[1]))
    dimensions()
    print("six-shell support checks passed")
