"""HC-X4. Address control on nonsplit time, richness and quartet subgroups.

All arithmetic is finite and exact. No universal conclusion relies on this.
"""
from collections import Counter
from itertools import product
from fractions import Fraction as F

def fiber(B, add, a):
    for w in product(*[(0,1)]*len(a)):
        v=0
        for j,bit in zip(a,w):
            if bit: v=add(v,j)
        yield v,w

def rich(p,m):
    # Character values represented by exponents in C_p. With d=1 the first
    # label, every residue including 1 recurs at least four times off it.
    a=[1]+list(range(p))*m
    # Bit masks giving each residue, as binary vectors.
    samples=[[] for v in range(p)]
    for v,w in fiber(range(p),lambda x,y:(x+y)%p,a):
        samples[v].append(w)
    for v,s in enumerate(samples):
        # Constants on a fiber are exactly the kernel of its difference
        # matrix. Row reduction computes the rank in F_p.
        basis={}
        for u in s:
            row=[(x-y)%p for x,y in zip(u,s[0])]
            while any(row):
                i=next(i for i in range(len(row)) if row[i])
                if i not in basis:
                    basis[i]=[(r*pow(row[i],-1,p))%p for r in row]
                    break
                row=[(r-row[i]*b)%p for r,b in zip(row,basis[i])]
        assert all(sum(x*y for x,y in zip(row,a))%p==0 for row in basis.values())
        assert len(a)-len(basis)==1
    return [len(s) for s in samples]
print("HC-X4.1 rich masks",rich(2,4),rich(3,4))
# Without richness a non-homomorphism can be constant on a fiber.
assert {(u[0]-u[1])%3 for v,u in fiber(range(3),lambda x,y:(x+y)%3,[1,1]) if v==0}=={0}

# S=Z/4, T={0,2}, quotient B=Z/2. Four rows, two masks with overlap.
M=((1,0),(0,1),(1,1),(1,0))
def hw(v,mod):
    return tuple(sum(h*x for h,x in zip(row,v))%mod for row in M)
N=2**len(M)
Q=2
m=2
q=2**m
N0=F(N,Q**m)
times=list(product((0,2),repeat=len(M)))
full=list(product(range(4),repeat=m))
def add4(x,y): return tuple((a+b)%4 for a,b in zip(x,y))
def sub4(x,y): return tuple((a-b)%4 for a,b in zip(x,y))
def rep(t):
    canon=min(add4(t,hw(v,4)) for v in product((0,2),repeat=m))
    # Use a nonlinear section of T^V / H T^m, not the linear pivot one.
    return add4(canon,hw((2,0),4)) if canon[-1] and canon[-2] else canon
catalog=sorted(set(map(rep,times)))
addresses={add4(t,hw(v,4)):(t,v) for t,v in product(catalog,full)}
assert len(addresses)==N*q==len(catalog)*4**m
bad=0
for x,y in product(addresses, repeat=2):
    for z in catalog:
        w=add4(sub4(x,y),z)
        tx,_=addresses[x]
        ty,_=addresses[y]
        tz,_=addresses[z]
        tw,_=addresses[w]
        correction=sub4(add4(sub4(tx,ty),tz),tw)
        assert correction in {hw(v,4) for v in product((0,2),repeat=m)}
        bad+=any(correction)
assert bad>0
# With the ordinary lift through S -> B, a slot increment can carry a
# nonzero T difference. It disappears in a uniform T^V average only.
lift=(1,1)
assert add4(hw(lift,4),hw(lift,4))==hw((2,2),4)!=hw((0,0),4)
# Every slot z carries |S| choices of x for a fixed w_2.
counts=Counter((tx,v[1]) for tx,v in addresses.values())
assert set(counts.values())=={4}
Nclasses=[1,3,8]
hit=F(Q**(2*m)*sum((4*r)**2 for r in Nclasses),len(addresses)**2)
formula=4**2*sum((r/(N0*q))**2 for r in Nclasses)
assert hit==formula
# Sums of first phases over a single address and the inferred phase ratio,
# including a non-real character to distinguish both possible signs.
for u,v,w,x in product(range(4),repeat=4):
    eq=(-((u-w)%4)+((v-x)%4))%4
    assert eq==(-(u-v)+(w-x))%4
assert any((-i)%4!=i for i in range(4))
print("HC-X4.2 addresses",len(addresses),"nonzero corrections",bad,"weighted pair mass",hit)

def table(n,kind):
    B=range(n)
    plus=(lambda x,y:x^y) if kind=="V4" else (lambda x,y:(x+y)%n)
    neg=[next(y for y in B if plus(x,y)==0) for x in B]
    G=list(product(B, repeat=3))
    op=lambda u,v:tuple(plus(x,y) for x,y in zip(u,v))
    subgroups={frozenset([G[0]])}
    pending=list(subgroups)
    while pending:
        U=pending.pop()
        for v in G:
            if v in U: continue
            L=set(U)
            w=v
            while w not in U:
                L.update(op(x,w) for x in U)
                w=op(w,v)
            V=frozenset(L)
            if V not in subgroups:
                subgroups.add(V)
                pending.append(V)
    classes=[0,0,0]
    for R in subgroups:
        exceptional=any(sum(bool(t) for t in v)==1 or (v[0] and v[0]==v[1]==v[2]) for v in R)
        if exceptional:
            classes[0]+=1
            continue
        assert len({(x,y) for x,y,z in R})==len(R)
        B1={x for x,y,z in R}
        B2={y for x,y,z in R if x==0}
        assert len(R)==len(B1)*len(B2)
        if len(R)<n*n:
            assert min(len(B1),len(B2))<n
            classes[1]+=1
            continue
        assert len(R)==n*n
        D={(x,y):z for x,y,z in R}
        A=[D[x,0] for x in B]
        C=[D[0,x] for x in B]
        T=[plus(x,neg[plus(A[x],C[x])]) for x in B]
        assert all(plus(A[x],C[y])==D[x,y] for x,y in product(B, repeat=2))
        for f in (A,C,T):
            assert len(set(f))==n
            assert all(plus(f[x],f[y])==f[plus(x,y)] for x,y in product(B,repeat=2))
        classes[2]+=1
    return classes

for n,k in [(2,"Z2"),(3,"Z3"),(4,"Z4"),(4,"V4")]:
    print("HC-X4.3 single move, small, maximal",k,table(n,k))
# Alternating energy upper bound by Holder for a non-alternating
# automorphism relation with coefficients (1,1,1,2) over Z5.
def count(a,b,c,d,vec):
    return sum(((a*vec[i]+b*vec[j]+c*vec[k]+d*vec[(j+k-i)%len(vec)])%5==0)
               for i,j,k in product(range(len(vec)),repeat=3))
strict=0
for v in product(range(5),repeat=4):
    s=count(1,1,1,2,v)
    t=count(1,-1,-1,1,v)
    assert s<=t
    strict+=s<t
assert strict
print("HC-X4.4 Holder comparison strict",strict,"of",5**4)

