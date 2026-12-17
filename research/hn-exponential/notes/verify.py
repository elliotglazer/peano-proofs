"""Certify radial inequalities for all real frequencies by exact integer arithmetic.

From this directory run python -E -B -X utf8 verify.py.
Use --only 7 11 for a subset. No optimizers or floating-point arithmetic.
"""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
import argparse
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import comb, factorial, isqrt, lcm
from pathlib import Path
from profiles import source, profile

S=1<<336
M=80
PIN='33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c'

def up(x):
    return -(-x.numerator//x.denominator)
def root(x):
    assert x>=0
    return isqrt(x.numerator*S*S//x.denominator)+1
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b):
                c[i+j]+=v*w
    return c
def translate(u,c):
    # Ascending coefficients of u(c+t).
    v=[0]*len(u)
    for j,x in enumerate(u):
        if x:
            for i in range(j+1):
                v[i]+=x*comb(j,i)*c**(j-i)
    return v
def accum(a,b,f=1):
    assert len(a)>=len(b)
    for j,x in enumerate(b):
        a[j]+=x*f

class Spherical:
    """f(s) = sphere average in dimension d at sqrt(q)*s."""
    def __init__(self,d,q):
        self.d=d
        self.q=q
        self.t=0
        self.a=S
        self.b=0
        self.e=0
        self.l=up(F(root(1/q),S))
    def step(self,c):
        # Approximate S f(c+t) on [0,1] using the two integer centre data.
        assert c==self.t
        n=self.q.numerator
        q=self.q.denominator
        d=self.d
        v=[self.a,self.b]
        if c==0:
            assert self.b==0
            for j in range(2,M+1):
                v.append((-n*v[j-2])//(q*j*(j+d-2)))
        else:
            for j in range(2,M+1):
                v.append((-(j-1)*(j+d-3)*q*v[j-1]-n*(c*v[j-2]+(v[j-3] if j>=3 else 0)))//(q*c*j*(j-1)))
        # Verify residual by collecting coefficients of
        # q*(c+t)*v'' + q*(d-1)*v' + n*(c+t)*v.
        res=[0]*(M+2)
        for j,w in enumerate(v):
            res[j]+=n*c*w
            res[j+1]+=n*w
            if j:
                res[j-1]+=q*j*(j+d-2)*w
                if j>1:
                    res[j-2]+=q*c*j*(j-1)*w
        assert c or res[0]==0
        self.e+=up(F(self.l*sum(map(abs,res)),q*max(c,1)))
        self.a=sum(v)
        self.b=sum(j*w for j,w in enumerate(v))
        self.t+=1
        return v,self.e

    def envelope(self):
        # Upper bound for S sqrt(Y(T)^2 + Y'(T)^2/Q(T)) / T^beta.
        T=self.t
        assert T>0
        beta=F(self.d-1,2)
        q0=self.q-beta*(beta-1)/(T*T)
        if q0<=0:
            return None
        a=abs(self.a)+self.e
        b=abs(self.b+beta*self.a/T)+(2+beta/T)*self.e
        assert self.q<=4
        return up(F(root(a*a+b*b/q0),S))

@lru_cache(None)
def rows(n):
    # n! times the transition from monomials to the Bernstein basis.
    return tuple(tuple(comb(i,j)*factorial(j)*factorial(n-j) for j in range(i+1)) for i in range(n+1))

def halves(v):
    left=[]
    right=[]
    m=len(v)-1
    for i in range(m+1):
        left.append(v[0]<<(m-i))
        right.append(v[-1]<<(m-i))
        v=[a+b for a,b in zip(v,v[1:])]
    return left,right[::-1]

def subdivision(b,h):
    if min(b)>=0:
        return h
    if b[0]<0 or b[-1]<0 or h>=26:
        return -1
    L,R=halves(b)
    i=subdivision(L,h+1)
    if i<0:
        return -1
    j=subdivision(R,h+1)
    return -1 if j<0 else max(i,j)

def positive(a):
    if a[0]>=sum(map(abs,a[1:])):
        return 0
    for n in (20,36,len(a)-1):
        b=a[:n+1]
        b[0]-=sum(map(abs,a[n+1:]))
        if b[0]<0:
            continue
        v=[sum(x*y for x,y in zip(row,b)) for row in rows(n)]
        depth=subdivision(v,0)
        if depth>=0:
            return depth
    return -1

def integral(v):
    assert v.denominator==1
    return v.numerator

def tail(d,T,z,P,Q,cut,spheres):
    beta=F(d-1,2)
    assert all(j<=beta for j,a in enumerate(P) if a) and all(j<=beta for j,a in enumerate(Q) if a)
    env={r:g.envelope() for r,g in spheres.items()}
    if None in env.values():
        return None
    debit=sum(abs(v)*env[r] for r,v in cut.items())
    if z*S<=debit:
        return None
    # x=T/s. Preserve cancellation within each of the two coefficients
    # of the normal form Y and Y'. 2*beta-2*m is either 0 or 1.
    m=(d-1)//2
    a=[integral(2*(p-beta*q))*T**j for j,(p,q) in enumerate(zip(P,Q[1:]+[0],strict=True))][::-1]
    b=[2*q*T**j for j,q in enumerate(Q)][::-1]
    v=mul(mul(b,b),[4*T*T,0,-(d-1)*(d-3)])
    accum(v,mul(a,a),4*T*T)
    v=[0]*(d-1-2*m)+v
    v=[-c*env[F(1)]**2 for c in v]
    v[0]+=16*T*T*(z*S-debit)**2
    return subdivision([sum(x*y for x,y in zip(row,v)) for row in rows(len(v)-1)],0)

def check(d,r):
    k,B,z,A,cut,C=profile(d,r)
    L=lcm(*(x.denominator for x in (z,*A,*cut.values())))
    z=integral(z*L)
    cut={q:integral(v*L) for q,v in cut.items()}
    A=[integral(v*L) for v in A]
    P=[v if j%2==0 else 0 for j,v in enumerate(A)]
    Q=[v if j%2 else 0 for j,v in enumerate(A)]
    spheres={q:Spherical(d,q) for q in sorted({F(1),*cut})}
    h=0
    for c in range(8192):
        out=[0]*(M+len(A))
        out[0]=z*S
        err=0
        for q,state in spheres.items():
            v,e=state.step(c)
            if q==1:
                w=[j*x for j,x in enumerate(v) if j]
                accum(out,mul(translate(P,c),v))
                accum(out,mul(translate(Q,c),w))
                err+=sum(abs(a)*(c+1)**j for j,a in enumerate(A))*e
            if q in cut:
                accum(out,v,cut[q])
                err+=abs(cut[q])*e
        out[0]-=err
        j=positive(out)
        if j<0:
            raise ArithmeticError(('interval',d,c,'error power',err.bit_length()-(L*S).bit_length()))
        h=max(h,j)
        T=c+1
        if T>=32 and T%8==0:
            rem=tail(d,T,z,P,Q,cut,spheres)
            if rem is not None and rem>=0:
                return [d,r['origin'],k+1,len(cut),T,h,rem]
    raise ArithmeticError(('tail',d,rem))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--only',nargs='+',type=int)
    args=parser.parse_args()
    assert __debug__ and sha256(Path(__file__).with_name('coefficients.json').read_bytes()).hexdigest()==PIN
    data=source()
    assert set(data)==set(range(5,25))
    selected=args.only or list(data)
    print('dimension source colours radii cutoff depth tail_depth')
    results=[]
    for d in selected:
        record=check(d,data[d])
        results.append(record)
        print(*record,flush=True)
    print(len(results),'whole half-lines verified')
if __name__=='__main__':
    main()
