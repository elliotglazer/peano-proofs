#!/usr/bin/env python3
"""Exact small controls for the exchangeable-gram calculation. No input files."""
from fractions import Fraction as R
from itertools import product, combinations
from math import prod
from collections import Counter, defaultdict


class Root:
    """Rational pair a+b*w with w a nontrivial cube root, w*w=-1-w."""
    def __init__(self, x=0, y=0):
        if isinstance(x, Root):
            self.a, self.b = x.a, x.b
        else:
            self.a, self.b = R(x), R(y)

    def __eq__(self, y):
        y = Root(y)
        return self.a == y.a and self.b == y.b

    def __add__(self, y):
        y = Root(y)
        return Root(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __mul__(self, y):
        y = Root(y)
        return Root(self.a*y.a-self.b*y.b,
                    self.a*y.b+self.b*y.a-self.b*y.b)

    __rmul__ = __mul__

    def conjugate(self):
        return Root(self.a-self.b, -self.b)


def measurement():
    w = Root(0, 1)
    omega = [Root(1), w, w*w]
    assert w*w*w == 1
    effects = [[[Root(R(1, 6)), z.conjugate()*R(1, 6)],
                [z*R(1, 6), Root(R(1, 6))]] for z in omega]
    effects += [[[Root(R(a == b == i, 2)) for b in (0, 1)]
                 for a in (0, 1)] for i in (0, 1)]
    for M in effects:
        assert M[0][1].conjugate() == M[1][0]
        assert M[0][0]*M[1][1] == M[0][1]*M[1][0]
        assert all(M[i][i].a >= 0 and M[i][i].b == 0 for i in (0, 1))

    def score(a, b, z):
        if a == b:
            return Root(4*(z == 3+a))
        if z >= 3:
            return Root()
        return 4*(omega[z] if a == 0 else omega[z].conjugate())

    for a, b in product((0, 1), repeat=2):
        assert sum(M[a][b] for M in effects) == int(a == b)
        for c, d in product((0, 1), repeat=2):
            assert sum(score(c, d, z)*M[a][b]
                       for z, M in enumerate(effects)) == 2*int((a, b) == (c, d))
    words = list(product((0, 1), repeat=3))

    def char(x):
        # An exchangeable finite rank-one table. Includes a mixed phase.
        return omega[(x[0]+x[1]+2*x[2]+x[0]*x[1]) % 3]

    Q = {(x, y): char(x).conjugate()*char(y) for x, y in product(words, repeat=2)}
    P = {}
    for a in product(range(5), repeat=3):
        P[a] = sum(Q[x, y]*prod(effects[z][i][j] for i, j, z in zip(x, y, a))
                   for x, y in Q)*R(1, 8)
        assert P[a].b == 0 and P[a].a >= 0
    assert sum(P.values()) == 1
    wrong = 0
    for (x, y), q in Q.items():
        check = sum(p*prod(score(i, j, z) for i, j, z in zip(x, y, a))
                    for a, p in P.items())
        assert q == check
        wrong += (check != Q[y, x])
    assert wrong > 0
    # Check every one-cell conditional after prescribing the other two.
    valid = 0
    for i in range(3):
        for a in product(range(5), repeat=2):
            conditional = [P[a[:i]+(z,)+a[i:]] for z in range(5)]
            q = sum(conditional)
            if q == 0:
                continue
            L = {(j, k): sum(score(j, k, z)*prob for z, prob in enumerate(conditional))
                 for j, k in product((0, 1), repeat=2)}
            assert L[0, 0]+L[1, 1] == 2*q
            den, num = L[0, 0]*L[1, 1], L[1, 0]*L[0, 1]
            assert num.b == den.b == 0 and 0 <= num.a <= den.a <= q.a*q.a
            valid += 1
    print("M1 outcomes %d entries %d positive-conditionings %d swapped-entry-errors %d" %
          (len(P), len(Q), valid, wrong))


def faces(n, d):
    return [sum(1 << i for i in S) for j in range(1, d+1)
            for S in combinations(range(n), j)]


def submasks(x):
    y = x
    while y:
        yield y
        y = (y-1) & x


def span(letters):
    V = {0}
    for x in letters:
        V |= {v ^ x for v in V}
    return V


def independent(letters):
    return len(span(letters)) == 1 << len(letters)


def config(v):
    # Canonical binary coordinates in greedy basis, independent of ambient GL.
    coordinates = {0: 0}
    for t in v:
        if t not in coordinates:
            n = len(coordinates)
            coordinates.update({t ^ u: n+i for u, i in coordinates.items()})
    return tuple(coordinates[t] for t in v)


def signs(v, d):
    return tuple(int(independent([x for j, x in enumerate(v) if (s >> j) & 1]))
                 for s in faces(len(v), d))


def rigidity():
    for d, n in [(2, 4), (3, 4), (4, 4)]:
        keys = faces(n, d)
        all_modes = defaultdict(set)
        classes = {}
        rank_frequency = Counter()
        for labels in product(range(1 << d), repeat=n):
            a = signs(labels, d)
            u = dict(zip(keys, a))
            expected = [0]*(1 << n)
            for s in range(1, 1 << n):
                bit = s & -s
                expected[s] = expected[s-bit] ^ labels[bit.bit_length()-1]
                assert sum(u.get(t, 0) for t in submasks(s)) % 2 == int(expected[s] != 0)
            canonical = config(labels)
            assert classes.setdefault(a, canonical) == canonical
            rank_frequency[len(span(labels))] += 1
            for i, j in product(range(n), repeat=2):
                if i < j:
                    assert u[(1 << i)+(1 << j)] == int(bool(labels[i]) and
                       bool(labels[j]) and labels[i] != labels[j])
            # Pull back on the partition {0,2}, {1,3}.
            blocks = [5, 10]
            new = tuple(sum(u[t] for t in keys
                   if sum((1 << i) for i, B in enumerate(blocks) if t & B) == s) % 2
                   for s in (1, 2, 3))
            assert new == signs((expected[5], expected[10]), d)
            for j, I in enumerate(keys):
                key = (I, a[:j]+a[j+1:])
                robust = len(span([x for k, x in enumerate(labels)
                                   if not (I >> k) & 1])) == 1 << d
                all_modes[key].add((a[j], robust))
        exceptions = 0
        both = 0
        for values in all_modes.values():
            if len({v[0] for v in values}) > 1:
                both += 1
                exceptions += any(v[1] for v in values)
        assert not exceptions and both
        assert len(set(classes.values())) == len(classes)
        total = 1 << (d*n)
        assert R(rank_frequency[1 << d], total) == prod(1-R(1 << j, 1 << n)
                                                          for j in range(d))
        print("M2 d=%d n=%d configs %d GL-classes %d full %d incomplete-ties %d robust-ties %d" %
              (d, n, total, len(classes), rank_frequency[1 << d], both, exceptions))


def block_means():
    nu = [R(0), R(1, 3), R(0), R(2, 3)]  # affine hyperplane, spans
    power = [R(1), R(0), R(0), R(0)]
    terms = []
    for _ in range(65):
        terms.append(power)
        power = [sum(a*nu[i ^ j] for i, a in enumerate(power)) for j in range(4)]

    def rank_failure(p, r):
        # For two-dimensional space: inclusion-exclusion for the three lines.
        return sum((p[0]+p[i])**r for i in (1, 2, 3))-2*p[0]**r

    def chi(c, x):
        return (-1)**bin(c & x).count("1")

    for N in [2, 7, 32]:
        p = [sum(terms[k][i] for k in range(N, 2*N+1))/(N+1)
             for i in range(4)]
        tv = sum(abs(u-R(1, 4)) for u in p)/2
        b = [sum(chi(c, i)*u for i, u in enumerate(nu)) for c in range(1, 4)]
        assert max(b) < 1
        assert tv <= sum(min(R(1), 2/((N+1)*(1-t))) for t in b)/2
        r = 8
        independent_failure = rank_failure(p, r)
        same_failure = sum(rank_failure(terms[k], r) for k in range(N, 2*N+1))/(N+1)
        assert abs(independent_failure-rank_failure([R(1, 4)]*4, r)) <= r*tv
        assert same_failure >= R(1, 2) and independent_failure < same_failure
        print("M3 N=%d TV %.9f independent-failure %.9f same-failure %.9f" %
              (N, float(tv), float(independent_failure), float(same_failure)))
    # Failure of convergence under a uniform-in-the-family claim.
    nu_zero = 1-R(1, 1024)
    assert nu_zero**(2*32*8) > R(1, 2)
    print("M3 varying-law lower bound at N=32 r=8 >", R(1, 2))


if __name__ == "__main__":
    measurement()
    rigidity()
    block_means()
