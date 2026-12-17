"""Finite, exact controls for hierarchy lifts and mixed edge effects."""

from itertools import combinations, product
from fractions import Fraction


def cells(names):
    for name in names:
        yield (name,)
    yield from combinations(names, 2)


def ordered(n):
    # Unused positions are -1. Every successive nonempty block is named.
    for r in range(n + 1):
        for assn in product(range(-1, r), repeat=n):
            live = [v for v in assn if v >= 0]
            if sorted(set(live)) == list(range(r)) and live == sorted(live):
                yield r, assn


def read_column(source, positions):
    cols = tuple(sorted(set(c for c, i in positions)))
    if len(positions) == 1:
        return source, cols, "singleton"
    return source, cols, "interior" if len(cols) == 1 else "edge"


def row_first(assn, positions):
    # The row letter at any support is a whole column word.
    rows = tuple(sorted(set(i for c, i in positions)))
    support = tuple(sorted(set(assn[i] for i in rows)))
    if support[0] == -1:
        source = ("exterior", rows)
    else:
        source = ("logical", support)
    return read_column(source, positions)


def physical_first(assn, positions):
    # Build the smaller physical grid and apply one ordered restriction.
    projected = tuple(sorted(set((c, assn[i]) for c, i in positions)))
    if any(v == -1 for c, v in projected):
        return None
    rows = tuple(sorted(set(v for c, v in projected)))
    name, columns, mode = read_column(("logical", rows), projected)
    if len(positions) == 2 and len(projected) == 1:
        assert mode == "singleton"
        mode = "interior"
    return name, columns, mode


def test_lifts():
    # E_*={0,1,2}, L=E_* x {0,1}, b forgets the auxiliary bit.
    alph = list(product(range(3), range(2)))
    words = list(product(alph, alph, range(3)))
    assert len(words) == 108
    for m in (1, 2, 3):
        maps = internal = external = collapsed = 0
        for n in range(1, 6):
            positions = list(product(range(m), range(n)))
            for r, assn in ordered(n):
                maps += 1
                raised = [c * r + assn[i] for c, i in positions if assn[i] >= 0]
                assert raised == sorted(raised) and set(raised) == set(range(m*r))
                for cell in cells(positions):
                    x = row_first(assn, cell)
                    y = physical_first(assn, cell)
                    if y is None:
                        external += 1
                        assert x[0][0] == "exterior"
                    else:
                        internal += 1
                        assert x == y
                        if len(cell) == 2 and x[2] == "interior" and len(x[0][1]) == 1:
                            collapsed += 1
        assert external > 0 and internal > 0 and collapsed > 0
        print("columns=%d maps=%d active-cells=%d exterior-cells=%d merges=%d" %
              (m, maps, internal, external, collapsed))
    # Two forbidden projections actually change physical pair entries.
    assert sum(w[0][0] != w[0][1] for w in words) == 72
    assert sum(w[2] != min(w[2], 1) for w in words) == 36


class Ring:
    """Integers in 1,i for p=2 or 1,exp(2*pi*i/3) for p=3."""
    def __init__(self, p):
        self.p = p
        self.m = int(p == 3)
        self.roots = ((1, 0), (0, 1), (-1, -1)) if self.m else ((1, 0), (-1, 0))

    def mul(self, a, b):
        x, y = a
        u, v = b
        return x*u-y*v, x*v+y*u-self.m*y*v

    def conj(self, a):
        x, y = a
        return x-self.m*y, -y

    def root(self, power):
        return self.roots[power % self.p]

    def signed(self, a, i):
        return self.conj(a) if i % 2 else a

    def contract(self, terms):
        s = (1, 0)
        for i, z in enumerate(terms):
            s = self.mul(s, self.signed(z, i))
        return s


def total(values):
    a = b = 0
    for x, y in values:
        a += x
        b += y
    return a, b


