"""Integer checks and rational projection diagnostics for E7.md. Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

if not __debug__:
    raise RuntimeError("Please leave assertions enabled.")

N = range(7)
edges = {(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6)}
C = tuple(tuple(2 if i == j else -int((min(i, j), max(i, j)) in edges)
                for j in N) for i in N)
unit = [tuple(int(i == j) for j in N) for i in N]
zero = (0,) * 7


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mat(x):
    return tuple(dot(row, x) for row in C)


def add(x, y, k=1):
    return tuple(a+k*b for a, b in zip(x, y))


def ref(i, x):
    return add(x, unit[i], -dot(C[i], x))


def det(a):
    if not a:
        return 1
    return sum((-1)**j * v * det([row[:j]+row[j+1:] for row in a[1:]])
               for j, v in enumerate(a[0]) if v)


assert [det([r[:i] for r in C[:i]]) for i in range(1, 8)] == [2, 4, 6, 5, 4, 3, 2]
assert sum(all(C[p[i]][p[j]] == C[i][j] for i in N for j in N)
           for p in permutations(N)) == 1
roots, todo = set(unit), list(unit)
while todo:
    a = todo.pop()
    for i in N:
        b = ref(i, a)
        if b not in roots:
            roots.add(b)
            todo.append(b)
pos = {a for a in roots if min(a) >= 0}
neg = {add(zero, a, -1) for a in pos}
assert len(pos) == 63 and pos | neg == roots and not pos & neg
assert all(dot(a, mat(a)) == 2 for a in roots)
for a in pos - set(unit):
    assert any(add(a, b, -1) in pos for b in unit)
for i in N:
    assert {a for a in pos if ref(i, a) in neg} == {unit[i]}
    assert {a for a in pos if sum(a)-a[i] == 0} == {unit[i]}
    assert {a for a in neg if sum(a)-a[i] == 0} == {add(zero, unit[i], -1)}
    assert all(dot(ref(i, a), mat(ref(i, b))) == dot(a, mat(b))
               for a in unit for b in unit)
    for j in N:
        assert (add(unit[i], unit[j]) in pos) == (C[i][j] == -1)

w = {a: a for a in roots}
for n in range(63):
    i = next(i for i in N if w[unit[i]] in pos)
    w = {a: w[ref(i, a)] for a in roots}
    assert sum(w[a] in neg for a in pos) == n+1
assert all(w[a] == add(zero, a, -1) for a in roots)
print("E7 integral tests OK. 126 roots, 7 off-node gradings, unique diagram action, length 63")


def multiply(a, b, p):
    return tuple(tuple(dot(row, col) % p for col in zip(*b)) for row in a)


def x(s, p):
    return ((1, 2*s % p, s*s % p), (0, 1, s % p), (0, 0, 1))


def y(s, p):
    return tuple(row[::-1] for row in x(s, p)[::-1])


for p in (3, 5, 7, 11, 13):
    for k in range(p):
        t = multiply(multiply(x(1, p), y(k, p), p), x(1, p), p)
        assert tuple(r[0] for r in t) == ((1+k)**2 % p, k*(1+k) % p, k*k % p)
        assert (t[0][0] == 0 and t[1][0] == 0) == (k == p-1)
        for s in range(1, p):
            for v in product(range(p), repeat=3):
                assert all((dot(row, v)-a) % p == 0 for row, a in zip(x(s, p), v)) == (v[1:] == (0, 0))
        # The intersections with a conjugate by a nonzero opposite parameter are trivial.
        X = {x(s, p) for s in range(p)}
        YX = {multiply(multiply(y(k, p), a, p), y(-k, p), p) for a in X}
        assert len(X & YX) == (p if not k else 1)
print("Rank-one tests OK over prime fields of orders 3, 5, 7, 11 and 13")


def solve(a, b):
    """Square rational solve by row reduction. Return None for a dependent row set."""
    rows = [list(map(F, row)) + [F(v)] for row, v in zip(a, b)]
    n = len(rows)
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        t = rows[j][j]
        rows[j] = [v/t for v in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = list(add(rows[i], rows[j], -rows[i][j]))
    return tuple(row[-1] for row in rows)


def optimum(rows):
    pts = []
    for k in range(min(len(rows), 7)+1):
        for sub in combinations(rows, k):
            gram = [[dot(r, mat(s)) for s in sub] for r in sub]
            co = solve(gram, [1]*k)
            if co is None:
                continue
            vec = zero
            for a, r in zip(co, sub):
                vec = add(vec, r, a)
            t = mat(vec)
            if all(dot(t, r) >= 1 for r in rows):
                pts.append((dot(t, vec), t, all(x >= 0 for x in co)))
    if not pts:
        return None
    best = min(x[0] for x in pts)
    assert len({t for v, t, _ in pts if v == best}) == 1
    # A nonnegative linear combination certifies the lower bound independently.
    assert any(v == best and cert for v, _, cert in pts)
    return min(pts)[:2]


assert optimum([]) == (0, zero)
assert optimum(unit)[1] == (1,)*7
assert optimum([zero]) is None
assert optimum([unit[0], add(zero, unit[0], -1)]) is None
for trial in ([unit[2]], [unit[1], unit[4]], sorted(pos)[::12],
              [add(unit[0], unit[2]), add(unit[1], unit[3]), unit[4], unit[3]],
              [add(alpha, alpha) for alpha in unit]):
    value, t = optimum(trial)
    for i in N:
        assert optimum([ref(i, a) for a in trial]) == (value, add(t, C[i], -t[i]))
print("Rational projection diagnostics OK. Feasible, infeasible, nonintegral and reflected tests")
