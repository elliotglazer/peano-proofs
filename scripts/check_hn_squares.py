"""Finite arithmetic controls for quadratic-field rotations in dimension three.

Run with standard-library Python 3.11 or later. No graph enumeration is attempted.
"""

from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, isqrt, lcm


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def scalar():
    # Exponents of X, allowing at least one exponent unit for small factors.
    h = 2**664
    r, w, k, n, d = 100000, 25700, 1200, 16, 65
    require(100*(40+664) < h and 10**12 < 2**40, "log absorption")
    require(n*4+1 <= d and d*18+1 < k and 6*d+8+1 < k, "interpolation")
    require(factorial(18) < 2**64, "determinant factor")
    require(3*w+5*k+2 < r and 3*w+3*k+d+2 < r, "paired separation")
    require(2*14200+5*k+2 < r, "odd inverse")
    require(2*1000+5*k+3*w+2 < r, "dyadic inverse")
    require(13000+1200 == 14200 and 1300 > 1205+3, "odd block")
    require(2*w+7 < 52002 and 14200+1205+2 < 52002, "height")
    require(98001+102 < 4*26000 and 52900+8*3+104 < 4*26000,
            "discarded returns")
    require(2*w+2 < r and w < 2*26000-1, "return lifts")
    # Difference of (outer^4-inner^4)^2 in the two annular comparisons.
    # Write x=3/N. The two factors have numerator
    # 15 +/- 36x + 18x^2 +/- 12x^3. Bound x by 3/64 after dividing by x.
    x = F(3, 64)
    require(3*4*(15+18*x*x)*(36+12*x*x) < 100*225, "annular error")
    require((15-36*x-12*x**3)**2 * 9**2 > 4*64, "inner count")
    require(F(7, 44)-F(800+48*4+40, 2**16) > F(1, 8),
            "absolute discrepancy")


def primes(limit):
    return [p for p in range(2, limit+1)
            if all(p % d for d in range(2, isqrt(p)+1))]


