"""Finite checks of individual identities in 22.1, 22.9--17. Python 3.10+."""
from itertools import combinations, product
from pathlib import Path
import re


def table(poly):
    """Multiplication in the binary polynomial basis modulo a monic polynomial."""
    q = 1 << (poly.bit_length() - 1)

    def mult(x, y):
        t = 0
        while x:
            if x & 1:
                t ^= y
            x >>= 1
            y <<= 1
            if y >= q:
                y ^= poly
        return t

    m = [[mult(x, y) for y in range(q)] for x in range(q)]
    assert all(len(set(row)) == q for row in m[1:])
    return m


def field_tests():
    planes = 0
    escape = 0
    for poly in (0b11, 0b111, 0b1011, 0b10011, 0b100101):
        m = table(poly)
        q = len(m)
        root = {m[x][x]: x for x in range(q)}
        assert len(root) == q
        # The two maximal square-zero axes, including their common origin.
        singular = {(x, t) for x, t in product(range(q), repeat=2) if not m[x][t]}
        assert len(singular) == 2 * q - 1
        assert all(not x or not t for x, t in singular)
        for c in range(1, q):
            r = m[c].index(1)
            for x, y in product(range(q), repeat=2):
                X = x ^ m[c][y]
                Y = y ^ m[r][X]
                X ^= m[c][Y]
                assert (X, Y) == (m[c][y], m[r][x])
                planes += 1
        if q == 2:
            continue
        for a in range(1, q):
            f = [m[root[t]][a] for t in range(q)]
            for x, y in product(range(q), repeat=2):
                assert f[x ^ y] == (f[x] ^ f[y])
                assert f[m[m[x][x]][y]] == m[x][f[y]]
                # An upper adjustment followed by a nontrivial lower fixer.
                X = x or next((m[t][y] ^ f[t] for t in range(q)
                               if m[t][y] ^ f[t]), 0)
                assert X
                s = m[X].index(a)
                t = m[s][s]
                assert t and m[t][X] == f[t]
                escape += 1
        # A plain linear cocycle fails the required torus covariance.
        assert any(m[x][x] != x for x in range(q))
    print(f"22.12, 22.14: {planes} Weyl actions, {escape} escaping stabilizers")


def rotation_tests():
    def plane(x, y):
        return frozenset((x, y, x ^ y))

    even = [a for a in range(1, 16) if a.bit_count() % 2 == 0]
    spans = {plane(x, y) for x, y in combinations(even, 2) if (x | y) == 15}
    assert len(spans) == 3
    assert all(sorted(x.bit_count() for x in P) == [2, 2, 4] for P in spans)
    assert sorted(x.bit_count() for x in plane(3, 5)) != [2, 2, 4]
    # Multiplication by a fifth root in F16, involution x -> x^4.
    m = table(0b10011)
    g = next(x for x in range(2, 16) if m[m[m[x][x]][m[x][x]]][x] == 1)
    h = g ^ m[g].index(1)
    fixed = [x for x in range(16) if m[m[x][x]][m[x][x]] == x]
    assert len(fixed) == 4 and m[h][h] ^ h == 1
    for x in fixed[1:]:
        assert {x, m[h][x], m[m[h][h]][x]} == set(fixed[1:])
        assert m[g][m[h][x]] == m[m[g][g]][x] ^ x
    print("22.9: three full-support planes, order-five transport cycle verified")


def ratio_tests():
    m = table(0b111)
    V = list(product(range(4), repeat=2))

    def action(a, square):
        # The negative control omits the off-diagonal term.
        return {v: (m[a][v[0]] ^ (m[m[a][a]][v[1]] if square else 0),
                    m[a][v[1]]) for v in V}

    def common(w, square):
        A = [action(a, square) for a in range(4)]
        inv = {y: x for x, y in A[1].items()}
        assert len(inv) == len(V)
        C = {x: inv[A[w][x]] for x in V}
        return all(A[m[w][a]][v] == A[a][C[v]]
                   for v in V for a in range(4))

    for w in (2, 3):
        assert not common(w, True)
        assert common(w, False)
    assert common(1, True)
    print("22.11: both parameter cycles excluded, diagonal and identity controls pass")


