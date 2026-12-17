"""Finite, nonessential controls for random placement and symmetry."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def projected(d):
    # Two ordered candidate groups of size two. The first is retained.
    # Only its 2d contact bits to the d possible omitted sites enter.
    # At the terminal end the 2x2 target matrix is a product of coin columns.
    tests = {((i*k, j*k), (i*l, j*l)) for i, j, k, l in product((0, 1), repeat=4)}
    assert len(tests) == 10
    possible = tuple(product((0, 1), repeat=2))
    count = Counter()
    sq = Counter()
    absolute = Counter()
    u = d*(d-1)
    total = 4**d
    for columns in product(possible, repeat=d):
        freq = Counter(columns)
        for test in tests:
            first, second = test
            ways = freq[first]*(freq[second] - int(first == second))
            count[test] += ways
            sq[test] += (16*ways-u)**2
            absolute[test] += abs(16*ways-u)
    tv = [F(absolute[t], 2*u*total) for t in tests]
    overlap = 1-F((d-2)*(d-3), u)
    for state, delta in zip(tests, tv):
        assert 16*count[state] == u*total
        mse = F(sq[state], total*u*u)
        assert 4*delta*delta <= mse <= 16**2 * overlap
    # Keeping both endpoints would reveal even one prescribed pair.
    assert F(15, 16) >= max(tv)
    print("d=%d patterns=%d TVmin=%s TVmax=%s" % (d, len(tests), min(tv), max(tv)))


def cut(n):
    # All sign choices for x,y, maximizing analytically over x for each y.
    # No conditioning on an independent coloring.
    edges = list(combinations(range(n), 2))
    ngraphs = 2**len(edges)
    c4sum = 0
    worst = 0
    signs = list(product((-1, 1), repeat=n))
    for bits in product((-1, 1), repeat=len(edges)):
        A = [[0]*n for _ in range(n)]
        for (i, j), b in zip(edges, bits):
            A[i][j] = A[j][i] = b
        value = max(sum(abs(sum(x*y for x, y in zip(v, row))) for row in A) for v in signs)
        c4 = sum(sum(x*y for x, y in zip(a, b))**2 for a in A for b in A)
        assert value**4 <= n**4 * c4
        c4sum += c4
        worst = max(worst, value)
    # Nonzero average products have one of i=i', j=j', with neither edge a loop.
    assert c4sum == ngraphs * n*(n-1)*(2*n-3)
    print("n=%d graphs=%d mean-C4=%s max-cut=%s" %
          (n, ngraphs, F(c4sum, ngraphs*n**4), F(worst, n**2)))


def times(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(v, w)) % 2 for w in zip(*b)) for v in a)


def rank(rows):
    basis = {}
    for r in rows:
        r = list(r)
        while any(r):
            i = r.index(1)
            if i not in basis:
                basis[i] = r
                break
            r = [a ^ b for a, b in zip(r, basis[i])]
    return len(basis)


def false_strict_symmetry():
    # H = F_2^2 plus its dual. Star is the adjoint for this hyperbolic pairing.
    pair = tuple(tuple(int(j == (i+2) % 4) for j in range(4)) for i in range(4))

    def star(m):
        return times(pair, times(tuple(zip(*m)), pair))

    def add(m, n):
        return tuple(tuple(x ^ y for x, y in zip(v, w)) for v, w in zip(m, n))

    def scalar(m):
        return m[0][3] ^ m[1][2]

    A = tuple(tuple(int(i == 0 and j == 3) for j in range(4)) for i in range(4))
    S = add(A, star(A))
    zero = add(A, A)
    assert S != zero and star(S) == S and scalar(S) == 0 and scalar(A) == 1
    assert all(times(x, y) == zero for x, y in product((A, star(A), S), repeat=2))
    witnesses = 0
    for entries in product((0, 1), repeat=16):
        X = tuple(entries[4*i:4*i+4] for i in range(4))
        if X == star(X):
            assert scalar(X) == 0
            witnesses += 1
    assert witnesses == 1024
    for n in (2, 4, 6, 8):
        # Upper triangle G=S, lower G=0. Delta_i=A. Every block of F is A.
        Q = [[add(S if i < j else (A if i == j else zero), A)
              for j in range(n)] for i in range(n)]
        assert all(Q[j][i] == star(Q[i][j]) for i, j in product(range(n), repeat=2))
        assert rank([[int(Q[i][j] == star(A)) for j in range(1, n, 2)]
                     for i in range(0, n, 2)]) == n//2
        extraction = [[scalar(v) for v in row] for row in Q]
        assert extraction == [[int(i != j) for i in range(n)] for j in range(n)]
        assert rank(extraction) == n
    print("PASS symmetry obstruction including all 1024 self-adjoint endomorphisms")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check requires assertions.")
    for size in range(2, 8):
        projected(size)
    for size in (2, 3, 4, 5):
        cut(size)
    false_strict_symmetry()
    print("PASS placement, cut and obstruction checks")

