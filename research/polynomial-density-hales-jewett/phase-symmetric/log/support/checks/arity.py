"""Finite support predictor and arithmetic stress tests. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial


def require(t):
    if not t:
        raise ArithmeticError("failed support check")


def ceiling_root(x, d):
    lo, hi = 0, 1
    while hi**d < x:
        hi *= 2
    while hi > lo+1:
        mid = (hi+lo)//2
        if mid**d >= x:
            hi = mid
        else:
            lo = mid
    return hi


def incidences():
    packets = totals = failures = 0
    for d in range(2, 6):
        sites = tuple(range(d+3))
        rows = tuple(combinations(sites, d))
        for e in rows:
            anchor = set(sites) - set(e)
            require(all(set(u) & anchor for u in rows if u != e))
            # Adding an unrelated site makes other all-test d-sets possible.
            freestanding = tuple(combinations(sites+(d+3,), d))
            failures += sum(not set(u) & anchor for u in freestanding if u != e)
            packets += 1
        n = 5
        sites = tuple(range(n))
        edges = tuple(combinations(sites, d))
        wt = [bin(x).count("1") for x in range(1 << len(edges))]
        for b in range(d, n+1):
            inc = [sum(1 << i for i, u in enumerate(edges) if set(u) <= set(group))
                   for group in combinations(sites, b)]
            for graph in range(len(wt)):
                values = [wt[graph & subset] for subset in inc]
                mass = sum(values)
                require(mass == wt[graph] * comb(n-d, b-d))
                var_num = len(values)*sum(x*x for x in values)-mass*mass
                require(var_num <= len(values)*mass*(1+d*comb(b-1, d-1)))
                totals += 1
    print("anchor packets", packets, "error hypergraphs and sample sizes", totals)
    print("control other hidden targets on enlarging the inspection packet", failures)


def constants():
    choices = growth = short = 0
    for d in (2, 3, 4, 5, 8, 12, 24, 40):
        for den in (20, 1000, 1 << 64):
            delta = Q(1, den)
            u = 2**((d+14)**2 + 2*d+5) * factorial(d+1) * den
            require(u >= 2*(d+1))
            # Check the binomial lower estimate for J=2^u symbolically.
            require(delta*comb(u, d+1) >= 8*2**((d+14)**2)*(u+1)**d)
            for k in (4*d, 8*d+1, 256*d):
                a, b = k//2, k-k//2
                require(comb(b, d) <= comb(a+d, d))
                require(b-d+1 >= Q(k, 4))
                exponent = (4*d+4)*k**(d-1)
                j = ceiling_root(exponent, d-1)
                require(k <= j <= (8*d+10)*k)
                require((j-1)**(d-1) < exponent <= j**(d-1))
                # n=2^exponent. The measurement and overlap ratios are
                # bounded by tests on bit lengths without constructing n.
                s = sum(comb(k, i) for i in range(1, d+1))
                q = 2*s*den
                prefactor = 2*d*q*q*k*k
                enough = (prefactor.bit_length()+2*d*k**(d-1)+1 <= exponent and
                          (2*k*k*den*den).bit_length()+d*k**(d-1) <= exponent)
                if not enough:
                    # The theorem separately assumes k sufficiently large.
                    require(d == 2 and den == 1 << 64 and k < 20)
                    if k == 8:
                        require(prefactor > 2**exponent)
                        short += 1
                    else:
                        require(prefactor.bit_length()+k+3+1 <= exponent)
                        print("coarse exponent too large, actual square exponent fits k =", k)
                choices += 1
            for t in (den, den**4):
                N = 8*t*t
                m = 4*(N+1)**2*t*t
                require(m <= 500*t**6)
                require((m+2)**2*(4*m+1)**2 <= (m+1)**10)
                growth += 1
    print("symbolic size and sample regimes", choices, "row growth controls", growth)
    print("control k>=4d alone insufficient at delta=2^-64", short)


incidences()
constants()
