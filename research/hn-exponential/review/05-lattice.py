"""Independent arithmetic checks for §§10.1–10.6, with Python's standard library.

Run python -I -B -S review/05-lattice.py from the directory containing double.tex.
An optional argument gives that directory. The frozen witness formatter is the
object of a comparison. No supplementary proof checker is imported.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path
import platform
import runpy
import sys


TABLE = [
    (24, 32), (54, 64), (110, 304), (180, 32), (357, 56),
    (756, 432), (1501, 928), (2819, 512), (5616, 472), (13123, 968),
    (24547, 704), (44827, 672), (86558, 1120), (180289, 424), (340061, 96),
    (696407, 248), (1485502, 1416), (3042087, 624), (5790982, 392), (10515016, 112),
]
BITS = 288
ONE = 1 << BITS
DEGREE = 72


def digest(path, expected):
    actual = sha256(path.read_bytes()).hexdigest()
    assert actual == expected, (path.name, actual)
    print(actual, path.name)


def integer_ceil_sqrt(r):
    """Least integer no smaller than the square root of a nonnegative rational."""
    assert r >= 0
    v = isqrt(r.numerator // r.denominator)
    return v + int(v * v < r)


def check_constants():
    # e^x is bounded above by a partial sum and a geometric remainder.
    def exp_upper(x):
        return sum(x**i / factorial(i) for i in range(9)) + (
            x**9 / factorial(9) / (1 - x / 10))
    assert exp_upper(F(11, 6)) * 2 * F(147, 32) < 60
    assert 2**7 * factorial(7) <= 7**7
    assert (F(6, 5) ** 4) > 2 and (F(7, 6) ** 4) < 2
    assert 180**2 * 8 < 512**2
    assert F(1, 1024) + F(512 * 6, 2**20) < F(1, 128)
    assert F(1, 64) + F(2, 2**60) < F(1, 32)
    assert 2**26 - 48 * 2**20 > 1029 + 17
    # Check both the recurrence and the closed form on truncated example chains.
    cs = [lcm(*range(1, 2**i + 1)) for i in range(1, 12)]
    denominator = 1
    for M in range(1, 2049):
        assert denominator == prod(c ** ((M - 1) // 2**(5*i//4))
                                    for i, c in enumerate(cs, 1))
        for i, c in enumerate(cs, 1):
            if M % 2**(5*i//4) == 0:
                denominator *= c


def check_recipe(recipe, d, target, gap, order, table):
    D = d if table else 4 * (d // 4)
    output = recipe(d, table)
    assert output[:3] == [
        f"Ambient dimension {d}, grid dimension D = {D}. Append {d-D} zeros.",
        f"Chromatic number at least {target}. Order strictly less than {order}.",
        f"u = {gap}"]
    # This comparison tests the varying fields. The fixed instructions for
    # vertices, adjacency and deletion are checked against the proof by hand.


def scalar_data(row, d, k):
    """Derive the coefficients from the Euler operator s*d/ds."""
    m = (d - 1) // 2
    B0 = F(row['bound'])
    assert k * B0 < 1 <= (k + 1) * B0 and 1 <= k < 2**24
    B = (B0 + F(1, k)) / 2
    assert F(1, k) - B >= F(1, 2**52)
    z = B
    weights = {}
    for b, denominator, coordinates, w in row['cuts']:
        assert isinstance(denominator, int) and denominator > 0
        assert len(b) == len(coordinates) and all(isinstance(v, int) for v in b)
        assert all(len(p) == len(coordinates[0]) <= d for p in coordinates)
        assert all(isinstance(x, int) for p in coordinates for x in p)
        w = F(w)
        assert w >= 0
        z += w * sum(b) / 2
        for i, p in enumerate(coordinates):
            for j, v in enumerate(coordinates):
                q = F(sum((x - y)**2 for x, y in zip(p, v)), denominator**2)
                coef = -w * b[i] * b[j] / 2
                if q:
                    weights[q] = weights.get(q, 0) + coef
                else:
                    z += coef
    weights = {q: w for q, w in weights.items() if w}
    assert all(F(1, 2**20) <= q <= 4 for q in weights)
    assert z >= F(1, 2**30) and sum(map(abs, weights.values())) <= 2**10
    coeff = [F(0)] * (m + 1)
    basis = [F(1)]
    assert row['basis'] in ('phi', 'h')
    assert len(row['coef']) <= m + 1
    for r, value in enumerate(row['coef']):
        for j, a in enumerate(basis):
            coeff[j] += F(value) * a
        if r == len(row['coef']) - 1:
            break
        # h_{r+1}=(2r-s*d/ds)h_r/lambda. For the other basis,
        # phi_{d-2r-2}=(1+s*d/ds/(d-2r-2))phi_{d-2r}.
        if row['basis'] == 'h':
            scale, shift = F(-2, d - 2), 2 * r
        else:
            assert d - 2*r - 2 >= 3
            scale, shift = F(1, d - 2*r - 2), -(d - 2*r - 2)
        nxt = [F(0)] * (r + 2)
        for j, a in enumerate(basis):
            nxt[j] += scale * a * (j - shift - (d - 1) * (j % 2))
            nxt[j+1] += scale * a * (-1)**j
        basis = nxt
    moments = [F(1)]
    for j in range(m):
        moments.append(moments[-1] * F(2*j + 1, d + 2*j))
    assert sum(abs(a) / moments[(j+1)//2] for j, a in enumerate(coeff)) <= 2
    assert z + sum(weights.values()) + coeff[0] >= 1
    if d in (7, 11):
        assert coeff[-1] == 0
    H = lcm(z.denominator, *(a.denominator for a in coeff + list(weights.values())))
    return int(H*z), {q: int(H*w) for q, w in weights.items()}, [int(H*a) for a in coeff]


def check_size(recipe, d, K, coeff):
    m = (d - 1) // 2
    critical = d % 2 == 1 and coeff[-1] != 0
    assert critical == (d in (5, 9, 13, 15, 17, 19, 21, 23))
    E = 2**134
    assert 9 * (d-1)**(d-1) < 2**108
    assert 8 * (K-1) * 2**54 * 2 * 2**52 <= E
    assert 54 + 10 - 90*(d-1)//2 < -30
    EA = 2 * E**3 * (8*(m+1)*E**3)**m
    assert EA <= 2**(403+409*m)
    if critical:
        C = 2 * EA
        log_upper = (EA-1).bit_length() + m*(100 + (C*C-1)*(C-1).bit_length())
        assert log_upper < 2**9822 and 2**9822 + 32 < 2**10000
        gap, order = "2^(2^9822)", "2^(2^(2^10000))"
    else:
        root = 2**(450 if d % 2 == 0 else 512)
        assert root**(2*d) >= EA**4 and root**2 >= 2**100
        assert EA * root**m <= 2**9852 and 9852 + 32 < 10000
        gap, order = "2^9852", "2^(2^10000)"
    assert d * (2**26 + 32*(d-1).bit_length()) < 2**32
    check_recipe(recipe, d, str(K), gap, order, True)


def approximate(d, q, c, previous):
    """Return p(t) in units of ONE^-1 and the next endpoint with an error.

    The residual is recomputed from p. The bound integrates each absolute
    monomial separately, using 1/(c+t) <= 1/c or the exact factor 1/t at c=0.
    """
    u, v = q.numerator, q.denominator
    start, slope, error = previous
    p = [start, slope]
    for j in range(DEGREE - 1):
        if c:
            top = -((j+1)*(j+d-1)*v*p[j+1] + u*(c*p[j] + (p[j-1] if j else 0)))
            bottom = v*c*(j+1)*(j+2)
        else:
            top = -u*p[j]
            bottom = v*(j+2)*(j+d)
        p.append((top + bottom//2)//bottom)
    residual = [0] * (DEGREE + 2)
    for j, a in enumerate(p):
        if j >= 2:
            residual[j-2] += v*c*j*(j-1)*a
        if j >= 1:
            residual[j-1] += v*j*(j+d-2)*a
        residual[j] += u*c*a
        residual[j+1] += u*a
    assert c or not residual[0]
    # A ceiling in residual units at each summand, then one overall ceiling.
    increment = sum((abs(a) + j) // (j+1) for j, a in enumerate(
        residual if c else residual[1:]))
    den = v * max(1, c)
    error += (integer_ceil_sqrt(1 / q)*increment + den-1) // den
    return p, (sum(p), sum(j*a for j, a in enumerate(p)), error)


def certify(b, limit):
    """Enclose on [0,1] by centered power series on dyadic subintervals.

    A nonconstant even power on [-1,1] lies in [0,1]. Odd powers lie in
    [-1,1]. Factor 2^n clears a change x -> (x +/- 1)/2 at each level.
    """
    if b[0] + sum(min(a, 0) for a in b[1:]) >= 0:
        return 0
    n = len(b)-1
    def visit(p, sign, depth):
        t = [0] * (n+1)
        for j, a in enumerate(p):
            a <<= n-j
            for i in range(j+1):
                t[i] += (-a if sign < 0 and (j-i) % 2 else a) * comb(j, i)
        lower = t[0] - sum(map(abs, t[1::2])) + sum(min(a, 0) for a in t[2::2])
        if lower >= 0:
            return depth
        if depth == limit or t[0] < 0:
            return None
        left = visit(t, -1, depth+1)
        if left is None:
            return None
        right = visit(t, 1, depth+1)
        return None if right is None else max(left, right)
    return visit(b, 1, 0)


def bounded_interval(d, c, z, weights, coeff, states):
    b = [0] * (DEGREE + len(coeff))
    b[0] = z * ONE
    for q in states:
        p, states[q] = approximate(d, q, c, states[q])
        if q in weights:
            w = weights[q]
            b[0] -= abs(w) * states[q][2]
            for i, a in enumerate(p):
                b[i] += w*a
        if q == 1:
            unit = p
    for parity in (0, 1):
        p = unit if parity == 0 else [i*a for i, a in enumerate(unit)][1:]
        for r in range(len(coeff)):
            factor = sum(comb(j, r)*coeff[j]*c**(j-r)
                         for j in range(r, len(coeff)) if j % 2 == parity)
            for i, a in enumerate(p):
                b[i+r] += factor * a
    b[0] -= states[F(1)][2] * sum(abs(a)*(c+1)**j for j, a in enumerate(coeff))
    # At low degree we may pay for every omitted negative coefficient at t=1.
    short = b[:25]
    short[0] += sum(min(0, v) for v in b[25:])
    depth = certify(short, 18)
    if depth is None:
        depth = certify(b, 25)
    assert depth is not None, (d, c)
    return depth


def infinite_tail(d, T, z, weights, coeff, states):
    beta, m = F(d-1, 2), (d-1)//2
    h = beta*(beta-1)/T**2
    U = {}
    for q, (f, fp, err) in states.items():
        assert q > h
        V = (abs(f)+err)**2 + (abs(fp + beta*f/T)+(2+beta/T)*err)**2 / (q-h)
        U[q] = integer_ceil_sqrt(V)
    Z = z*ONE - sum(abs(w)*U[q] for q, w in weights.items())
    assert Z > 0
    A, D = [F(0)]*(m+1), [F(0)]*(m+1)
    for j, a in enumerate(coeff):
        if j % 2:
            D[m-j] += a*T**j
            A[m-j+1] -= beta*a*T**(j-1)
        else:
            A[m-j] += a*T**j
    tail = [F(Z**2)] + [F(0)]*(d+1)
    for i in range(m+1):
        for j in range(m+1):
            t = i+j+d-1-2*m
            tail[t] -= U[F(1)]**2 * (A[i]*A[j]+D[i]*D[j])
            tail[t+2] += U[F(1)]**2 * h*D[i]*D[j]
    scale = lcm(*(v.denominator for v in tail))
    depth = certify([int(scale*v) for v in tail], 25)
    assert depth is not None, (d, "tail")
    return depth


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print(platform.python_implementation(), platform.python_version())
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    notes = base / "notes"
    digest(base / "double.tex", "6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062")
    digest(notes / "witness.py", "3adb895dcb5845a12b2e7085c383baefafa708e1592d675afe3f5facaaffd0b8")
    digest(notes / "coefficients.json", "33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c")
    recipe = runpy.run_path(str(notes / "witness.py"))["recipe"]
    data = json.loads((notes / "coefficients.json").read_text(encoding="utf-8"))
    check_constants()
    for d in range(16, 1025):
        D = 4 * (d // 4)
        assert D-8 >= d-11 and D.bit_length()+27+6*D*D < 7*d*d
        check_recipe(recipe, d, f"2^{D-8} + 1", f"2^{6*D*D}", f"2^(2^{7*d*d})", False)
    print("Constants, chain lengths 1 through 2048, uniform recipe d=16 through 1024 passed.")
    print("Degree", DEGREE, "precision bits", BITS)
    total = 0
    print("d K intervals scales max_interval_depth tail_depth")
    for d, (K, T) in enumerate(TABLE, 5):
        z, w, coeff = scalar_data(data[str(d)], d, K-1)
        check_size(recipe, d, K, coeff)
        states = {q: (ONE, 0, 0) for q in set(w) | {F(1)}}
        depth = max(bounded_interval(d, c, z, w, coeff, states) for c in range(T))
        tail_depth = infinite_tail(d, T, z, w, coeff, states)
        print(d, K, T, len(states), depth, tail_depth, flush=True)
        total += T
    assert total == 9608
    print("Passed 20 table recipes, 9608 intervals and 20 infinite tails.")


if __name__ == "__main__":
    main()
