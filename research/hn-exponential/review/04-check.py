"""Independent exact check of the derivative certificate hypotheses in §§10.5–10.6.

Run with Python 3.11 or newer and the path to notes/coefficients.json.
Uses only standard-library integer and rational arithmetic.
"""

import hashlib
import json
import sys
from collections import defaultdict
from fractions import Fraction as Rat
from math import comb, isqrt, lcm
from pathlib import Path


ROWS = [
    (24, 32), (54, 64), (110, 304), (180, 32), (357, 56),
    (756, 432), (1501, 928), (2819, 512), (5616, 472), (13123, 968),
    (24547, 704), (44827, 672), (86558, 1120), (180289, 424), (340061, 96),
    (696407, 248), (1485502, 1416), (3042087, 624), (5790982, 392), (10515016, 112)
]
DATA_HASH = "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c"
SCALE = 1 << 288
DEGREE = 88


def coefficients(row, d, k):
    """Use the Euler derivative, with phi and phi' alternating in successive powers."""
    m = (d - 1) // 2
    basis = row["basis"]
    weights = list(map(Rat, row["coef"]))
    assert basis in ("h", "phi") and len(weights) <= m + 1
    a = [Rat(0)] * (m + 1)
    v = [Rat(1)]
    for j, weight in enumerate(weights):
        for i, b in enumerate(v):
            a[i] += b * weight
        if j + 1 == len(weights):
            break
        # v_next = (r + t*s*d/ds) v.  The ODE eliminates second derivatives.
        if basis == "h":
            r, t = Rat(4*j, d-2), Rat(-2, d-2)
        else:
            r, t = Rat(1), Rat(1, d-2-2*j)
        out = [Rat(0)] * (len(v) + 1)
        for i, b in enumerate(v):
            out[i] += b * (r + t * (i - (d-1) * (i % 2)))
            out[i+1] += b * t * (-1)**i
        v = out
    B = (Rat(row["bound"]) + Rat(1, k)) / 2
    terms = defaultdict(Rat)
    terms[0] = B
    for signs, denom, coords, w in row["cuts"]:
        half = Rat(w) / 2
        assert half >= 0 and type(denom) == int and denom > 0
        assert len(signs) == len(coords) and all(type(b) == int for b in signs)
        assert all(len(p) <= d and all(type(t) == int for t in p) for p in coords)
        sites = [p + [0]*(d-len(p)) for p in coords]
        terms[0] += half * sum(signs)
        for b, p in zip(signs, sites):
            for e, r in zip(signs, sites):
                q = Rat(sum((x-y)**2 for x, y in zip(p, r)), denom**2)
                terms[q] -= b * e * half
    z = terms.pop(0)
    moments = [Rat(1)]
    for i in range(m):
        moments.append(moments[-1] * Rat(2*i+1, d+2*i))
    assert z + sum(terms.values()) + a[0] >= 1
    assert sum(abs(b)/moments[(i+1)//2] for i, b in enumerate(a)) <= 2
    assert 1 <= k < 2**24 and Rat(1, k) - B >= Rat(1, 2**52)
    assert z >= Rat(1, 2**30) and sum(map(abs, terms.values())) <= 2**10
    assert all(Rat(1, 2**20) <= q <= 4 for q in terms)
    assert (a[m] == 0) == (d in (7, 11))
    return z, dict(terms), a


def step(d, q, c, state):
    """Advance by one with nearest-integer coefficients. All errors in units 1/SCALE."""
    numer, denom = q.numerator, q.denominator
    y, dy, err = state
    p = [y, dy]
    for j in range(DEGREE-1):
        if c == 0:
            top = -numer*p[j]
            bottom = denom*(j+2)*(j+d)
        else:
            top = -denom*(j+1)*(j+d-1)*p[j+1] - numer*(c*p[j] + (p[j-1] if j else 0))
            bottom = denom*c*(j+1)*(j+2)
        p.append((top + bottom//2)//bottom)
    # Sum absolute coefficients of denom*SCALE times the differential residual.
    ext = p + [0, 0, 0]
    residual = 0
    for j in range(DEGREE+2):
        term = (denom*(j+1)*(c*(j+2)*ext[j+2] + (j+d-1)*ext[j+1])
                + numer*(c*ext[j] + (ext[j-1] if j else 0)))
        if c == j == 0:
            assert term == 0
        residual += abs(term)
    divisor = isqrt(numer*denom) * max(1, c)
    err += (residual + divisor - 1)//divisor
    return p, (sum(p), sum(i*b for i, b in enumerate(p)), err)


def prove_positive(p, depth=0):
    """Abel summation on [0,1]. If a prefix sum fails, try each dyadic half."""
    total = 0
    for b in p:
        total += b
        if total <= 0:
            break
    else:
        return depth
    assert depth < 22 and p[0] > 0 and sum(p) > 0
    n = len(p)-1
    left = [b << (n-i) for i, b in enumerate(p)]
    right = [sum(left[j]*comb(j, i) for j in range(i, n+1)) for i in range(n+1)]
    return max(prove_positive(left, depth+1), prove_positive(right, depth+1))


def integral_scale(values):
    den = lcm(*(t.denominator for t in values))
    return [t.numerator*(den//t.denominator) for t in values]


def tail(d, T, z, terms, a, states):
    beta = Rat(d-1, 2)
    m = len(a)-1
    loss = beta*(beta-1)/T**2
    energy = {}
    for q, (y, dy, err) in states.items():
        assert q > loss
        b = abs(dy + beta*y/T) + (2 + beta/T)*err
        energy[q] = ((abs(y) + err)**2 + b**2/(q-loss))/SCALE**2
    Z = z
    for q, b in terms.items():
        upper = Rat(isqrt(int(energy[q]*SCALE**2)) + 1, SCALE)
        assert upper**2 >= energy[q]
        Z -= abs(b)*upper
    assert Z > 0
    # x^m(P-beta Q/s), x^m Q in powers of x=T/s.
    A = [Rat(0)]*(m+1)
    D = [Rat(0)]*(m+1)
    for j, b in enumerate(a):
        if j % 2:
            A[m-j+1] -= beta*b*T**(j-1)
            D[m-j] += b*T**j
        else:
            A[m-j] += b*T**j
    poly = [Rat(0)]*(d+2)
    poly[0] = Z**2
    for i, x in enumerate(A):
        for j, y in enumerate(A):
            idx = d-1-2*m+i+j
            poly[idx] -= energy[1]*(x*y + D[i]*D[j])
            poly[idx+2] += energy[1]*loss*D[i]*D[j]
    return prove_positive(integral_scale(poly))


def check_row(row, d, K, T):
    z, terms, a = coefficients(row, d, K-1)
    scaled = integral_scale([z, *terms.values(), *a])
    zs, weights, coeff = scaled[0], dict(zip(terms, scaled[1:])), scaled[-len(a):]
    states = {q: (SCALE, 0, 0) for q in set(terms) | {Rat(1)}}
    max_depth = 0
    for c in range(T):
        p = [0]*(DEGREE+len(a))
        p[0] = zs*SCALE
        for q, state in states.items():
            fq, states[q] = step(d, q, c, state)
            err = states[q][2]
            if q in weights:
                w = weights[q]
                p[0] -= abs(w)*err
                for i, b in enumerate(fq):
                    p[i] += w*b
            if q == 1:
                dp = [i*b for i, b in enumerate(fq) if i]
                for j, w in enumerate(coeff):
                    p[0] -= abs(w)*err*(c+1)**j
                    for r in range(j+1):
                        factor = w*comb(j, r)*c**(j-r)
                        for i, b in enumerate(dp if j % 2 else fq):
                            p[i+r] += factor*b
        # Bound the terms of degree 33 and higher on the entire unit interval.
        p[0] -= sum(map(abs, p[33:]))
        max_depth = max(max_depth, prove_positive(p[:33]))
    return max_depth, tail(d, T, z, terms, a, states)


def main():
    if not __debug__:
        raise RuntimeError("This check requires assertions to be enabled")
    raw = Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == DATA_HASH
    data = json.loads(raw)
    assert sorted(map(int, data)) == list(range(5, 25))
    print("d  K  unit_intervals  max_depth  tail_depth")
    for d, (K, T) in enumerate(ROWS, 5):
        print(d, K, T, *check_row(data[str(d)], d, K, T), flush=True)
    print("PASS", len(ROWS), "rows", sum(t for _, t in ROWS), "intervals and all tails")


if __name__ == "__main__":
    main()
