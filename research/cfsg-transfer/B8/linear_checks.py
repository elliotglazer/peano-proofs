"""Finite diagnostics for Linear.md, Python 3.10+ with assertions enabled."""
from itertools import combinations, permutations, product


def rank(rows):
    piv = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in piv:
                piv[i] = row
                break
            row ^= piv[i]
    return len(piv)


def affine_equations(m):
    # Coordinate bits of f(t_ij), with independent variables for the generators.
    ts = list(permutations(range(m), 2))
    f = {t: [1 << (m * i + j) for j in range(m)] for i, t in enumerate(ts)}

    def word(w):
        y = [0] * m
        for i, j in reversed(w):
            y[i] ^= y[j]
            y = [a ^ b for a, b in zip(y, f[i, j])]
        return y

    def add_rel(rows, lhs, rhs):
        rows.extend(a ^ b for a, b in zip(word(lhs), word(rhs)))

    rows = []
    for t in ts:
        add_rel(rows, [t,t], [])
    for t, u in product(ts, repeat=2):
        if t[0] != u[1] and t[1] != u[0]:
            add_rel(rows, [t,u], [u,t])
    for i,j,k in permutations(range(m),3):
        add_rel(rows, [(i,j),(j,k)], [(j,k),(i,k),(i,j)])
    dim = m * len(ts) - rank(rows)
    assert dim == m
    # The m translations themselves are independent solutions.
    sols = [sum(f[i,j][i] for i,j in ts if j == b) for b in range(m)]
    assert rank(sols) == m
    assert all((s & r).bit_count() % 2 == 0 for s in sols for r in rows)
    return dim


def triples(m):
    pts = list(range(1, 1 << m))
    planes = sorted({tuple(sorted((a,b,a^b))) for a,b in combinations(pts,2)})
    var = {p:1 << i for i,p in enumerate(planes)}

    def f(a,b):
        if not a or not b or a == b:
            return 0
        return var[tuple(sorted((a,b,a^b)))]

    def df(a,b,c):
        return f(a,b) ^ f(a^b,c) ^ f(b,c) ^ f(a,b^c)

    # Every independent triple must have the same discrepancy.
    independent = [df(a,b,c) for a,b,c in permutations(pts,3) if a ^ b ^ c]
    normal = independent[0]
    dim = len(planes) - rank(t ^ normal for t in independent)
    flips = [sum(v for p,v in var.items() if k in p) for k in pts]
    assert dim == rank(flips) == len(pts) - m
    assert all(not (v & r).bit_count() % 2 for v in flips for r in independent)
    assert df(2,4,8) ^ df(3,4,8) ^ df(1,6,8) ^ df(1,2,12) ^ df(1,2,4) == 0
    assert independent[0] != 0
    return len(planes), dim


def dot(a,b):
    return (a & b).bit_count() % 2


def geometry(n):
    # Point u represents all distinct rank-one additions I + u * linear form.
    pts = list(range(1,1 << n))
    u = 1
    a = [f for f in range(1 << n) if not dot(u,f)]
    assert len(a) == 2 ** (n - 1)
    labels = {}
    for v in pts[1:]:
        a0 = tuple(f for f in a if not dot(v,f))
        labels.setdefault(a0, []).append(v)
        assert len(a0) == 2 ** (n - 2)
        # At every other point there is exactly one transvection per nonzero center.
        for f in a0[1:]:
            assert f and not dot(u,f) and not dot(v,f)
            # Products of the two commuting transvections have center u+v.
            for t in range(n):
                z = 1 << t
                assert (z ^ (v * dot(z,f)) ^ (u * dot(z,f))) == (z ^ ((u ^ v) * dot(z,f)))
    assert len(labels) == 2 ** (n - 1) - 1
    assert all(len(pair) == 2 and pair[0] ^ pair[1] == u for pair in labels.values())
    assert set(pts[1:]) == {v for pair in labels.values() for v in pair}
    # The induced permutations are independent of the representative modulo u.
    assert all((x >> 1) ^ (y >> 1) == ((x ^ y) >> 1) for x,y in combinations(pts,2))
    print(f"GL_{n}(2): {len(pts)} points, {len(labels)} pairs over the base point")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    print("Affine translation dimensions", [affine_equations(n) for n in (4,5,6,8)])
    print("Triple plane counts and relabeling ranks", [triples(n) for n in (4,5)])
    geometry(7)
    geometry(8)
