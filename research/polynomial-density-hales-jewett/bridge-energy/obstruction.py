"""Exact checks of HE-01--07. Standard library only."""
from itertools import product
from fractions import Fraction
from collections import Counter

R = range(3)
beta = (1, -1, 0)
signs = (1, -1)
V = [r for r in product(R, repeat=3) if sum(r) % 3 == 0]
A = {(0, 0, 0), (1, 0, 2), (1, 2, 0)}
counts = [Counter(r[h] for r in A) for h in R]
ONE = (1, 0)


def plus(x, y):
    return (x[0]+y[0], x[1]+y[1])


def times(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c-b*d)


def om(x):
    return ((1, 0), (0, 1), (-1, -1))[x % 3]


def scale(t, x):
    return (t*x[0], t*x[1])


def norm2(x):
    a, b = x
    return a*a-a*b+b*b


def poly(h, c, w):
    return c*w*(w-beta[h])


def delta(h, c, x, z, t):
    return (poly(h, c, z+(x+beta[h])*t)-poly(h, c, z)) % 3


def coeff(h, c, z, y):
    # 3 times C_{j,h}(y) at w=z
    ret = (0, 0)
    for u in R:
        ret = plus(ret, om(poly(h, c, z+u)-poly(h, c, z)-y*u))
    return ret


def lifted_num(r):
    # 3 times the formal value in HE-04
    return sum(counts[h][r[h]] for h in R)-2


def check():
    assert len(V) == 9
    for r in V:
        assert lifted_num(r) == 3*int(r in A)
    print("Indicator identity on all 9 points of V")
    nr = neg = 0
    for c, x, z in product(signs, R, R):
        for t in R:
            ds = [delta(h, c, x, z, t) for h in R]
            assert sum(ds) % 3 == (2*c*t*(t-1)) % 3
            for h in R:
                total = (0, 0)
                for y in R:
                    C = coeff(h, c, z, y)
                    assert norm2(C) == 3
                    total = plus(total, times(C, om(t*(x+beta[h])*y)))
                assert total == scale(3, om(ds[h]))
            if t == 2:
                for r in V:
                    rp = tuple((r[h]+ds[h]) % 3 for h in R)
                    nr += 1
                    if rp == (2, 1, 1):
                        neg += 1
                        assert lifted_num(rp) == -2
    assert Fraction(neg, nr) == Fraction(1, 18)
    print("All 54 one-site base cases have the indicated drift and Fourier values")
    print("Double-loop edit, mass at (2,1,1):", Fraction(neg, nr), "value: -2/3")
    # Joint frequency measure at b=0, denominator 3^3 * 6
    qweight = [(0, 0)]*3
    for y in product(R, repeat=3):
        s = (0, 0)
        for c, z in product(signs, R):
            v = ONE
            for h in R:
                v = times(v, coeff(h, c, z, y[h]))
            s = plus(s, v)
        if sum(y) % 3:
            assert s == (0, 0)
        k = (y[0]-y[1]) % 3
        qweight[k] = plus(qweight[k], s)
    assert qweight == [(81, 0), (0, -81), (81, 81)]
    print("Signed q weights at b=0: (1, -omega, -omega^2)/2")
    for t, target in enumerate([162, 162, -81]):
        v = (0, 0)
        for j in R:
            v = plus(v, times(qweight[j], om(t*j)))
        assert v == (target, 0)
    v = [1, 0, 0]
    for p in range(1, 1025):
        v = [v[(i+1) % 3]+v[(i-1) % 3] for i in R]
        assert sum(v) == 2**p
        assert 3*v[1] == 2**p-(-1)**p
    print("Grouped defect law checked recursively through group size 1024")


if __name__ == "__main__":
    check()
