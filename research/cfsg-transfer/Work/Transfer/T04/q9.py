"""Independent replay for GH74/GLS/Stage4/Q9, pin in T04.md.
The calculations use F9 and pairs a+b*r, r^2=r+1. No input files.
"""
from collections import Counter
from itertools import product
from math import gcd, lcm

# x denotes x%3 + i*(x//3), with i^2=-1.
F = range(9)
add = [[(a+b) % 3 + 3*((a//3+b//3) % 3) for b in F] for a in F]
mul = [[(a*b-(a//3)*(b//3)) % 3 +
        3*((a*(b//3)+b*(a//3)) % 3) for b in F] for a in F]
sq = {mul[a][a] for a in F}
I, Z, nu = (1,0,0,1), (2,0,0,2), 4
assert nu not in sq
A0 = (0,nu,1,0)
Ainv = (0,1,next(x for x in F if mul[x][nu] == 1),0)


def mm(M,N):
    a,b,c,d = M
    e,f,g,h = N
    return (add[mul[a][e]][mul[b][g]], add[mul[a][f]][mul[b][h]],
            add[mul[c][e]][mul[d][g]], add[mul[c][f]][mul[d][h]])


def sigma(M):
    return mm(mm(A0,M),Ainv)


def classify(M):
    a,b,c,d = M
    t = add[a][d]
    if mul[t][t] == 1:
        if not (b or c):
            return 0
        return 1 if (b or c) in sq else 2
    if t == 0:
        return 3
    if mul[t][t] == 2:
        return 4
    return 5 if mul[t][t] == 3 else 6


lines = [(1,t) for t in F] + [(0,1)]


def fixed(M):
    a,b,c,d = M
    return sum(mul[x][add[mul[c][x]][mul[d][y]]] ==
               mul[y][add[mul[a][x]][mul[b][y]]] for x,y in lines)


def row(M,e):
    N, b = I, 0
    for n in range(1,1441):
        N, b = mm(N, sigma(M) if b else M), b ^ e
        if (N,b) == (I,0):
            break
        if (N,b) == (Z,0):
            n *= 2
            break
    else:
        raise ValueError("element order")
    j = classify(M) if e == 0 else 0
    return e,n,N == Z,j,fixed(M if e == 0 else mm(M,A0))-1


G = {(a,b,c,d) for a,b,c,d in product(F,repeat=4)
     if mul[a][d] == add[1][mul[b][c]]}
assert len(G) == 720 and {sigma(M) for M in G} == G
types = Counter(row(M,e) for M in G for e in (0,1))
assert len(types) == 15
print("rows", sorted(types.items()))
rho = [(8,0),(-1,0),(-1,0),(0,0),(0,0),(0,1),(1,-1)]
mu = [10,1,1,2,-2,0,0]

tot = Counter()
for ((e,n,z,j,a),w),((f,m,y,k,b),v) in product(types.items(),repeat=2):
    if e != f:
        continue
    h = w*v
    tot["order"] += h
    pair_order = lcm(n,m)
    if z and y and (pair_order//n)%2 and (pair_order//m)%2:
        pair_order //= 2
    central = (n == 1 and m == 2 and y) or (m == 1 and n == 2 and z)
    S = ((z and (n//2)%gcd(n,m) == 0) or
         (y and (m//2)%gcd(n,m) == 0) or pair_order%3 == 0 or
         (pair_order == 5 and e == 0 and 0 in (j,k)))
    alpha = a*b
    x,r = ((c*mu[k] for c in rho[j]) if e == 0 else (0,0))
    if not S or central:
        assert (1-alpha+x,r) == (0,0)
    if pair_order == 1 or central:
        assert (alpha,x,r) == (81,80,0)
    if pair_order == 2 and not central:
        tot["J"] += h
        assert (alpha,x,r) == (1,0,0)
    for p in (2,3,5):
        if S and pair_order in (p**i for i in range(1,12)):
            tot[p] += h
    tot["aa"] += h*alpha**2
    tot["bb"] += h*(x*x+r*r)
    tot["bb_r"] += h*r*(r+2*x)
assert not tot["bb_r"]
for name in tot:
    assert tot[name]%2 == 0
    tot[name] //= 2
print("quotient", dict(tot))
assert tot == Counter({"order":518400,"aa":518400,"bb":518400,
                       "J":6642,2:42661,3:6560,5:288})
kappa = 43571520
assert 80*tot["J"]**2 == 81*kappa
assert kappa == 25920*41**2
c = tot["order"]
assert all((45523*tot[p]+1)%v == 0 for p,v in ((2,256),(3,81),(5,25)))
assert [45523+c*i for i in range(81,88) if (45523+c*i)%7 == 0] == [7*1039*5851]
assert [45523+c*i for i in range(7*41**2) if (45523+c*i)%(7*41**2) == 0] == [4651130323]
assert 81*c*29520**2 < kappa*(29520-509)**2
assert 88*c*29520**2 > kappa*(29520+510)**2
assert (720+510)**2 < 3*720**2
print("congruences verified")
