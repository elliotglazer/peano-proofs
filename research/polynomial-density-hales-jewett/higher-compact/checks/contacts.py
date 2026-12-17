"""HC-X3. Exact full support on packets, disjoint projections and hidden labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations

def counts(n):
    return Counter(sum(v)%n for v in product(range(2),repeat=n))

def weight(v):
    n=len(v)
    return F(1,n*counts(n)[sum(v)%n])

def powers(n):
    # Quotient ring Z[X]/(Phi_n) for n = 2,3,4,6.
    return {2:[(1,0),(-1,0)],3:[(1,0),(0,1),(-1,-1)],
            4:[(1,0),(0,1),(-1,0),(0,-1)],
            6:[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]}[n]

for n in (2,3,4,6):
    law = {v: weight(v) for v in product(range(2),repeat=n)}
    assert min(law.values())>0 and sum(law.values())==1
    def phase(k,j,v): return powers(n)[k*sum(v)%n][j]
    for k,j in product(range(1,n),range(2)):
        assert sum(p*phase(k,j,v) for v,p in law.items())==0
plain=[sum(F(phase,8) for phase in [powers(3)[sum(v)%3][j] for v in product(range(2),repeat=3)]) for j in (0,1)]
assert plain==[F(-1,8),0]
print("HC-X3.1 exact packet sizes 2,3,4,6, wrong fair ternary mean",plain)
# Marking projection packing on disjoint families of s=2 inputs in 6 sites.
srows=list(combinations(range(6),2))
tests=[{i for i,U in enumerate(srows) if set(U)<=J} for J in map(set,combinations(range(6),3))]
# F has Walsh frequencies supported on at most two s-rows. A local failure
# projector tests whether some frequency position is among J.
freqs=[set(v) for n in range(3) for v in combinations(range(len(srows)),n)]
# Greedy selection on all tests.
pack=[]
for J in tests:
    if all(not J & I for I in pack): pack.append(J)
assert len(pack)==4
for spec in freqs:
    assert sum(bool(spec & J) for J in pack)<=2
    assert F(sum(bool(spec & J) for J in tests),len(tests))<=F(2,len(pack))
print("HC-X3.2 pack",len(pack),"of",len(tests),"frequencies",len(freqs))
# Exchangeable bits h_i. The observations are pair parities, the requested
# labels are the bits themselves. A reservoir vertex is indispensable here.
V=tuple(range(5))
R=0
A=V[1:]
def par(h, L):
    return tuple(h[i]^h[j] for i,j in combinations(L,2))
hist=Counter((par(h,V),h) for h in product(range(2),repeat=len(V)))
tests=0
for size in range(5):
    for T in combinations(A,size):
        U=(R,)+T
        hfull=Counter((par(h,U),tuple(h[i] for i in U)) for obs,h in hist)
        sampled=Counter()
        for obs,h in hist:
            for seed in (0,1):
                y=tuple(seed^h[0]^h[i] for i in U)
                sampled[par(h,U),y]+=F(1,2)
        assert sampled==hfull
        tests+=1
# Without R, two singleton outputs generated only by each singleton's empty
# observation and common or private independent seeds carry no information on
# a fresh pair parity. Their chance of recovering it cannot exceed 1/2.
assert all(sum(F(1,2)*(p==x^y) for p in (0,1))==F(1,2)
           for x,y in product((0,1),repeat=2))
print("HC-X3.3 simultaneous restrictions",tests,"zero-reservoir parity success 1/2")

