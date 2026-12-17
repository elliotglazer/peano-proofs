"""Independent integer check of the scalar inequalities in sections 10.5-10.6.

Usage: python -I -B 01-scalar.py path/to/coefficients.json
The only input is the normalized rational data. No floating point operations.
"""

import hashlib
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import comb, isqrt, lcm
from pathlib import Path


ROWS = [
    (24, 32), (54, 64), (110, 304), (180, 32), (357, 56),
    (756, 432), (1501, 928), (2819, 512), (5616, 472), (13123, 968),
    (24547, 704), (44827, 672), (86558, 1120), (180289, 424),
    (340061, 96), (696407, 248), (1485502, 1416), (3042087, 624),
    (5790982, 392), (10515016, 112),
]
S = 1 << 384
DEG = 88


def coefficients(d, k, row):
    m = (d - 1) // 2
    bound = (F(row["bound"]) + F(1, k)) / 2
    assert 1 <= k < 2**24 and F(1, k) - bound >= F(1, 2**52)
    # Expand each ordered pair separately, including coincident sites.
    coeff = defaultdict(F)
    coeff[F(0)] = bound
    for b, den, points, raw in row["cuts"]:
        half = F(raw) / 2
        assert half >= 0 and den > 0 and len(points) == len(b)
        assert all(type(t) is int for t in b)
        assert all(len(p) == len(points[0]) <= d for p in points)
        coeff[F(0)] += half * sum(b)
        for u, x in zip(b, points):
            for v, y in zip(b, points):
                q = F(sum((i - j)**2 for i, j in zip(x, y)), den**2)
                coeff[q] -= half * u * v
    z = coeff.pop(0)
    ell = {q: w for q, w in coeff.items() if w}
    assert z >= F(1, 2**30) and sum(map(abs, ell.values())) <= 2**10
    assert all(F(1, 2**20) <= q <= 4 for q in ell)
    # Use the Euler operator s d/ds on the alternating phi, phi' basis.
    a = [F(0)] * (m + 1)
    h = [F(1)]
    assert row["basis"] in ("h", "phi")
    for i, raw in enumerate(row["coef"]):
        assert i <= m
        if row["basis"] == "h":
            u, v = F(4 * i, d - 2), F(-2, d - 2)
        else:
            u, v = F(1), F(1, d - 2 * i - 2)
        nxt = [F(0)] * (i + 2)
        for j, val in enumerate(h):
            a[j] += F(raw) * val
            nxt[j] += (u + v * (j - (d - 1) * (j % 2))) * val
            nxt[j + 1] += (-1)**j * v * val
        h = nxt
    moments = [F(1)]
    for i in range(m):
        moments.append(moments[-1] * F(2*i + 1, d + 2*i))
    assert sum(abs(t) / moments[(j+1)//2] for j, t in enumerate(a)) <= 2
    assert z + sum(ell.values()) + a[0] >= 1
    assert d not in (7, 11) or a[m] == 0
    scale = lcm(*(t.denominator for t in [z, *ell.values(), *a]))
    return (int(z * scale), {q: int(t * scale) for q, t in ell.items()},
            [int(t * scale) for t in a])


def step(d, q, c, state):
    # p approximates S f_q. Nearest integer rounding is used throughout.
    n, b = q.numerator, q.denominator
    y, dy, error = state
    p = [y, dy]
    for i in range(2, DEG + 1):
        if c:
            top = b*(i-1)*(i+d-3)*p[i-1] + n*(c*p[i-2] + (p[i-3] if i > 2 else 0))
            bot = b*c*i*(i-1)
        else:
            top, bot = n*p[i-2], b*i*(i+d-2)
        p.append((-top + bot//2) // bot)
    # Accumulate the residual by applying the differential operator to
    # every monomial, independently of the recursion for p.
    r = [0] * (DEG + 2)
    for i, t in enumerate(p):
        if i >= 2:
            r[i-2] += b*c*i*(i-1)*t
        if i >= 1:
            r[i-1] += b*i*(i+d-2)*t
        r[i] += n*c*t
        r[i+1] += n*t
    assert c or r[0] == 0
    num = (1 + isqrt((b-1)//n)) * sum(map(abs, r))
    error += -(-num // (b * max(c, 1)))
    return p, (sum(p), sum(i*t for i, t in enumerate(p)), error)


def nonnegative(h):
    # Coefficients of (1+z)^n h(z/(1+z)), in descending index order.
    n = len(h) - 1
    return all(sum(h[j] * comb(n-j, i-j) for j in range(i+1)) >= 0
               for i in range(n, -1, -1))


def certify(h, depth=0):
    if h[0] + sum(min(0, x) for x in h[1:]) >= 0:
        return depth
    if depth == 0:
        for cutoff in (18, 32):
            short = h[:cutoff+1]
            short[0] += sum(min(0, x) for x in h[cutoff+1:])
            if nonnegative(short):
                return 0
    if nonnegative(h):
        return depth
    assert depth < 20 and h[0] >= 0 and sum(h) >= 0
    # Direct substitution into the monomial basis on each half interval.
    left = [t << (len(h)-1-i) for i, t in enumerate(h)]
    right = [sum(comb(i, j) * left[i] for i in range(j, len(h)))
             for j in range(len(h))]
    return max(certify(left, depth+1), certify(right, depth+1))


def tail(d, T, a, z, ell, states):
    beta = F(d - 1, 2)
    m = len(a) - 1
    h = beta * (beta-1) / T**2
    upper = {}
    for q, (y, dy, err) in states.items():
        assert q > h
        dy_bound = abs(dy + beta*y/T) + (2 + beta/T)*err
        square = (abs(y) + err)**2 + dy_bound**2 / (q-h)
        upper[q] = 1 + isqrt((square.numerator-1) // square.denominator)
    gap = S*z - sum(abs(w)*upper[q] for q, w in ell.items())
    assert gap > 0
    A, D = [F(0)]*(m+1), [F(0)]*(m+1)
    for j, t in enumerate(a):
        if j % 2:
            D[m-j] += t * T**j
            A[m-j+1] -= beta*t*T**(j-1)
        else:
            A[m-j] += t * T**j
    target = [F(0)]*(d+2)
    target[0] = gap**2
    for i in range(m+1):
        for j in range(m+1):
            p = d-1-2*m+i+j
            target[p] -= upper[1]**2*(A[i]*A[j]+D[i]*D[j])
            target[p+2] += upper[1]**2*h*D[i]*D[j]
    assert nonnegative(target)


def check(d, K, T, row):
    z, ell, a = coefficients(d, K-1, row)
    states = {q: (S, 0, 0) for q in set(ell) | {F(1)}}
    depth = 0
    for c in range(T):
        h = [0]*(DEG+len(a))
        h[0] = S*z
        for q in states:
            p, states[q] = step(d, q, c, states[q])
            err = states[q][2]
            if q in ell:
                h[0] -= abs(ell[q])*err
                for i, t in enumerate(p):
                    h[i] += t*ell[q]
            if q == 1:
                dp = [i*p[i] for i in range(1, len(p))]
                for parity, basis in enumerate((p, dp)):
                    for j in range(len(a)):
                        w = sum(a[k]*comb(k,j)*c**(k-j) for k in
                                range(parity, len(a), 2) if k >= j)
                        if w:
                            for i, t in enumerate(basis):
                                h[i+j] += w*t
                h[0] -= err * sum(abs(t)*(c+1)**j for j, t in enumerate(a))
        depth = max(depth, certify(h))
    tail(d, T, a, z, ell, states)
    return depth


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to enable assertions.")
    data = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == (
        "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c")
    rows = json.loads(data)
    depth = max(check(d, k, t, rows[str(d)])
                for d, (k, t) in enumerate(ROWS, start=5))
    print(f"{len(ROWS)} rows, {sum(t for k,t in ROWS)} unit intervals, "
          f"{len(ROWS)} tails certified. Maximum bisection depth {depth}.")
