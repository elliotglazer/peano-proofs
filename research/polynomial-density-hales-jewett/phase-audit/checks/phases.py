"""Rational tests for phase grouping, derivative signs, and chord choices."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def demand(good):
    if not good:
        raise ArithmeticError("failed phase diagnostic")

one, zero = (Q(1),Q(0)), (Q(0),Q(0))

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def scale(x,a):
    return (x*a[0],x*a[1])

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def sq(a):
    return a[0]**2+a[1]**2

def den(a):
    p,q = (c.denominator for c in a)
    return (p//gcd(p,q))*q

def times(items):
    out=one
    for x in items:
        out=mul(out,x)
    return out

def conjugate(a):
    return (a[0],-a[1])

def submasks(S):
    T=S
    while True:
        yield T
        if T==0:break
        T=(T-1)&S

def size(S):
    return bin(S).count("1")

def chord(z):
    if z==one:return [(1,one)]
    k=2*(1-z[0])/sq(add(z,(-1,0)))
    return [(1-1/k,one),(1/k,add(one,scale(k,add(z,(-1,0)))))]

def check_chord():
    n=0
    for q in range(1,10):
        for x,y in product(range(-q,q+1),repeat=2):
            z=(Q(x,q),Q(y,q))
            if sq(z)>1:continue
            n+=1
            for aug in (False,True):
                r=(1+sq(z))/2 if aug else Q(1)
                terms=[(r*p,w) for p,w in chord(scale(1/r,z))]
                terms.extend(((1-r)/4,w) for w in [(1,0),(0,1),(-1,0),(0,-1)])
                demand(all(p>=0 and sq(w)==1 for p,w in terms))
                demand(sum(p for p,w in terms)==1)
                avg=zero
                second=zero
                for p,w in terms:
                    avg=add(avg,scale(p,w))
                    second=add(second,scale(p,mul(w,w)))
                demand(avg==z)
                if aug:
                    demand(sq(second)<=r*r)
                    demand(1-abs(x)/Q(q)<=5*sum(p*w[1]**2 for p,w in terms))
    # An arbitrary sign-preserving rounding at zero gives no second-moment gap.
    bad=chord(zero)
    demand(sum(p*w[1]**2 for p,w in bad)==0)
    print("disk points with ordinary and randomized chord checks",n)
    print("modulus bound for an arbitrary chord rejected")

def check_masks():
    phases = [(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13)),(Q(0),Q(-1)),(Q(-1),Q(0))]
    count=mob=normal=0
    n=6
    V=(1<<n)-1
    for d in range(1,5):
        z={I:phases[(5*I+I//3+size(I)+d)%4] for I in range(1<<n) if size(I)<=d}
        D=1
        for v in z.values():D*=den(v)
        f={A:times(z[I] for I in submasks(A) if I in z) for A in range(1<<n)}
        for H in range(1<<n):
            # Group by the part off H, requiring an actual contact with H.
            g={}
            for I,x in z.items():
                if I & H:
                    J=I & ~H
                    demand(size(J)<d)
                    g[J]=mul(g.get(J,one),x)
            D1=1
            for x in g.values():D1*=den(x)
            demand(D%D1==0)
            for A in submasks(V^H):
                val=times(g[I] for I in submasks(A) if I in g)
                demand(val==mul(f[A|H],conjugate(f[A])))
                count+=1
                norm=times(g[I] for I in submasks(A) if I and I in g)
                demand(norm==mul(val,conjugate(g.get(0,one))))
                normal+=1
        for I in range(1,1<<n):
            got=times(f[A] if size(I^A)%2==0 else conjugate(f[A])
                      for A in submasks(I))
            demand(got==z.get(I,one))
            mob+=1
        # Repeated-site blocks, arbitrary nonuniform lengths.
        for blocks in [(3,12,48),(1,6,56),(2,8,16,32)]:
            union=sum(blocks)
            compressed={}
            for I,x in z.items():
                if I & ~union:continue
                J=sum(1<<j for j,B in enumerate(blocks) if I&B)
                demand(size(J)<=d)
                compressed[J]=mul(compressed.get(J,one),x)
            for S in range(1<<len(blocks)):
                bits=sum(B for j,B in enumerate(blocks) if S & (1<<j))
                demand(f[bits]==times(compressed[I] for I in submasks(S) if I in compressed))
    # A repeated nonunit coefficient fails to cancel in a derivative.
    z=(Q(1,2),Q(0))
    demand(mul(z,conjugate(z))!=one)
    print("disjoint differences",count,"normalizations",normal,"inversions",mob)
    print("disk cancellation without unit lifting rejected")

def check_bounds():
    cases=0
    for d in range(2,17):
        t=Q(1,2**d)
        a,b=1-2*t,1-4*t
        for R in [32,33,64,256,4096,65536]:
            demand(R*((a+Q(16,R))**2-a*a)+Q(9,2)<=48)
            demand(R*((b+Q(24,R))**2-b*b)+8<=80)
            demand(a*(5+72*t)<=12)
            demand(8*(58*t*t+Q(100,16))<=80)
            demand(8*(72*t*t+Q(128,16))<=100)
            cases+=1
    for J in range(3,400):
        mass=Q(1,J-J//2)
        demand(mass<=2*Q(2*(J//2),J*(J-1)))
    d=2
    K=Q(1,8)
    w=2**d
    k=next(k for k in range(2*d,100) if (1<<k)*K*K>=4096*w**3*k**d)
    p=k**d
    e=K*K/(4096*w**4*p**3)
    r=(1024*k*w*w+e)//e
    if r-1==1024*k*w*w/e:r-=1
    R=128*r
    J=R**(3*d+1)
    demand(k==35 and r==70741805036994560000000)
    demand(Q(160*k*w*w,r)+Q(4*k*k,J)+Q(k,R**2)<=e)
    zeta=2*w**3*p**2*e+Q(2*w**2,1<<k)
    demand(zeta+p*(w*w*e+6*zeta)<=K*K/(64*w))
    demand(11*w**3*p**2*e+Q(2*w,1<<k)<=K*K/(64*w))
    threshold=Q(1,3)-Q(1,10**26)
    gain=(3*threshold-1)/2+Q(5,8)/(100*r)
    demand(gain>0)
    demand((3*(Q(1,3)-Q(1,10**24))-1)/2+Q(5,8)/(100*r)<0)
    print("defect bounds",cases,"upper-half marginals",397)
    print("square arithmetic k",k,"r",r,"divided count lower bound",gain)
    print("larger 10^-24 subtraction under this estimate rejected")

if __name__=="__main__":
    check_chord()
    check_masks()
    check_bounds()
