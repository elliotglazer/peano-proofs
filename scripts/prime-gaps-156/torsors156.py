"""Examples for Section 4 on y |-> (y^p-y)^m, m dividing p-1.

Use the full affine deck group with multipliers of order dividing m.
Compare the different, the integral class sum and direct counts over
both F_p and F_(p^2). These are finite regression tests only.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Run these checks without -O")


def field(p,n):
    d = next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
    values = list(product(range(p),range(1 if n==1 else p)))
    def multiply(u,v):
        a,b=u
        c,e=v
        return ((a*c+d*b*e)%p,(a*e+b*c)%p)
    def power(x,i):
        z=(1,0)
        while i:
            if i%2:
                z=multiply(z,x)
            i//=2
            x=multiply(x,x)
        return z
    return values,power


def test(p,m):
    H=[a for a in range(1,p) if pow(a,m,p)==1]
    G=list(product(H,range(p)))
    order=len(G)
    assert order==p*m
    def compose(g,h):
        a,b=g
        c,d=h
        return (a*c%p,(a*d+b)%p)
    def inverse(g):
        a,b=g
        c=pow(a,-1,p)
        return (c,-c*b%p)
    def conj(g,h):
        return compose(compose(h,g),inverse(h))
    def fixed(g):
        return sum((g[0]*y+g[1]-y)%p==0 for y in range(p))
    # Classify by direct conjugation. Every nonidentity translation
    # has i=2 at infinity, and all other nonidentity stabilizers at
    # zero or infinity have i=1.
    cls={}
    centralizer={}
    for g in G:
        if g in cls:
            continue
        orbit=Counter(conj(g,h) for h in G)
        key=min(orbit)
        assert set(orbit.values())=={order//len(orbit)}
        centralizer[key]=order//len(orbit)
        for v in orbit:
            cls[v]=key
    identity=cls[(1,0)]
    euler=Counter()
    euler[identity]=-Fraction(1,m)
    for b in range(p):
        euler[cls[(1,b)]]+=Fraction(1,order)
    assert sum(euler.values())==0
    assert all(euler[key].denominator%2 for key in centralizer)
    assert euler[identity]==Fraction(1-p,order)
    for key,c in centralizer.items():
        assert euler[key]*c==(1-p if key==identity else int(key[0]==1))
    assert sum(fixed(key)*euler[key] for key in centralizer)==-Fraction(p-1,m)
    # At an even m neither summand of the identity coefficient
    # separately permits reduction at 2.
    if m%2==0:
        assert all(x.denominator%2==0 for x in (Fraction(-1,m),Fraction(1,order)))
    counted=orientation=boundary=0
    for n in (1,2):
        Q=p**n
        values,power=field(p,n)
        # The class of y^Q on the fibre over t has multiplier
        # a=t^((Q-1)/m). For a != 1 all translations are conjugate.
        # At a=1 the translation is the additive trace of an m-th root.
        roots={}
        for w in values[1:]:
            t=power(w,m)
            wp=power(w,p)
            b=w[0]
            if n==2:
                assert (wp[1]+w[1])%p==0
                b=(b+wp[0])%p
            key=cls[inverse((1,b))]
            assert roots.setdefault(t,key)==key
        assert len(roots)*m==Q-1
        counts=Counter()
        for t in values[1:]:
            a,b=power(t,(Q-1)//m)
            assert b==0 and a in H
            assert (t in roots)==(a==1)
            key=roots[t] if a==1 else cls[inverse((a,0))]
            assert key[0]*a%p==1
            orientation+=int(key[0]!=a)
            counts[key]+=1
            counted+=1
        for key,c in centralizer.items():
            # y^Q = a*y+b has Q simple roots, before excluding F_p.
            assert counts[key]*c==Q-fixed(key)
            boundary+=int(counts[key]*c!=Q+1-fixed(key))
    return counted,orientation,boundary,len(centralizer)


cases=[(p,m) for p in (5,7,11,13,17,19) for m in range(1,p) if (p-1)%m==0]
results=[test(p,m) for p,m in cases]
fibres,signs,misses,classes=map(sum,zip(*results,strict=True))
assert signs>0 and misses==2*classes
print("Affine covers",len(cases),"conjugacy classes",classes,"rational fibres",fibres)
print("Inverse multiplier differs",signs,"missing infinity rejected",misses)
