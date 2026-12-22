"""Exact certificate for an upper bound on unit pairs in planar sets of order at most 86.

The circular Laplacian at frequency zero is the Euclidean squared distance.
Interpolation and interval subdivision follow the earlier 85-point certificate.
"""
from fractions import Fraction as Q
from math import isqrt,lcm
from functools import lru_cache
from collections import Counter
from pathlib import Path
import sys

N=86
M=471
S=1<<22
P=10**9
H=10**7
Y=H*S
L=(Q(31,5),Q(16))
TEMP=(Q(191,50),)
D1=(12,3)
D2=(2,6)
NB=(43,85,43,85,43)
def read(file):
    global G,BETA,ETA,W,Z,WW,DATA,STEP,K,U,OFF,BONUS,GOAL,SCALE,A,B
    lines=Path(file).read_text(encoding="ascii").splitlines()
    K=int(lines[0])
    assert K in (8,16,32) and S%K==0
    G,BETA,ETA=(Q(int(x),H)for x in lines[1].split())
    A=tuple(Q(int(x),H)for x in lines[2].split())
    B=tuple(Q(int(x),H)for x in lines[3].split())
    DATA=tuple(tuple(map(int,x.split()))for x in lines[4:])
    require(len(DATA)==4*K+3 and all(len(v)==7 for v in DATA))
    require(len(A)==2 and len(B)==5 and min(A+B)>0)
    require(not any(DATA[0][2:]+DATA[1][2:]))
    W=tuple(t/N for t in A)+tuple(t/j for t,j in zip(B,NB))
    Z=lcm(*(x.denominator for x in W))
    WW=tuple(int(x*Z) for x in W)
    STEP=S//K
    U=tuple(c*S for c in DATA[-1])
    SCALE=Z*Y*Y*P
    OFF,BONUS,GOAL=[int(x*SCALE) for x in (G,ETA,BETA)]
    require(all(Q(x,SCALE)==y for x,y in zip((OFF,BONUS,GOAL),(G,ETA,BETA))))
    require(all(int(t*Y)==t*Y for t in L))

def require(ok):
    if not ok:
        raise ArithmeticError('failed exact test')


