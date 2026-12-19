"""Finite diagnostics for WeakUnitary.md. Python 3.10+, no dependencies."""
from itertools import combinations, product
from collections import Counter
from random import Random
from unitary_checks import M, h, trace, add, scale, polar_line


def pfaffian(a, inds):
    if not inds:
        return 1
    t = 0
    for j in range(1, len(inds)):
        t ^= a[inds[0]][inds[j]] & pfaffian(a, inds[1:j] + inds[j+1:])
    return t


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def degree_checks():
    rng = Random(81)
    for n in (6, 8, 10):
        def alt():
            a = [[0] * n for _ in range(n)]
            for i, j in combinations(range(n), 2):
                a[i][j] = a[j][i] = rng.randrange(2)
            return a
        mats = [alt() for _ in range(n)]
        bits = []
        for v in range(1 << (n - 1)):
            bit = sum(((v >> j) & (v >> (j+1))) & 1 for j in range(0, n-2, 2)) % 2
            t = v | (bit << (n-1))
            a = [[sum(((t >> k) & 1) * m[i][j] for k, m in enumerate(mats)) % 2
                  for j in range(n)] for i in range(n)]
            p = pfaffian(a, list(range(n)))
            assert p == (rank([sum(b << j for j, b in enumerate(row)) for row in a]) == n)
            bits.append(p)
        for i in range(n - 1):
            for v in range(1 << (n-1)):
                if v >> i & 1:
                    bits[v] ^= bits[v ^ (1 << i)]
        assert all(v.bit_count() <= n // 2 + 1 for v, b in enumerate(bits) if b)
        assert bits[-1] == 0
    print("Alternating determinant and binary degree through n=10")


def five_points():
    v = tuple(product(range(4), repeat=3))
    for b in v:
        c = scale(2, b)
        assert h(b,b) == h(c,c) == h(add(b,c), add(b,c))
        for a in v:
            def beta(u):
                return (trace[h(u,b)], trace[h(u,c)])
            i, j = beta(a)
            assert beta(scale(2, a)) == (i ^ j, i)
            assert (i ^ j) == trace[h(a, add(b, c))]
    print("Three isometries and field-linear evaluation on the residual six-space")


def planes():
    # Hyperbolic pair in positions 0 and 4, orthonormal positions 1,2,3.
    def gram(u,v):
        return h(u,(v[4],v[1],v[2],v[3],v[0]))
    vs = [v for v in product(range(4), repeat=5) if any(v) and not gram(v,v)]
    lines = {polar_line(x) for x in vs}
    assert len(vs) == 495 and len(lines) == 165
    counts = Counter()
    paired = Counter()
    for a,b in combinations(vs,2):
        if trace[gram(a,b)] or not b < add(a,b):
            continue
        kind = "line" if polar_line(a) == polar_line(b) else gram(a,b)
        counts[kind] += 1
        r = len({0,a[-1],b[-1],a[-1]^b[-1]}).bit_length() - 1
        paired[r] += 1
        if kind != "line":
            assert any(gram(a,l) and gram(b,l) and gram(a,l)!=gram(b,l) for l in lines)
        if r == 1:
            f,u = (a,b) if a[-1] else (b,a)
            if u[-1]:
                u = add(f,u)
            assert not u[-1] and f[-1]
            if any(u[1:4]):
                # A unitary radical translate sends u to u+ce with f pairing to one.
                assert any(trace[M[M[f[-1]][f[-1]]][h(u[1:4],c)]]
                           for c in product(range(4),repeat=3))
    assert counts["line"] == len(lines) and all(counts[i] for i in (0,1))
    assert paired[2] == 8192
    print("Singular planes at width five", dict(counts), "pairing ranks", dict(paired))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    degree_checks()
    five_points()
    planes()
