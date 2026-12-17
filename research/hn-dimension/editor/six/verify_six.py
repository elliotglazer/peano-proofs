"""Self-contained integer replay of the six-shell input and the match cost.

Use Ali Uyar's unmodified harmonics.json from revision 446dcfe6, with
normalization and inequalities as specified in SIX.md. The two original
source replays are supplementary. No third-party imports.
"""
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, prod
from hashlib import sha256
from pathlib import Path
from collections import Counter
import json,sys

PIN='f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e'
R=10**23
F=10**24
ORDER=18
T=2048
COUNT=T*3

def check(ok,label):
    if not ok:
        raise ArithmeticError(label)

def read(path):
    raw=Path(path).read_bytes()
    check(sha256(raw).hexdigest()==PIN,'six-shell pin')
    return json.loads(raw)

def pivot(A):
    """Positive pivots by rational elimination."""
    n=len(A)
    check(all(len(row)==n for row in A) and A==list(map(list,zip(*A))),'symmetry')
    m=[list(map(Q,row)) for row in A]
    for k in range(n):
        check(m[k][k]>0,'matrix pivot')
        for i in range(k+1,n):
            t=m[i][k]/m[k][k]
            for j in range(k+1,n):
                m[i][j]-=t*m[k][j]

def angular(a,b):
    """Return floors of R P_l(a/b), plus a common upper bound above l=60."""
    g=gcd(a,b)
    a,b=a//g,b//g
    check(-b<=a<=b and b>0,'valid triangle')
    if abs(a)==b:
        return [R*(a//b)**l for l in range(61)],R
    # Homogenize Bonnet's recurrence at (2b)^l.
    t=2*b
    z=[1,2*a]
    for l in range(1,180):
        val,rem=divmod((4*l+2)*a*z[-1]-l*t*t*z[-2],l+1)
        check(rem==0,'Bonnet normalization')
        z.append(val)
    X=t*z[-2]
    Y=z[-1]
    sq=((X*X+Y*Y)*b*b-2*a*b*X*Y)*R*R
    lim=isqrt(sq//((b*b-a*a)*t**360))+1
    for l in range(61,181):
        lim=max(lim,abs(z[l])*R//t**l+1)
    return [R*z[l]//t**l for l in range(61)],min(R,lim)

def build(s):
    D=s['den']
    r=s['radii']+[1000]
    n=len(r)-1
    z,G,B,V=s['z'],s['G'],s['B'],s['V']
    check(D==10**11 and r==[250,370,480,560,675,830,1000] and len(V)==61,'input dimensions')
    check(len(z)==len(G)==n and min(z)>=0,'tail data')
    check(set(s)==set('den radii lam B V G z angular linear'.split()),'input fields')
    for M in V+[B]:
        check(len(M)==7,'full shape')
        pivot(M)
    K=7*D//50-B[n][n]-sum(z)
    C=Counter({1000:s['lam']})
    for i in range(n):
        C[r[i]]-=G[i]+2*B[n][i]
    H=[[[2*R*(V[l][i][j]+(G[i] if i==j else 0)-(B[i][j] if l==0 else 0))
          for j in range(n)] for i in range(n)] for l in range(61)]
    payment=[2*R*(a+b) for a,b in zip(G,z)]
    for i,j,d,u,v in s['angular']:
        check(0<=j<=i<n and d>0 and min(u,v)>=0,'angular row')
        y,b=angular(r[i]**2+r[j]**2-d*d,2*r[i]*r[j])
        C[d]-=u
        payment[i]-=(u+v)*b
        payment[j]-=(u+v)*b
        for l,A in enumerate(H):
            if i==j:
                A[i][i]+=2*((u-v)*y[l]-abs(u-v))
            else:
                A[i][j]+=(u-v)*y[l]
                A[j][i]+=(u-v)*y[l]
                A[i][i]-=abs(u-v)
                A[j][j]-=abs(u-v)
    check(min(payment)>=0,'angular remainder')
    for A in H:
        pivot(A)
    for typ,d,v in s['linear']:
        check(d>0 and v>=0 and typ in (1,2),'linear row')
        if typ==1:
            C[d]-=v
        else:
            K-=v
            C[d]+=2*v
            C[2*d]-=v
    M=[[[v-(z[i] if i==j<n else 0) for j,v in enumerate(row)]
        for i,row in enumerate(A)] for A in V]
    check(1<=min(C) and max(C)<=1660,'angles for grid')
    excess=K+sum(C.values())-sum(map(sum,M[0]))-D
    check(excess==13184352 and K==252071075,'origin surplus and limit')
    cost=s['lam']+2*sum((2*l+1)*sum(abs(v) for v in A[n][:n]) for l,A in enumerate(V))
    check(cost==1269759383943<13*D,'cost')
    check((Q(1,7)-Q(7,50))/13==Q(1,4550) and 4550*1024<2**32 and 14*32==448,'transfer')
    print('degrees, angular rows, linear rows, positive matrices',len(M),len(s['angular']),len(s['linear']),len(V)+1+len(H))
    print('K, origin excess, cost, denominator',K,excess,cost,D)
    return K,C,M,r,D

def estimates(K,C,M,r,D):
    """Precompute the ordered pointwise weights, interpolation and tail bounds."""
    w=[(l,i,j,(2*l+1)*a) for l,A in enumerate(M) for i,row in enumerate(A)
       for j,a in enumerate(row) if a]
    A=sum(Q(abs(v)*1000,d) for d,v in C.items())
    B=sum(Q(abs(v)*10**6,r[i]*r[j]) for l,i,j,v in w)
    U=T*T-16*60*61
    check(U>0 and K>A/T+B/U,'frequency tail')
    N=ORDER
    H=sum(abs(v)*d**N for d,v in C.items())+sum(abs(v)*(r[i]+r[j])**N for l,i,j,v in w)
    remainder=(H*prod(range(1,N,2))**2*F**2)//(6000**N*factorial(N))+1
    uncertainty=F*(2*sum(map(abs,C.values()))+5*sum(abs(v) for l,i,j,v in w))
    check(remainder*10**8<D*F**2 and uncertainty*10**18<D*F**2,'interpolation and node errors')
    print('sinc arguments, ordered matrix terms, tail',len(C),len(w),T)
    print('scaled interpolation and node debits',remainder,uncertainty)
    return w,remainder,uncertainty

def trig(d,P):
    """Generate the scaled cosine and sine at node angles jd/3000."""
    check(0<d<=1660 and factorial(257)>P>=10**50,'trigonometric scale')
    a,b=P,0
    for q in range(256,0,-1):
        a,b=P-(b*d)//(q*3000),(a*d)//(q*3000)
    x,y=P,0
    for j in range(COUNT+ORDER//2):
        yield x,y
        x,y=(a*x-b*y)//P,(a*y+b*x)//P

def bessel(j,r,c,s,P):
    if not j:return [F]+[0]*60
    d=j*r
    A=[s*3000//d]
    A.append((A[0]-c)*3000//d)
    for l in range(1,60):
        A.append((2*l+1)*3000*A[-1]//d-A[-2])
    return [v//(P//F) for v in A]

def samples(K,C,w,r):
    A=10**50
    B=10**260
    check(10**9*1500**60*F<B and 10**6*3000*F<A,'wave budget')
    vals=[K*F]*(COUNT+ORDER//2)
    for d,v in C.items():
        for j,(_,s) in enumerate(trig(d,A)):
            sn=F if j==0 else s*3000//(j*d*(A//F))
            vals[j]+=v*sn
    shell=[trig(d,B) for d in r]
    for j in range(len(vals)):
        waves=[bessel(j,d,*next(gen),B) for d,gen in zip(r,shell)]
        vals[j]=vals[j]*F-sum(v*waves[i][l]*waves[k][l] for l,i,k,v in w)
    return vals

def basis():
    n=ORDER-1
    M=[]
    # z=(x-1)/(x+1). Interpolation nodes z_i=2i-n are odd integers.
    for i in range(n+1):
        v=[(-1)**(n-i)*comb(n,i)]
        for k in range(n+1):
            if k==i:continue
            z=2*k-n
            v=[(-1-z)*a+(1-z)*b for a,b in zip(v+[0],[0]+v)]
        M.append(v)
    rows=list(zip(*M))
    D=2**n*factorial(n)
    for k,row in enumerate(rows):
        check(sum(row)==D*comb(n,k),'constant interpolation')
    return rows,D

def verify(path):
    data=read(path)
    K,C,M,r,D=build(data)
    w,rem,eps=estimates(K,C,M,r,D)
    values=samples(K,C,w,r)
    check(len(values)==6153 and values[0]==F**2*(D+13184352),'origin sample')
    A,den=basis()
    costs=[sum(abs(v) for v in row)*eps+comb(ORDER-1,k)*den*rem for k,row in enumerate(A)]
    floor=10**15
    for j in range(COUNT):
        points=[values[abs(i)] for i in range(j+1-ORDER//2,j+1+ORDER//2)]
        coeff=[sum(v*f for v,f in zip(row,points))-c for row,c in zip(A,costs)]
        check(min(coeff)>0,'nonpositive coefficient')
        floor=min(floor,min(c*10**12//(D*F**2*den*comb(ORDER-1,k)) for k,c in enumerate(coeff)))
    print('nodes, intervals, positive coefficients',len(values),COUNT,COUNT*ORDER)
    print('least lower coefficient in trillionths',floor)
    print('six-shell verification passed')

if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('usage: python3 -B -E -I verify_six.py PATH_TO_HARMONICS_JSON')
    verify(sys.argv[1])
