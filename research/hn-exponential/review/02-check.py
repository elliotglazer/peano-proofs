"""Independent verification of the twenty scalar inequalities, version 1.

Run with Python 3.12, standard library only
    python -B 02-check.py path/to/coefficients.json

The input is the rational coefficient table. The dimensions, chromatic
thresholds and tail cutoffs are transcribed from the stated theorem.
See 02-product.md for the error analysis and expected output.
"""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from json import loads
from math import comb, isqrt, lcm
from pathlib import Path
from sys import argv


TABLE = [
    (24, 32), (54, 64), (110, 304), (180, 32), (357, 56),
    (756, 432), (1501, 928), (2819, 512), (5616, 472), (13123, 968),
    (24547, 704), (44827, 672), (86558, 1120), (180289, 424), (340061, 96),
    (696407, 248), (1485502, 1416), (3042087, 624), (5790982, 392), (10515016, 112)
]
HASH = "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c"
SCALE = 1 << 256
DEGREE = 72


def require(test, *detail):
    if not test:
        raise ArithmeticError(detail)


def transform(d, basis, coeff):
    """Represent even powers times phi and odd powers times phi' by one list."""
    m = (d - 1) // 2
    out = [Q(0)] * (m + 1)
    row = [Q(1)]
    lam = Q(d - 2, 2)
    require(basis in ("h", "phi") and 0 < len(coeff) <= m + 1)
    for i, value in enumerate(coeff):
        for j, v in enumerate(row):
            out[j] += Q(value) * v
        if i + 1 == len(coeff):
            break
        nxt = [Q(0)] * (i + 2)
        if basis == "phi":
            r = d - 2*i - 2
            require(r >= 3)
            for j, v in enumerate(row):
                nxt[j] += v * (1 + Q(j - (d-1)*(j % 2), r))
                nxt[j+1] += (-1)**j * v / r
        elif i == 0:
            nxt[1] = -1/lam
        else:
            for j, v in enumerate(row):
                nxt[j] += 2*(lam+i)*v/lam
            for j, v in enumerate(prev):
                nxt[j+2] -= v/lam**2
        prev, row = row, nxt
    return out


def profile(d, k, data):
    a = transform(d, data["basis"], data["coef"])
    B = (Q(data["bound"]) + Q(1, k)) / 2
    terms = defaultdict(Q)
    terms[0] = B
    for b, divisor, pts, weight in data["cuts"]:
        w = Q(weight)/2
        require(w >= 0 and len(pts) == len(b) and type(divisor) is int and divisor > 0)
        require(all(type(bi) is int for bi in b))
        require(all(len(p) <= d and all(type(x) is int for x in p) for p in pts))
        pts = [p + [0]*(d-len(p)) for p in pts]
        terms[0] += w * sum(b)
        for bi, p in zip(b, pts):
            for bj, r in zip(b, pts):
                q = Q(sum((x-y)**2 for x, y in zip(p, r)), divisor**2)
                terms[q] -= w * bi * bj
    z = terms.pop(0)
    require(1 <= k < 2**24 and Q(1, k)-B >= Q(1, 2**52))
    require(z >= Q(1, 2**30) and z+sum(terms.values())+a[0] >= 1)
    require(all(Q(1, 2**20) <= q <= 4 for q in terms))
    require(sum(map(abs, terms.values())) <= 2**10)
    moment, total = Q(1), Q(0)
    for j, v in enumerate(a):
        if j % 2:
            moment *= Q(j, d+j-1)
        total += abs(v)/moment
    require(total <= 2 and (d not in (7, 11) or a[-1] == 0))
    terms[Q(1)] += Q(0)
    L = lcm(*(v.denominator for v in [z, *a, *terms.values()]))
    return L, int(L*z), [int(L*v) for v in a], {q: int(L*v) for q, v in terms.items()}


def advance(d, q, c, state):
    """Approximate phi_d(2 sqrt(q) (c+t)), 0 <= t <= 1, in SCALE units."""
    y, yp, err = state
    p = [y, yp]
    num, den = 4*q.numerator, q.denominator
    remainder = 0
    if c == 0:
        require(y == SCALE and yp == err == 0)
        for k in range(2, DEGREE+1):
            v, rem = divmod(-num*p[k-2], den*k*(k+d-2))
            p.append(v)
            remainder += rem
    else:
        for k in range(2, DEGREE+1):
            b = den*(k-1)*(k+d-3)*p[k-1] + num*(c*p[k-2] + (p[k-3] if k >= 3 else 0))
            v, rem = divmod(-b, den*c*k*(k-1))
            p.append(v)
            remainder += rem
    k = DEGREE
    if c:
        remainder += abs(den*k*(k+d-2)*p[k] + num*(c*p[k-1]+p[k-2]))
    remainder += abs(num*(c*p[k]+p[k-1])) + abs(num*p[k])
    err += (512*remainder + den-1)//den
    return p, (sum(p), sum(j*v for j, v in enumerate(p)), err)