def signed_square(a, p):
    v = pow(a, (p-1)//2, p)
    return v if v <= 1 else v-p


def two_squares(v):
    return any(x*x+isqrt(v-x*x)**2 == v for x in range(isqrt(v)+1))

def axes():
    ps = primes(4096)
    count = max_q = 0
    for m in range(1, 512, 2):
        factors = [p for p in ps if m % p == 0]
        if any(m % (p*p) == 0 for p in factors):
            continue
        M = 2*m
        q = next(q for q in ps if q % 4 == 1 and M % q
                 and signed_square(2, q) == (-1)**((m-1)//2)
                 and all(signed_square(-q, p) == 1 for p in factors))
        max_q = max(q, max_q)
        require(signed_square(-M, q) == 1, "reciprocity")
        b = next(x for x in range(q) if (x*x+M) % q == 0)
        t = next(x for x in range(M) if (q*x*x+1) % M == 0)
        solutions = 0
        # Enumerate the lattice vectors of squared norm at most M.
        for y in range(-isqrt(q), isqrt(q)+1):
            bound = isqrt(M*(q-y*y))
            start = -bound+(b*y+bound) % q
            for A in range(start, bound+1, q):
                v, remainder = divmod(A*A+M*y*y, q)
                require(remainder == 0, "second norm")
                R = (t*A+M//2) % M-M//2
                norm = R*R+v
                require(norm % M == 0, "lattice norm")
                if norm != M:
                    continue
                require(two_squares(v), "axis extraction")
                solutions += 1
        require(solutions > 0, "missing short vector")
        count += 1
    # Every rational scaling of the eight-length list leaves at least
    # one squared length with even exponent and odd part seven modulo eight.
    lengths = [1, 3, 5, 7, 2, 6, 10, 14]
    for parity, a, b in product(range(2), range(1, 8, 2), range(1, 8, 2)):
        require(sum(d % (2**parity) == 0 and
                    d//2**parity*a*b % 8 == 7 for d in lengths) == 1,
                "eight lengths")
    return count, max_q


def character_checks():
    count = 0
    for m in (1, 3, 5, 15):
        M = 8*m
        factors = [p for p in primes(m) if m % p == 0]
        for mask in range(1, 2**(2+len(factors))):
            def char(a):
                if gcd(a, M) != 1:
                    return 0
                val = (-1)**((a-1)//2) if mask & 1 else 1
                if mask & 2:
                    val *= (-1)**((a*a-1)//8)
                for j, p in enumerate(factors, 2):
                    if mask & (1 << j):
                        val *= signed_square(a, p)
                return val

            chi = [char(n) for n in range(M)]
            require(sum(chi) == 0, "period sum")
            for a, b in product(range(M), repeat=2):
                require(chi[a]*chi[b] == chi[(a*b) % M], "character product")
            for H in (3, 11, 32):
                f = [0]*(1+H*H)
                g = [0]*(1+H*H)
                for a in range(1, H*H+1):
                    for i in range(a, H*H+1, a):
                        f[i] += chi[a % M]
                for i in range(1, H+1):
                    for j in range(1, H*H//i+1):
                        g[i*j] += chi[i % M]
                        if j > H:
                            g[i*j] += chi[j % M]
                require(f == g and min(f) >= 0, "hyperbola")
                require(all(f[i*i] >= 1 for i in range(1, H+1)), "squares")
            count += 1
    return count


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def qmul(a, b):
    x, y, z, w = a
    k, l, m, n = b
    return (x*k-y*l-z*m-w*n, x*l+y*k+z*n-w*m,
            x*m-y*n+z*k+w*l, x*n+y*m-z*l+w*k)


def qconj(a):
    x, y, z, w = a
    return x, -y, -z, -w


def rot(a, b):
    # Rationalized numerator A + sqrt(2) B of the quaternion rotation.
    s = dot(a, a)+2*dot(b, b)
    t = 2*dot(a, b)
    D = s*s-2*t*t
    A, B = [], []
    for j in range(1, 4):
        e = tuple(int(i == j) for i in range(4))
        ae, be = qmul(a, e), qmul(b, e)
        aa, bb = qmul(ae, qconj(a)), qmul(be, qconj(b))
        ab, ba = qmul(ae, qconj(b)), qmul(be, qconj(a))
        x = [u+2*v for u, v in zip(aa, bb)]
        y = [u+v for u, v in zip(ab, ba)]
        require(x[0] == y[0] == 0, "real part")
        A.append(tuple(s*x[i]-2*t*y[i] for i in range(1, 4)))
        B.append(tuple(s*y[i]-t*x[i] for i in range(1, 4)))
    for i, j in product(range(3), repeat=2):
        require(dot(A[i], A[j])+2*dot(B[i], B[j]) == D*D*(i == j)
                and dot(A[i], B[j])+dot(B[i], A[j]) == 0, "two embeddings")
    return D, tuple(zip(*A)), tuple(zip(*B))

def annular():
    # For integers compare a+b*sqrt(2) to zero without real arithmetic.
    def nonneg(a, b):
        if b == 0:
            return a >= 0
        if b > 0:
            return a >= 0 or a*a <= 2*b*b
        return a >= 0 and a*a >= 2*b*b

    rows = []
    N = 2
    for raw in product(range(-1, 2), repeat=8):
        a, b = raw[:4], raw[4:]
        s = dot(a, a)+2*dot(b, b)
        t = 2*abs(dot(a, b))
        if nonneg(s-N*N, -t) and not nonneg(s-4*N*N, t):
            sample = rot(a, b)
            require(N**4 <= sample[0] < 16*N**4, "annular denominator")
            rows.append(sample)
    return rows


def invert_rows(rows, size):
    # Return original independent rows with indices, plus determinant
    # magnitude, using exact elimination with a moving basis.
    pivots = {}
    chosen = []
    det = F(1)
    for index, row in enumerate(rows):
        v = list(map(F, row))
        for j, p in pivots.items():
            if v[j]:
                x = v[j]
                v = [a-x*b for a, b in zip(v, p)]
        j = next((i for i, x in enumerate(v) if x), None)
        if j is None:
            continue
        det *= abs(v[j])
        pivots[j] = [x/v[j] for x in v]
        chosen.append((index, row))
        if len(pivots) == size:
            require(det.denominator == 1, "integral determinant")
            return chosen, int(det)
    raise ArithmeticError("insufficient rank")


def solve(chosen, rhs):
    matrix = [list(map(F, row))+[F(b)] for (_, row), b in zip(chosen, rhs)]
    for j in range(len(matrix)):
        k = next(i for i in range(j, len(matrix)) if matrix[i][j])
        matrix[j], matrix[k] = matrix[k], matrix[j]
        p = matrix[j][j]
        matrix[j] = [v/p for v in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [x-row[j]*y for x, y in zip(row, matrix[j])]
    return tuple(row[-1] for row in matrix)


def projections(sample, index):
    _, A, B = sample
    if not index:
        return [a+b for a, b in zip(A, B)]
    return [tuple(2*x for x in b)+a for a, b in zip(A, B)]


def project(sample, index, z):
    d = sample[0]
    return tuple(dot(row, z)/F(d) for row in projections(sample, index))

def interpolation():
    samples = annular()
    matrix = [sum(A+B, ()) for _, A, B in samples]
    chosen, det = invert_rows(matrix, 18)
    p = 65537
    # Rational rotation about the first axis with denominator p.
    T = [(F(1), F(0), F(0)), (F(0), F(-65535, p), F(-512, p)),
         (F(0), F(512, p), F(-65535, p))]
    for j, k in product(range(3), repeat=2):
        require(dot(T[j], T[k]) == (j == k), "rational tail")
    z = (F(1, 9), F(-7, 12), F(5, 4), F(4, 3), F(-6, 5), F(5, 2))
    q = lcm(*(x.denominator for x in z))
    common = lcm(*(a[0] for a in samples))
    integral = tuple(u*q*p*common for u in z)
    cleared_cases = 0
    for i in (0, 1):
        six, determinant = invert_rows(
            (row for sample in samples for row in projections(sample, i)), 6)
        m = [project(samples[j//3], i, z)[j % 3] for j, _ in six]
        right = [x*samples[j//3][0] for x, (j, _) in zip(m, six)]
        require(solve(six, right) == z, "recover pair")
        require(determinant*lcm(*(x.denominator for x in m)) % q == 0,
                "pair denominator")

        for row in T:
            for pair in (z, integral):
                right = [dot(row, project(samples[j], i, pair))*samples[j][0]
                         for j, _ in chosen]
                coeff = solve(chosen, right)
                x, y = pair[:3], pair[3:]
                u, v = (x, y) if i == 0 else (y, tuple(2*a for a in x))
                target = tuple(a*b for group in (u, v) for a in row for b in group)
                require(coeff == target, "row interpolation")
                denominator = lcm(*(r.denominator for r in right))
                require(all((r*det*denominator).denominator == 1 for r in coeff),
                        "tensor denominator")
                if pair == integral:
                    require(all(r.denominator == 1 for r in right), "integral hits")
                    for sample in samples:
                        image = dot(row, project(sample, i, integral))
                        require(image.denominator == 1, "transfer to whole sample")
                        cleared_cases += 1

    # A nonintegral preimage of an integral rotation output can occur
    # at a fixed T. Probability control before conditioning is essential.
    bad = T[1]
    require(any(v.denominator == p for v in bad)
            and tuple(dot(row, bad) for row in T) == (0, 1, 0), "early fixing of T")
    # A rotation family lying in the rational subspace misses y.
    identity = rot((1, 0, 0, 0), (0, 0, 0, 0))
    one_sided = (0, 0, 0, 0, F(1, p), 0)
    require(project(identity, 0, one_sided) == (0, 0, 0)
            and project(identity, 1, one_sided)[1].denominator == p,
            "rational rotations")
    return len(samples), abs(det).bit_length(), cleared_cases


def time_in_band():
    # Enumerate every schedule for small numbers of primes, including
    # first failure and exit. Marks are chosen before the step.
    checks = 0
    low, high = -1, 2
    for n, end in product((2, 3, 4), (3, 5, 7)):
        shifts = [10**i for i in range(n)]
        for start in (-2, -1, 1, 3):
            active = selected = 0
            for schedule in product(range(n), repeat=6):
                E = [start-a-(i % 2) for i, a in enumerate(shifts)]
                picks = 0
                for j, p in enumerate(schedule):
                    values = [a+b for a, b in zip(E, shifts)]
                    level = max(values)
                    if low <= level <= high:
                        active += 1
                        if values.index(level) == p:
                            selected += 1
                            picks += 1
                    if j == end and p == 1:
                        break
                    E[p] += 1+(j % 2)
                require(picks <= high-low+2, "band duration")
                checks += 1
            require(active == n*selected, "uniform marks")
    return checks


def main():
    scalar()
    print("Scalar, volume and signed-error margins: passed")
    count, max_q = axes()
    print("Even square-free targets:", count, "largest auxiliary prime:", max_q)
    print("Real character products:", character_checks())
    count, bits, checks = interpolation()
    print("Annulus samples:", count, "18-row determinant bits:", bits)
    print("Integral row projections:", checks)
    print("Marked-prime schedules:", time_in_band())
    print("Eight-length, rational-subspace and fixed-rotation controls: passed")


if __name__ == "__main__":
    main()
