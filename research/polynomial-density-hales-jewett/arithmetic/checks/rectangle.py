"""Exact atom diagnostic. Four binary labels at each of two sites."""
from fractions import Fraction
from functools import lru_cache
from itertools import product


def require(ok, name):
    if not ok:
        raise ValueError(name)


def sign(a):
    return 1-2*(a % 2)


def form(a, b):
    t = ((a & 5) << 1) ^ ((a & 10) >> 1)
    return bin(t & b).count("1") % 2


def quad(a):
    return ((a & 1)+int((a & 3) == 3)+int((a & 12) == 12)) % 2


def pair(a, b):
    return a + (b << 4)


def labels(v):
    return v & 15, v >> 4


H = frozenset(range(16))
A = frozenset(range(256))
G = list(product(range(2), repeat=3))


@lru_cache(None)
def orth(S):
    return frozenset(a for a in H if all(form(a,b) == 0 for b in S))


def plus(S,T):
    return frozenset(x ^ y for x in S for y in T)


@lru_cache(None)
def square(S):
    return frozenset(pair(x,y) for x in S for y in S)


def reps(F, S):
    require(S <= F, "invalid quotient")
    return sorted({min(x ^ v for v in S) for x in F})


@lru_cache(None)
def quotient(F, S):
    return {x:min(x ^ v for v in S) for x in F}


def quadratic(X, a):
    l, m, r = X
    u,v = labels(a)
    return (l*quad(u)+m*form(u,v)+r*quad(v)) % 2


def multiply(X, a):
    l, m, r = X
    u,v = labels(a)
    return pair((u*l) ^ (v*m), (u*m) ^ (v*r))


def characters(a):
    x, y = labels(a)
    return [sign(form(x,b & 15)+form(y,b >> 4)) for b in range(256)]


require(all(quad(x ^ y) == (quad(x)+quad(y)+form(x,y)) % 2 for x in H for y in H),
        "refinement")
require(orth(H) == frozenset({0}), "nondegenerate")
chi = [characters(a) for a in range(256)]
D = frozenset((0,1))
W = orth(D)
groups = {frozenset((0,))}
for v in W:
    groups |= {plus(S, frozenset((0,v))) for S in groups}
require(len(groups) == 16, "subgroup enumeration")
c = [((k*37 + k*k*3 + k//3 + (k >> 4)**3) % 11)-5 for k in range(256)]


@lru_cache(None)
def fibres(C):
    K = square(orth(C))
    return {r:sorted(r ^ v for v in K) for r in reps(A,K)}


def ordinary_energy():
    return sum(sum(c[a]**2 for a in row)**2 for row in fibres(D).values())


def projected_power(X, row):
    coeff = [c[a]*sign(quadratic(X,a)) for a in row]
    return [sum(z*chi[h][a] for z,a in zip(coeff,row))**2 for h in range(256)]


def fourth():
    total = 0
    for X in G:
        for row in fibres(D).values():
            total += sum(v*v for v in projected_power(X,row))
    return Fraction(total,len(A)*len(G))


@lru_cache(None)
def fsquares(C, r):
    basis = square(C)
    cosets = [a for a in fibres(C)[r] if quotient(A,basis)[a] == a]
    # The character input can be any label representing the desired restriction.
    return [sum(sum(c[a ^ v]*chi[h][v] for v in basis)**2 for a in cosets) for h in range(256)]


def atoms(C):
    total = wrong = 0
    beta = min(v for v in H if all(form(v,a) == quad(a) for a in C))
    K = square(orth(C))
    hk = quotient(A,K)
    for X in G:
        beta_shift = pair(X[0]*beta, X[2]*beta)
        for r,row in fibres(C).items():
            exact = projected_power(X,row)
            means = {h:Fraction(sum(exact[h ^ v] for v in K),len(K)) for h in reps(A,K)}
            sq = fsquares(C,r)
            for h in A:
                a = means[hk[h]]
                z = h ^ multiply(X,r)
                require(a == sq[z ^ beta_shift], "conditional shift")
                wrong += a != sq[z]
                total += a*a
    return total/(len(A)*len(G)), wrong


@lru_cache(None)
def fourier(x, s):
    return sum(sum(c[a ^ x]*c[a]*chi[s][a] for a in row)**2
               for row in fibres(D).values())


def generated():
    total = uniform = 0
    loss = 0
    for x in square(W):
        p,q = labels(x)
        S = square(frozenset((0,p,q,p ^ q)))
        image = [multiply(X,x) for X in G]
        require(set(image) <= S and len(S) <= 2*len(set(image)), "image index")
        exact = Fraction(sum(fourier(x,s) for s in image),len(image))
        model = Fraction(sum(fourier(x,s) for s in S),len(S))
        require(exact <= 2*model, "image upper bound")
        loss += int(exact > model)
        total += exact
        uniform += model
    require(loss > 0, "negative image control")
    return total, uniform, loss


def rectangles(S,T):
    lhs = sum(c[a ^ x]*c[a]*c[a ^ x ^ y]*c[a ^ y]
              for a in A for x in square(S) for y in square(T))
    avg = Fraction(sum(fourier(x,s) for x in square(S) for s in square(S)),
                   len(square(S)))
    require(avg == lhs, "uniform rectangle")
    C = S & T
    U = plus(S,T)
    require(U <= orth(C), "annihilator")
    C2 = square(C)
    si,tj = reps(square(S),C2), reps(square(T),C2)
    thetas = reps(A,square(orth(C)))
    exact = upper = 0
    for l in reps(A,square(U)):
        for theta in thetas:
            M = [[sum(c[l ^ a ^ b ^ z]*chi[theta][z] for z in C2) for b in tj]
                 for a in si]
            exact += sum(sum(x*y for x,y in zip(v,w))**2 for v in M for w in M)
            upper += sum(x*x for v in M for x in v)**2
    require(exact == lhs*len(thetas) and exact <= upper, "Schatten estimate")
    return avg,Fraction(upper,len(thetas)),C


if __name__ == "__main__":
    direct = fourth()
    spectral, first, bad = generated()
    require(direct == spectral, "first Parseval")
    print("H=F2^4 n=2 unnormalized", "fourth", direct, "uniform", first,
          "bad image substitutions", bad)
    costs = {frozenset({0}): ordinary_energy()}
    total = total_wrong = 0
    for S in sorted(groups,key=lambda s: (len(s),sorted(s))):
        avg,hs,C = rectangles(S,W & orth(S))
        if C not in costs:
            costs[C],neg = atoms(C)
            total_wrong += neg
        require(hs <= costs[C], "coset grouping")
        total += avg
    require(first <= total and direct <= 2*len(groups)*max(costs.values()),
            "aggregate bound")
    require(total_wrong > 0, "negative beta control")
    print("rectangles",len(groups),"C choices",len(costs),"expanded",total,
          "max coset",max(costs.values()),"missing beta errors",total_wrong)

