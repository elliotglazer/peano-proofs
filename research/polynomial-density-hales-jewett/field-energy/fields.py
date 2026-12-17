"""Small exact linked-incidence controls. Standard library, Python 3.9+.
This script tests examples only. No proof depends on its output.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

def check(statement, claim):
    if not statement:
        raise RuntimeError(claim)


def setup(size, kind):
    global q, typ, V, M, plus, neg, conj, sq, eta
    q, typ = size, kind
    V = range(q)
    # In F4, 2 denotes z and 3 denotes z+1 with z^2=z+1.
    if q == 4:
        M = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
        plus = tuple(tuple(x ^ y for y in V) for x in V)
        neg = tuple(V)
        sq = 2
    else:
        M = tuple(tuple(x * y % q for y in V) for x in V)
        plus = tuple(tuple((x+y) % q for y in V) for x in V)
        neg = tuple(-x % q for x in V)
        sq = None
    conj = tuple(M[x][x] if typ == 'H' else x for x in V)
    eta = dict(S=0, H=1, A=2).get(typ)


def count_exp(twice_exponent):
    if typ == 'H':
        return F(sq) ** twice_exponent
    check(twice_exponent % 2 == 0, 'integral exponent')
    return F(q) ** (twice_exponent // 2)


def form_count(n):
    return count_exp(n * (n + 1 - eta))


def g(j):
    return prod((1 - F(1, q**i) for i in range(1, j+1)), start=F(1))


def subspaces(j, n):
    return q**(j*(n-j)) * g(n) / (g(j) * g(n-j))


def nonsingular(n):
    lam = F(1) / form_count(1)
    u = [F(1), 1 - lam]
    for i in range(2, n+1):
        u.append((1-lam)*u[-1] + lam*(1-F(q)**(1-i))*u[-2])
    return u[n]


def nullprob(n, j):
    if j < 0 or j > n:
        return F(0)
    return subspaces(j, n) * form_count(n-j) / form_count(n) * nonsingular(n-j)


def linked(n):
    diagonal = dict(S=V, H=(0, 1), A=(0,))[typ]
    upper = tuple(combinations(range(n), 2))
    for d in product(diagonal, repeat=n):
        for u in product(V, repeat=len(upper)):
            a = [[0] * n for _ in range(n)]
            for i, z in enumerate(d):
                a[i][i] = z
            for (i, j), z in zip(upper, u):
                a[i][j] = z
                a[j][i] = neg[z] if typ == 'A' else conj[z]
            yield a


def dot(x, y, adj=False):
    t = 0
    for z, w in zip(x, y):
        t = plus[t][M[conj[z] if adj else z][w]]
    return t


def apply(a, x):
    return tuple(dot(row, x) for row in a)


def dim(cardinality):
    h = 0
    while cardinality > 1 and cardinality % q == 0:
        cardinality //= q
        h += 1
    check(cardinality == 1, 'not a power')
    return h


def rk2(x, y):
    if not any(x) or not any(y):
        return int(any(x) or any(y))
    return 1 if any(y == tuple(M[a][b] for b in x) for a in V) else 2


def compatible(x, y, m):
    b = dot(x[:m], y[m:], True)
    c = dot(y[:m], x[m:], True)
    if typ == 'A':
        return (not dot(x[:m], x[m:]) and not dot(y[:m], y[m:])
                and b == neg[c])
    return (b == conj[c] and dot(x[:m], x[m:], True) == conj[dot(x[:m], x[m:], True)]
            and dot(y[:m], y[m:], True) == conj[dot(y[:m], y[m:], True)])


def test_matrix(n):
    vectors = tuple(product(V, repeat=n))
    law = Counter()
    planes = {m: Counter() for m in (1, 2)}
    pair_counts = {m: Counter() for m in (1, 2)}
    for a in linked(n):
        xy = [(x, apply(a, x)) for x in vectors]
        law[dim(sum(not any(y) for x, y in xy))] += 1
        for m, ps in planes.items():
            incidence = Counter(x[:m] + y[:m] for x, y in xy if not any(y[m:]))
            j = dim(incidence[(0,) * (2*m)])
            marked = tuple(sorted(incidence))
            check(len(marked) == q**m, 'plane size')
            check(all(c == q**j for c in incidence.values()), 'fiber size')
            t = dim(len({u[:m] for u in marked}))
            if typ == 'A':
                check((j+t-n) % 2 == 0, 'alternating parity')
            ps[j, t, marked] += 1
            for x, y in product(marked, repeat=2):
                pair_counts[m][x, y] += q**(2*j)
    size = sum(law.values())
    check(size == form_count(n), 'matrix number')
    for j in range(n+1):
        check(F(law[j], size) == nullprob(n, j), 'linked kernel mass')

    tested = 0
    for m, ps in planes.items():
        for (j, t, marked), ct in ps.items():
            h = j + m - t
            target = nullprob(n-m, h) * F(q)**(-t*h) * g(h) / g(j) / form_count(t)
            check(F(ct, size) == target, 'linked plane mass')
        for x, y in product(product(V, repeat=2*m), repeat=2):
            tested += 1
            pair = pair_counts[m][x, y]
            if not compatible(x, y, m):
                check(pair == 0, 'incompatible pair')
                continue
            u, d = rk2(x, y), rk2(x[:m], y[:m])
            target = 0
            for s in range(u, 3):
                completions = q**((n-m)*d) * prod(q**(n-m) - q**i for i in range(s-d))
                target += (subspaces(s-u, 2-u)*completions
                           * count_exp(-2*n*s + s*(s-1+eta)))
            check(F(pair, size) == target, 'linked product moment')
    print(typ, q, n, 'matrices', size, 'pairs', tested, 'nullities', sorted(law.items()))


def rectangular(n, c):
    law = Counter()
    vecs = tuple(product(V, repeat=n))
    for a in product(vecs, repeat=n+c):
        law[dim(sum(not any(apply(a, x)) for x in vecs))] += 1
    for j in range(max(0, -c), n+1):
        target = (g(n) * g(n+c) / (g(j) * g(n-j) * g(j+c))) * F(q)**(-j*(j+c))
        check(F(law[j], q**(n*(n+c))) == target, 'rectangular')
    print('R', q, n, c, 'nullities', sorted(law.items()))


def parity_control():
    setup(2, 'A')
    vecs = tuple(product(V, repeat=2))
    shifted = []
    for a in linked(2):
        a[0][0] = 1
        shifted.append(dim(sum(not any(apply(a, x)) for x in vecs)))
    check(sorted(shifted) == [0, 1], 'rank-one parity control')
    print('rank one diagonal change, nullities', sorted(shifted))


def cross_control():
    # Alternating matrices over F2 as binary row integers.
    setup(2, 'A')
    for n in (2, 4, 6):
        binary = range(2**n)
        parity = [bin(x).count('1') % 2 for x in binary]
        cross = {r: 0 for r in sorted({2, n})}
        for a in linked(n):
            rows = [sum(b << j for j, b in enumerate(x)) for x in a]
            ax = [sum(parity[row & x] << j for j, row in enumerate(rows)) for x in binary]
            first = ax.count(0)
            for r in cross:
                mask = (1 << r) - 1
                odd = sum(1 << i for i in range(1, r, 2))
                second = sum(y == (((x & odd) >> 1) | ((x & (mask ^ odd)) << 1))
                             for x, y in enumerate(ax))
                cross[r] += first * second
        for r, total in cross.items():
            nonzero = 2**n - 1
            radical = 2**(n-r) - 1
            independent = radical * (2**n-2) + (nonzero-radical)*(2**(n-1)-2)
            target = (1 + (2*nonzero + radical) * F(2)**(1-n)
                      + independent * F(2)**(3-2*n))
            check(F(total) / form_count(n) == target, 'mixed shift count')
            single = 1 + nonzero * F(2)**(1-n)
            print('shift n', n, 'rank', r, 'covariance', target - single**2)


if __name__ == '__main__':
    for size, n, types in ((2, 4, 'SA'), (3, 3, 'SA'), (4, 3, 'H')):
        for kind in types:
            setup(size, kind)
            test_matrix(n)
    setup(2, 'R')
    for c in (-1, 0, 1):
        rectangular(3, c)
    parity_control()
    cross_control()
