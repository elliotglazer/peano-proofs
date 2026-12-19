"""Finite checks for the projection matrix and the Frobenius layers. No library fields."""
from itertools import product

assert __debug__


def mul(f, g):
    # In F2[T], a polynomial is a bit string, low bit first.
    a = 0
    while g:
        if g & 1:
            a ^= f
        f <<= 1
        g >>= 1
    return a


def rem(f, g):
    while f.bit_length() >= g.bit_length():
        f ^= g << (f.bit_length() - g.bit_length())
    return f


def span(vectors):
    rows = {}
    for v in vectors:
        while v and v.bit_length() in rows:
            v ^= rows[v.bit_length()]
        if v:
            rows[v.bit_length()] = v
    return rows


def inside(rows, value):
    while value:
        if value.bit_length() not in rows:
            return False
        value ^= rows[value.bit_length()]
    return True


K = tuple(range(64))
# F64 contains splitting fields of all binary polynomials through degree 3.
times = [[rem(mul(x, y), 0b1000011) for y in K] for x in K]
assert all(1 in times[x] for x in K[1:])
small = tuple(x for x in K if times[x][x] == x)
fourth = tuple(times[times[x][x]][times[x][x]] for x in K)
mid = tuple(x for x in K if fourth[x] == x)
assert small == (0, 1) and len(mid) == 4


def evaluate(f, x):
    y = 0
    for c in bin(f)[2:]:
        y = times[x][y] ^ int(c)
    return y


for D in (1, 2, 3):
    fs = range(2**(D+1))
    roots = {f: {x for x in K if not evaluate(f, x)} for f in fs}
    witness, cases, naive = 0, 0, 0
    for f, g in product(fs, repeat=2):
        A = span(a << i for a in (f, g) for i in range(D*D+1))
        for B in fs:
            v = 1
            for _ in range(D):
                v = mul(v, B)
            predicted = not inside(A, v)
            actual = bool((roots[f] & roots[g]) - roots[B])
            assert actual == predicted
            naive += actual != (not inside(A, B))
            witness += actual
            cases += 1
    print("degree", D, "systems", cases, "soluble", witness, "errors without powering", naive)
    if D > 1:
        assert naive > 0
# T^2=0, T nonzero. The unpowered polynomial is not in the ideal.
assert not inside(span([4]), 2) and inside(span([4]), mul(2, 2))


def matrices(field):
    return {x for x in product(field, repeat=4) if times[x[0]][x[3]] ^ times[x[1]][x[2]] == 1}


def mt(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (times[a][e] ^ times[b][g], times[a][f] ^ times[b][h],
            times[c][e] ^ times[d][g], times[c][f] ^ times[d][h])


def act(A, g):
    a, b, c, d = g
    return mt(mt((d, b, c, a), A), g)


def translate(X, g):
    return frozenset(act(x, g) for x in X)


def sylows(field, X):
    U = {(1, s, 0, 1) for s in field}
    assert len(X) % len(U) == 0 and (len(X)//len(U)) % 2 == 1
    return {translate(U, g) for g in X}


def change_diagonal(X):
    return {(a ^ 1, b, c, d ^ 1) for a, b, c, d in X}


def matrix_span(P):
    W = {(0, 0, 0, 0)}
    for x in change_diagonal(P):
        W = {tuple(a ^ times[t][b] for a, b in zip(y, x)) for y in W for t in mid}
    return W


def F(X):
    return {tuple(times[a][a] for a in x) for x in X}


X0, X1 = matrices(small), matrices(mid)
assert (len(X0), len(X1)) == (6, 60)
low, high = sylows(small, X0), sylows(mid, X1)
assert len(low) == 3 and len(high) == 5
chains = 0
for P0, P1 in product(low, high):
    if not P0 <= P1:
        continue
    W = matrix_span(P0)
    assert len(W) == 4 and W == matrix_span(P1)
    assert change_diagonal(W) & X1 == P1
    N = {g for g in X1 if translate(P1, g) == P1}
    assert N == {g for g in X1 if translate(W, g) == W}
    T = {g for g in X1 if translate(F(P1), g) <= P1}
    assert T == {g for g in X1 if translate(F(P0), g) <= P1}
    assert T == {g for g in X1 if translate(F(W), g) == W}
    x = min(T & X0)
    assert T == {mt(x, y) for y in N}
    chains += 1
assert chains == len(low)
print("SL2 over fields of sizes 2 and 4,", chains, "nested choices, span and coset equalities matched.")

# H consists of the pairs (t,t^4) in additive first-row coordinates.
dims = []
for field in (small, mid, K):
    assert all(fourth[x ^ y] == fourth[x] ^ fourth[y] for x in field for y in field)
    dims.append(1 if all(t == fourth[t] for t in field) else 2)
assert dims == [1, 1, 2]
print("Graph of the fourth power, ranks on field sizes 2,4,64", *dims)
print("Finite diagnostics only. The general degree and stabilization bounds use the paper proof.")
