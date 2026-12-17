"""Exact modular checks for CP-C1. Run under Python 3 with assertions on."""
from itertools import combinations, product

if not __debug__:
    raise SystemExit("requires assertions")


def transpose(a):
    return [list(row) for row in zip(*a)]


def linear(a, b, p, sign=1):
    return [[(x + sign*y) % p for x, y in zip(row, other)]
            for row, other in zip(a, b)]


def multiply(a, b, p):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) % p for col in bt] for row in a]


def chain(p, a, *args):
    for b in args:
        a = multiply(a, b, p)
    return a


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def echelon(a, p):
    r, cols, a = 0, [], [list(row) for row in a]
    for j in range(len(a[0])):
        k = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        inv = pow(a[r][j], -1, p)
        a[r] = [(inv*x) % p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                a[i] = [(x-a[i][j]*y) % p for x, y in zip(a[i], a[r])]
        r += 1
        cols.append(j)
    return cols, a


def rank(a, p):
    return len(echelon(a, p)[0])


def pseudo(m, p):
    # Symmetric generalized inverse, supported on independent columns.
    pivots, _ = echelon(m, p)
    n, r = len(m), len(pivots)
    x = [[0]*n for _ in range(n)]
    if r:
        h = [[m[i][j] for j in pivots] for i in pivots]
        ix, inverse = echelon([row+e for row, e in zip(h, eye(r))], p)
        assert ix == list(range(r))
        for i, k in enumerate(pivots):
            for j, l in enumerate(pivots):
                x[k][l] = inverse[i][j+r]
    assert chain(p, m, x, m) == m and transpose(x) == x
    return x


def symmetric(d, p):
    indices = [(i, j) for i in range(d) for j in range(i, d)]
    for entries in product(range(p), repeat=len(indices)):
        m = [[0]*d for _ in range(d)]
        for (i, j), z in zip(indices, entries):
            m[i][j] = m[j][i] = z
        yield m


def updates(p):
    # Two sites, hyperbolic B per site. Toggle the only pair.
    b = [eye(4)[i ^ 1] for i in range(4)]
    e = [eye(4)[i ^ 2] for i in range(4)]
    counts = [0, 0, 0]
    for k in range(1, 5 if p == 2 else 4):
        for subset in combinations(range(4), k):
            u = transpose([eye(4)[i] for i in subset])
            ub = multiply(transpose(u), b, p)
            edge = chain(p, ub, e, u)
            for m in symmetric(k, p):
                mp = linear(m, edge, p)

                def q_of(a):
                    v = chain(p, u, pseudo(a, p), ub)
                    return [[(-x) % p for x in row] for row in v]

                q, qp = q_of(m), q_of(mp)
                assert multiply(b, q, p) == multiply(transpose(q), b, p)
                bound = 2*k-rank(m, p)-rank(mp, p)
                difference = linear(qp, q, p, -1)
                for first, second in ((q, qp), (qp, q)):
                    update = chain(p, first, e, second)
                    assert rank(linear(difference, update, p, -1), p) <= bound
                    counts[0] += 1
                    counts[1] += int(bound == 0)
                    counts[2] += int(rank(linear(difference, update, p), p) > bound)
    assert counts[0] > counts[1] > 0 and (counts[2] > 0) == (p != 2)
    print("CP-C1a", p, "updates, exact nonsingular, wrong-sign rejected", *counts)


def bad_lift():
    # Hyperbolic adjoint on M_2(F_2), T=span(I), D=diag(1,0).
    # Off-diagonal D above, D*=D+I below. Diagonal zero.
    # Decomposition D everywhere (rank 1), plus D on the diagonal
    # and I below. Trace kills every self-adjoint block over F_2.
    b = [[0, 1], [1, 0]]
    d = [[1, 0], [0, 0]]
    ds = chain(2, b, transpose(d), b)
    assert ds == linear(d, eye(2), 2) and ds != d
    for a, c, x, y in product(range(2), repeat=4):
        block = [[a, c], [x, y]]
        if chain(2, b, transpose(block), b) == block:
            assert (a+y) % 2 == 0
    ranks = []
    for n in (5, 8, 9, 12):
        traced = [[int(i != j) for i in range(n)] for j in range(n)]
        ranks.append(rank(traced, 2))
        assert ranks[-1] == n - n % 2
    print("CP-C1b false self-adjoint lifting rejected, trace ranks", *ranks)


def joint(p):
    # T is two simultaneous copies of an upper triangular algebra.
    # It has zero middle diagonal, and * is antidiagonal transpose.
    def unit(i, j):
        a = [[0]*3 for _ in range(3)]
        a[i][j] = 1
        return a

    support = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    basis = [(unit(*ij), unit(*ij)) for ij in support]
    z = [[0]*3 for _ in range(3)]

    def tested(x, y):
        return tuple(multiply(v, w, p) for v, w in zip(x, y))

    def tests(x):
        a, b = x
        outside = [a[i][j] for i, j in product(range(3), repeat=2)
                   if (i, j) not in support]
        agreement = [(a[i][j]-b[i][j]) % p for i, j in product(range(3), repeat=2)]
        return outside + agreement

    for x, y in product(basis, repeat=2):
        assert not any(tests(tested(x, y)))
    for x in basis:
        adjoint = tuple([list(reversed(row)) for row in reversed(transpose(v))] for v in x)
        assert not any(tests(adjoint))
    for x in product(range(p), repeat=3):
        if any(x):
            assert any(any(row[0] for row in multiply(a, transpose([x]), p)) for a, _ in basis)

    def kinds(d):
        return (any(any(tests(tested(d, b))) for b in basis),
                any(any(tests(tested(b, d))) for b in basis))

    d1 = (unit(2, 1), unit(2, 1))
    d2 = (unit(1, 0), unit(1, 0))
    d3 = (eye(3), z)
    assert kinds(d1) == (False, True)
    assert kinds(d2) == (True, False)
    assert kinds(d3) == (True, True)     # each word alone misses this
    assert kinds((eye(3), eye(3))) == (False, False)

    # Matched slots j -> j xor 1. Columns span T^t with codimension l.
    # Restrict independent functionals, allowing dependent observed columns.
    count = 0
    for t in (4, 6, 8):
        defects = [d1, d2, d3, (eye(3), eye(3))] * 2
        for side in (0, 1):
            full = [[[0]*(t*len(basis)) for _ in range(t)]
                    for _ in range(len(tests(d1)))]
            for j in range(t):
                for r, v in enumerate(basis):
                    x = tested(defects[j], v) if side == 0 else tested(v, defects[j])
                    for f, k in enumerate(tests(x)):
                        full[f][j][(j ^ 1)*len(basis)+r] = k
            for matrix in full:
                hits = sum(int(any(row)) for row in matrix)
                assert rank(matrix, p) == hits
                for l in [0, 1, 3]:
                    q = t*len(basis)
                    inputs = [[(int(i == j) + int(i >= q-l)*(i+2*j+1)) % p
                               for j in range(q-l)] for i in range(q)]
                    assert rank(inputs, p) == q-l
                    observed = multiply(matrix, inputs, p)
                    assert hits-l <= rank(observed, p) <= hits
                    count += 1
    print("CP-C1c", p, "joint rank tests", count, "both one-sided errors and joint error detected")


def nonalgebra(p):
    # T=span(E12,E23) is closed under * but misses E13.
    # f=entry 13 detects the whole matched bilinear product.
    for t in (4, 6, 10):
        pairing = [[int(i % 2 == 0 and j == 2*((i//2) ^ 1)+1)
                    for j in range(2*t)] for i in range(2*t)]
        assert rank(pairing, p) == t
        for r, s in product(range(3), repeat=2):
            left = [row[s:] for row in pairing[r:]]
            assert rank(left, p) >= t-r-s
    print("CP-C1d", p, "nonalgebra detected by ranks 4 6 10")


if __name__ == "__main__":
    bad_lift()
    for prime in (2, 3):
        updates(prime)
        joint(prime)
        nonalgebra(prime)

