"""Exact tests for the four-variable sphere and quaternion argument. Python 3.11+."""

from collections import Counter
from fractions import Fraction as F
from math import gcd


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def scalar():
    cases = 0
    for u in (1, 2, 7, 31, 2**40, 2**80 + 1):
        for ell in (0, 1, 17, 300, 2**40):
            logu = (u-1).bit_length()
            h = 2**14 * u * (16 + ell + logu)
            m = 2**12 * u
            j = m * (2*ell + 3)
            require(2*j <= h and 20*h*2**240 <= h**16, "H")
            require(64*128 + h//2 <= h and 20*128 <= h, "tails")
            require(6 + 2*ell + 20 + logu <= h//64, "normalized error")
            require(16*h >= 59 + 2*ell + 4*logu, "multiplicity")
            require(ell+8*h+1+m*(12+logu) <= 9*h, "factorial bits")
            require(75+5*logu+ell <= h, "box bits")
            require(F(1, 1024*u)+F(3, m)+F(4*(2*ell+3), j) < F(1, 128*u),
                    "character bound")
            cases += 1
    return cases


def primes(n):
    return [p for p in range(2, n+1) if all(p % d for d in range(2, p))]


def fourth_moments():
    # Sum_b |K_p(b,1)|^4 equals p times a root-of-unity sum with this
    # histogram. Equal multiplicities at all nonzero roots make it rational.
    cases = 0
    for p in primes(101)[1:]:
        rows = [Counter() for _ in range(p)]
        for x in range(1, p):
            for y in range(1, p):
                rows[(x+y) % p][(pow(x, -1, p) + pow(y, -1, p)) % p] += 1
        hist = [0]*p
        for row in rows:
            for a in row:
                for b in row:
                    hist[(a-b) % p] += row[a]*row[b]
        require(len(set(hist[1:])) == 1, "moment rationality")
        require(p*(hist[0]-hist[1]) <= 3*p**3, "moment")
        cases += 1
    return cases

def local_counts():
    checks = 0
    for p in primes(127):
        q = p
        while q <= 128:
            row = [1] + [0]*(q-1)
            for _ in range(4):
                row = [sum(row[(n-x*x) % q] for x in range(q)) for n in range(q)]
            require(sum(row) == q**4, "total")
            # Unnormalized fourth power at primitive q-th roots. After
            # subtracting its predicted rational value the polynomial
            # is a multiple of Phi_(p^j) exactly when each fibre is constant.
            target = q*q if p > 2 else (0 if q == 2 else -4*q*q)
            poly = row.copy()
            poly[0] -= target
            for n in range(q//p):
                require(len(set(poly[n::q//p])) == 1, "Gauss fourth power")
            for n in range(1, q):
                pk = 1
                while n % (pk*p) == 0:
                    pk *= p
                if p == 2:
                    expected = 1 if pk == 1 else F(3, pk)
                else:
                    # Primitive conductor sums through v_p(n)+1.
                    expected = (1 + F(1, p)*(1-F(1, pk)) - F(1, pk*p*p))
                require(F(row[n], q**3) == expected, "local mass")
                checks += 1
            q *= p
    return checks


def farey():
    cases = 0
    for u in range(2, 54):
        fractions = sorted(F(a, q) for q in range(1, u+1)
                           for a in range(q) if gcd(a, q) == 1)
        fractions.append(F(1))
        for i in range(1, len(fractions)-1):
            a, q = fractions[i].as_integer_ratio()
            for step in (-1, 1):
                r = fractions[i+step].denominator
                require(u-q < r <= u and (a*r + step) % q == 0, "neighbour")
                require(q*u < q*(q+r) <= 2*q*u, "arc")
                cases += 1
    return cases

def matrix_check():
    # Pairs represent a+b*sqrt(2). Matrix of four times left multiplication.
    a, b, c, d = (-3, 0), (1, 0), (0, 1), (2, 0)

    def neg(v):
        return -v[0], -v[1]

    def dot(x, y):
        return (sum(r*t + 2*s*u for (r, s), (t, u) in zip(x, y)),
                sum(r*u + s*t for (r, s), (t, u) in zip(x, y)))

    mat = [(a, neg(b), neg(c), neg(d)), (b, a, neg(d), c),
           (c, d, a, neg(b)), (d, neg(c), b, a)]
    for i, row in enumerate(mat):
        for j, col in enumerate(zip(*mat)):
            require(dot(row, mat[j]) == (16*(i == j), 0), "orthogonal")
            r, s = dot(row, col)
            t, u = mat[i][j]
            require((r+6*t+16*(i == j), s+6*u) == (0, 0), "trace")
    return 16


def v2(n):
    return (n & -n).bit_length()-1


def recurrences():
    checks = 0
    # Integer recurrence for 2^i y_i with arbitrary integral initial values.
    for a in range(-18, 19):
        for b in range(-18, 19):
            x, y = a, b
            counts = Counter()
            for i in range(80):
                if x:
                    counts[i-v2(x)] += 1
                x, y = y, -3*y-4*x
            require(max(counts.values(), default=0) <= 2, "repeated exponent")
            checks += 1
    v = [0, 1]  # 2^(i-1) U_i
    for _ in range(256):
        v.append(-3*v[-1] - 4*v[-2])
    require(all(x % 2 for x in v[1:]), "interpolation denominator")
    for h in range(1, 80):
        for k in range(h+1, 120):
            # sin(h theta) sin((k+1)theta)
            # = sin(k theta) sin((h+1)theta) - sin((k-h)theta) sin(theta).
            require(v[h]*v[k+1] == v[k]*v[h+1] - v[k-h]*4**h, "interpolation")
    return checks

def odd_centres():
    odds = [1]
    for j in range(1, 90):
        odds.append(odds[-1] * (j >> v2(j)))
    checks = 0
    for i in range(1, 27):
        for p in primes(43)[1:]:
            for j in range(i, 90):
                denominator = F(2*odds[i], p*odds[j]).denominator
                require(denominator % p**(1+(j-i)//p) == 0, "factorial valuation")
                checks += 1
    return checks


def controls():
    # An odd chain never changes the conductor of this dyadic phase.
    require(all(F(1, 2).denominator == F(m, 2).denominator
                for m in range(1, 41, 2)), "parity control")
    # Integral trace zero in place of -3/2 permits a repeating denominator.
    x, y = F(1, 2), F(1, 2)
    seen = []
    for _ in range(12):
        seen.append(x.denominator)
        x, y = y, -x
    require(seen == [2]*12, "trace control")


def main():
    print("Scalar parameters:", scalar())
    print("Prime fourth moments:", fourth_moments())
    print("Local masses:", local_counts())
    print("Farey neighbours:", farey())
    print("Quaternion entries:", matrix_check())
    print("Rational recurrences:", recurrences())
    print("Odd valuation tests:", odd_centres())
    controls()
    print("Odd chain and integral trace controls: passed")


if __name__ == "__main__":
    main()