def projective_signs():
    count = 0
    for p in (5, 7, 11, 13, 17, 19):
        V = list(product(range(p), repeat=2))
        for a, b in product((-1, 1), repeat=2):
            for x, y in V:
                X, Y = a * x % p, b * y % p
                if (x * Y - y * X) % p == 0:
                    continue
                line = [(s, t) for s, t in V
                        if ((x - X) * s + (y - Y) * t) % p == 0]
                assert len(line) == p
                assert all((x*s + y*t) % p != 0 for s, t in line[1:])
                count += 1
    # A codimension-one subspace and its invertible image meet if dim >= 3.
    for r in range(3, 7):
        for a, b in combinations(range(1, 1 << r), 2):
            assert any(not ((x & a).bit_count() % 2 or (x & b).bit_count() % 2)
                       for x in range(1, 1 << r))
    assert not any(not ((x & 1).bit_count() % 2 or (x & 2).bit_count() % 2)
                   for x in range(1, 4))
    print(f"22.15: {count} independent weight pairs, binary hyperplanes at ranks 3--6")


def rank_tests():
    bounds = []
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        m = next(i for i in range(1, p) if pow(2, i, p) in (1, p-1))
        assert m >= 2 and ((m == 2) == (p == 5))
        for r in (2, 3):
            for d in range(1, r+1):
                for f in range(1, d+1):
                    if not d % f and 2*m*r <= 2*d+3*f:
                        bounds.append((p, r, f, d))
        for c in range(1, 4):
            for f in range(1, c+1):
                if m*c <= (f if f == 1 else 2*f):
                    assert p == 5 and c == f and f in (2, 3)
    assert bounds == [(5, 2, 2, 2), (5, 3, 3, 3)]
    assert 2*2*2 <= 2*3+3  # The rank-two bound d <= 2 is needed.
    print(f"22.12, 22.14, 22.15: surviving small tuples (p,r,f,d) {bounds}")


def lift_tests():
    tests = 0
    for p in (5, 7, 11, 13):
        for e in (1, 2, 3):
            M = p**e
            for k in range(p if e > 1 else 1):
                a = 1 + k*p**(e-1)
                assert sum(pow(a, i, M) for i in range(p)) % M == p % M
                tests += 1
        # Two opposite elementary groups generate the determinant-one group.
        generators = [(1, 1, 0, 1), (1, 0, 1, 1)]
        found = {(1, 0, 0, 1)}
        queue = list(found)
        for a, b, c, d in queue:
            for x, y, z, t in generators:
                v = ((a*x+b*z) % p, (a*y+b*t) % p,
                     (c*x+d*z) % p, (c*y+d*t) % p)
                if v not in found:
                    found.add(v)
                    queue.append(v)
        assert len(found) == p*(p*p-1)
        assert len({(1, i, 0, 1) for i in range(p)}) < len(found)
    print(f"22.15, 22.17: {tests} power sums and four determinant-one closures")


def sources():
    here = Path(__file__).resolve().parent
    docs = sorted(here.glob("*.md"))
    n = 0
    for f in docs:
        t = f.read_text(encoding="utf-8")
        assert all(line.rstrip() == line for line in t.splitlines()), f.name
        assert not t.count("$") % 2, f.name
        assert not sum(line.strip() == "$$" for line in t.splitlines()) % 2, f.name
        for url in re.findall(r"\]\(([^)]+)\)", t):
            if url.startswith(("https://", "#")):
                continue
            assert (here / url.split("#", 1)[0]).is_file(), (f.name, url)
            n += 1
    print(f"Editorial checks: {len(docs)} Markdown files and {n} local file links")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization so the checks execute.")
    field_tests()
    rotation_tests()
    ratio_tests()
    projective_signs()
    rank_tests()
    lift_tests()
    sources()
