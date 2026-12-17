"""Finite regression for HP-K2. Distinct and repeated residues, then cyclic masks."""
from collections import Counter
from itertools import permutations, product
from math import factorial

def lift_count(p, x):
    r = len(x)
    modulus = p**r
    def sums(v, q):
        return tuple(sum(pow(a, j, q) for a in v) % q
                     for j in range(1, r+1))
    residues = [v for v in product(range(p), repeat=r)
                if sums(v, p) == sums(x, p)]
    assert set(residues) == set(permutations(x))
    count = Counter()
    for v in residues:
        for digits in product(range(p**(r-1)), repeat=r):
            y = tuple(a + p*b for a,b in zip(v, digits))
            t = sums(y, modulus)
            if all((a-b) % (p**j) == 0
                   for j,(a,b) in enumerate(zip(t, sums(x, modulus)), 1)):
                count[t] += 1
    return len(count), max(count.values())

for p,x in ((3,(0,1)), (5,(2,4)), (5,(0,2,4))):
    r = len(x)
    assert lift_count(p,x) == (p**(r*(r-1)//2), factorial(r))
assert lift_count(3,(0,0))[1] > 2
print("Lifts pass. A repeated residue defeats uniqueness.")

cases = 0
for N in (5,7,9):
    for m in range(1-N,N):
        for A in product((0,1), repeat=N):
            T = A[m%N:] + A[:m%N]
            wrap = [not 0 <= i+m < N for i in range(N)]
            child = [a and (t or w) for a,t,w in zip(A,T,wrap)]
            drop = sum(A)-sum(child)
            loss = sum(a != t for a,t in zip(A,T))
            assert loss <= 2*(drop+abs(m))
            assert sum(wrap) == abs(m)
            cases += 1
assert cases == 10656
print(cases, "cyclic indicator comparisons pass")
