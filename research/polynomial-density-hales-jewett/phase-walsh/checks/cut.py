#!/usr/bin/env python3
"""Exact Bell, Galois and marginal checks. Python 3.9, stdlib only."""
from math import gcd
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

C = (-1,-1,-1,-1,0,1,1,1)


def bell_phases(t, X, Y, U):
    return [(X*i + Y*j + U*k) % t
            for k in [0,1] for j in [0,1] for i in [0,1]]


def add_to_gram(g, A):
    # coefficient of X^r in the signed sum times its conjugate
    for i, x in enumerate(A):
        for j, y in enumerate(A):
            g[(x-y) % len(g)] += C[i]*C[j]


def divide(poly, denom):
    q = [0] * (max(0,len(poly) - len(denom) + 1))
    rem = list(poly)
    assert denom[-1] == 1
    for i in reversed(range(len(q))):
        b = rem[i+len(denom)-1]
        q[i] = b
        for j,d in enumerate(denom):
            rem[i+j] -= b * d
    return q, rem[:len(denom)-1]


@lru_cache(maxsize=None)
def primitive(t):
    f = [-1] + [0]*(t-1) + [1]
    for k in range(1,t):
        if not t % k:
            f, rem = divide(f,primitive(k))
            assert not any(rem)
    return f


def exact_group(H, phase, t):
    # Compare the expansion of I to 7+10Re b+4(Re b)^2-16/s-4Re(b bar b2).
    s = len(H)
    g, target = [0]*t, [0]*t
    target[0] = 7*s*s - 16*s
    for X in phase:
        target[X] += 5*s
        target[-X] += 5*s
    for x,X in enumerate(phase):
        for y,Y in enumerate(phase):
            U = (phase[H[x][y]]-X-Y) % t
            add_to_gram(g,bell_phases(t, X, Y, U))
            for a,b in product((-1,1),repeat=2):
                target[(a*X+b*Y) % t] += 1
            target[(X-2*Y) % t] -= 2
            target[(2*Y-X) % t] -= 2
    assert not any(divide([a-b for a,b in zip(g,target)],primitive(t))[1])
    return g


def cyclic():
    count = 0
    for s in range(1,17):
        H = [[(x+y) % s for y in range(s)] for x in range(s)]
        for k in range(s):
            if gcd(k,s) != 1:
                continue
            for l in range(s):
                P = [(2*l*x + k*x*(x-s)) % (2*s) for x in range(s)]
                exact_group(H,P,2*s)
                count += 1
    print("J1 cyclic groups up to order 16: %d exact polar expansions" % count)


def main():
    dist = [(sum(x*y for x,y in zip(C,F)))**2 for F in product((-1,1),repeat=8)]
    assert min(dist) == 1 and max(dist) == 49
    print("J2 256 sign tables: squared values",sorted((i,dist.count(i)) for i in set(dist)))
    H4 = [[x^y for y in range(4)] for x in range(4)]
    H5 = [[(x+y)%5 for y in range(5)] for x in range(5)]
    g4 = exact_group(H4,[0,1,1,1],2)
    assert g4[0]-g4[1] == 16
    for a in [2,3]:
        g5 = exact_group(H5,[a*x*x%5 for x in range(5)],5)
        # For zeta=e(1/5), 2cos(2pi/5)=(sqrt5-1)/2. Use this and
        # 2cos(4pi/5)=(-sqrt5-1)/2 to evaluate exactly.
        assert g5[1] == g5[4] and g5[2] == g5[3]
        assert 2*g5[0]-g5[1]-g5[2] == 270
        assert g5[1]-g5[2] == -100
    assert 22**2 < 4*5*25 and Q(123,55)**2 > 5
    print("J3 binary I=1 and quadratic modulo five I=27/5-2 sqrt(5) < 1")
    # A zero pair table is not enough. A rank one edge field has zero
    # individual means, but a four-cycle product equal to one.
    values = []
    for a,b,c,d in product((-1,1),repeat=4):
        values.append((a*b,(a*b)*(b*c)*(c*d)*(d*a)))
    assert sum(x for x,_ in values) == 0 and sum(y for _,y in values) == 16
    print("J4 zero mean per edge does not imply four-cycle vanishing")


def detector():
    # Detector tag orders: 0,1,2,3,01,02,03,12,13,23.
    # Values written as exponents of a tenth root of unity.
    E = [(i,j) for i in range(4) for j in range(i+1,4)]
    bad = [5,2,2,2,0,0,0,6,6,6]
    def passes(labels):
        return all((a-b)%10 for a,b in zip(labels,bad))
    for v in product(range(4),repeat=4):
        labels = [5*bool(x) for x in v]
        labels += [5*int(bool(v[i] and v[j] and v[i]!=v[j])) for i,j in E]
        assert not passes(labels)
    def f5(v):
        return [4*x*x for x in v] + [8*v[i]*v[j] for i,j in E]
    count = 0
    for v in product(range(5),repeat=4):
        true = f5(v)
        assert not passes([2*x for x in true])
        count += passes(true)
    assert passes(f5([1,1,1,1]))
    print("J5 four-site detector: 256 binary and 625 conjugate assignments killed,"
          " %d true assignments pass" % count)


def marginal():
    tests = 0
    for k in range(1,13):
        C0 = 1 << k
        for d in range(2,8):
            # Each Walsh product factor is constant exactly on a zero site.
            assert Q(1,1 << d)**k == Q(1,C0**d)
    for v in range(1,101):
        for a in range(1,v):
            u = Q(a,v)
            k = max(1, (v//a).bit_length()-1)
            C0 = 1 << k
            for d in range(3,9):
                p = Q(1,C0**d)
                gap = (u*(Q(2,C0)-u)/(1-u*u)-p)/(1-p)
                assert gap >= Q(3,7)*u*u
                if 2*a <= v:
                    assert gap >= u*u/2
                tests += 1
    # At d=2, u=1/8, using C=4 or 8 cannot give the d>=3 slope.
    u = Q(1,8)
    for C0 in [4,8]:
        p = Q(1,C0*C0)
        gap = (u*(Q(2,C0)-u)/(1-u*u)-p)/(1-p)
        assert gap < Q(3,7)*u*u
    print("J6 marginal tests=%d, d=2 failure of the same C rule checked" % tests)


if __name__ == "__main__":
    cyclic()
    main()
    detector()
    marginal()
