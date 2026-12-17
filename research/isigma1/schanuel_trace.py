"""Exact trace test for Corollary 25.6 of the Schanuel manuscript.

All coefficient lists are in ascending order. A Gaussian integer is
represented by a pair (real, imaginary). No floating point is used.
The function count_embeddings accepts a monic squarefree polynomial f,
a reduced Gaussian integer numerator W and positive denominator d,
and an exact positive squared threshold c1/c2. The caller is responsible
for irreducibility, field, coefficient and height conditions. In fact the
identity works on any monic squarefree polynomial.

Run the file with Python 3.10+ to check examples with known exact answers.
This tests a single presentation. It does not enumerate the whole grid.
"""
from math import comb, gcd

ONE = (1, 0)
I = (0, 1)


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def scale(n, z):
    return n * z[0], n * z[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def conj(z):
    return z[0], -z[1]


def products(p, q):
    c = [(0, 0)] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            c[i+j] = add(c[i+j], mul(u, v))
    return c


def newton_sums(f, m):
    """S_k = sum alpha^k through k=m over roots with multiplicities."""
    h = len(f) - 1
    if h <= 0 or f[-1] != 1 or any(type(a) is not int for a in f):
        raise ValueError("expected a nonconstant monic integer polynomial")
    sums = [h]
    for k in range(1, m + 1):
        v = k*f[h-k] if k <= h else 0
        v += sum(f[h-i]*sums[k-i] for i in range(1, min(k-1, h)+1))
        sums.append(-v)
    return sums


def fixed_basis(h):
    for j in range(h):
        yield [(ONE, j, j)]
    for j in range(h):
        for l in range(j+1, h):
            yield [(ONE, j, l), (ONE, l, j)]
            yield [(I, j, l), (conj(I), l, j)]


def trace_matrices(f, W, d, c1, c2=1):
    """Return the two symmetric matrices and the unsigned trace form."""
    h = len(f) - 1
    if not W or len(W) > h or any(len(a) != 2 or
            any(type(x) is not int for x in a) for a in W):
        raise ValueError("expected a reduced Gaussian integer polynomial")
    if any(type(v) is not int or v < 1 for v in (d, c1, c2)):
        raise ValueError("expected positive integer denominator and threshold")
    S = newton_sums(f, 4*h - 4)
    V = []
    for p in ([ONE], W, products(W, W)):
        row = []
        for t in range(2*h-1):
            z = (0, 0)
            for l, u in enumerate(p):
                z = add(z, scale(S[l+t], u))
            row.append(z)
        V.append(row)
    bas = list(fixed_basis(h))
    N = h*h
    result = []
    for s in (1, 2, 0):
        weights = [comb(s, j)*c2**j*(-c1*d*d)**(s-j) for j in range(s+1)]
        moments = {}
        for q in range(2*h-1):
            for r in range(2*h-1):
                z = (0, 0)
                for v, w in zip(V, weights):
                    z = add(z, scale(w, mul(v[q], conj(v[r]))))
                moments[q, r] = z
        A = [[0]*N for _ in range(N)]
        for a, u in enumerate(bas):
            for b in range(a+1):
                z = (0, 0)
                for e, j, l in u:
                    for t, x, y in bas[b]:
                        z = add(z, mul(mul(e, t), moments[x+j, y+l]))
                if z[1]:
                    raise ArithmeticError("trace not real")
                A[a][b] = A[b][a] = z[0]
        result.append(A)
    return tuple(result)


def inertia(A):
    """Integer symmetric pivots with positive rescaling of each complement."""
    pos = neg = 0
    H = [row[:] for row in A]
    while H:
        n = len(H)
        diag = next((i for i in range(n) if H[i][i]), None)
        if diag is not None:
            ids = [i for i in range(n) if i != diag]
            p = H[diag][diag]
            sgn = 1 if p > 0 else -1
            pos += int(p > 0)
            neg += int(p < 0)
            H = [[abs(p)*H[i][j] - sgn*H[i][diag]*H[diag][j]
                  for j in ids] for i in ids]
        else:
            edge = next(((i, j) for i in range(n) for j in range(i)
                         if H[i][j]), None)
            if edge is None:
                break
            a, b = edge
            p = H[a][b]
            ids = [i for i in range(n) if i not in edge]
            sgn = 1 if p > 0 else -1
            pos += 1
            neg += 1
            H = [[abs(p)*H[i][j] - sgn*(H[i][a]*H[b][j]+H[i][b]*H[a][j])
                  for j in ids] for i in ids]
        common = 0
        for row in H:
            common = gcd(common, *row)
        if common > 1:
            H = [[v//common for v in row] for row in H]
    return pos, neg, len(A)-pos-neg


def count_embeddings(f, W, d, c1, c2=1):
    """Count |W(alpha)/d|^2 below, equal to, and above c1/c2."""
    h = len(f)-1
    M, N, Id = trace_matrices(f, W, d, c1, c2)
    p, n, null = inertia(Id)
    if null or p-n != h:
        raise ValueError("the polynomial must be squarefree")
    p, n, _ = inertia(M)
    q, m, _ = inertia(N)
    s1, s2 = p-n, q-m
    if not abs(s1) <= s2 <= h or (s1+s2) % 2:
        raise ArithmeticError("invalid signature combination")
    return (s2-s1)//2, h-s2, (s2+s1)//2

def _test():
    checks = 0

    def verify(f, w, d, u, v, want):
        nonlocal checks
        got = count_embeddings(f, w, d, u, v)
        if got != want:
            raise AssertionError((f, w, d, u, v, want, got))
        checks += 1

    def classify(residuals):
        return tuple(sum(1 for z in residuals if (z > 0)-(z < 0) == side)
                     for side in (-1, 0, 1))

    # Q(i), one exact zero at alpha=i and a boundary value at -i.
    verify([1, 0, 1], [(0, -1), ONE], 1, 4, 1, (1, 1, 0))
    verify([1, 0, 1], [(0, -1), ONE], 1, 1, 1, (1, 0, 1))
    verify([-2, 0, 0, 1], [ONE, (0, 0), ONE], 3, 1, 4, (2, 0, 1))
    verify([1, 0, 0, 0, 1], [(0, 0), ONE], 1, 1, 1, (0, 4, 0))
    # Rational roots, including zero multipliers on the whole algebra.
    for z in range(-5, 6):
        for v in range(1, 5):
            verify([z-1, 1], [(z, 1)], 3, 1, v, classify([v*(z*z+1)-9]))
    verify([-1, 1], [(0, 0)], 2, 1, 4, (1, 0, 0))

    # Mixed real and complex fields with exact quadratic comparisons.
    def sign_quad(r, t, k):
        # sign of r + t sqrt(k), for k > 0
        s = lambda v: (v > 0)-(v < 0)
        if r*t >= 0:
            return s(r+t)
        return s(r)*s(r*r-t*t*k)

    for k in (-7, -2, -1, 2, 3, 5):
        for a in range(-2, 3):
            for b in range(-2, 3):
                for c, e in ((1, 0), (-1, 1), (0, 2), (2, 3)):
                    for u, v in ((1, 4), (1, 1), (2, 1), (5, 3)):
                        w = [(a,b),(c,e)]
                        r = v*(a*a+b*b+abs(k)*(c*c+e*e)) - 4*u
                        t = 2*v*(a*c+b*e if k > 0 else b*c-a*e)
                        expected = classify([sign_quad(r,t,abs(k)),
                                             sign_quad(r,-t,abs(k))])
                        verify([-k,0,1], w, 2, u, v, expected)

    # Each root of X^h - k has |alpha|^h = |k|.
    for h in range(2, 7):
        for k in (-2, -1, 2, 3):
            for j in range(h):
                for u, v in ((1, 2), (1, 1), (5, 4), (2, 1)):
                    rhs = (5*v)**h*abs(k)**(2*j) - (4*u)**h
                    verify([-k]+[0]*(h-1)+[1], [(0,0)]*j+[(1,2)], 2,
                           u, v, classify([rhs]*h))

    # Rational roots of unity and combinations that hit the boundary.
    for h in (2, 3, 4, 5, 6):
        for j in range(h):
            verify([-1]+[0]*(h-1)+[1], [(0,0)]*j+[(3,4)], 5,
                   1, 1, (0,h,0))
    for f in ([1,-2,1], [0,0,1], [4,0,-4,0,1]):
        try:
            count_embeddings(f, [ONE], 1, 1)
        except ValueError:
            continue
        raise AssertionError("multiple root not rejected")
    print(f"{checks} exact embedding counts and 3 repeated-root rejections passed")


if __name__ == "__main__":
    _test()
