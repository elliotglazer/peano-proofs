"""Exact finite controls for the Fourier mask comparison and retained forms.

No imported data. All rank operations are over the stated prime fields.
Enumeration of finite group actions is by generators, not random sampling.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def transpose(a):
    return tuple(zip(*a))


def mm(a, b, p):
    t = transpose(b)
    return tuple(tuple(sum(x*y for x, y in zip(v, w)) % p for w in t) for v in a)


def eliminate(rows, p):
    out = []
    pivots = []
    for row in rows:
        a = list(row)
        for v, i in zip(out, pivots):
            a = [(x - a[i]*y) % p for x, y in zip(a, v)]
        i = next((i for i, x in enumerate(a) if x), None)
        if i is not None:
            out.append(tuple(x * pow(a[i], -1, p) % p for x in a))
            pivots.append(i)
    return tuple(out)


def inverse(a, p):
    n = len(a)
    b = eliminate([x + y for x, y in zip(a, eye(n))], p)
    assert len(b) == n
    lookup = []
    for i, row in reversed(list(enumerate(b))):
        j = next(j for j, x in enumerate(row) if x)
        for v, h in lookup:
            row = tuple((x - row[h]*y) % p for x, y in zip(row, v))
        lookup.append((row, j))
    lookup.sort(key=lambda z: z[1])
    result = tuple(row[n:] for row, _ in lookup)
    assert mm(a, result, p) == eye(n)
    return result


def stabilizer_generators(m, p, rows):
    retained = eliminate(rows, p)
    k = len(retained)
    R = eliminate(retained + eye(m), p)
    inv = inverse(R, p)
    gs = []
    for i in range(k, m):
        for j in range(m):
            if i == j and p == 2:
                continue
            G = [list(u) for u in eye(m)]
            G[i][j] += 1  # scaling by 2 is sufficient for p=3
            g = mm(mm(inv, G, p), R, p)
            assert mm(rows, g, p) == rows
            assert len(eliminate(g, p)) == m
            gs.append(g)
    return gs, k


def digits(v, p, size):
    out = []
    for i in range(size):
        v, r = divmod(v, p)
        out.append(r)
    assert v == 0
    return tuple(out)


def decode(v, p):
    z = 0
    for a in reversed(v):
        z = p*z + a
    return z


def plus(v, w, p):
    return tuple((a+b) % p for a, b in zip(v, w))


def permutation(a, p):
    """Action x -> sum x_i row_i of the full numerical column list."""
    n = len(a)
    arr = [0]
    for row in a:
        v = decode(row, p)
        if p == 2:
            arr = arr + [x ^ v for x in arr]
        else:
            arr = arr + [decode(plus(digits(x, p, n), tuple(t*y for y in row), p), p)
                         for t in range(1, p) for x in arr]
    assert sorted(arr) == list(range(p**n))
    return arr


def orbits(perm, number, seeds=None):
    seen = bytearray(number)
    for i in (range(number) if seeds is None else seeds):
        if seen[i]:
            continue
        seen[i] = 1
        found = [i]
        for x in found:
            for f in perm:
                y = f[x]
                if not seen[y]:
                    found.append(y)
                    seen[y] = 1
        yield found


class Array:
    def __init__(self, p, m, star):
        self.p, self.m, self.b, self.star = p, m, len(star), star
        assert mm(star, star, p) == eye(self.b)
        B = eye(self.b)
        self.diag = eliminate([plus(a, t, p) for a, t in zip(B, star)], p)
        self.fixed = [x for x in product(range(p), repeat=self.b) if self.conj(x) == x]
        self.rep = eliminate(self.diag + tuple(self.fixed), p)[len(self.diag):]
        self.table = {}
        for v in product(range(p), repeat=len(self.diag)):
            y = mm([v], self.diag, p)[0] if self.diag else (0,)*self.b
            self.table[y] = v
        self.pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
        self.dim = self.b*len(self.pairs) + m*len(self.diag)
        self.size = p ** self.dim
        self.basis = [self.unpack(v) for v in eye(self.dim)]
        assert [self.pack(y) for y in self.basis] == list(eye(self.dim))

    def conj(self, x):
        return mm([x], self.star, self.p)[0]

    def unpack(self, v):
        matrices = [[[0] * self.m for _ in range(self.m)] for __ in range(self.b)]
        l = 0
        for i, j in self.pairs:
            row = v[l:l+self.b]
            l += self.b
            for k, (x, y) in enumerate(zip(row, self.conj(row))):
                matrices[k][i][j], matrices[k][j][i] = x, y
        for i in range(self.m):
            d = len(self.diag)
            if d:
                y = mm([v[l:l+d]], self.diag, self.p)[0]
                l += d
                for k, z in enumerate(y):
                    matrices[k][i][i] = z
        assert l == self.dim
        return tuple(tuple(tuple(s) for s in B) for B in matrices)

    def pack(self, matrices):
        v = []
        for i, j in self.pairs:
            a = tuple(B[i][j] for B in matrices)
            assert self.conj(a) == tuple(B[j][i] for B in matrices)
            v.extend(a)
        for i in range(self.m):
            v.extend(self.table[tuple(B[i][i] for B in matrices)])
        return tuple(v)

    def action(self, g, Y):
        return tuple(mm(mm(transpose(g), B, self.p), g, self.p) for B in Y)

    def dual_scalar(self, test, a):
        # x^T M y = xi(x y^T a + y x^T a^*), by evaluation on basis pairs.
        conj = self.conj(a)
        result = []
        for x in eye(self.m):
            entries = []
            for y in eye(self.m):
                B = tuple(tuple(tuple((r*u*v + s*w*z) % self.p
                                      for v, z in zip(y, x)) for u, w in zip(x, y))
                          for r, s in zip(a, conj))
                entries.append(sum(t*u for t, u in zip(test, self.pack(B))) % self.p)
            result.append(tuple(entries))
        return tuple(result)

    def fix_lift(self, forms):
        # Representatives of a diagonal modulo {a + a*} in characteristic two.
        assert len(self.rep) == len(forms)
        return tuple(tuple(tuple(sum(y[t]*v[i]*v[j] for y, v in zip(self.rep, forms)) % self.p
                                for j in range(self.m)) for i in range(self.m))
                     for t in range(self.b))


def verify(p, m, star, matching, rows, tag):
    B = Array(p, m, star)
    gens, k = stabilizer_generators(m, p, rows)
    actions = [tuple(B.pack(B.action(g, Y)) for Y in B.basis) for g in gens]
    primal = [permutation(a, p) for a in actions]
    dual = [permutation(transpose(a), p) for a in actions]
    match = [B.b*B.pairs.index(pair)+l for pair in matching for l in range(B.b)]
    positions = [p**i for i in match]
    D = [sum(j*u for j, u in zip(ts, positions))
         for ts in product(range(p), repeat=len(positions))]
    sparse = set(D)
    factor = len(sparse)
    rhs = F(0)
    clipped_rank = [m]*len(matching)
    for orb in orbits(dual, B.size, D[1:]):
        part = sparse.intersection(orb)
        assert part
        rhs += F(len(part)**2, len(orb))
        for xi in part:
            test = digits(xi, p, B.dim)
            active = sum(any(test[i] for i in match[j:j+B.b])
                         for j in range(0, len(match), B.b))
            maxrank = 0
            for a in eye(B.b):
                M = B.dual_scalar(test, a)
                maxrank = max(maxrank, len(eliminate(M, p)))
                for g, dual_map in zip(gens, dual):
                    pulled = digits(dual_map[xi], p, B.dim)
                    C = B.dual_scalar(pulled, a)
                    assert C == mm(mm(g, M, p), transpose(g), p)
            assert maxrank*B.b >= active
            clipped_rank[active-1] = min(clipped_rank[active-1], maxrank)

    zero_mask = (0,) * len(match)
    other = tuple(1 + i % (p-1) for i in range(len(match)))
    chis = [F(0), F(0)]
    l1 = [F(0), F(0)]
    mass = [F(0), F(0)]
    for orb in orbits(primal, B.size):
        counts = Counter(tuple((x//v) % p for v in positions) for x in orb)
        a = counts[zero_mask]
        b = counts[other]
        for j, hits in enumerate([F(a), F(a+2*b, 3)]):
            prob = F(len(orb), B.size)
            density = hits*factor/len(orb)
            mass[j] += prob * density
            chis[j] += prob * (density-1)**2
            l1[j] += prob * abs(density-1)
    assert mass == [1, 1]
    assert chis[0] == rhs
    assert max(chis) <= rhs
    for j in (0, 1):
        assert l1[j]**2 <= chis[j]
    if len(rows) == 0:
        assert k == 0
    if k == m:
        assert rhs == factor-1 and not gens
    else:
        assert rhs < factor-1
        # Alternatively all free entries set to zero, violating conditional uniformity.
        assert (2*F(B.size-1, B.size))**2 > rhs or rhs > 1
    print("%s p=%d m=%d b=%d k=%d sparse=%d minrank=%s collision=%s TVs=(%s,%s)" %
          (tag, p, m, B.b, k, factor, clipped_rank, rhs, l1[0]/2, l1[1]/2))


def lifts():
    p, m = 2, 4
    star = ((1, 0, 0), (0, 0, 1), (0, 1, 0))
    B = Array(2, m, star)
    assert len(B.fixed) == 4 and len(B.diag) == 1 and len(B.rep) == 1
    not_fixed = False
    for row in product(range(2), repeat=m):
        g, _ = stabilizer_generators(m, p, (row,))
        Y = B.fix_lift([row])
        for a in g:
            assert B.action(a, Y) == Y
            not_fixed |= B.action(transpose(a), Y) != Y
            for y in B.basis:
                # Subtract the lift (in F_2, add it) before and after congruence.
                def add(z, w):
                    return tuple(tuple(plus(u, v, p) for u, v in zip(x, t)) for x, t in zip(z, w))
                assert add(B.action(a, add(y, Y)), Y) == B.action(a, y)
    assert not_fixed
    # A nonfixed diagonal in a swapped plane cannot be of the required form.
    bad = (0, 1, 0)
    assert bad not in B.fixed and bad not in B.table
    print("all 16 retained diagonal rows in dimension four pass, transpose-only error detected")


def nonmatching():
    # In even dimension with T=F_2 and *=identity the arrays are alternating.
    # Requiring the whole first row to vanish forces singularity permanently.
    for m in (2, 4, 6):
        B = Array(2, m, ((1,),))
        full = 0
        for v in product(range(2), repeat=B.dim):
            y = B.unpack(v)[0]
            invertible = len(eliminate(y, 2)) == m
            if not any(y[0]):
                assert not invertible
            full += int(invertible)
        proportion = F(full, B.size)
        predicted = F(1)
        for k in range(1, m, 2):
            predicted *= (1-F(1, 2**k))
        assert proportion == predicted > F(1, 3)
        print("star obstruction m=%d uniform invertibility=%s" % (m, proportion))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires assertions.")
    pair2 = [(0, 1)]
    pair4 = [(0, 3), (1, 2)]
    no = ()
    row = ((1, 0, 1, 1),)
    redundant = ((1, 1, 1, 1), (0, 1, 1, 1), (1, 0, 0, 0), (0, 0, 0, 0))
    verify(2, 4, ((1,),), pair4, no, "alternating")
    verify(2, 4, ((1,),), pair4[:1], row, "partial")
    verify(2, 4, ((0, 1), (1, 0)), pair4, redundant, "swapped")
    verify(3, 4, ((2,),), pair4, no, "skew")
    verify(3, 4, ((1,),), pair4, redundant, "symmetric")
    verify(3, 2, ((0, 1), (1, 0)), pair2, no, "swapped")
    verify(2, 4, ((1,),), pair4, eye(4), "all-fixed")
    lifts()
    nonmatching()
    print("PASS all orbit, collision, retained-form and adversarial checks")

