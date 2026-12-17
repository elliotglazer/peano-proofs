"""Exact checks of the convolution sign and support.
Use integer pairs for a+b*omega, omega^2+omega+1=0.
"""
import sys
sys.dont_write_bytecode = True

from collections import defaultdict
from itertools import product
import fields as ar


def root(t):
    if ar.q == 3:
        return ((1, 0), (0, 1), (-1, -1))[t]
    trace = t if ar.q == 2 else t // 2
    return (1-2*trace, 0)


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def vadd(x, y):
    return tuple(ar.plus[a][b] for a, b in zip(x, y))


def vneg(x):
    return tuple(ar.neg[a] for a in x)


def madd(a, b):
    return tuple(vadd(x, y) for x, y in zip(a, b))


def field(a, b=None, t=None):
    r = defaultdict(lambda: (0, 0))
    vectors = list(product(ar.V, repeat=len(a)))
    for d, x in product(vectors, repeat=2):
        ph = root(ar.dot(d, x, True))
        y = ar.apply(a, x)
        if b is None:
            key = d + y
            r[key] = add(r[key], ph)
        else:
            for e in vectors:
                if not any(vadd(y, ar.apply(b, vadd(ar.apply(t, x), e)))):
                    key = d + e
                    r[key] = add(r[key], ph)
    return {key: val for key, val in r.items() if any(val)}


def transfer(r, k, n):
    ans = defaultdict(lambda: (0, 0))
    for x, a in r.items():
        for y, b in k.items():
            t = vadd(x, y)
            ans[t] = add(ans[t], mul(a, b))
    normalized = {}
    for t, a in ans.items():
        if any(a):
            ar.check(all(v % (ar.q**n) == 0 for v in a), 'normalization')
            normalized[t] = tuple(v // (ar.q**n) for v in a)
    return normalized


def initial(r):
    return {(d1, d2, e1, e2): val
            for (d1, d2, d3, e1, e2, e3), val in r.items()
            if not (d3 or e3)}


def linked(q):
    ar.setup(q, 'H' if q == 4 else 'S')
    a = ((0, 0, 1), (0, 1, 0), (1, 0, 0))
    b = 2 if q == 4 else 1
    d = ((0, b, 0), (ar.conj[b], 0, 0), (0, 0, 0))
    j = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
    action = field(d)
    old = initial(field(a))
    new = initial(field(madd(a, d)))
    support = initial(action)
    ar.check(len(action) == len(support), 'support')
    ar.check(transfer(old, support, 3) == new, 'linked transition')
    marginals = defaultdict(lambda: (0, 0))
    for (_, u, _, v), value in support.items():
        marginals[u, v] = add(marginals[u, v], value)
    pushed = {k: a for k, a in marginals.items() if any(a)}
    ar.check(pushed == {(0, 0): (q**3, 0)}, 'quotient transition')
    ar.check(all(old.get((d1, d2, e1, e2)) == old.get((0, d2, 0, e2))
                 for d1, d2, e1, e2 in product(ar.V, repeat=4)), 'periodicity')
    ar.check(new == old, 'preserved array')
    ar.check(initial(field(madd(a, j))) != old, 'forbidden quotient')
    print('linked q', q, 'support', len(support), 'push', pushed[0, 0])


def rectangular(q):
    ar.setup(q, 'R')
    a = ((1, 0), (0, 1))
    b = ((1, 1), (0, 0))
    t = ((1, 0), (0, 0))
    z = ((0, 0), (0, 0))
    old = field(a, b, z)
    new = field(a, b, t)
    kernel = field(tuple(map(vneg, t)))
    ar.check(transfer(old, kernel, 2) == new, 'rectangular transition')
    if q == 3:
        ar.check(transfer(old, field(t), 2) != new, 'opposite sign control')
    print('rectangular q', q, 'old support', len(old), 'new support', len(new))


if __name__ == '__main__':
    for q in (2, 3, 4):
        linked(q)
        rectangular(q)
