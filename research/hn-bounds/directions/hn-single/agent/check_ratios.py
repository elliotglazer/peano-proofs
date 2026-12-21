"""Exact finite controls for ratios.tex. These examples are not a proof."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import sys

def verify(x, case):
    if not x:
        raise AssertionError(case)

def bounds():
    m=30_000_000
    verify(F(36,m-17)+F(3000,m)<F(1,8000), "small reciprocal sum")
    verify(2*(20+F(m+1,10000))/(m-17)<F(1,2000), "extended sieve")
    verify(32*F(3000,m-17)<F(1,100), "factor count")
    verify(F(3000,1_000_000)+F(1,1000)<F(1,100),"ordinary divisors")
    verify(3**8192 * 2**5003 < 5**8192, "subset Fourier moment")
    verify(1+2000-110-992-924 == -25, "Burgess exponent")
    verify(4*(F(4,100)+64)<258<487-200, "cross ratio no wrap")
    verify(1950>4*(249+231+F(2,100)+F(1,100)), "collision no wrap")
    verify(F(1,72)-F(1,1024)-F(4,2**16)>F(1,100),"spectral margin")
    verify(5*46<=240 and 6*46<=5*56 and F(338,560)>F(3,5),"large pole moment")
    verify(F(90,256)<F(1,2),"ordered product divisors")
    verify(256*(48+3)+1 < F(2**24,100), "sieve parameter")
    verify(F(64,10000)<F(1,100), "sieve modulus size")
    verify(F(3,16)**64<F(1,2**100), "truncated tail")
    verify(3**8<2**13 and F(26,100*(2**24))<F(1,1000), "sieve loss")
    # 3/5 < 2^(-7/10) gives a rational exponent check.
    verify(3**10*2**7<5**10 and
           2003+8192*(F(1,20)-F(7,10)*F(999,1000)) < -3000,
           "simultaneous deletion patterns")
    print("PASS exponent budgets and probability margins")

def val(x,p,h):
    return next((j for j in range(h) if x%(p**(j+1))),h)

def derivative():
    # Local primitive quadratic root cover. The derivative tests are
    # checked for every possible quadruple drawn from a small integer box.
    total=0
    for p,a in [(3,2),(3,3),(3,4),(3,6),(5,4),(7,2)]:
        h=a//2
        for r,s,t,u in product(range(6),repeat=4):
            linear=(t+u)-(r+s)
            constant=t*u-r*s
            P=(linear,2*constant,(r+s)*t*u-(t+u)*r*s)
            j=min(val(linear,p,a),val(constant,p,a))
            verify(j==min(val(v,p,a) for v in P),"derivative content")
            roots={x for x in range(p**h) if
                   (P[0]*x*x+P[1]*x+P[2])%p**h==0}
            if j<h:
                mod=p**((h-j+1)//2)
                verify(len({x%mod for x in roots})<=2,"quadratic root cover")
            verify(len(roots)**2<=4*p**(h+j),"primitive high-power loss")
            for x in (r,s):
                verify((x-t)*(x-u)%p**j==0, "gcd comparison")
            total+=1
    print("PASS derivative, quadratic root cover and gcd on",total,"cases")

# Values of a multiplicative character of order four are represented as
# pairs of ordinary integers to keep the finite-field sums exact.
I=((1,0),(0,1),(-1,0),(0,-1))
def norm(z): return z[0]*z[0]+z[1]*z[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def conj(a): return a[0],-a[1]
def charlog(p):
    g=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
    return {pow(g,i,p):i%4 for i in range(p-1)}
def char(log,x): return I[log[x]] if x else (0,0)
def add(z): return tuple(map(sum,zip(*z)))

def projective():
    for p in (5,13,17,29):
        log=charlog(p)
        # Let the fourth point vary after normalizing a triple.
        f=[mul(char(log,x),char(log,(x-1)%p)) for x in range(p)]
        sums=[add([mul(f[x],conj(char(log,(x-z)%p))) for x in range(p)])
              for z in range(p)]
        lhs=sum(norm(t) for t in sums)
        rhs=p*sum(norm(t) for t in f)-norm(add(f))
        verify(lhs==rhs<=p*p,"orthogonality in the fourth point")
        M=defaultdict(int)
        projective_size={}
        for r,s,t,u in product(range(min(7,p)),repeat=4):
            if len({r,s,t,u})<3:
                continue
            a=(r-t)*(s-u)%p
            b=(r-u)*(s-t)%p
            verify(a or b,"nonvanishing cross ratio")
            lam=a*pow(b,-1,p)%p if b else p
            tot=add([mul(mul(char(log,(x+r)%p),char(log,(x+s)%p)),
                         conj(mul(char(log,(x+t)%p),char(log,(x+u)%p))))
                     for x in range(p)])
            # Add the point at infinity. In this ordering its summand is 1.
            nn=norm((tot[0]+1,tot[1]))
            if len({r,s,t,u})==4:
                verify(projective_size.setdefault(lam,nn)==nn,
                       "projective invariance")
            else:
                verify(nn<=p and norm(tot)<=4*p,"Jacobi case")
            M[lam]=max(M[lam],norm(tot))
        verify(sum(M.values())<=256*p*p, "finite field envelope")
    print("PASS projective invariance, three-root bound and fourth-point average")

def cross_ratios():
    table=defaultdict(int)
    for r,s,t,u in product(range(-4,5),repeat=4):
        if len({r,s,t,u})<4:
            continue
        a=(r-t)*(s-u)
        b=(r-u)*(s-t)
        v=s-r; x=t-r; y=u-r
        verify(((b-a)*x+a*v)*((b-a)*y-b*v)==-a*b*v*v,"divisor identity")
        verify(a*b*(a-b)!=0,"nondegeneracy")
        table[F(a,b)]+=1
    # Deliberately retain a repeated pair to show why degeneracies are split off.
    r,s,t,u=0,1,0,2
    verify((r-t)*(s-u)==0,"degenerate control")
    print("PASS lifted ratio factorization on",len(table),"ratios and zero-factor control")

def moment():
    # A conjugate pair of split ideals with independent residue variables x,y.
    p=13
    log=charlog(p)
    C=[(0,1),(2,4),(5,6),(7,3),(9,4)]
    def L(a):
        r,s,t,u=a
        return add([mul(mul(char(log,(x+r)%p),char(log,(x+s)%p)),
                    conj(mul(char(log,(x+t)%p),char(log,(x+u)%p))))
                    for x in range(p)])
    lhs=0
    for x,y in product(range(p),repeat=2):
        z=add([mul(char(log,(x+a)%p),conj(char(log,(y+b)%p))) for a,b in C])
        lhs+=norm(z)**2
    rhs=add([mul(L(a),conj(L(b))) for a,b in
             (tuple(zip(*cs)) for cs in product(C,repeat=4))])
    verify(rhs==(lhs,0), "paired conductor factorization")
    verify(rhs!=((lhs+1),0),"deliberate perturbed target")
    print("PASS paired fourth moment exactly =",F(lhs,p*p*len(C)**4))

def pole_ideal():
    from check import d1,d2,mul as prod4,bar
    p=next(q for q in (31,37,41,43,47,53,59,61,67,71,73,79)
           if d1*d2%q and any((a*a+d2)%q==0 for a in range(q)))
    a=next(a for a in range(1,p*p) if (a*a+d2)%p==0 and (a*a+d2)%(p*p))
    pole=(a,0,1,0)
    v=prod4(pole,pole)
    directions=[prod4(v,e) for e in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]]
    verify(all(y%p==0 for y in prod4(v,bar(v))), "opposite pole ideals")
    for h in product(range(p),repeat=2):
        test=all((h[0]*u[0]+h[1]*u[2])%p==0 for u in directions)
        if test:
            verify((d2*h[0]**2+h[1]**2)%p==0, "reserve congruence")
    print("PASS reserve-pole annihilator congruence modulo",p)

def large_conductor():
    # Gaussian model of the anti-invariant lifting step.
    p=65537
    root=256
    verify((root*root+1)%p==0,"split prime")
    atoms=[(2,1),(3,1),(2,3),(4,1),(1,3),(3,2)]
    def reduce_ratio(x):
        a,b=x
        return ((a+root*b)*pow(a-root*b,-1,p))%p
    events=0
    for a,b,c,d in product(atoms,repeat=4):
        lift=mul(mul(a,b),conj(mul(c,d)))
        same=(reduce_ratio(a)*reduce_ratio(b)-reduce_ratio(c)*reduce_ratio(d))%p==0
        verify(same==(lift[1]==0), "conjugate lifting")
        events+=same
    verify(reduce_ratio((1,p))==1 and (1,p)[1]!=0,"wrap negative control")
    print("PASS large conductor collision lift on",events,"matches and a wrap control")

def test_deletion():
    # Model the two groups as cyclic of order four.
    table=[(2,1),(1,1),(0,2),(2,0),(1,3),(0,1)]
    for deleted in [(0,),(0,1),(2,4),(0,3,5)]:
        keep=[row for i,row in enumerate(table) if i not in deleted]
        values=[]
        for bits in product(range(2),repeat=len(keep)):
            g=sum(b*x[0] for x,b in zip(keep,bits))%4
            h=sum(b*x[1] for x,b in zip(keep,bits))%4
            values.append((g,h))
        for u,v in product(range(4),repeat=2):
            S=add([I[(g*u+h*v)%4] for g,h in values])
            sq=prod(F(norm(add([I[0],I[(x*u+y*v)%4]])),4) for x,y in keep)
            verify(F(norm(S),len(values)**2)==sq, "deleted bit product")
    print("PASS multiplicative test after deleting exposed bit sets")

def check_sieve():
    from math import comb
    primes=[17,19,23,29,31]
    for n in (1,5,7):
        bins=[0]*3
        for x in range(18721):
            if x%n:
                continue
            k=sum((x*x-1)%p==0 for p in primes)
            bins[0]+=sum((-1)**j*comb(k,j) for j in range(4))
            bins[1]+=int(k==0)
            bins[2]+=sum((-1)**j*comb(k,j) for j in range(5))
        verify(bins[0]<=bins[1]<=bins[2],"Bonferroni with a residue test")
    print("PASS even and odd sieve truncations with simultaneous residue tests")

if __name__=="__main__":
    print("Python",sys.version.split()[0])
    bounds()
    derivative()
    projective()
    cross_ratios()
    moment()
    pole_ideal()
    large_conductor()
    test_deletion()
    check_sieve()
