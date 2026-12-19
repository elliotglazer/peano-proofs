"""Finite sanity checks for LF and LE. Run with Python 3 and assertions."""

from collections import Counter
from itertools import product


def odd_prime(p):
    """PGL matrices with first nonzero entry one, inner group by determinant."""
    elements = [(0,) * i + (1,) + rest
                for i in range(4)
                for rest in product(range(p), repeat=3 - i)]
    det = {(a, b, c, d): (a*d - b*c) % p for a, b, c, d in elements}
    g = {t for t in elements if det[t]}
    s = {t for t in g if pow(det[t], (p-1)//2, p) == 1}
    assert len(g) == p * (p*p - 1) == 2 * len(s)

    def mul(x, y):
        a, b, c, d = x
        e, f, h, k = y
        z = (a*e + b*h, a*f + b*k, c*e + d*h, c*f + d*k)
        inv = pow(next(t % p for t in z if t % p), -1, p)
        return tuple((inv*t) % p for t in z)

    invol = {x for x in g if (x[0] + x[3]) % p == 0}
    a = min(s & invol)
    ca = {x for x in s if mul(x, a) == mul(a, x)}
    bs = {b for b in invol - {a} if mul(b, a) == mul(a, b)}
    assert len(ca) == p - (1 if p % 4 == 1 else -1)
    outcomes = Counter()
    for b in bs:
        cb = {x for x in s if mul(x, b) == mul(b, x)}
        # Alternate right multiplication by the two full fixed subgroups.
        reached = set(ca)
        fringe = set(ca)
        for i in range(len(s)):
            if not fringe or reached == s:
                break
            group = cb if i % 2 == 0 else ca
            fringe = {mul(x, y) for x in fringe for y in group} - reached
            reached |= fringe
        outcomes[(b in s, len(reached))] += 1
        if p >= 11:
            assert reached == s
        if p == 7 and reached != s:
            assert len(reached) == 24
            cboth = {x for x in g if all(mul(x, y) == mul(y, x)
                                         for y in reached)}
            assert len(cboth) == 1
            assert len(reached & invol) == 9
            assert len(s & invol) == 21
            assert len({x for x in ca if mul(b, x) != mul(x, b)}) > 0
    print("odd q", p, "inner b?, generated size, count",
          sorted((i, size, n) for (i, size), n in outcomes.items()))


def binary(f):
    # Irreducible polynomials at degrees 2,3,4,6.
    mod = {2: 7, 3: 11, 4: 19, 6: 67}[f]
    q = 1 << f
    k = range(q)

    def field_mul(a, b):
        x = 0
        while b:
            if b & 1:
                x ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= mod
        return x

    m = [[field_mul(x, y) for y in k] for x in k]
    assert all(sorted(m[x]) == list(k) for x in k if x)
    assert all(m[x][y] == m[y][x] for x, y in product(k, repeat=2))
    for x, y in product(k, repeat=2):
        for z in k:
            assert m[m[x][y]][z] == m[x][m[y][z]]
            assert m[x][y ^ z] == m[x][y] ^ m[x][z]
    assert (2**(f-1) + 2**(f-2) < q-1) == (q > 4)
    if f % 2 == 0:
        r = 1 << (f // 2)
        sigma = list(k)
        for _ in range(f // 2):
            sigma = [m[x][x] for x in sigma]
        fixed = {x for x in k if sigma[x] == x}
        assert len(fixed) == r
        assert {x ^ sigma[x] for x in k} == fixed
    if f <= 4:
        # Every binary subspace containing 1, not just the proper subfields.
        todo = [frozenset((0, 1))]
        seen = set(todo)
        shapes = Counter()
        for a in todo:
            for x in k:
                b = a | frozenset(y ^ x for y in a)
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
            h = len(a)
            if h <= 2:
                continue
            graphs = [{(x, m[c][x]) for x in a if x} for c in k]
            assert len(set.union(*graphs)) == q*(h - 1)
            for gamma in k:
                singular = {(u, x) for u, x in product(a, k)
                            if not m[gamma ^ u][x]}
                assert len(singular) == h + (q-1 if gamma in a else 0)
                if gamma and gamma in a:
                    assert (0, 1) not in singular
                    assert all((0, x ^ y) not in singular
                               for x in k for y in k if x != y)
                shapes[(h, gamma == 0, gamma in a)] += 1
        print("additive q", q, "subspaces", len(seen)-1,
              "square maps", sum(shapes.values()))
    for kind in ([1, 2, 3] if f % 2 == 0 else [2]):
        field = sigma if kind & 1 else list(k)
        swap = bool(kind & 2)
        # Compare fixed triples with involutions in the corresponding coset.
        fix = inv = noncentral_fixed_involutions = 0
        for u, x, v in product(k, repeat=3):
            u1, x1, v1 = field[u], field[x], field[v]
            if swap:
                u1, x1 = x1, u1
                v1 ^= m[u1][x1]
            if (u, x, v) == (u1, x1, v1):
                fix += 1
                if (u or x) and not m[u][x]:
                    noncentral_fixed_involutions += 1
            inv += int(u == u1 and x == x1 and (v ^ v1) == m[x][u1])
        assert inv * fix == q**3
        assert fix == (q if kind == 2 else r**3)
        assert (noncentral_fixed_involutions > 0) == (kind == 1)
        if swap:
            b = q if kind == 2 else r
            assert (b*b//2 > b) == (kind == 2 or q > 4)
        print("exchange q", q, "field/swap bits", kind,
              "centralizer", fix, "coset involutions", inv)


def inequalities():
    for f in range(3, 257):
        q = 1 << f
        assert 2**(f-1) > f and f+2 < 2*f
        for d in range(1, f):
            s = 1 << d
            if (q-1) % (s-1):
                continue
            assert s*((q-1)//(s-1)) > q
            assert (q//s-1) % (s-1) == 0
            assert ((q//s-1)//(s-1)) % 2
        if not f % 2:
            assert f <= 1 << (f // 2)
    print("inequality exponents 3..256")


if __name__ == "__main__":
    for p0 in (5, 7, 11, 13, 17, 19):
        odd_prime(p0)
    for f0 in (2, 3, 4, 6):
        binary(f0)
    inequalities()
