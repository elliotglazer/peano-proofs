"""Exact diagnostics for pa:variance on finite subset levels."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

def demand(ok):
    if not ok:
        raise ArithmeticError("failed averaging diagnostic")

def levels(n):
    return [[sum(1 << j for j in A) for A in combinations(range(n), k)]
            for k in range(n + 1)]

def kernel(X, Y, Z):
    # Go X -> a uniformly chosen incident Y -> an incident Z.
    # We only call this on consecutive layers, with X=Z.
    walk = {x: [y for y in Y if x & y in (x, y)] for x in X}
    nexts = {y: [z for z in Z if y & z in (y, z)] for y in Y}
    out = {(x,z): Q(0) for x in X for z in Z}
    for x in X:
        for y in walk[x]:
            for z in nexts[y]:
                out[x,z] += Q(1,len(walk[x])*len(nexts[y]))
    return out

def test_walks():
    entries = negative = controls = 0
    for n in range(2,9):
        X = levels(n)
        for s in range(1,n):
            U = kernel(X[s], X[s+1], X[s])
            D = kernel(X[s], X[s-1], X[s])
            b = Q(s*(n-s+1),(s+1)*(n-s))
            bad = Q(s,s+1)
            if 1-b < 0:
                negative += 1
            for (x,y), value in U.items():
                entries += 1
                I = int(x==y)
                demand(value == (1-b)*I + b*D[x,y])
            # Replacing b with its lower bound loses the identity.
            demand(any(value != (1-bad)*int(x==y)+bad*D[x,y]
                       for (x,y), value in U.items()))
            controls += 1
    print("operator entries", entries, "levels with negative I coefficient",negative)
    print("incorrect recurrence rejected on",controls,"levels")

def test_variance():
    count = nonzero = 0
    for n in range(1,6):
        X = levels(n)
        for a in range(1,n+1):
            for u in range(a,n+1):
                q = comb(u,a)
                lists = [[p for p, A in enumerate(X[a]) if A & U == A]
                         for U in X[u]]
                demand(all(len(s)==q for s in lists))
                for f in product((-1,1),repeat=len(X[a])):
                    t = Q(sum(f),len(f))
                    variance = 1-t*t
                    sums = [sum(f[p] for p in s) for s in lists]
                    outer = Q(sum(x*x for x in sums),len(sums)*q*q)-t*t
                    demand(0 <= outer <= Q(a,u)*variance)
                    if a==u:
                        demand(outer==variance)
                    nonzero += int(outer>0)
                    count += 1
    print("all sign tests",count,"positive variances",nonzero)
    # Smaller observations in the same union are not independent.
    # With n=3 choose U of size two and inspect a random singleton.
    # f marks the first site. Caution against product of expectations.
    X=levels(3)
    a = [Q(int(1 & U != 0),2) for U in X[2]]
    demand(Q(sum(t*t for t in a),len(a)) != Q(sum(a),len(a))**2)
    print("unconditional independence inside one union rejected")

if __name__=="__main__":
    test_walks()
    test_variance()
