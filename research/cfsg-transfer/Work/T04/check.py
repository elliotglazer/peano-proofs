"""T04. Coefficient and equation checks over F_3 for the seven-space.

Python 3.10+ standard library only. Run from this directory with no options.
All tuples of matrices are coefficient lists in increasing powers.
"""
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / 'B4/data/half-certificate.json'
DIGEST = '95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0'
R = range(7)


def require(test, msg):
    if not test:
        raise ValueError(msg)


def reject(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise AssertionError("accepted corrupted example")


def matrix(fn):
    return tuple(tuple(fn(i, j) % 3 for j in R) for i in R)


Z = matrix(lambda i, j: 0)
I = matrix(lambda i, j: i == j)
J = matrix(lambda i, j: i + j == 6)
B = matrix(lambda i, j: (i + j == 6) * (1, -1, 1, 1, 1, -1, 1)[i])


def sparse(entries):
    values = {(i, j): x for i, j, x in entries}
    require(len(values) == len(entries) and all(i in R and j in R for i, j in values),
            "bad sparse coordinates")
    return matrix(lambda i, j: values.get((i, j), 0))


def tr(A):
    return tuple(zip(*A))


def dot(seq):
    ans = I
    for A in seq:
        cols = tr(A)
        ans = matrix(lambda i, j: sum(x*y for x, y in zip(ans[i], cols[j])))
    return ans


def linear(seq):
    terms = list(seq)
    return matrix(lambda i, j: sum(c*A[i][j] for c, A in terms))


def at(P, c):
    return linear((c**k, A) for k, A in enumerate(P))


def coefficients(row):
    return {(s, i): tuple(sparse(A) for A in matrices)
            for s, i, *matrices in row['roots']}


def monomial(P):
    require(dot([P, tr(P)]) == I and all(sum(x != 0 for x in row) == 1 for row in P),
            "signed permutation")
    return tuple(next(i for i in R if P[i][j]) for j in R)


def conj(P, chart):
    monomial(P)
    return tuple(dot([P, A, tr(P)]) for A in chart)


def six(letters):
    n, m = [dot([at(letters[1, i], 1), at(letters[-1, i], -1), at(letters[1, i], 1)])
            for i in range(2)]
    s, l = letters[1, 0], letters[1, 1]
    alpha, beta = conj(m, s), conj(n, l)
    gamma, delta = conj(n, alpha), conj(m, beta)
    return n, m, [s, l, alpha, beta, gamma, delta]


def chart_input(row):
    require(row['n'] == 7 and row['p'] == 3 and row['exponents'] == [3, 1],
            "parameter row")
    require(row['weights'] == [[1, 0], [-1, 1], [2, -1], [0, 0], [-2, 1], [1, -1], [-1, 0]],
            "torus weights")
    A = coefficients(row)
    require(len(row['roots']) == len(A) == 4, "chart count")
    X = (I, sparse([(0, 1, 1), (2, 3, 2), (3, 4, 1), (5, 6, 1)]), sparse([(2, 4, 1)]))
    Y = (I, sparse([(1, 2, 1), (4, 5, 1)]), Z)
    require(A == {(1, 0): X, (1, 1): Y, (-1, 0): conj(J, X), (-1, 1): conj(J, Y)},
            "signed chart entries")
    return A


def wedge(word):
    entries = []
    for a, b in word.split():
        i, j = int(a), int(b)
        entries.extend([(i, j, 1), (j, i, -1)])
    return sparse(entries)


PAIRS = ((0, 1), (0, 2), (1, 4), (1, 5), (2, 5), (4, 6), (5, 6))


def project(A):
    return tuple((A[i][j] - (A[0][6] if k == 3 else 0)) % 3
                 for k, (i, j) in enumerate(PAIRS))


def graph_input(row):
    names = 'ABCDEFGIKLMNRS'
    words = ('01', '02', '03 12', '04 13', '05 23', '06 24', '14', '15 24',
             '16 34', '25', '26 35', '36 45', '46', '56')
    W = {n: wedge(w) for n, w in zip(names, words, strict=True)}
    require(len(row['basis']) == 14, "basis length")
    for A, (coords, image) in zip(W.values(), row['basis'], strict=True):
        require(A == sparse(coords), "graph domain")
        require(sparse(image) == matrix(lambda i, j: project(A)[i]*(j == 0)),
                "graph projection")
    for k, (i, j) in enumerate(PAIRS):
        lift = wedge(f"{i}{j}" + (' 24' if k == 3 else ''))
        require(lift in W.values() and project(lift) == I[k], "minor lift")
    return W


# The two displayed nonconstant columns of the hand calculation.
CHANGES = [
    {"D": [(1, 2, "C")], "F": [(1, 1, "E")],
     "G": [(1, 1, "D"), (2, 1, "C"), (3, 1, "B")],
     "I": [(1, 1, "E")],
     "K": [(1, 1, "F"), (1, 1, "I"), (2, 1, "E")],
     "N": [(1, 2, "M")],
     "R": [(1, 1, "N"), (2, 1, "M"), (3, 1, "L")]},
    {"B": [(1, 1, "A")], "E": [(1, 1, "D")], "F": [(1, 1, "G")],
     "I": [(1, 2, "G")], "L": [(1, 1, "I"), (2, 1, "G")],
     "M": [(1, 1, "K")], "S": [(1, 1, "R")]}
]


def bilinear(P, Q, A, d):
    return linear((1, dot([X, A, tr(Y)]))
                  for i, X in enumerate(P) for j, Y in enumerate(Q) if i + j == d)


def graphs(A, W, changes=CHANGES):
    pivots = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 4),
              (1, 5), (1, 6), (2, 5), (2, 6), (3, 6), (4, 6), (5, 6)]
    for k, X in enumerate(W.values()):
        require([X[i][j] for i, j in pivots] == [int(a == k) for a in range(14)],
                "basis pivots")
        Y = dot([J, X, J])
        require(linear([(-1, Y)]) in W.values(), "reversal stability")
        require(project(Y) == tuple(-x % 3 for x in reversed(project(X))),
                "quotient reversal")
    for (sign, node), P in A.items():
        rev = A[sign, 1 - node]
        e = (3, 1)[node]
        Q = tuple(tr(M) for M in P)
        for d in range(5):
            require(bilinear(Q, Q, B, d) == (B if d == 0 else Z), "form")
        for name, X in W.items():
            for d in range(7):
                Y = bilinear(P, P, X, d)
                require(Y == linear((Y[i][j], U) for (i, j), U in zip(pivots, W.values())),
                        "domain invariance")
                if sign == 1:
                    target = X if d == 0 else linear(
                        (c, W[n]) for k, c, n in changes[node].get(name, []) if k == d)
                    require(Y == target, "positive change table")
                M = rev[d // e] if d % e == 0 and d // e <= 2 else Z
                image = tuple(sum(x*y for x, y in zip(r, project(X))) % 3 for r in M)
                require(project(Y) == image, "half map action")


def w_check(A, Wts):
    n, m, U = six(A)
    require(monomial(n) == (1, 0, 4, 3, 2, 6, 5) and
            monomial(m) == (0, 2, 1, 3, 5, 4, 6), "node permutations")
    require([i for i in R if 2 in tr(n)[i]] == [0, 3, 5] and
            [i for i in R if 2 in tr(m)[i]] == [1, 4], "node signs")
    for i, x in enumerate((n, m)):
        require(dot([x, x]) == matrix(lambda j, k: (j == k)*(-1 if Wts[j][i] % 2 else 1)),
                "torus involution")
    w = dot([n, m]*3)
    require(w == dot([m, n]*3) == matrix(lambda i, j: (i + j == 6)*(-1)**i),
            "longest element")
    r, r_rev = dot([n, m]), dot([m, n])
    perms = {}
    for d in range(6):
        for e in range(2):
            X = dot([r]*d + [n]*e)
            Y = dot([r_rev]*d + [m]*e)
            perms[monomial(X)] = monomial(Y)
    fixed = [p for p in perms if perms[p] == p]
    require(len(perms) == 12 and len(set(perms.values())) == 12, "dihedral group")
    require(fixed == [tuple(R), tuple(reversed(R))], "fixed permutations")
    require({p[0] for p in perms} == set(R) - {3}, "orbit")
    for p in perms:
        require(all(p[6 - i] == 6 - p[i] for i in R), "opposite pairs")
    return n, m, w, U


def triangular(U, Wts):
    linear_support = [{(0, 1), (2, 3), (3, 4), (5, 6)},
                      {(1, 2), (4, 5)},
                      {(0, 2), (1, 3), (3, 5), (4, 6)},
                      {(0, 4), (2, 6)},
                      {(0, 3), (1, 4), (2, 5), (3, 6)},
                      {(0, 5), (1, 6)}]
    require(sum(map(len, linear_support)) == 18 and
            set.union(*linear_support) == {(i, j) for i in R for j in R if i < j and i + j != 6},
            "linear coverage")
    quadratic_support = [{(2, 4)}, set(), {(1, 5)}, set(), {(0, 6)}, set()]
    negative = [{(2, 3)}, set(), {(0, 2), (1, 3), (3, 5), (1, 5)},
                {(2, 6)}, {(3, 6)}, {(0, 5), (1, 6)}]
    w = [(2, -1), (-3, 2), (-1, 1), (3, -1), (1, 0), (0, 1)]
    height = [1, 1, 2, 4, 3, 5]
    for k, P in enumerate(U):
        require(P[0] == I, "constant matrix")
        for d, positions in enumerate((linear_support, quadratic_support), 1):
            require({(i, j) for i in R for j in R if P[d][i][j]} == positions[k],
                    "entry table")
            for i, j in positions[k]:
                require(P[d][i][j] == 1 + int((i, j) in negative[k]), "entry sign")
                require(j - i == d * height[k], "height")
                require(all(Wts[i][b] - Wts[j][b] == d * w[k][b] for b in (0, 1)),
                        "torus character")


def commuting(P, Q):
    for X in P:
        for Y in Q:
            require(dot([X, Y]) == dot([Y, X]), "commuting factors")


def factors(A, n, m, U, torus):
    for sign in (1, -1):
        for other in (1, -1):
            commuting(conj(m, A[sign, 0]), conj(n, A[other, 1]))
    commuting(U[4], U[5])
    require(dot([m, n, n, tr(m)]) == dot([n, m, m, tr(n)]) == torus,
            "common centre")
    col = [0, 2, 4, 6]
    signs = [1, -1, 1, 1]
    for eps in (1, -1):
        for node, c in enumerate((m, n)):
            P = conj(c, A[eps, node])
            for d in range(3):
                for i in range(4):
                    for j in range(4):
                        a, b = i % 2, i // 2
                        u, v = j % 2, j // 2
                        linear_entry = (b == v and u - a == eps) if node == 0 else (a == u and v - b == eps)
                        value = (int(i == j), int(linear_entry), 0)[d]
                        require(P[d][col[i]][col[j]] == (value*signs[i]*signs[j]) % 3,
                                "tensor block")


def pivots(U, w, t, d=1):
    u = dot([at(U[2], 1), at(U[3], 1)])
    v = dot([at(U[4], d), at(U[5], d)])
    require(u[0] == (1, 0, 2, 0, 1, 0, 1), "row u")
    require(tr(v)[6] == (1, 2, 0, 2, 0, 0, 1), "column v")
    require(dot([w, u, w])[6][0] == w[6][0] == 1 and
            dot([w, u, v, w])[6][0] == dot([w, t])[6][0] == 2,
            "opposite pivots")


def coordinate_test(n, m, w, U):
    require(dot([m, n, tr(m), n, m, tr(n)]) == w, "projective interchange")
    # Distinct indeterminates z, Z, A, B, C, D in split order.
    # Store the monomial as the indices of its factors with repetitions.
    expected = {
        (0, 2): {(0, 1): 1, (2,): 2}, (1, 3): {(2,): 2},
        (0, 3): {(4,): 1, (0, 2): 2}, (5, 6): {(0,): 1},
        (4, 6): {(2,): 1}, (3, 6): {(0, 2): 1, (4,): 2},
        (2, 3): {(0,): 2},
    }
    terms = {ij: {} for ij in expected}
    for ds in product(*(range(3 if P[2] != Z else 2) for P in U)):
        key = tuple(i for i, d in enumerate(ds) for _ in range(d))
        M = dot([P[d] for P, d in zip(U, ds, strict=True)])
        for i, j in terms:
            if M[i][j]:
                terms[i, j][key] = M[i][j]
    require(terms == expected, "upper coordinate entries")
    # Independent r and R in w x_gamma(-1) x_delta(-1) x_alpha(-r) x_beta(-R).
    v = dot([w, at(U[4], -1), at(U[5], -1)])
    target = {(0, 0): (1, 0, 0, 2, 0, 2, 1), (1, 0): (0, 0, 2, 0, 0, 2, 0),
              (0, 1): (0, 0, 0, 0, 1, 0, 0), (1, 1): (0, 0, 0, 0, 0, 0, 1)}
    for i, j in product(range(3), repeat=2):
        M = dot([v, U[2][i], U[3][j]])
        column = tuple(((-1)**(i+j)*M[k][6]) % 3 for k in R)
        require(column == target.get((i, j), (0,)*7), "exchange column")


def main():
    raw = DATA.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "coefficient source")
    data = json.loads(raw)
    require(data["revision"] == "8da081f38942c3b2b4930ac863f772106d6ef9d8", "revision")
    row = data["G2"]
    A, W = chart_input(row), graph_input(row)
    graphs(A, W)
    print("G2 F3 signed charts 4, basis pairs 14, degrees 0..6, lifts 7")
    print("form, graph, change table, reversal, quotient PASS")
    weights = row['weights']
    n, m, w, U = w_check(A, weights)
    triangular(U, weights)
    print("dihedral permutations 12, fixed 2, positive letters 6, nonopposite entries 18")
    t = dot([n, n, m, m])
    require(t == matrix(lambda i, j: (i == j)*(-1)**(i+1)), "torus centre")
    factors(A, n, m, U, t)
    pivots(U, w, t)
    print("commuting factors, tensor block, common involution, pivots 1 -1 PASS")
    coordinate_test(n, m, w, U)
    print("upper coordinates and exchange column, formal coefficients PASS")
    bad = deepcopy(row)
    bad['roots'][2][3][1][2] = 1
    reject(chart_input, bad)
    reject(graphs, coefficients(bad), W)
    bad = deepcopy(row)
    bad['basis'][5][1][0][2] = 1
    reject(graph_input, bad)
    bad = deepcopy(CHANGES)
    bad[0]['G'] = bad[0]['G'][:-1]
    reject(graphs, A, W, bad)
    reject(triangular, U[:2] + [U[3], U[2]] + U[4:], weights)
    reject(triangular, U[:5] + [(I, linear([(-1, U[5][1])]), Z)], weights)
    reject(factors, A, n, m, U, I)
    reject(pivots, U, w, t, 0)
    reject(coordinate_test, n, m, w, U[:2]+[U[3], U[2]]+U[4:])
    print("negative controls 9 PASS")


if __name__ == '__main__':
    main()
