"""Small exact controls for simultaneous reciprocal steps and spatial lifts.

The CRT tests use small depths, dyadic quarter turns (square roots of
half-turns), exact rationals and integer square roots.  Trigonometric
comparisons below are diagnostic only.  The manuscript does not use the
tests as premises. Standard Python 3.11 or later.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod, gcd, isqrt, pi
from cmath import exp

rng = Random(20261220)

def simultaneous():
    count=0
    for ps,m in [((2,2),2), ((2,3),2), ((3,3),1), ((2,2,3),1)]:
        mod=[p**m for p in ps]
        def points(j):
            return list(product(*(range(p**j) for p in ps)))
        A=points(m)
        units=[x for x in A if all(i%p for i,p in zip(x,ps))]
        def add(x,y,t):
            return tuple((a+p**t*b)%q for a,b,p,q in zip(x,y,ps,mod))
        for L in range(1,m+1):
            space=list(product(A,A))
            for _ in range(3):
                S=set(rng.sample(space,rng.randrange(1,len(space)+1)))
                for t in range(L):
                    s=L-1-t
                    u,b=rng.choices(units,k=2)
                    v=tuple(d*pow(a,-1,q)%q for d,a,q in zip(b,u,mod))
                    direct=sum((add(x,u,t),add(y,v,s)) in S for x,y in S)
                    lift=0
                    for X,Y in product(points(t),points(s)):
                        B={(x,y) for x,y in space if (add(X,x,t),add(Y,y,s)) in S}
                        lift+=sum((add(x,u,0),add(y,v,0)) in B for x,y in B)
                    assert lift==direct*prod(ps)**(L-1)
                    count+=1
    print('simultaneous prefix and step controls',count)

def minus_squarefree(t):
    for a in range(2,isqrt(t)+1):
        while t%(a*a)==0:t//=a*a
    return -t

def root(a,p,k):
    h=3 if p==2 else 1
    z=next(j for j in range(p**h) if (j*j-a)%p**h==0)
    while h<k:
        w=p**(h-1 if p==2 else h)
        z=next(z+i*w for i in range(p) if ((z+i*w)**2-a)%p**(h+1)==0)
        h+=1
    return z

def residue(x,m):
    return (x.numerator*pow(x.denominator,-1,m))%m

# Rational multiple b of 1/sqrt(a). Halves go towards the lower integer.
def nearest(b,a):
    n=isqrt(b.numerator**2//(b.denominator**2*a))
    t=4*b*b-a*(2*n+1)**2
    return n+int(t>0) if b>=0 else -(n+int(t>=0))

def crt(eq):
    v=0;r=1
    for x,q in eq:
        v+=r*((x-v)*pow(r,-1,q)%q);r*=q
    return v

def directions(ps,r,num):
    a,b=(lambda A:(minus_squarefree(A-1),minus_squarefree(A*(A-1)-1)))(4*prod(ps))
    assert a%8==b%8==1 and gcd(a,b)==1 and max(a,b)<-1
    d=a*b; L=2*r+1; k=2*L+4; R=prod(ps)**k; D=prod(ps)**r
    H=7; J=num; U=2**(H+8)*(J+1)*d*R

    def mul(x,y):
        ret=[0]*4
        for i in range(4):
            for j in range(4):
                ret[i^j]+=x[i]*y[j]*(a if i&j&1 else 1)*(b if i&j&2 else 1)
        return tuple(ret)
    def conj(z,i=1,j=1):
        return z[0],i*z[1],j*z[2],i*j*z[3]
    def dot(x,y):return sum(i*j for i,j in zip(x,y))
    def valsp(p):
        al=root(a,p,k+12)
        be=root(b,p,k+12)
        return [conj((1,al,be,al*be),i,j) for i,j in [(1,1),(-1,-1),(1,-1),(-1,1)]]
    V={p:valsp(p) for p in ps}
    T=(1,0,0,0)
    common=1
    for _ in range(num):
        parts=[[] for j in range(4)]
        expect={}
        for p in ps:
            target=[];signed=[];q=p**k
            for i in [0,2]:
                v=rng.randrange(-r,r+1)
                u=rng.randrange(1,p**L)
                if u%p==0:u+=1
                target.extend([4*p**max(v,0)*u,4*p**max(-v,0)])
                signed.extend([p**(r+v)*u,p**(r-v)*pow(u,-1,p**L)])
            for j in range(4):
                z=sum(w//4*pow(row[j],-1,q) for row,w in zip(V[p],target))
                parts[j].append((z%q,q))
            expect[p]=tuple(w%p**L for w in signed)
        x0,x1=rng.choice([(1,0),(0,1)])
        y0,y1=rng.choice([(1,0),(0,1)])
        den=(1,-a,-b,d)
        coeff=(x0+y0,x1+y1,x1-y1,y0-x0)
        Z=[]
        for j,g in enumerate(parts):
            z=crt(g)
            # Choose Z_j=z+R t near U*coeff[j]/(2 sqrt(den[j])).
            t=nearest(F(U*coeff[j],2*R),den[j])
            choices=[z+R*w for w in range(t-2,t+2)]
            def le(y):
                return y<=0 if coeff[j]==0 else (
                  y<=0 or 4*y*y*den[j]<=U**2*coeff[j]**2) if coeff[j]>0 else (
                  y<0 and 4*y*y*den[j]>=U**2*coeff[j]**2)
            low=max(y for y in choices if le(y))
            middle=F(2*low+R,2)
            equal=(4*middle**2*den[j]==U**2*coeff[j]**2 and middle*coeff[j]>=0)
            Z.append(low+R if le(middle) and not equal else low)
        W=mul(conj(Z,-1),conj(Z,1,-1))
        norm=mul(mul(Z,conj(Z,-1,-1)),W)
        n=norm[0]; assert norm==(n,0,0,0) and 0<n<=(2*U)**4
        Y=tuple(F(x,n) for x in mul(mul(Z,Z),W))
        assert mul(Y,conj(Y,-1,-1))==T
        for p in ps:
            got=tuple(residue(p**r*dot(row,Y),p**L) for row in V[p])
            assert got==expect[p]
            while n%p==0:n//=p
        assert all((z*4*D*n).denominator==1 for z in Y)
        common*=n
        # Exact check in each embedding via a sum of squared errors.
        for j,(s0,s1) in zip((1,-1),((x0,x1),(y0,y1))):
            assert (Z[0]+(-j)*(d**.5)*Z[3]-U*s0)**2+(
                   (-a)**.5*Z[1]+j*(-b)**.5*Z[2]-U*s1)**2<=(4*d*R)**2
            vec=conj(Y,1,j)
            main=vec[0]*(s0-s1)
            cross=vec[3]*(s0-s1)
            z=1-main-F(1,2**(2*H+1))
            # Real part of (s0-s1) phi_j(Y) = main - sqrt(d)*cross.
            assert (-cross>0 and (z<=0 or d*cross*cross>=z*z)) or (
                -cross<=0 and z<=0 and d*cross*cross<=z*z)
    assert gcd(common,D)==1 and common<=(2*U)**(4*J)
    print('signature factors',ps,'r',r,'tests',num,'product bits',common.bit_length())

def digits():
    count=0
    for p in (2,3,5,7,11,13,17,19,29,101):
        m=(p-1).bit_length()
        g=next(x for x in range(1,p) if len({pow(x,i,p) for i in range(p-1)})==p-1)
        for L in (1,2,5,15):
            for _ in range(35):
                u=rng.randrange(1,p**L)
                if u%p==0:u+=1
                n=next(b for b in range(p-1) if pow(g,b,p)==u%p)
                y=prod(g**(2**b) for b in range(m) if (n>>b)&1)
                for j in range(1,L):
                    x=(u*pow(y,-1,p**(j+1))%p**(j+1)-1)//p**j
                    y*=prod((1+(1<<b)*p**j) for b in range(m) if (x>>b)&1)
                assert y%p**L==u
                count+=1
    print('binary unit products',count)

def smoothing():
    err=0
    for T,M,n in [(2,3,3),(3,5,2),(7,3,4)]:
        q=4*M+1
        while gcd(q,n)!=1:q+=1
        steps=q*n
        z=[(j*j+3*j+2)%5==0 for j in range(steps)]
        e=lambda x:exp(2j*pi*x)
        K=lambda x:abs(sum(e(k*x) for k in range(M)))**2/M
        for b in range(n):
            for y in [0.0,.174,.221,.393,.78]:
                raw=sum(K(y-j/steps)*z[j] for j in range(b,steps,n))/q
                s=0j
                for k in range(-M+1,M):
                    for h in range(n):
                        s+=e(k*y+h*b/n)*(1-abs(k)/M)*sum(z[j]*
                           e(-k*j/steps-h*j/n) for j in range(steps))/steps
                err=max(err,abs(raw-s))
        for j in range(steps):
            assert sum(1 for y in range(steps) if y+j>=steps)==j
    assert err<1e-11
    assert 8*2**8<2**(10+2)
    assert 2*259025+14==518064
    assert F(1,256)+F(1,64)+F(1,128)<F(1,2)
    print('Fejer formula, wrap and error budgets, max floating discrepancy',err)

if __name__=='__main__':
    simultaneous()
    digits()
    for ps in [(2,),(2,3),(2,5,7)]:
        for r in [1,2]:
            directions(ps,r,25)
    smoothing()