def positive(poly, depth=0):
    """Prove strict positivity by lower bounds in the ordinary power basis."""
    if poly[0] + sum(v for v in poly[1:] if v < 0) > 0:
        return depth
    if depth >= 25 or poly[0] <= 0 or sum(poly) <= 0:
        return -1
    n = len(poly)-1
    left = [v << (n-j) for j, v in enumerate(poly)]
    right = left.copy()
    # Translate 2^n P(t/2) by 1 using repeated additions.
    for j in range(n):
        for i in range(n-1, j-1, -1):
            right[i] += right[i+1]
    a = positive(left, depth+1)
    if a < 0:
        return -1
    b = positive(right, depth+1)
    return max(a, b) if b >= 0 else -1


def compact(d, T, z, a, terms):
    state = {q: (SCALE, 0, 0) for q in terms}
    depth = 0
    for c in range(T//2):
        h = [0]*(DEGREE+len(a))
        h[0] = z*SCALE
        for q, v in terms.items():
            p, state[q] = advance(d, q, c, state[q])
            if q == 1:
                unit = p
            h[0] -= abs(v)*state[q][2]
            if v:
                for i, u in enumerate(p):
                    h[i] += v*u
        der = [j*u for j, u in enumerate(unit) if j > 0]
        for j, v in enumerate(a):
            h[0] -= abs(v)*(2*c+2)**j*state[1][2]
            v *= 2**(j-j%2)
            for k in range(j+1):
                w = v*comb(j, k)*c**(j-k)
                if w:
                    for i, u in enumerate(der if j % 2 else unit):
                        h[k+i] += w*u
        reduced = h[:37]
        reduced[0] -= sum(map(abs, h[37:]))
        level = positive(reduced)
        if level < 0:
            level = positive(h)
        require(level >= 0, "compact", d, c)
        depth = max(depth, level)
    return state, depth


def tail(d, T, z, a, terms, state):
    beta = Q(d-1, 2)
    Z = z*SCALE
    for q, v in terms.items():
        y, yp, err = state[q]
        lam = q - beta*(beta-1)/T**2
        require(lam > 0)
        norm2 = (abs(y)+err)**2 + (abs(Q(yp, 2)+beta*y/T)+(2+beta/T)*err)**2/lam
        radius = isqrt(norm2.numerator//norm2.denominator)+1
        require(radius**2 >= norm2)
        Z -= abs(v)*radius
        if q == 1:
            U = radius
    require(Z > 0)
    m = len(a)-1
    A, D = [0]*(m+1), [0]*(m+1)
    for j, v in enumerate(a):
        if j % 2:
            A[m-j+1] -= (d-1)*v*T**(j-1)
            D[m-j] += 2*v*T**j
        else:
            A[m-j] += 2*v*T**j
    h = [0]*(d+2)
    h[0] = 4*(2*T)**2 * Z**2
    for i in range(m+1):
        for j in range(m+1):
            k = d-1-2*m+i+j
            h[k] -= U**2*(2*T)**2*(A[i]*A[j]+D[i]*D[j])
            h[k+2] += U**2*(d-1)*(d-3)*D[i]*D[j]
    depth = positive(h)
    require(depth >= 0, "tail", d)
    return depth


def main():
    raw = Path(argv[1]).read_bytes()
    require(sha256(raw).hexdigest() == HASH)
    source = loads(raw)
    print("d K T compact_depth tail_depth")
    for d, (K, T) in enumerate(TABLE, 5):
        _, z, a, terms = profile(d, K-1, source[str(d)])
        require(T % 2 == 0)
        state, first = compact(d, T, z, a, terms)
        last = tail(d, T, z, a, terms, state)
        print(d, K, T, first, last, flush=True)
    print("Passed", len(TABLE), "profiles and tails and", sum(T//2 for K, T in TABLE), "two-unit intervals")


if __name__ == "__main__":
    main()
