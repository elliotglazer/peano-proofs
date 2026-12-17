"""Exhaustive, nonessential checks of D_0 and its observable projection D_1."""

from collections import Counter
from itertools import product


class ScalarField:
    def __init__(self, q):
        self.q = q
        self.values = tuple(range(q))
        self.zero = 0
        self.add = [[x ^ y if q == 4 else (x + y) % q
                     for y in self.values] for x in self.values]
        # GF(4) = F_2[t]/(1+t+t^2) in the basis 1,t.
        self.mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]] if q == 4 else [
            [x * y % q for y in self.values] for x in self.values]
        self.bar = (0, 1, 3, 2) if q == 4 else self.values
        self.minus = tuple(x if q == 4 else (-x) % q for x in self.values)

    def total(self, terms):
        out = 0
        for value in terms:
            out = self.add[out][value]
        return out

    def dot(self, u, v):
        return self.total(self.mul[x][y] for x, y in zip(u, v))

    def observation(self, u):
        return (u >> 1, self.mul[u][2] >> 1) if self.q == 4 else (u,)


def axis(n, i):
    return tuple(int(j == i) for j in range(n))


def maps(field, n, rank):
    for data in product(field.values, repeat=n*rank):
        rows = [data[j:j+n] for j in range(0, n*rank, n)]
        kernel = [v for v in product(field.values, repeat=n) if not any(field.dot(row, v) for row in rows)]
        basis = []
        space = {(0,) * n}
        for v in kernel:
            if v not in space:
                basis.append(v)
                space = {tuple(field.add[x][field.mul[t][y]] for x, y in zip(u, v))
                         for u in space for t in field.values}
        assert space == set(kernel)
        # S = span of the first two axes. Gamma = span of the first.
        cardinal = sum(not any(v[2:]) for v in kernel)
        dim = next(i for i in range(3) if field.q**i == cardinal)
        kills = axis(n, 0) in space
        on_E = tuple(row[1:] for row in rows)
        yield tuple(basis), kills, dim, on_E


def forms(field, kind, m, n):
    free = [(i, j) for i in range(m) for j in range(n)
            if kind == "rect" or i < j or (i == j and kind != "alt")]
    choices = [range(2) if i == j and kind == "herm" else field.values for i, j in free]
    for data in product(*choices):
        f = [[0] * n for _ in range(m)]
        for (i, j), t in zip(free, data):
            f[i][j] = t
            if kind == "herm":
                f[j][i] = field.bar[t]
            if kind == "sym":
                f[j][i] = t
            if kind == "alt":
                f[j][i] = field.minus[t]
        yield f


def reciprocal(field, kind, m, n):
    # Number of forms divided by number of forms on the quotient.
    if kind == "rect":
        return field.q ** (m+n-1)
    if kind == "alt":
        return field.q ** (m-1)
    if kind == "sym":
        return field.q ** m
    return 2 ** (2*m-1)


def check(q, kind, m=3, n=3, c=0):
    field = ScalarField(q)
    if kind != "rect":
        assert m == n and c == 0
    kernel = {}
    posterior = Counter()
    weighted = Counter()
    counts = Counter()
    before = Counter()
    after = Counter()
    neg = Counter()
    # r=1. In rectangular type use independent maps.
    gamma_weight = q ** (2+c if kind == "rect" else 1)
    phase_weight = reciprocal(field, kind, 2, 2)
    all_f = list(forms(field, kind, m, n))
    for a in maps(field, m, 1):
        for b in maps(field, n, 1+c) if kind == "rect" else (a,):
            T, ok, u, X = a
            U, yes, v, Y = b
            for f in all_f:
                E = (X, Y, tuple(tuple(row[1:]) for row in f[1:]))
                periodic = not (f[0][0] or f[0][1] or f[1][0])
                d0 = gamma_weight * phase_weight * int(ok and yes and periodic)
                before[E] += 1
                after[E] += d0

                # Recover Z exactly by evaluating all supported basis pairs
                # with prime-field basis multiples of the second argument.
                # The observation key stores the actual supported spaces.
                values = []
                test = []
                for x in T:
                    xF = tuple(field.dot(tuple(field.bar[t] for t in x), row) for row in zip(*f))
                    for y in U:
                        t = field.dot(xF, y)
                        values.append(field.observation(t))
                obs = (T, U, tuple(values))
                counts[obs] += 1
                weighted[obs] += d0

                # Determine observed periodicity from entries on S only.
                if ok and yes:
                    for xx in product(field.values, repeat=2):
                        x = xx + (0,) * (m-2)
                        for yy in product(field.values, repeat=2):
                            y = yy + (0,) * (n-2)
                            if x not in kernel:
                                kernel[x] = True
                            # Since e0 is killed, the supported subspaces of S
                            # are either span(e0) or all of S.
                            if (x[1] and u < 2) or (y[1] and v < 2):
                                continue
                            test.append(field.dot(tuple(field.bar[t] for t in x), tuple(row[0] for row in f)))
                            test.append(field.dot(f[0], y))
                if ok and yes and not any(test):
                    posterior[obs] += gamma_weight * reciprocal(field, kind, u, v)
                    neg[obs] += gamma_weight * phase_weight

    assert dict(before) == dict(after)
    keys = counts.keys()
    assert all(weighted[k] == posterior[k] for k in keys)
    assert any(weighted[k] != neg[k] for k in keys)
    assert sum(counts.values()) == sum(weighted.values())
    assert sum(weighted.values()) != sum(weighted.values()) // gamma_weight
    # The transverse statement would be false in the direction Gamma itself.
    assert any(T and axis(m, 0) not in T and counts[T, U, V] > weighted[T, U, V]
               for T, U, V in keys)
    wrong = sum(1 for k in keys if weighted[k] != neg[k])
    print("%s q=%d m=%d n=%d c=%d parameters=%d arrays=%d lost-if-wrong=%d" %
          (kind, q, m, n, c, sum(counts.values()), len(keys), wrong))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires assertions.")
    for prime in (2, 3):
        for sort in ("sym", "alt"):
            check(prime, sort)
    check(4, "herm")
    check(2, "rect", n=2, c=1)
    check(3, "rect", n=2, c=-1)
    print("PASS all D0, D1, transverse laws and negative controls")

