"""Exact, nonessential controls for the signed wave calculation."""

from collections import defaultdict
from itertools import product


class Cyclotomic:
    # p=3 uses Eisenstein integers, p=2 Gaussian integers.
    def __init__(self, p):
        self.m = int(p == 3)
        self.p = p
        self.one = (1, 0)
        self.roots = (self.one, (0, 1), (-1, -1)) if p == 3 else (self.one, (-1, 0))

    def times(self, a, b):
        return (a[0] * b[0] - a[1] * b[1],
                a[0] * b[1] + a[1] * b[0] - self.m * a[1] * b[1])

    def bar(self, a):
        return a[0] - self.m * a[1], -a[1]

    def norm(self, a):
        return a[0] ** 2 - self.m * a[0] * a[1] + a[1] ** 2

    def prod(self, terms):
        value = self.one
        for entry in terms:
            value = self.times(value, entry)
        return value

    def root(self, n):
        return self.roots[n % self.p]


def sum_pairs(terms):
    x = y = 0
    for u, v in terms:
        x += u
        y += v
    return x, y


def multiply(n, z):
    return n * z[0], n * z[1]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check(p, j):
    c = Cyclotomic(p)
    H = list(product(range(p), repeat=j))
    n = len(H)
    eps = (1,) * 4 + (-1,) * 4

    def shift(a, b):
        return tuple((x + y) % p for x, y in zip(a, b))

    def neg(a):
        return tuple((-x) % p for x in a)

    # A=(p-1)J-I in this pair of characteristics.
    def finish(v):
        y = [tuple(((p-1) * sum(row) - row[i]) % p for row in zip(*v))
             for i in range(4)]
        return tuple(v) + tuple(y)

    def coeff(i, t):
        return (1 + (i + 2 * t + i * t + t * t) % 11,
                ((i + t) * (i + 2) + 2 * i * i) % 13 - 6)

    f = [{a: coeff(i, t) for t, a in enumerate(H)} for i in range(8)]

    def wave(i, x, t):
        return sum_pairs(c.times(f[i][a], c.root(
            eps[i] * (dot(a, x) + (t * a[0] * a[1] if j == 2 else 0))))
            for a in H)

    waves = {(i, x, bit): wave(i, x, bit)
             for i, x, bit in product(range(8), H, (0, 1))}
    rows = [finish(t) for t in product(H, repeat=4)]
    for v in rows:
        for l in range(j):
            assert sum(eps[i] * v[i][l] for i in range(8)) % p == 0
        for l, h in product(range(j), repeat=2):
            assert sum(eps[i] * v[i][l] * v[i][h] for i in range(8)) % p == 0
    primal = sum_pairs(c.prod(f[i][v[i]] for i in range(8)) for v in rows)
    assert c.norm(primal) > 0

    def averaged(bit, wrong=False):
        contact = H[-1]
        return sum_pairs(c.prod(waves[(i, shift(v[i], contact)
                                        if i or not wrong else v[i], bit)]
                                for i in range(8)) for v in rows)

    for bit in range(j):
        assert averaged(bit) == multiply(len(rows), primal)
    assert averaged(0, wrong=True) != multiply(len(rows), primal)

    # Translation/modulation ambiguity coefficients. The sign enters
    # only in the character here; f already contains signed coefficients.
    def ambiguity(i, y, z):
        return sum_pairs(c.prod((c.bar(f[i][a]), f[i][shift(a, y)],
                                 c.root(eps[i] * dot(a, z)))) for a in H)

    b = {(i, y, z): ambiguity(i, y, z)
         for i, y, z in product(range(8), H, H)}
    for i in range(8):
        total = sum(c.norm(z) for z in f[i].values())
        spectrum = [c.norm(b[i, y, z]) for y, z in product(H, repeat=2)]
        assert sum(spectrum) == n * total**2
        assert sum(x*x for x in spectrum) <= n * total**4

    def line(u):
        return u, neg(u), neg(u), u

    def cut(indices):
        buckets = defaultdict(list)
        for a in product(H, repeat=4):
            if shift(a[0], a[2]) != shift(a[1], a[3]):
                continue
            orbit = min(tuple(shift(x, y) for x, y in zip(a, line(t)))
                        for t in H)
            buckets[orbit].append(c.prod(f[i][x] for i, x in zip(indices, a)))
        assert len(buckets) == n**2
        assert {len(v) for v in buckets.values()} == {n}
        by_cosets = sum(c.norm(sum_pairs(v)) for v in buckets.values())

        def rhs(wrong):
            return sum_pairs(c.prod(b[i, a, neg(t) if wrong and not l else t]
                                    for l, (i, a, t) in enumerate(zip(indices, line(y), line(z))))
                             for y, z in product(H, repeat=2))

        assert rhs(False) == (n * by_cosets, 0)
        assert rhs(False) != (by_cosets, 0)
        if p == 3:
            assert rhs(True) != rhs(False)
        return by_cosets

    left, right = cut((0, 1, 4, 5)), cut((2, 3, 6, 7))
    assert c.norm(primal) <= left * right
    print("p=%d j=%d shifts=%d contraction=%s R=%s" %
          (p, j, len(rows), primal, (left, right)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires assertions.")
    for prime, width in product((2, 3), (1, 2)):
        check(prime, width)
    print("PASS signed shifts, Parseval, powers, cuts and negative controls")

