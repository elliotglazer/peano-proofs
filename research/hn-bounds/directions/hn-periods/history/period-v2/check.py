"""Exact arithmetic checks for the period manuscript. No non-standard modules.

The tests exercise finite instances and elementary slack. The proof does
not call this program or use a floating point sign decision.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, prod

def cancellation():
    count=hits=0
    for p,a in ((2,5),(3,3),(5,2),(7,2)):
        n=p**a
        inv={z:pow(z,-1,n) for z in range(1,n) if z%p}
        ex=[next(i for i in range(a+1) if (j*p**i)%n==0) for j in range(n)]
        for i,j in product(range(n),repeat=2):
            for L in (1,3,5,9,13):
                negative=0
                for t in range(L):
                    b=i*p**t%n
                    c=j*p**(L-1-t)%n
                    h,l=ex[b],ex[c]
                    if h==l==0:continue
                    count+=1
                    table=Counter((b*w+c*z)%n for w,z in inv.items())
                    assert all(table[x]==table[-x%n] for x in table)
                    if h!=l and max(h,l)>=2:
                        # Multiplication by a primitive p-th root preserves the sum.
                        assert all(table[x]==table[(x+n//p)%n] for x in table)
                        hits+=1
                    else:negative+=1
                assert negative<=2
    print("reciprocal phases, exact cancellations",count,hits)

def conics():
    cases=energy=orbits=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        for d in (1,next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)):
            def mul(u,v):
                x,y=u
                a,b=v
                return ((a*x+d*b*y)%p,(a*y+b*x)%p)
            C=[(x,y) for x,y in product(range(p),repeat=2) if (x*x-d*y*y)%p==1]
            assert len(C)==p-1 if d==1 else len(C)==p+1
            counts=Counter(((a-x)%p,(b-y)%p) for a,b in C for x,y in C)
            assert counts.pop((0,0))==len(C) and max(counts.values())<=2
            E=len(C)**2+sum(x*x for x in counts.values())
            assert E<=3*len(C)**2
            for a,b in product(range(p),repeat=2):
                if a==b==0:continue
                assert len({mul(u,(a,b)) for u in C})==len(C)
                assert sum((a*x+b*y)%p==0 for x,y in C)<=2
                assert sum((a*d*y+b*x)%p==0 for x,y in C)<=2
                orbits+=1
            # Uniform ratios and their nilpotent traces in the ramified model.
            units={(x,y) for x,y in product(range(p),repeat=2) if (x*x-d*y*y)%p}
            ratios=Counter()
            for x,y in units:
                z=pow(x*x-d*y*y,-1,p)
                ratios[mul((x,y),(x*z,y*z))]+=1
            assert set(ratios)==set(C) and len(set(ratios.values()))==1
            traces=Counter(2*x%p for x,y in product(range(p),repeat=2))
            assert len(traces)==p and set(traces.values())=={p}
            cases+=1;energy+=E
    print("split and field conics, total energy, nonzero tests",cases,energy,orbits)

def sqf(n):
    for j in range(2,isqrt(n)+1):
        while n%(j*j)==0:n//=j*j
    return n

def root(a,p,h):
    j=3 if p==2 else 1
    z=next(x for x in range(p**j) if (x*x-a)%p**j==0)
    while j<h:
        step=p**(j-(p==2))
        z=next(x for x in (z+i*step for i in range(p)) if (x*x-a)%p**(j+1)==0)
        j+=1
    return z

def lift():
    tests=adics=0
    for S in [(2,),(2,3),(2,3,5),(2,3,5,7,11)]:
        A=8*prod(S[1:])
        d1,d2=sqf(A-1),sqf(A*(A-1)-1)
        assert d1%8==d2%8==7 and gcd(d1,d2)==1
        for r in (1,2,4,6):
            L=2*r+1
            K=L+4
            mod={p:p**(K+r+4) for p in S}
            R=prod(mod.values())
            signs=((1,1),(-1,-1),(1,-1),(-1,1))
            for a,b in product(range(L),repeat=2):
                # Permute t independently to exercise CRT and reciprocal units.
                Z=[0]*4
                expected={}
                for p,n in mod.items():
                    x,y=(root(-d,p,K+r+4) for d in (d1,d2))
                    spec=[];wanted=[]
                    for t,w in (((a+p)%L,1+p*(b+1)),((b+1)%L,1+p*(2*a+1))):
                        spec.extend((p**max(0,t-r)*w,p**max(0,r-t)))
                        wanted.extend((p**t*w,p**(2*r-t)*pow(w,-1,p**K)))
                    inv=[(1,l*pow(x,-1,n),j*pow(y,-1,n),l*j*pow(x*y,-1,n)) for l,j in signs]
                    assert all((4*spec[j])%n for j in range(4))
                    for i in range(4):
                        z=sum(va[i]*c for va,c in zip(inv,spec))%n
                        Z[i]=(Z[i]+R//n*pow(R//n,-1,n)*z)%R
                    expected[p]=(x,y,[w%p**K for w in wanted],spec)
                assert any(Z)
                for p,n in mod.items():
                    x,y,wanted,spec=expected[p]
                    v=[Z[0]+Z[1]*x*l+Z[2]*y*j+Z[3]*x*y*j*l for l,j in signs]
                    assert all((f-4*c)%n==0 for f,c in zip(v,spec))
                    for i in range(4):
                        rat=F(p**r*v[i],v[i^1])
                        assert rat.denominator%p
                        assert (rat.numerator-wanted[i]*rat.denominator)%p**K==0
                        adics+=1
                tests+=1
    print("two-pair CRT specifications and signed checks",tests,adics)

def sieve():
    count=cases=miss=0
    for d,r in product(range(2,30,2),range(84)):
        upper=sum((-1)**i*comb(r,i) for i in range(d+1))
        assert 0<=upper-(r==0)<=comb(r,d)
        count+=1
    for x in range(5000):
        # Toy avoidance problem small enough to use much shorter cutoffs.
        blocks=([3,5,7,11,13],[17,19,23,29,31,37],[41,43,47,53,59,61,67])
        u=[];v=[];i=[]
        for j,qs in enumerate(blocks):
            h=2+2*j
            m=sum((x*x+2*x+5)%q<q//2 for q in qs)
            u.append(sum((-1)**t*comb(m,t) for t in range(h+1)))
            v.append(comb(m,h))
            i.append(int(not m))
        a=prod(u)
        b=sum(v[j]*prod(u[:j]+u[j+1:]) for j in range(3))
        assert a-b<=prod(i)<=a
        if a>prod(i):miss+=1
        cases+=1
    assert miss
    for k in (2,3,4,5,7,20,100,1000):
        d0=1024+2*k
        # exp(1)<3.
        assert 2*3*128<d0
        assert 4*3**256*10**5*k<3*2**d0
        assert 32*10**5*k<2**(2*k+62)
        q=64*k**4+1
        assert 3*q**3<=4*(q-1)**3 and 4*(2*k)**4<q
        assert 2*2*k<=q-1
        for m in (2,3,100,2**20,2**512):
            b=(m-1).bit_length()
            s=1024*k**2*(1+b);u=64*k*(k+20)*m
            assert 1+5*b<s//(128*k*k)
            assert (17+k)*m<u//(8*k)
    print("Bonferroni cutoffs, toy blocks, strict upper cases",count,cases,miss)

def cycle():
    for m,h in product((1,2,4,5,27,80,613,10402), (2,10,100,10**4,10**6,2**1000)):
        R=32*m+20+h.bit_length()
        assert 2*(1+h+81*m)<2**(R-26*m)
        assert 26*m+1<40*m+40+2-26
        assert 2**(2*R)-2*R-1 >= 2*R*2**(R+1)
    # Test both parts of the character survival calculation without exponentials.
    cases=exceptions=0
    for q in (2,3,5,7,11):
        for A,B in product(product(range(-2,3),repeat=2),repeat=2):
            C=[((A[0]+a*B[0])%q,(A[1]+a*B[1])%q) for a in range(q)]
            if not any(t%q for t in (*A,*B)):
                assert C.count((0,0))==q
                exceptions+=1
            else: assert C.count((0,0))<=1
            for x,y in set(C)-{(0,0)}:
                assert all(v==q for v in Counter((x*i+y*j)%q for i,j in product(range(q),repeat=2)).values())
            cases+=1
    assert exceptions
    assert 28**2+49**2 < 64**2
    assert F(13,14)<1-F(1,64)
    assert 7*F(4,5)**2>(F(13,14)+1+F(1,64))**2
    for a,b in product(range(-21,22),repeat=2):
        if (a+3*b)%7==0:assert (a*a+a*b+b*b)%7==0
    for a,b in ((35,0),(-35,70)):
        assert (a+3*b)%7==0
        assert (F(4,5)*a+F(2,5)*b,F(7,10)*b) in ((28,0),(0,49))
    print("prime cycle tests, exceptional reductions",cases,exceptions)

if __name__=="__main__":
    cancellation()
    conics()
    lift()
    sieve()
    cycle()
    print("OK")
