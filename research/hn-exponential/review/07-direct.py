"""Independent integer check for Theorem 25, Python 3.12 standard library.

Usage: python -I -B 07-direct.py DIRECTORY
DIRECTORY contains double.tex and notes/coefficients.json.
No imports from the two supplied verification programs.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path
import re
import sys

TEX = "6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062"
DATA = "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c"
H = 4
N = 120
S = 1 << 384
MARGIN = F(1, 1 << 52)


def table(dirpath):
    src = (dirpath / "double.tex").read_bytes()
    raw = (dirpath / "notes" / "coefficients.json").read_bytes()
    assert sha256(src).hexdigest() == TEX and sha256(raw).hexdigest() == DATA
    tex = src.decode("utf8").split(r"\label{tab:orders}")[1].split(r"\bottomrule")[0]
    fields = re.findall(r"(\d+)&(\d+)&([CDT])&(\d+)", tex.replace(r"\,", ""))
    data = json.loads(raw)
    assert len(fields) == len(data) == 20
    assert sorted(int(d) for d, *_ in fields) == list(range(5, 25))
    assert sum(int(T) for *_, T in fields) == 9608
    for d, K, origin, T in sorted(fields, key=lambda x: int(x[0])):
        assert origin == data[d]["origin"] and int(T) % (2 * H) == 0
        yield int(d), int(K), int(T), data[d]


def basis(d, row):
    # Divide each s^(2i) coefficient by its counterpart in phi_d.
    # The resulting polynomials in i can be compared identically.
    def multiply(p, root, factor):
        v = [F(0)] * (len(p) + 1)
        for j, a in enumerate(p):
            v[j] -= a * root * factor
            v[j+1] += a * factor
        return v

    m = (d-1)//2
    nu = F(d-2, 2)
    right = [F(0)] * (m+1)
    p = [F(1)]
    use_h = row["origin"] != "T"
    assert row["basis"] == ("h" if use_h else "phi")
    assert use_h == (d not in (7, 11))
    assert len(row["coef"]) == m + int(use_h)
    for j, a in enumerate(map(F, row["coef"])):
        for r, b in enumerate(p):
            right[r] += a*b
        p = multiply(p, j, -2/nu) if use_h else multiply(p, j-nu, 1/(nu-j))
    out = [F(0)] * (m+1)
    for j in reversed(range(m+1)):
        p = [F(1)]
        for r in range(j//2):
            p = multiply(multiply(p, r, -4), r-nu, 1)
        if j % 2:
            p = multiply(p, j//2, 2)
        assert len(p) == j+1 and p[-1]
        out[j] = right[j]/p[-1]
        for r, b in enumerate(p):
            right[r] -= out[j]*b
    assert not any(right) and (use_h or not out[m])
    if d % 2:
        assert (out[m] == 0) == (d in (7, 11))
    return out


def collect(d, K, row):
    a = basis(d, row)
    assert sum(abs(v) * prod(F(d+2*r, 1+2*r) for r in range((j+1)//2))
               for j, v in enumerate(a)) <= 2
    k = K-1
    b0 = F(row["bound"])
    B = (b0 + F(1, k))/2
    assert 1 <= k < 2**24 and k*b0 < 1 <= K*b0 and F(1, k)-B >= MARGIN
    at_zero = B
    l = {}
    for b, den, pts, weight in row["cuts"]:
        assert len(b) == len(pts) > 0 and type(den) is int and den > 0
        assert all(type(x) is int for x in b)
        assert all(len(p) == len(pts[0]) <= d and all(type(x) is int for x in p)
                   for p in pts)
        w = F(weight)
        assert w >= 0
        at_zero -= w * (sum(b)**2-sum(b)) / 2
        for i, p in enumerate(pts):
            for j in range(i):
                q = F(sum((x-y)**2 for x, y in zip(p, pts[j], strict=True)), den**2)
                assert q > 0
                l[q] = l.get(q, 0) - w*b[i]*b[j]
    z = at_zero - sum(l.values())
    assert at_zero + a[0] >= 1 and z >= F(1, 2**30)
    l = {q: v for q, v in l.items() if v}
    assert sum(map(abs, l.values())) <= 1024
    assert all(F(1, 2**20) <= q <= 4 for q in l)
    scale = lcm(*(v.denominator for v in [*a, z, *l.values(), MARGIN]))

    def integer(v):
        assert (scale*v).denominator == 1
        return int(scale*v)

    return [integer(v) for v in a], integer(z-MARGIN), {q: integer(v) for q, v in l.items()}


def series(d, q, c):
    # Evaluate directly at the integer c. No data propagate between centers.
    a, b = q.as_integer_ratio()
    x = 1 + isqrt(a*c*c//b)
    n = 2*x + 512
    extra = 2*x + 16
    scale = S << extra
    y = scale
    for i in range(n, 0, -1):
        y = scale - (a*c*c*y)//(2*b*i*(d+2*i-2))
    # Horner rounding cost < exp(x)/scale < 2^-400 before final truncation.
    # The sphere integral Taylor remainder is at most
    # x^(2n+2)/(2n+2)! < (3/4)^(2n+2) < 2^-400.
    return y >> extra


def center(d, q, c):
    a, b = q.as_integer_ratio()
    f = series(d, q, c)
    g = (-a*c*series(d+2, q, c))//(b*d)
    # f_q'(c) = -(q*c/d) phi_(d+2)(sqrt(q)*c)
    return f, g, 2, 2 + (2*a*c)//(b*d)


def local(d, q, c):
    # Taylor coefficients in y = (s-c)/H, with individual coefficient errors.
    f, g, ef, eg = center(d, q, c)
    a, b = q.as_integer_ratio()
    v = [f, H*g]
    err = [ef, H*eg]
    for j in range(2, N+1):
        weights = [H*b*(j-1)*(j+d-3), H**2*a*c, H**3*a]
        den = c*j*(j-1)*b
        v.append((-sum(w*u for w, u in zip(weights, reversed(v))))//den)
        inherited = sum(w*u for w, u in zip(weights, reversed(err)))
        err.append(1 + (inherited + den - 1)//den)
    # Bound both the value and s-derivative errors used in the sum.
    # For q=1 the derivative remainder needs only H^N/N!.
    e = sum(max(1, j)*u for j, u in enumerate(err)) + 1 + S*8**N//factorial(N)
    return v, e


def positive(p):
    # Taylor lower bound to order one on dyadic intervals in [-1,1].
    # All arithmetic is integral after multiplying by 2^(h*degree).
    if p[0] >= sum(map(abs, p[1:])):
        return 0
    n = len(p)-1
    assert n >= 2
    curvature = sum(j*(j-1)*abs(a)//2 for j, a in enumerate(p))
    todo = [(0, 0)]
    depth = 0
    while todo:
        t, h = todo.pop()
        depth = max(depth, h)
        value, slope = p[-1], 0
        for j in reversed(range(n)):
            slope = t*slope + value
            value = t*value + (p[j] << ((n-j)*h))
        if value - abs(slope) >= curvature << ((n-2)*h):
            continue
        assert value > 0 and h < 48, (value, t, h)
        todo.extend([(2*t-1, h+1), (2*t+1, h+1)])
    return depth


def block(d, c, a, z, l):
    p = [z*H*S] + [0]*(N+len(a)-1)
    for q in sorted({F(1), *l}):
        v, error = local(d, q, c)
        if q in l:
            for j, u in enumerate(v):
                p[j] += H*l[q]*u
            p[0] -= H*abs(l[q])*error
        if q == 1:
            for j, w in enumerate(a):
                if not w:
                    continue
                p[0] -= H*abs(w)*(c+H)**j*error
                for r in range(j+1):
                    factor = w * comb(j, r) * c**(j-r) * H**r
                    if j % 2 == 0:
                        for i, u in enumerate(v):
                            p[i+r] += H*factor*u
                    else:
                        for i, u in enumerate(v[1:], 1):
                            p[i+r-1] += factor*i*u
    return positive(p)


def tail(d, T, a, z, l):
    # Direct new evaluations at T and rational energy bounds.
    beta = F(d-1, 2)
    m = (d-1)//2
    lam = beta*(beta-1)/T**2
    U = {}
    for q in sorted({F(1), *l}):
        assert q > lam
        f, g, ef, eg = center(d, q, T)
        r = abs(g + beta*f/T) + eg + beta*ef/T
        U[q] = 1 + isqrt(int((abs(f)+ef)**2 + r*r/(q-lam)))
    Z = S*z - sum(abs(w)*U[q] for q, w in l.items())
    assert Z > 0
    # Build the normal form at x=T/s in the variable y=2x-1 directly.
    def power(n):
        return [F(comb(n, i), 2**n) for i in range(n+1)]

    def add(p, k, r):
        for j, b in enumerate(r):
            p[j] += k*b

    def mul(p, r):
        res = [F(0)]*(len(p)+len(r)-1)
        for i, b in enumerate(p):
            for j, c in enumerate(r):
                res[i+j] += b*c
        return res

    A = [F(0)]*(m+1)
    D = A.copy()
    for j, w in enumerate(a):
        if j % 2:
            add(D, w*T**j, power(m-j))
            add(A, -beta*w*T**(j-1), power(m-j+1))
        else:
            add(A, w*T**j, power(m-j))
    Q = [F(1), F(0), F(0)]
    add(Q, -lam, power(2))
    p = mul(Q, mul(D, D))
    add(p, 1, mul(A, A))
    p = [-U[1]**2*b for b in mul(power(d-1-2*m), p)]
    p[0] += Z**2
    scale = lcm(*(b.denominator for b in p))
    return positive([int(b*scale) for b in p])


def constants(d, a):
    m = (d-1)//2
    assert 9*(d-1)**(d-1) < 2**108
    assert 2**54 * 1024 * 2**30 < (2**90)**2
    E = 2**134
    assert 8*2**24 * 2**54 * 2 * 2**52 <= E
    EA = 2*E**3 * (8*(m+1)*E**3)**m
    assert EA <= 2**(403+409*m) <= 2**4902
    if d % 2 == 0 or d in (7, 11):
        R = 2**(900 if d % 2 == 0 else 1024)
        assert (d % 2 == 0 or not a[m]) and R**d >= EA**4
        assert EA * isqrt(R)**m <= 2**9852
    else:
        assert 4902 + m*(100 + 4903*(2*EA)**2) < 2**9822
    assert d*(2**26+32*(d-1).bit_length()) < 2**32


def main():
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    print("Python", sys.version.split()[0])
    print("double.tex", TEX)
    print("coefficients.json", DATA)
    print("d K T blocks max_depth tail_depth")
    count = 0
    for d, K, T, row in table(Path(sys.argv[1])):
        a, z, l = collect(d, K, row)
        constants(d, a)
        tail_depth = tail(d, T, a, z, l)
        centers = range(H, T, 2*H)
        depths = [block(d, c, a, z, l) for c in centers]
        count += len(depths)
        print(d, K, T, len(depths), max(depths), tail_depth, flush=True)
    assert count == 1201
    print("Verified F(s) >= 2^-52 on", count, "blocks and 20 tails.")


if __name__ == "__main__":
    main()
