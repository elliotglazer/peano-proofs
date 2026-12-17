"""Finite diagnostic only. Exact integers and dyadic phases in Gaussian integers."""
from collections import Counter
from itertools import product
from math import prod

def tuples(w, n):
    return product(range(w), repeat=n)

def bits(left, right, flip):
    return tuple((left[i] == right[j]) ^ bool(flip[i][j])
                 for i in range(len(left)) for j in range(len(right)))

def paths(c, t):
    one = sum(v for b, v in c.items() if b[0])
    assert all(sum(v for b, v in c.items() if b[0] and b[s]) * t == one**2
               for s in (1, 2))

def shapes():
    total = 0
    for w in range(1, 5):
        for n in range(1, 4):
            # Trace of the alternating cycle on 2n probes counts constant tags.
            pairs = Counter()
            c = 0
            for tags in tuples(w, 2*n):
                x, y = tags[:n], tags[n:]
                c += int(x == y and x == y[1:] + y[:1])
                if x == y:
                    pairs[bits(x, y, [[0]*n]*n)] += 1
                total += 1
            assert c == w
            assert sum(pairs.values()) == w**n
            for b, count in pairs.items():
                t = len(set(b[i*n:(i+1)*n] for i in range(n)))
                assert count == prod(range(w-t+1, w+1))
    print("Positive tag lists", total)
    # Pairwise tests and the conditional support bound do not eliminate
    # left-mark dependence. A bilinear twist changes marked four-cycles.
    laws = Counter()
    for a in tuples(2, 2):
        for z in tuples(2, 2):
            sign = [[i*j for j in z] for i in a]
            c = Counter(bits(x, y, sign) for x in tuples(2, 2)
                        for y in tuples(2, 2))
            paths(c, 16)
            assert len(c) <= 16
            laws[a] += c[(1,1,1,1)]
    assert laws == {(0,0):8, (1,1):8, (0,1):4, (1,0):4}
    print("Twist, four-cycle counts /64", sorted(laws.items()))

# Plain integer pairs for the Gaussian integers.
def mult(z, w):
    a,b=z
    c,d=w
    return (a*c-b*d, a*d+b*c)
def conj(z):
    return (z[0], -z[1])
def mul(*xs):
    v=(1,0)
    for x in xs: v=mult(v,x)
    return v
def add(xs):
    a=b=0
    for x,y in xs: a+=x; b+=y
    return (a,b)
def scale(z,k):
    return (z[0]*k, z[1]*k)
def dot(a,b):
    return add(mult(x,conj(y)) for x,y in zip(a,b))
def sum2(a): return add(a)

def phases():
    phase=((1,0),(0,1),(-1,0),(0,-1))
    states = list(product(phase, repeat=2))
    t=len(states)
    # U is the unordered observation. The individual coordinates are
    # orthonormal and have conditional expectation H/2 for H=z0+z1.
    for i in range(2):
        for j in range(2):
            assert add(mult(a[i],conj(a[j])) for a in states) == (t*(i==j),0)
        for a in states:
            assert add((a[i],a[1-i])) == sum2(a)
    for a in states:
        assert add(mult(dot(a,b),sum2(b)) for b in states) == scale(sum2(a),t)
        for b in states:
            assert add(mult(dot(a,c),dot(c,b)) for c in states) == scale(dot(a,b),t)
            assert add(dot(x,y) for x in (a,a[::-1]) for y in (b,b[::-1])) == \
                scale(mult(sum2(a),conj(sum2(b))),2)
    assert any(dot(a,b) != conj(dot(a,b)) for a in states for b in states)
    # Product-one law on three roles, pairwise independent. Given two
    # roles, the ordered tuple of phases in the third is forced.
    triples=[(a,b,tuple(conj(mult(a[k],b[k])) for k in range(2)))
             for a in states for b in states]
    good=[]
    for p in tuples(2,3):
        avg=add(mul(*(z[j][p[j]] for j in range(3))) for z in triples)
        if len(set(p))==1: good.append(p)
        assert avg == (len(triples)*(len(set(p))==1),0)
    assert add(mul(*(sum2(v) for v in z)) for z in triples)==(2*t*t,0)
    print("Complex kernel states",t,"joined triples",len(triples),"perfect indices",good)
    # Dropping positivity leaves a negative mode even with all even traces.
    eig=(-1,1)
    assert all(sum(x**(2*n) for x in eig)==2 for n in range(1,4))
    assert any(x*x != x for x in eig)
    print("Negative spectrum passes even traces and fails idempotence")

shapes()
phases()
