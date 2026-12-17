"""Exact small Gaussian rational arithmetic for independent phase checks."""
from fractions import Fraction as Q


def check(test):
    if not test:
        raise ValueError("unexpected arithmetic result")


def plus(*args):
    return sum(x for x,y in args), sum(y for x,y in args)


def sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def scale(x, z):
    return x*z[0], x*z[1]


def mul(*args):
    u, v = Q(1), Q(0)
    for x,y in args:
        u, v = u*x-v*y, u*y+v*x
    return u,v


def bar(z):
    return z[0], -z[1]


def norm(z):
    return z[0]**2 + z[1]**2


def divide(z, w):
    return scale(Q(1)/norm(w), mul(z, bar(w)))


def mean(items):
    seq = list(items)
    return scale(Q(1,len(seq)), plus(*seq))


def powu(z, n):
    check(norm(z) == 1)
    if n < 0:
        return powu(bar(z), -n)
    if not n:
        return ONE
    if n % 2:
        return mul(z,powu(z,n-1))
    s = powu(z,n//2)
    return mul(s,s)


ONE = (Q(1),Q(0))
I = (Q(0),Q(1))


def unit(t):
    return divide((1,t),(1,-t))


def sqerr(z, w):
    return norm(sub(z,w))


def sign(z):
    return 1 if z[0] >= 0 else -1
