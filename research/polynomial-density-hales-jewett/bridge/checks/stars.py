"""Exact finite tests of the signed two-defect construction in notes/stars.md."""
from itertools import product

p=11
support={j%p for j in (0,1,-1,2,-2)}


def expect(condition, message):
    if not condition:
        raise ValueError(message)


def reduce_powers(seq):
    a=[0]*p
    for j in seq:
        a[j%p]+=1
    return tuple(t-a[-1] for t in a[:-1])


def integer(x):
    return (x,)+(0,)*(p-2)


for t in range(p):
    raw=reduce_powers((t-h)*x for h in support for x in range(p))
    expect(raw==integer(p*(t in support)),"ordinary transform")
    raw=reduce_powers((t-5)*x for x in range(p))
    expect(raw==integer(p*(t==5)),"defect transform")
detect={t for t in range(p) if any((t+h)%p==5 for h in range(3))}
ordinary={t for t in range(p) if any((t+h)%p in support for h in range(3))}
expect(detect=={3,4,5} and not ordinary & detect,"disjoint frequencies")
expect({0,1,2}<=support,"marginal identity")
counts=[]
for power in (0,1,5):
    mass=0
    for x,y,e in product(range(2),repeat=3):
        exact=reduce_powers((x+e+power-5)*a+(y+e+power-5)*b
                            for a,b in product(range(p),repeat=2))
        expect(exact in (integer(0),integer(p*p)),"two-label transform")
        mass+=exact[0]//(p*p)
    counts.append(mass)
expect(counts==[0,0,1],"excess fifth mode")
print("ordinary",sorted(ordinary),"defect",sorted(detect))
print("nonzero pair events out of eight at powers 0,1,5",counts)
print("OK HB-N01 signed coefficient controls")