def scale(n, z):
    return n*z[0], n*z[1]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def test_four(p):
    # Two reservoir sites, H=F_p^2. Three marked beta sites realize
    # four readings in one chart. Color 2 never becomes a test bit.
    ring = Ring(p)
    V = list(product(range(p), repeat=4))
    words = ((0, 1, 1), (1, 1, 1), (2, 1, 1), (2, 0, 1))

    def add(x, y):
        return tuple((a+b) % p for a, b in zip(x, y))

    def coeff(word, t):
        q = word[0] + 3*word[1] + 9*word[2]
        return ((1 + (q*t+t*t+3*q) % 17), (t*t+5*t+q*t+q*q) % 13-7)

    def edge(x):
        return dot(x[:2], x[2:])

    def label(x, y):
        # T(r_1,r_2)=(-r_2,r_1) is skew also in characteristic two.
        Ty = ((-y[1]) % p, y[0], (-y[3]) % p, y[2])
        return add(x, y), x, add(x, Ty), add(add(x, y), Ty)

    labels = [label(x, y) for x, y in product(V, repeat=2)]
    assert len(set(labels)) == len(V)**2
    for row in labels:
        for col in zip(*row):
            assert (col[0] - col[1] + col[2] - col[3]) % p == 0
        assert (edge(row[0])-edge(row[1])+edge(row[2])-edge(row[3])) % p == 0
    c = [{x: coeff(w, t) for t, x in enumerate(V)} for w in words]

    def wave(i, h, bit):
        return total(ring.mul(c[i][a], ring.root(dot(a, h) + bit*edge(a))) for a in V)

    table = {(i, h, e): wave(i, h, e)
             for i, h, e in product(range(4), V, (0, 1))}
    for i, k in product(range(4), repeat=2):
        expected = total(ring.mul(c[i][x], ring.conj(c[k][x])) for x in V)
        for e in (0, 1):
            actual = total(ring.mul(table[i, h, e], ring.conj(table[k, h, e])) for h in V)
            assert actual == scale(len(V), expected)
            if p == 2:
                actual = total(ring.mul(table[i, h, e], table[k, h, e]) for h in V)
                assert actual == scale(len(V), total(ring.mul(c[i][x], c[k][x]) for x in V))
    expected = total(ring.contract(c[i][x] for i, x in enumerate(row)) for row in labels)
    assert expected != (0, 0)
    h = (1, 1, 0, 1)

    def average(bit, mutate=""):
        def factor(i, x):
            shared = x if mutate == "letters" and i == 2 else add(x, h)
            use = 1 if mutate == "tertiary" and i == 2 else i
            e = 1-bit if mutate == "edge" and i == 1 else bit
            return table[use, shared, e]
        return total(ring.contract(factor(i, x) for i, x in enumerate(row)) for row in labels)
    for bit in (0, 1):
        assert average(bit) == scale(len(labels), expected)
    for fault in ("letters", "edge", "tertiary"):
        assert average(0, fault) != scale(len(labels), expected)
    print("p=%d signed-rows=%d four-slot=%s faults=3" % (p, len(labels), expected))


def test_deletion():
    # One quadratic phase on F3, global uniform scalar t. For one
    # reading each deleted site only changes that scalar by a constant.
    ring = Ring(3)
    tally = [0, 0, 0]
    cross = []
    for a, b, h, t in product(range(3), repeat=4):
        w = (t + a*h + 2*a*b) % 3
        v = (t + a*h) % 3
        tally[w] += 1
        cross.append(ring.root(w-v))
    assert tally == [27, 27, 27]
    assert scale(3, total(cross)) == (len(cross), 0)
    assert total(cross) != (len(cross), 0)
    print("one-reading=%s shared-cross=%s illicit-joint-deletion=1" %
          (tally, Fraction(total(cross)[0], len(cross))))


def test_intersections():
    # Distinct tests may continue the same positive prefix differently.
    parent, left, right = {(0,)}, {(0, 0)}, {(0, 1)}
    assert {x[:1] for x in left} == parent == {x[:1] for x in right}
    assert len(left) == len(parent) == len(right)
    assert len(left & right) == 0 < len(parent)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test_lifts()
    test_four(2)
    test_four(3)
    test_deletion()
    test_intersections()
    print("PASS lifts, common signed shifts, mixed second moments and negative controls")

