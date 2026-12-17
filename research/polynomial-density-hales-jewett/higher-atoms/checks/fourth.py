"""Exact finite Fourier checks in products of two-element groups."""
from fractions import Fraction as Q
from itertools import product


def require(cond, message):
    if not cond:
        raise RuntimeError(message)


def sign(s, t):
    return (-1)**(bin(s & t).count("1"))


def mean(xs):
    ls = list(xs)
    return Q(sum(ls), len(ls))


def test(h):
    N = len(h)
    allv = range(N)
    T = [range(1 << j) for j in range(N.bit_length())]

    def coeff(V, f):
        return [[mean(sign(s, xi)*f[x ^ s] for s in V) for xi in V] for x in allv]

    def d(V, W):
        return mean(mean(h[x ^ s]*h[x ^ s ^ t] for s in W)**2
                    for t, x in product(V, allv))

    F = coeff(allv, h)
    ms = [x*x for x in F[0]]
    order = sorted(allv, key=lambda i: (-ms[i], i))
    for V in T:
        H = [[a*a for a in row] for row in coeff(V, h)]
        m = list(map(mean, zip(*H)))
        for xi in V:
            require(m[xi] == sum(ms[j] for j in allv if j % len(V) == xi),
                    "cylinder consistency")
        D = d(V,V)
        require(D == mean(sum(e*e for e in r) for r in H), "fourth sum")
        require(d(V, allv) == sum(e*e for e in m), "conditional fourth")
        require(D-d(V,allv) == mean(sum((a-b)**2 for a,b in zip(r,m)) for r in H),
                "variance identity")
        for W in T:
            require(d(V,W) == d(W,V), "symmetry")
            if len(V) >= len(W):
                require(d(V,W) >= D, "monotonicity")
    for k in range(N+1):
        rem = [h[x]-sum(F[x][i] for i in order[:k]) for x in allv]
        M = max(a*a for a in coeff(allv, rem)[0])
        require(M*M*(k+1) <= mean(a**4 for a in h), "tail")
    # For the nonconstant test, averaging only the pointwise square of h
    # must fail the atom formula on at least one proper subgroup.
    return any(d(V, allv) != d(V,V) for V in T[:-1])


if __name__ == "__main__":
    tests = [tuple([2]*8), (3,-1,7,3,-2,-2,0,4),
             (4,0,0,0,0,0,0,0), tuple(range(-4,4))]
    detects = sum(test(t) for t in tests)
    require(detects == 3, "missing conditioning control")
    print("orbits",len(tests),"subgroups 4, rectangle comparisons",16*len(tests))
    print("tail tests",9*len(tests),"omitted conditioning detections",detects)
