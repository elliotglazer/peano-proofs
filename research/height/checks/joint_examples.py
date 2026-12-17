"""Finite illustrations for joint.tex, deformation.tex and kernel.tex.

Run with Python 3 and assertions enabled. The paper does not assume
the results of any of these tests. All arithmetic is exact.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod


class Gaussian:
    def __init__(self, x=0, y=0):
        if isinstance(x, Gaussian):
            self.x, self.y = x.x, x.y
        else:
            self.x, self.y = Q(x), Q(y)

    def __eq__(self, rhs):
        z = Gaussian(rhs)
        return self.x == z.x and self.y == z.y

    def __add__(self, rhs):
        z = Gaussian(rhs)
        return Gaussian(self.x + z.x, self.y + z.y)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.x, -self.y)

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, rhs):
        return (-self) + rhs

    def __mul__(self, rhs):
        z = Gaussian(rhs)
        return Gaussian(self.x * z.x - self.y * z.y,
                        self.y * z.x + self.x * z.y)

    __rmul__ = __mul__

    def conjugate(self):
        return Gaussian(self.x, -self.y)

    def __truediv__(self, rhs):
        z = Gaussian(rhs)
        a = z.x*z.x + z.y*z.y
        return self * Gaussian(z.x/a, -z.y/a)

    def __rtruediv__(self, rhs):
        return Gaussian(rhs) / self


def tr(A):
    return [list(row) for row in zip(*A)]


def conj(A):
    return [[x.conjugate() for x in row] for row in A]


def star(A):
    return conj(tr(A))


def mul(A, B, *further):
    C = [[sum(a*b for a, b in zip(row, col))
          for col in tr(B)] for row in A]
    return mul(C, *further) if further else C


def add(A, B, s=1):
    return [[a + s*b for a, b in zip(row1, row2)]
            for row1, row2 in zip(A, B)]


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inverse(A):
    n = len(A)
    aug = [a+b for a, b in zip(A, identity(n))]
    for k in range(n):
        j = next(j for j in range(k, n) if aug[j][k] != 0)
        aug[k], aug[j] = aug[j], aug[k]
        v = [a/aug[k][k] for a in aug[k]]
        aug[k] = v
        for j in range(n):
            if j != k:
                aug[j] = [a-aug[j][k]*b for a, b in zip(aug[j], v)]
    result = [row[n:] for row in aug]
    assert mul(result, A) == identity(n)
    return result


def pivots(A, order):
    n = len(A)
    B = [row[:] for row in A]
    p = [None]*n
    for i in order:
        p[i] = B[i][i]
        assert p[i] > 0
        B = [[B[j][k] - B[j][i]*B[i][k]/p[i] for k in range(n)]
             for j in range(n)]
    return p


def metric_test(original, gaps):
    n = len(original)
    ix = range(n)
    a0, b0 = tr(original)
    a = [a0[i] + sum(gaps[:i]) for i in ix]
    b = [b0[i] + sum(gaps[:i]) for i in ix]
    m = [b[i]-a[i] for i in ix]
    assert all(x > 0 for x in m)
    assert all(b[i] < a[i+1] for i in range(n-1))
    sign = [1 if t > 0 else -1 for t in a0]
    p = [max(abs(a0[i]), abs(b0[i])) for i in ix]
    q = [min(abs(a0[i]), abs(b0[i])) for i in ix]

    def factor(i, j):
        return Q(b[i]-a[j], b[i]-b[j])

    w = [[Q(0)]*n for _ in ix]
    r = []
    for i in ix:
        r.append(m[i]*prod(factor(i, j) for j in ix if j != i))
        w[i][i] = Q(m[i])*prod(factor(i, j) for j in range(i))
        for j in range(i+1, n):
            w[i][j] = (w[i][i] * Q(m[j], b[i]-b[j]) *
                       prod(factor(i, k) for k in range(i+1, j)))
        assert sum(w[i]) == r[i] > 0
    P = [[sum(w[h][i]*w[h][j]/r[h] for h in ix)
          for j in ix] for i in ix]
    assert [sum(row) for row in P] == m
    B = [[b[i] if i == j else m[j] if i < j else 0
          for j in ix] for i in ix]
    assert mul(P, B) == mul(tr(B), P)
    G = [[P[i][j] if sign[i] == sign[j] else Q(0) for j in ix] for i in ix]
    K = add(G, P, -1)
    S = add(G, mul(K, inverse(G), K), -1)
    L2 = pivots(S, sorted(ix, key=lambda i: p[i]))
    Uinv2 = pivots(G, sorted(ix, key=lambda i: -q[i]))
    F = pivots(P, ix)
    Fr = pivots(P, range(n-1, -1, -1))
    assert F == [w[i][i]**2/r[i] for i in ix]
    assert sum(G[i][i] for i in ix) <= 2*sum(F[:-1])+F[-1]
    assert [Uinv2[i] if sign[i] == -1 else L2[i] for i in ix] == F
    assert [L2[i] if sign[i] == -1 else Uinv2[i] for i in ix] == Fr
    # Compare exponentials of twice the logarithmic sums.
    left = prod(L2[i]**p[i] / Uinv2[i]**q[i] for i in ix)
    right = Q(prod(t**t for t in m))
    for i in ix:
        for j in range(i+1, n):
            d = sum(gaps[i:j])

            def gt(s):
                return Q(s+d)**s

            right *= (gt(b0[j]-a0[i])*gt(a0[j]-b0[i]) /
                      (gt(b0[j]-b0[i])*gt(a0[j]-a0[i])))
    assert left == right


def signed_examples():
    arrays = [
        [(-7, -6), (-5, -2), (1, 2), (3, 6), (8, 11)],
        [(-12, -8), (-7, -4), (-3, -1)],
        [(1, 2), (3, 4), (6, 7), (8, 9)],
        [(-6, -4), (-3, -1), (1, 3), (4, 6)],
        [(-2, -1)],
        [(-9, -7), (-7, -3), (-3, -2), (1, 2), (2, 4)],
    ]
    count = 0
    for A in arrays:
        for gaps in product([0, 1, 7], repeat=len(A)-1):
            if any(A[i][1] + 1 > A[i+1][0] + gaps[i] for i in range(len(gaps))):
                continue
            metric_test(A, gaps)
            count += 1
    print(f"Signed kernel, trace and pivot identities in {count} arrangements")


def deformation_examples():
    g = Gaussian
    u = Q(3, 5)
    v = Q(4, 5)
    C = [[g(u*u), g(0, u*v)], [g(0, u*v), g(u*u)]]
    T = [[g(0, v*u), g(v*v)], [g(-v*v), g(0, -v*u)]]
    I = identity(2)
    assert mul(star(T), T) == add(I, mul(star(C), C), -1)
    X = [[g(Q(1, 5), Q(1, 7)), g(Q(-2, 9), Q(1, 11))],
         [g(Q(-2, 9), Q(1, 11)), g(Q(-1, 7), Q(-1, 9))]]
    J = add(I, mul(X, C))
    A = mul(T, inverse(J))
    Y = mul(A, add(X, star(C)), inverse(conj(T)))
    assert tr(Y) == Y
    assert add(I, mul(Y, star(Y)), -1) == mul(A, add(I, mul(X, star(X)), -1), star(A))
    wrong = mul(A, add(X, C), inverse(conj(T)))
    assert tr(wrong) != wrong
    cases = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        t = [[g(a, b)], [g(c, d)]]
        W = add(t, mul(X, conj(t)))
        tprime = mul(inverse(star(T)), add(t, mul(star(C), conj(t)), -1))
        Wprime = mul(A, W)
        assert Wprime == add(tprime, mul(Y, conj(tprime)))
        assert (mul(star(t), W)[0][0]-mul(star(tprime), Wprime)[0][0] ==
                mul(tr(W), C, inverse(J), W)[0][0])
        cases += 1
    print(f"Complex change-of-metric identities for {cases} vectors")
    print("The altered unconjugated formula fails the symmetry test")


def edge_examples():
    # The order of the three frequencies changes at successive edges.
    edges = [[2, 5, 4], [9, 6, 8], [12, 15, 13], [16, 17, 19]]
    size = 10**5
    m = len(edges[0])
    n = len(edges)-1
    h = lambda j, i: -j*size+(i+j-1 if j < n else 0)
    delta = lambda j, i: 2*i-3*j+2
    step = lambda j: size if j else size**2
    rank = lambda j, i: sorted(edges[j]).index(edges[j][i])+1 if j <= n else 0
    count = 0
    for k in range(11, 427):
        r = Q(k, 14)
        if any(abs(r / u - 1) <= Q(1000, size) for edge in edges for u in edge):
            continue
        total, intended = 0, 0
        for i in range(m):
            current = size**2
            effect = 0
            max_cost = 0
            for j in range(n+1):
                d = step(j)*edges[j][i]
                current -= d/r
                max_cost = max(max_cost, current-h(j, i))
                if r > edges[j][i]:
                    effect -= delta(j, i)/r
                lo = -j*size-200+Q(7*rank(j+1, i))/r
                hi = size**2 if not j else -(j-1)*size-200+Q(7*rank(j, i))/r
                if r > edges[j][i] and (j == n or r < edges[j+1][i]):
                    lo = h(j, i)
                total += max(hi-lo-(d+delta(j, i))/r, 0)
            intended += max_cost+effect
        assert total == intended
        count += 1
    print(f"Perturbed edge telescoping at {count} radii outside the endpoint strips")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    signed_examples()
    deformation_examples()
    edge_examples()
