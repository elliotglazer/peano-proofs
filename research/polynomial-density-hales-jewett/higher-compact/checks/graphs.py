"""HC-X2. F4 graph, circuit, restriction and affine detector controls.

E = F4 over F2, m = 2. For j=(x,y) use the F4 line B_j=(1,x,y).
The actual reading is a uniform F2-linear map F4^3 -> F2^2 written via
the trace. Two words differ by a fixed change of the prescription.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

K = range(4)
def mul(a,b):
    # r^2=r+1 with 2=r.
    z = (a if (b&1) else 0) ^ ((a<<1) if (b&2) else 0)
    return (z^7) if z&4 else z

def tr(x):
    return (x^mul(x,x))

assert all(mul(x, mul(y,z))==mul(mul(x,y), z) for x,y,z in product(K,repeat=3))
assert all(tr(x) in (0,1) for x in K)

W = list(product(K, repeat=2))
q = len(W)
def plus(u,v): return (u[0]^v[0], u[1]^v[1])
def mult(a,v): return (mul(a,v[0]),mul(a,v[1]))

# Represent an F2-linear map by F4 coefficients evaluated under the trace.
for y,z in product(K,repeat=2):
    columns = [(tr(mul(y,a)),tr(mul(z,a))) for a in K]
    assert len(set(columns))==1 if y==z==0 else len(set(columns))>1
assert len({tuple(tr(mul(y,a)) for a in K) for y in K})==4
d = (1,2)
actual,rect = Counter(),Counter()
subset = set(W[:11])
detectors = 0
for p,r in product(W,repeat=2):
    rows = {j: plus(mult(j[0],p),mult(j[1],r)) for j in W}
    # Independent common t over all words. Each nonempty fiber has equal size.
    fibers = {s:{j for j in W if rows[j]==s} for s in W}
    assert len({len(v) for v in fibers.values() if v})==1
    for threshold in (1,2,5,8,16,17):
        total=sum(len(v) for v in fibers.values() if len(v)>=threshold)
        kept=sum(len(v & subset) for v in fibers.values() if len(v)>=threshold)
        assert total*len(subset)==q*kept
        detectors+=1
    for t in W:
        k, l = len(fibers[t]),len(fibers[plus(t,d)])
        actual[k,l] += 1
        for dprime in W:
            # The extra coordinate of the rectangular comparison independently
            # changes the second coset's target. This is a distinct finite law.
            rect[k,len(fibers[plus(t,dprime)])] += 1
assert sum(actual.values())==q**3 and sum(rect.values())==q**4
m1=lambda hist: Counter({k:F(sum(n for (a,b),n in hist.items() if k==a),sum(hist.values())) for k in {a for a,b in hist}})
assert m1(actual)==m1(rect)
mixed=lambda hist: F(sum(a*b*n for (a,b),n in hist.items()),sum(hist.values()))
assert mixed(actual)==1-F(1,q) and mixed(rect)==1
# Ordered direct triples over F4 and additive circuits quadruples from them.
def det(i,j,k):
    x,y=plus(i,j)
    t,u=plus(i,k)
    return mul(x,u)^mul(t,y)
direct3=sum(det(i,j,k)!=0 for i,j,k in product(W,repeat=3))
energy4=sum(plus(plus(i,j),k) in W for i,j,k in product(W,repeat=3))
assert direct3==16*15*12 and energy4==16**3
for i,j,k in product(W,repeat=3):
    if det(i,j,k):
        v=plus(plus(i,j),k)
        assert v not in {i,j,k}
        assert all(det(*c)!=0 for c in combinations([i,j,k,v],3))
f4=sum(prod(range(k-3,k+1))*prob for k,prob in m1(actual).items())
assert f4>=F(direct3,q**3)
# A full uniform source automorphism over F2 of E need not be a scalar.
for a,b in product(K,repeat=2):
    e=lambda x: ((a if x&1 else 0) ^ (b if x&2 else 0))
    scalar=any(all(e(x)==mul(u,x) for x in K) for u in K)
    assert scalar==all(e(mul(2,x))==mul(2,e(x)) for x in K)
# |res_2E S| |res_E[2] S| <= |S|, E cyclic of order 4.
Z4=list(product(range(4),repeat=2))
add4=lambda x,y: ((x[0]+y[0])%4,(x[1]+y[1])%4)
def subgroups(U, add):
    seen={frozenset([U[0]])}
    changed=True
    while changed:
        changed=False
        for K in tuple(seen):
            for v in U:
                L=set(K)
                old=0
                while old < len(L):
                    old=len(L)
                    L|={add(x,v) for x in L}
                if frozenset(L) not in seen:
                    seen.add(frozenset(L))
                    changed=True
    return seen
groups=subgroups(Z4,add4)
assert all(len({add4(x,x) for x in L})**2<=len(L) for L in groups)
print("HC-X2.1 map laws",sum(actual.values()), sum(rect.values()),"one-slot masses",sorted(m1(actual).items()))
print("HC-X2.2 mixed second moments",mixed(actual),mixed(rect),"threshold equalities", detectors)
print("HC-X2.3 direct triples",direct3,"of",energy4,"E(N)_4",f4)
print("HC-X2.4 endomorphisms",16,"Z/4 squared subgroups",len(groups))

