"""Integer diagnostics for HA-B.  No proof depends on these calculations."""
from itertools import product,combinations
from math import comb, factorial, prod
from random import Random
from collections import Counter
rng=Random(150316)
def summ(xs):
    k=Counter(x%3 for x in xs)
    return (k[0]-k[2],k[1]-k[2]) # using 1+w+w^2=0
def times(x,y):
    a,b=x;c,d=y
    return a*c-b*d, a*d+b*c-b*d
def bar(x):
    a,b=x;return a-b,-b
w=(0,1)
h=summ([n*n for n in range(3)])
left=summ([n*n+2*n for n in range(3)])
assert left==times(h,bar(w))!=times(h,w)
assert bar(h)==(-h[0],-h[1]) # invariant correction = -1
adjust=times((-1,0),bar(left))
assert adjust==times(h,w)
print('third roots, numerator pairs for h, left, target, corrected', h,left,times(h,w),adjust)

# Conditional lower bound for full multiaffine products with lower terms
for p,b in [(2,2),(2,3),(3,2),(3,3)]:
    pts=list(product(range(p),repeat=b))
    polys=product(range(p),repeat=2**b-1)
    masks=[[prod(x[j] for j in range(b) if mask>>j&1) for mask in range(2**b)] for x in pts]
    n=0;minimum=len(pts)
    for co in polys:
        values=[(sum(u*v for u,v in zip(line,co))+line[-1])%p for line in masks]
        minimum=min(minimum,len(values)-values.count(0))
        n+=1
    print('multiaffine p, b, lower coefficient choices, minimum',p,b,n,minimum)
    assert minimum==(p-1)**b

# Compare overlap grouping with disjoint decorated partitions.
def faces(X,r): return tuple(combinations(sorted(X),r))
def subsets(X): return [f for k in range(len(X)+1) for f in faces(X,k)]
vertices=range(6)
patterns=[((1,2),(2,1)),((2,2),),((1,2),(1,1)),((2,2),(1,2)),((2,1),(2,1),(1,1))]
tot=0
for pattern in patterns:
    j=sum(r*b for r,b in pattern)
    labels=[{face:rng.randrange(19) for face in faces(vertices,r)} for r,b in pattern]
    for P in (2,3,4,6,8,9):
        for X in subsets(vertices):
            direct=0; allowed=0; correction=Counter()
            pool=[combinations(faces(X,r),b) for r,b in pattern]
            for choice in product(*pool):
                touched=frozenset(v for group in choice for face in group for v in face)
                u=prod(labels[i][face] for i,group in enumerate(choice) for face in group)
                allowed+=u
                if len(touched)==j: direct+=u
                else:
                    assert 0<len(touched)<j
                    correction[touched]+=u
            pieces=[]
            for i,(r,b) in enumerate(pattern):
                categories=Counter(labels[i][f] for f in faces(X,r))
                # product (1+u*t)^n up to degree b, top coefficient
                co=[1]+[0]*b
                for u,runs in categories.items():
                    old=co[:]; n=runs%(P*factorial(j))
                    co=[sum(old[s-h]*comb(n,h)*u**h for h in range(s+1))%P for s in range(b+1)]
                pieces.append(co[b])
            assert (allowed-prod(pieces))%P==0
            assert (direct+sum(correction.values())-prod(pieces))%P==0
            tot+=1
print('overlap comparisons',tot)

# A lift from Z/2 to Z/4 with no additive section.
for n in range(128):
    pairs=comb(n,2)
    for m in range(50):
        q=(pairs+2*m)%4
        assert q==(2*(m%2)+comb(n%8,2))%4
print('non-split count checks',128*50)
