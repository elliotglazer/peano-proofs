#!/usr/bin/env python3
"""Finite examples for squared-error selection and an auxiliary sensor.
Internal complex arithmetic uses Gaussian integers. Every coordinate
before printing is integral, with modulus below 2^21. Integer sums use
Python ints. Support denominators are cleared or represented by Fraction.
"""

from fractions import Fraction
from itertools import combinations, product


def require(x):
    if not x:
        raise AssertionError("finite projection test failed")


def z2(z):
    require(max(abs(z.real), abs(z.imag)) < 2**21)
    a, b = int(z.real), int(z.imag)
    require((z.real, z.imag) == (a, b))
    return a*a+b*b


def unit(a):
    return (1, 1j, -1, -1j)[a % 4]


def rays(n):
    # Over binary dimension 1 or 2, supports are points, pairs or all four.
    for i in range(n):
        yield tuple(int(x == i) for x in range(n))
    for i, j in combinations(range(n), 2):
        for r in range(4):
            yield tuple(int(x == i) + unit(r)*int(x == j) for x in range(n))
    if n == 4:
        for r, s, t in product(range(4), range(4), range(2)):
            yield 1, unit(r), unit(s), unit(r+s+2*t)


def norm(f, denom=1):
    return Fraction(sum(z2(v) for v in f.values()), denom**2 * len(f))


def proj(f, r):
    n = len(r)
    s = sum(v != 0 for v in r)
    a = [sum(r[x].conjugate()*f[x, y] for x in range(n)) for y in range(n)]
    z = {(x, y): r[x]*a[y] for x, y in f}
    cross = sum(f[k].conjugate() * z[k] for k in f)
    require(cross.imag == 0 and int(cross.real) == cross.real)
    require(Fraction(int(cross.real), s * len(f)) == norm(z, s))
    require(sum(z2(v)**2 for v in z.values()) <=
            s**4 * sum(z2(v)**2 for v in f.values()))
    return z, s


def best(f):
    return max(norm(*proj(f, r)) for r in rays(2 if len(f) == 4 else 4))


def wave(bits, fun):
    idx = tuple(product(range(4), repeat=2))
    def pairing(a, x):
        return int(bool(a & x & 1)) + int(bool(a & x & 2))
    return {(x, y): sum(fun(a, b) * (-1)**(pairing(a, x)+pairing(b, y)+
                           bits*(int(a == 3) + int(b == 3)))
                        for a, b in idx)
            for x, y in idx}


def freeze(f, j, p, q):
    return {(x, y): f[(p << j) + (x << (1-j)), (q << j) + (y << (1-j))]
            for x, y in product(range(2), repeat=2)}


def section_test():
    examples = (
        lambda a, b: unit(a)*(a+2*b-3),
        lambda a, b: int((a, b) in ((0, 0), (1, 2))),
        lambda a, b: (a ^ b) + unit(1)*(a*b-4))
    tests = vanished = strict = lost = 0
    for fun in examples:
        full = []
        for bit in (0, 1):
            f = wave(bit, fun)
            full.append(best(f))
            for j in range(2):
                opt = {(p,q): best(freeze(f,j,p,q)) for p,q in product(range(2), repeat=2)}
                require(sum(opt.values()) >= 4 * full[-1])
                for r in rays(4):
                    v, s = proj(f, r)
                    gains = []
                    for (p,q), maximum in opt.items():
                        tests += 1
                        g, z = freeze(f,j,p,q), freeze(v,j,p,q)
                        # Error reduction of z/s on the slice.
                        gain = norm(g) - norm({a:s*g[a]-z[a] for a in g}, s)
                        require(gain <= maximum)
                        gains.append(gain)
                        if not any(z.values()):
                            require(gain == 0)
                            vanished += 1
                            continue
                        t = tuple(r[(p << j) + (x << (1-j))] for x in range(2))
                        pivot = next(a for a in t if a)
                        require(tuple(a*pivot.conjugate() for a in t) in list(rays(2)))
                        u, d = proj(g,t)
                        error = norm({a:s*u[a]-d*z[a] for a in g}, s*d)
                        require(maximum-gain == maximum-norm(u,d)+error)
                        strict += int(error > 0)
                        lost += int(norm(v,s) == full[-1] and norm(u,d) < maximum)
                    require(sum(gains) == 4 * norm(v,s))
        require(full[0] == full[1])
    require(vanished > 0 and strict > 0 and lost > 0)
    print("gain_tests=%d vanished=%d positive_errors=%d" %
          (tests, vanished, strict))
    print("full_optima_losing_optimality_on_nonzero_slices=%d" % lost)


def selection_control():
    # F=1+(-1)^(x_0+y_1), with independent D and E binary letters.
    f = wave(0,lambda a,b: int((a,b) in ((0,0),(1,2))))
    optimal = [(r,proj(f,r)) for r in rays(4)
               if norm(*proj(f,r)) == 1]
    require(best(f) == 1 and len(optimal) == 6)
    frozen = [freeze(v,0,0,0) for _, (v,s) in optimal]
    require(sum(not any(w.values()) for w in frozen) == 1)
    # Five nonzero restrictions, all with the same D direction.
    require(all(w[0,x] == w[1,x] for x in range(2) for w in frozen))
    # If a word sees the actual reservoir letter, it may choose an
    # optimal projector whose value there vanishes.
    require(all(any(v[k] == 0 for _,(v,s) in optimal) for k in f))
    print("tied_maxima=6 distinct_nonzero_slice_directions=1")
    print("letter_dependent_selection=0 honest_mean_gain=1")


def ghost_control():
    # H=(Z/2)^2, C the second coordinate. A tested two-site chart.
    labels = tuple(product(range(4), repeat=2))
    def wal(a,x):
        return (-1)**(int(bool(a & x & 1))+int(bool(a & x & 2)))
    def hyper(alpha,beta):
        return (-1)**((alpha & 1)*(beta >> 1)+(beta & 1)*(alpha >> 1))
    def nonlinear(a,b):
        return (a ^ b) + unit(1)*(a*b-4)
    # Input letters (x,y), first label (a,b), pairing a*y+b*x.
    def graph(c, x, y):
        return sum(nonlinear(a,b)*wal(a,y)*wal(b,x)*hyper(a,b)**c
                   for a,b in labels)
    # Actual correlation in the second coordinate at shifts t.
    def read(c,x,t,y):
        return sum(graph(c,x,y^v).conjugate()*graph(c,x,y^v^t)
                   for v in range(4))
    baseline = {(x,t): read(0,x,t,0) for x,t in labels}
    numer = {(a,b): sum(baseline[x,t]*wal(a,t)*wal(b,x)
                        for x,t in labels) for a,b in labels}
    mismatch = 0
    for c,x,t in product(range(2),range(4),range(4)):
        values = [read(c,x,t,y) for y in range(4)]
        require(all(z2(v-values[0]) == 0 for v in values))
        # Clear Walsh normalization 16.
        require(16*values[0] == sum(numer[a,b]*wal(a,t)*wal(b,x)*hyper(a,b)**c
                                    for a,b in labels))
        if c:
            mismatch += int(values[0] != baseline[x,t])
    require(mismatch > 0)
    print("hyperbolic_correlations=128 zero_edge_in_place_of_one_failures=%d" % mismatch)


if __name__ == "__main__":
    section_test()
    selection_control()
    ghost_control()