@lru_cache(None)
def table(x,far=False):
    if far:
        require(2*S<=x<=6*S)
        i=min(2*K-1,(K//2)*(x-2*S)//S)
        r=(K//2)*(x-2*S)-i*S
        i+=2*K+1
    else:
        require(0<=x<=2*S)
        i=min(2*K-1,K*x//S)
        r=K*x-i*S
    return tuple((S-r)*u+r*v for u,v in zip(DATA[i],DATA[i+1]))


def bounds(x,t,n=54):
    # Bounds on 1-J(t*x/S) from truncations at even n and odd n+1.
    require(n%2==0 and 2*(n+1)>6*t)
    p=(t.numerator*x)**2
    q=(2*t.denominator*S)**2
    a=0
    b=1
    for k in range(n,0,-1):
        a=p*(b-a)
        b*=q*k*k
    v=(2*t.denominator*S*(n+1))**2
    return a*v,a*v+p**(n+1),b*v


DEN=tuple(bounds(S,t) for t in TEMP)


@lru_cache(None)
def phi(x):
    require(0<=x<=6*S)
    out=[(P*x*x//(S*S),-(-P*x*x//(S*S)))]
    for t,(u,v,b) in zip(TEMP,DEN):
        lo,hi,d=bounds(x,t)
        a=P*lo*b//(d*v)
        z=-(-P*hi*b//(d*u))
        require(0<=a<=z<=a+2)
        out.append((a,z))
    return tuple(out)


def lower(z,p,q):
    return z*(p if z>=0 else q)


def cheb(a,b):
    # Exact floor of P*T_k(a/b), k=1,...,5.
    require(0<b and -b<=a<=b)
    u,v=1,a
    o=[P*a//b]
    w=b
    for k in range(2,6):
        u,v=v,2*a*v-b*b*u
        w*=b
        o.append(P*v//w)
    return o


def angular(x,y,c):
    if x==0:
        require(not any(c[2:]))
        return 0
    values=cheb(S*S+x*x-y*y,2*x*S)
    return sum(w*lower(e,t,t+1) for w,e,t in zip(WW[2:],c[2:],values))


@lru_cache(100000)
def corner(x,y,fx,fy):
    a,b=table(x,fx),table(y,fy)
    total=angular(x,y,a)+angular(y,x,b)
    for j,((p,q),(r,s)) in enumerate(zip(phi(x),phi(y))):
        total+=WW[j]*((a[j]+b[j])*P+lower(a[j]-b[j],p-s,q-r))
    return total


def curvature(x,far):
    # Bound on the second derivative of h along any segment of unit
    # maximum coordinate speed in a knot interval starting at x/S.
    a=table(x,far);b=table(x+STEP,far)
    top=[Q(max(abs(i),abs(j)),Y) for i,j in zip(a,b)]
    slope=[Q(K*abs(i-j),Y) for i,j in zip(a,b)]
    result=sum(W[j]*(2*slope[j]*(2*D1[j])+top[j]*2*D2[j]) for j in (0,1))
    if x==0:
        require(not any(top[2:]))
        return result
    v=2+Q(2*S,x)
    w=(1+2*v)*Q(S,x)
    for k in range(1,6):
        result+=W[k+1]*(2*slope[k+1]*k*k*v+top[k+1]*(k**2*w+(k**4-k**2)//3*v*v))
    return result





class Unresolved(ArithmeticError):
    pass


def triple_test(goal):
    out=Counter()
    scale=Z*Y*P
    def visit(x,y,h,fx,fy,d,err):
        if x>y+h+S or y>x+h+S or x+y+2*h<S:return
        out['boxes']+=1;out['max_depth']=max(out['max_depth'],d)
        # Intersect the square with |x-y|<=1<=x+y. Since the grid
        # divides one, every vertex of the polygon is a square corner.
        target=goal*scale+err*h*h
        for r in (x,x+h):
            for s in (y,y+h):
                if abs(r-s)<=S<=r+s and corner(r,s,fx,fy)<=target:
                    if h<2:
                        raise Unresolved(('unresolved',r,s,corner(r,s,fx,fy),target))
                    for xx in (x,x+h//2):
                        for yy in (y,y+h//2):
                            visit(xx,yy,h//2,fx,fy,d+1,err)
                    return
        out['leaves']+=1
    step=STEP
    c=[curvature(i*step,i>=2*K) for i in range(6*K)]
    for i in range(6*K):
        for j in range(i,6*K):
            visit(i*step,j*step,step,i>=2*K,j>=2*K,0,(c[i]+c[j])*scale/(4*S*S))
    print('triangle check',dict(out),flush=True)


def min_product(a,b):
    u,v=a
    p,q=b
    return min(u*p,u*q,v*p,v*q)


def interval_points(x,y,far):
    step=STEP
    rows=[table(x,far),table(y,far)]
    for v in range((x//step+1)*step,y,step):
        rows.append(table(v,far))
    return tuple((min(z),max(z)) for z in zip(*rows))


def near_angles(m,h):
    # T_k at 1-d^2/2 and d/2. Enclose by the derivative bound k^2.
    a=cheb(2*S*S-m*m,2*S*S)
    b=cheb(m,2*S)
    def surround(v,num,den):
        out=[]
        for k,t in enumerate(v,1):
            error=(k*k*num+den-1)//den
            out.append((max(-P,t-error), min(P,t+1+error)))
        return out
    return surround(a,2*h*P,S),surround(b,h*P,2*S)


def cost(c,x,y,far=False,unit=False):
    # Lower bound for W_c on x/S <= d <= y/S.
    require(0<=x<=y<=6*S and (not far or c==0))
    m=(x+y)//2
    h=y-m
    ps=phi(m)
    values=tuple((max(0,a-(D1[j]*P*h+S-1)//S),b+(D1[j]*P*h+S-1)//S)
                 for j,(a,b) in enumerate(ps))
    if unit:
        require(x==y==S)
        V=tuple((u,u) for u in U)
    else:
        V=interval_points(x,y,far)
    out=(c+2*int(far))*SCALE
    for j,(a,b) in enumerate(values):
        u,v=V[j]
        t=int(L[j]*Y)
        out+=WW[j]*(N*c*(a-2*P)*Y**2-max((t+u)**2,(t+v)**2)*b)
    for k in range(2,7):
        out-=WW[k]*max(z*z for z in V[k])*P
    if c:
        tri,half=near_angles(m,h)
        total=0
        for j,(a,b) in enumerate(values):
            total+=WW[j]*(min_product(V[j],(a,b))+lower(U[j],2*P-b,2*P-a))
        for k in range(2,7):
            a,b=tri[k-2]
            out-=WW[k]*NB[k-2]*c*b*Y**2
            total+=WW[k]*(min_product(V[k],half[k-2])+lower(U[k],a,b))
        out+=(1 if unit else 2)*c*(total*Y-OFF)
    return out-BONUS*int(unit)


def reflect(x,y):
    return isqrt(4*S*S-y*y),1+isqrt(4*S*S-x*x) if x else 2*S


def pair_test(c,far=False):
    goal=GOAL
    out=Counter()
    def visit(x,y,d):
        out['boxes']+=1;out['max_depth']=max(out['max_depth'],d)
        a=cost(c,x,y,far)-goal
        if c==2:
            a+=cost(2,*reflect(x,y))-goal
        if a>=0:
            out['leaves']+=1
            return
        if y-x<2:
            raise Unresolved(('unresolved pair',c,x,y,Q(a,SCALE)))
        m=(x+y)//2
        visit(x,m,d+1)
        visit(m,y,d+1)
    visit(2*S if far else 0,6*S if far else 1+isqrt(2*S*S) if c==2 else 2*S,0)
    if not far:
        a=cost(c,S,S,unit=True)-goal
        if c==2:
            a+=cost(2,*reflect(S,S))-goal
        require(a>=0)
    print('pair check',c,far,dict(out),flush=True)



def coefficients():
    h=(2*sum(w*z for w,z in zip(W[:2],U[:2]))+sum(w*z for w,z in zip(W[2:],U[2:])))/Y
    def D(n):
        return ETA+2*h+(n-2)*G+2*sum(w*(l*n/N-1)for w,l in zip(A,L))-sum(B)
    print("H(1,0)",h,"slope",D(1)-D(0),"intercept",D(0))
    def check(n,m):
        val=BETA*(n*(n-1)//2)+m*D(n)
        j=n*(n-1)-Q(4*(37*m-155*(n-2)),9)
        c=n*(n-1)-Q(2*(73*m-305*(n-2)),9)
        return val,j,c
    print("endpoint",check(86,M),"journal margin",check(86,M)[0]-check(86,M)[1],"conference margin",check(86,M)[0]-check(86,M)[2])
    for n in range(3,87):
        m=5*n+(M-5*86)
        val,j,c=check(n,m)
        require(20*m-55*n+14*(n-7)>j)
        if 20*m-55*n<=j:
            print(n,m,"slope",D(n),"journal excess",val-j)
            require(D(n)>0 and val>j)

def controls():
    t=TEMP[0]
    l,u,d=DEN[0]
    require(0<l<u and t*d<3*l and t*t*d<12*l)
    require(phi(S)==((P,P),(P-1,P+1)))
    require(phi(0)==((0,0),(0,0)) and phi(6*S)[0]==(36*P,36*P))
    require(cheb(0,2)==[0,-P,0,P,0])
    require(cheb(1,1)==[P]*5)
    require(cheb(-1,1)==[-P,P,-P,P,-P])
    print("controls passed")

def run():
    read(sys.argv[1])
    controls()
    coefficients()
    triple_test(G)
    for c in (0,1,2):pair_test(c)
    pair_test(0,True)
    print("PASS")

if __name__=="__main__":run()
