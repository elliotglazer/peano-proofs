"""Independent exact checks of double.tex sections 10.5 to 10.7, version 1.

Run with python -I -B 08-audit.py coefficients.json harmonics.json.
The inputs are data only. This file imports no project code.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path

K = (24, 54, 110, 180, 357, 756, 1501, 2819, 5616, 13123, 24547, 44827,
     86558, 180289, 340061, 696407, 1485502, 3042087, 5790982, 10515016)
T = (32, 64, 304, 32, 56, 432, 928, 512, 472, 968, 704, 672, 1120, 424,
     96, 248, 1416, 624, 392, 112)
S = 2**288
ORDER = 68


def series(d, n):
    """Coefficient of t^(2n) in the angular Fourier transform."""
    return F((-1)**n, prod(2*j*(d+2*j-2) for j in range(1, n+1)))


def fit(d, row, m):
    """Recover a_j from the first m+1 coefficients by linear algebra.

    Dividing the coefficient at 2n by that of phi_d gives a polynomial
    in n. Column j has degree j. The two input bases also give polynomials
    of degree <= m, by falling factorials and the ratio of sphere series.
    Thus the m+1 identities imply the full power-series identity.
    """
    weights = list(map(F, row["coef"]))
    assert len(weights) <= m+1
    systems = []
    for n in range(m+1):
        line = []
        for j in range(m+1):
            h = n-j//2
            line.append(series(d, h) * (2*h if j % 2 else 1) if h >= 0 else F(0))
        if row["basis"] == "h":
            rhs = series(d, n)*sum(w*F(-4, d-2)**i*comb(n, i)*factorial(i)
                                    for i, w in enumerate(weights))
        else:
            assert row["basis"] == "phi" and d-2*len(weights) == 1
            rhs = sum(w*series(d-2*i, n) for i, w in enumerate(weights))
        systems.append(line+[rhs])
    for i in range(m+1):
        t = next(j for j in range(i, m+1) if systems[j][i] != 0)
        systems[i], systems[t] = systems[t], systems[i]
        base = [x/systems[i][i] for x in systems[i]]
        systems[i] = base
        for j, line in enumerate(systems):
            if j != i:
                systems[j] = [v-line[i]*c for v, c in zip(line, base)]
    return [line[-1] for line in systems]


def coefficients(d, k, row):
    m = (d-1)//2
    a = fit(d, row, m)
    B = (F(row["bound"]) + F(1, k))/2
    assert 1 <= k < 2**24 and F(1, k)-B >= F(1, 2**52)
    terms = defaultdict(F)
    terms[0] += B
    for bits, denom, sites, w in row["cuts"]:
        w = F(w)
        assert w >= 0 and type(denom) is int and denom > 0
        assert all(type(x) is int for x in bits)
        assert len(bits) == len(sites)
        assert all(0 < len(p) <= d and all(type(h) is int for h in p) for p in sites)
        pts = [p+[0]*(d-len(p)) for p in sites]
        for b, p in zip(bits, pts):
            terms[0] += w*b/2
            for c, r in zip(bits, pts):
                q = F(sum((x-y)**2 for x, y in zip(p, r)), denom**2)
                terms[q] -= w*b*c/2
    z = terms.pop(0)
    assert z >= F(1, 2**30) and z+sum(terms.values())+a[0] >= 1
    assert all(F(1, 2**20) <= q <= 4 for q in terms)
    assert sum(map(abs, terms.values())) <= 2**10
    assert sum(abs(h)/prod(F(2*i+1, d+2*i) for i in range((j+1)//2))
               for j, h in enumerate(a)) <= 2
    assert d not in (7, 11) or a[m] == 0
    den = lcm(*(x.denominator for x in (z, *terms.values(), *a)))
    return int(den*z), {q: int(den*w) for q, w in terms.items()}, [int(x*den) for x in a]


def step(d, q, c, start):
    """Polynomial and uniform upper bound on sqrt(e^2 + e'^2/q), scaled by S.

    Round to nearest and form the full residual independently. Use
    1/sqrt(q) <= 1024 globally, discarding the helpful factor 1/c.
    """
    a, b = q.numerator, q.denominator
    u, v, err = start
    p = [u, v]
    for i in range(2, ORDER+1):
        h = -a*(c*p[i-2]+(p[i-3] if i >= 3 else 0))
        if c:
            h -= b*(i-1)*(i+d-3)*p[i-1]
            denom = b*c*i*(i-1)
        else:
            h = -a*p[i-2]
            denom = b*i*(i+d-2)
        p.append((2*h+denom)//(2*denom))
    residual = [0]*(ORDER+2)
    for i, val in enumerate(p):
        if i > 1:
            residual[i-2] += b*c*i*(i-1)*val
        if i:
            residual[i-1] += b*i*(i+d-2)*val
        residual[i] += a*c*val
        residual[i+1] += a*val
    assert c or residual[0] == 0
    err += (1024*sum(map(abs, residual))+b-1)//b
    return p, (sum(p), sum(i*x for i, x in enumerate(p)), err)


def positive(p, depth=0):
    """Prove positivity on [0,1] by dyadic subdivision in the power basis."""
    if p[0] > sum(-x for x in p[1:] if x < 0):
        return depth
    assert p[0] > 0 and sum(p) > 0 and depth < 30, (depth, p[0], sum(p))
    # Discard high powers with a uniform error charge when this is affordable.
    if len(p) > 25:
        charge = sum(map(abs, p[25:]))
        if charge*2**50 < p[0]:
            p = [p[0]-charge]+p[1:25]
    left = [x << (len(p)-1-j) for j, x in enumerate(p)]
    right = [0]*len(p)
    for j, x in enumerate(left):
        for i in range(j+1):
            right[i] += x*comb(j, i)
    return max(positive(left, depth+1), positive(right, depth+1))


def envelope(d, q, t, data):
    """Return S times a bound on |phi(sqrt(q) s)| (s/t)^beta above t."""
    v, der, e = data
    beta = F(d-1, 2)
    lam = q-beta*(beta-1)/t**2
    assert lam > 0
    norm = (abs(v)+e)**2 + (abs(der+v*beta/t)+(2+beta/t)*e)**2/lam
    return 1+isqrt(int(norm))


def verify(d, k, t, row):
    z, cuts, a = coefficients(d, k, row)
    m = len(a)-1
    states = {q: (S, 0, 0) for q in {*cuts, F(1)}}
    depth = 0
    for c in range(t):
        total = [S*z]+[0]*(ORDER+m)
        for q in states:
            p, states[q] = step(d, q, c, states[q])
            e = states[q][2]
            if q in cuts:
                w = cuts[q]
                total[0] -= abs(w)*e
                for i, b in enumerate(p):
                    total[i] += b*w
            if q != 1:
                continue
            for parity, f in enumerate((p, [i*p[i] for i in range(1, len(p))])):
                mult = [0]*(m+1)
                for j in range(parity, m+1, 2):
                    total[0] -= abs(a[j])*(c+1)**j*e
                    for i in range(j+1):
                        mult[i] += a[j]*comb(j, i)*c**(j-i)
                for i, b in enumerate(mult):
                    if b:
                        for l, h in enumerate(f):
                            total[i+l] += b*h
        depth = max(depth, positive(total))
    # Exact scaled polynomial comparison at x = t/s including x = 0.
    bounds = {q: envelope(d, q, t, data) for q, data in states.items()}
    lower = z*S-sum(abs(w)*bounds[q] for q, w in cuts.items())
    assert lower > 0
    A, D = [0]*(m+1), [0]*(m+1)
    for j, b in enumerate(a):
        if j % 2:
            D[m-j] += 2*t**j*b
            A[m-j+1] -= (d-1)*t**(j-1)*b
        else:
            A[m-j] += 2*t**j*b
    out = [16*t*t*lower**2]+[0]*(d+1)
    for i in range(m+1):
        for j in range(m+1):
            h = d-1-2*m+i+j
            out[h] -= 4*t*t*(A[i]*A[j]+D[i]*D[j])*bounds[1]**2
            out[h+2] += (d-1)*(d-3)*D[i]*D[j]*bounds[1]**2
    return depth, positive(out)


def small_dim(harmonics):
    vv = harmonics["V"]
    assert harmonics["radii"] == [250, 370, 480, 560, 675, 830]
    assert all(len(v) == 7 and all(len(r) == 7 for r in v) and v[-1][-1] >= 0 for v in vv)
    numerator = harmonics["lam"]+sum(2*(2*j+1)*sum(map(abs, v[-1][:-1]))
                                      for j, v in enumerate(vv))
    penalty = F(numerator, harmonics["den"])
    assert penalty == F("12.69759383943")
    coeffs = []
    for d, bias, spans in [(4, F(1, 20), [(0, 29), (29, 48), (48, 289)]),
                           (5, F(".09"), [(0, 36)]), (6, F(".06"), [(0, 36)]),
                           (7, F(".05"), [(0, 49)])]:
        p = [series(d, i) for i in range(24)]
        if d == 4:
            p = [b*(1 + F(2, 5)**i/5 - F(7, 16)*F(9, 10)**i) for i, b in enumerate(p)]
        p[0] += bias
        for a, b in spans:
            arr = [F(0)]*24
            for i, val in enumerate(p):
                for j in range(i+1):
                    for h in range(24-i):
                        arr[j+h] += val*comb(i, j)*a**(i-j)*b**j*comb(23-i, h)
            coeffs.extend(arr)
    assert len(coeffs) == 144 and min(coeffs) > F(1, 100000)
    for d, x, cap in ((4, 10, 52), (4, 16, 26), (5, 6, 90), (6, 6, 60), (7, 7, 50)):
        def modulus(n):
            return max(abs(sum(series(n, i)*x**(2*i) for i in range(end+1))) for end in (22, 23))
        assert modulus(d)**2 + (modulus(d+2)*x/d)**2 < F(cap, 1000)**2
    print("Section 10.7: six-shell penalty", penalty, "144 coefficients and 5 energy bounds passed")


def data(path, expected):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == expected
    return json.loads(raw)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require Python assertions")
    print("08-audit version 1, Python", sys.version.split()[0])
    rows = data(sys.argv[1], "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c")
    if len(sys.argv) == 3:
        small_dim(data(sys.argv[2], "f821934d5bdcbc3ad23c4be0e3212cf0d88da4b216a1fd209a2d1ac06b5ad14e"))
    assert len(rows) == len(T) == len(K) == 20 and sum(T) == 9608
    for dim, (target, cutoff) in enumerate(zip(K, T), 5):
        finite, tail = verify(dim, target-1, cutoff, rows[str(dim)])
        print(f"d={dim} K={target} T={cutoff} depths={finite},{tail}", flush=True)
    print("PASS: 20 rows, 9608 unit intervals, 20 complete tails")
