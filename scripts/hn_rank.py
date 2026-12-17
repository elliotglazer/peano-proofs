"""Exact finite diagnostics for the square-class paper. Python 3.11+, no inputs."""

from fractions import Fraction
from itertools import product
from math import gcd, prod

PRIMES = (2, 3, 5, 7)
F = 1679
E = 24
K = 8 * E + 7
F0 = K + E + 3


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def rank(rows):
    """Rational rank for a nonempty matrix."""
    rows = [list(map(Fraction, row)) for row in rows]
    r = 0
    for col in range(len(rows[0])):
        pivot = next((k for k in range(r, len(rows)) if rows[k][col]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for k in range(r + 1, len(rows)):
            multiple = rows[k][col] / rows[r][col]
            rows[k] = [x - multiple * y for x, y in zip(rows[k], rows[r], strict=True)]
        r += 1
    return r


def tensor_bound(labels, vectors):
    """Uniform law. Each nonsingleton conditional fibre contributes one bit."""
    dimension = rank([(1, a, b, a*b) for a, b in vectors])
    gain = sum(sum(z[k] == w[k] for w in labels) > 1
               for z in labels for k in range(2))
    return dimension ** len(labels) >= 2**gain


def check_tensors():
    grid = list(product((-1, 0, 1), repeat=2))
    tests = 0
    for mask in range(1, 1 << len(grid)):
        points = [z for j, z in enumerate(grid) if mask & (1 << j)]
        require(tensor_bound(points, points), f"tensor support {mask}")
        tests += 1
    # Distinct labels with identical vectors violate independence.
    require(not tensor_bound([(0, 0), (1, 0)], [(0, 0), (0, 0)]), "tensor control")
    return tests


def valuation(x, p):
    require(x != 0, "valuation of zero")
    count = 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def lift(p, v):
    """Return s modulo p**F0 prescribing the unit v for p**E t(s)."""
    q, modulus = p**E, p**F0
    square = (q-v) * pow(F*(q+v), -1, modulus) % modulus
    start = 3 if p == 2 else 1
    s = next(a for a in range(p**start) if (a*a-square) % p**start == 0)
    for j in range(start, F0):
        step = p**(j-1 if p == 2 else j)
        s = next(a for a in (s+i*step for i in range(p)) if (a*a-square) % p**(j+1) == 0)
    require(valuation(1+F*s*s, p) == E + int(p == 2), "lost digits at division")
    value = Fraction(1-F*s*s, 1+F*s*s)
    require(valuation(value.denominator, p) == E, "reduced cosine denominator")
    require(residue(q * value, p**K) == v, "unit after lifting")
    return s


def polynomial(p, d, ell, x):
    """Compute p**(ED) times P_{d,ell}(x/p**E) by scaled Chebyshev recursion."""
    q = p**E
    degree, lower = d+ell, abs(d-ell)
    scaled = [1, x]
    for _ in range(2, degree+1):
        scaled.append(2*x*scaled[-1] - q*q*scaled[-2])
    return 2*(scaled[degree] - q**(degree-lower)*scaled[lower])


def check_shifts(p, v):
    tests = 0
    for d, ell in product(range(1, 5), repeat=2):
        degree = d + ell
        nu = valuation(degree * 2**degree, p)
        start = polynomial(p, d, ell, v)
        for h in (2*nu+2, E*degree+7):
            step, modulus = p**(h-nu-1), p**h
            values = [polynomial(p, d, ell, v+j*step) % modulus for j in range(p)]
            # Lower coefficients contribute zero to the increment modulo p**h.
            delta = step * degree * 2**degree * v**(degree-1)
            require(values == [(start+j*delta) % modulus for j in range(p)], "increment")
            require(len(set(values)) == p, "missing top digit")
            require(len({y % (modulus//p) for y in values}) == 1, "lower digit changed")
            tests += 1
    return tests


def check_conics(roots):
    """Combine local tests. The extra congruence retains a common numerator."""
    require(F == 8*prod(PRIMES)-1 == 23*73, "squarefree conic parameter")
    C = prod(p**F0 for p in PRIMES)
    m0 = 1 + F*C
    m = m0**3
    period = m0*C
    target = Fraction(1, 64*F)
    A = 3072*F
    cases = max(map(len, roots.values()))
    seen = set()
    for i in range(cases):
        j, base = 1, m0
        units = {}
        for p in PRIMES:
            v, s = roots[p][i % len(roots[p])]
            seen.add((p, v))
            units[p] = v
            modulus = p**F0
            j += base * ((m*s-j) * pow(base, -1, modulus) % modulus)
            base *= modulus
        j += period * round((m*target-j)/period)
        require(j % m0 == 1 and gcd(m, F*j) == 1, "extra congruence")
        require(abs(Fraction(j, m)-target) <= Fraction(period, 2*m), "nearest lift")
        t = Fraction(m*m-F*j*j, m*m+F*j*j)
        require(1-Fraction(2, A) <= t < 1-Fraction(1, A), "cosine interval")
        require(1-t*t == F*Fraction(2*m*j, m*m+F*j*j)**2, "square class")
        for p, v in units.items():
            require(valuation(t.denominator, p) == E, "CRT denominator")
            require(residue(p**E * t, p**K) == v, "CRT unit")
        value = 4*(t*t-1)
        require(value.numerator % (m*m) == 0, "common numerator")
    require(len(seen) == sum(map(len, roots.values())), "missing local test")
    return cases


def check_support():
    """Exact endpoints and elementary inequalities used for the support bound."""
    # 2 sum_{j>=0} (1/3)^(2j+1)/(2j+1) = ln(2).
    require(2*(Fraction(1, 3)+Fraction(1, 81)) > Fraction(69, 100), "ln(2)")
    require(64**32 < 2*63**32, "ratio at 64")
    require(1 + Fraction(2*64*100, 63*69) + Fraction(55*33, 63*32) <= 5,
            "entropy error")
    require(1 - Fraction(1, 8)/Fraction(63, 64) == Fraction(55, 63),
            "entropy coefficient")
    require(1-Fraction(1, 8)/Fraction(7, 8) == Fraction(6, 7), "fixed threshold")
    count = 0
    for r in range(64, 20001):
        m = (55*r+62)//63 + 2
        w = Fraction(63, 64)+Fraction(1, r)
        require(m <= r and w <= 1, "mixture domain")
        require(w*(1-Fraction(m, r)) + Fraction(1, r) < Fraction(1, 8), "shift cost")
        require(w*(1-Fraction(1, r)) >= Fraction(63, 64), "overlap")
        count += 1
    require(Fraction(63, 64)*(1-Fraction(1, 64)) < Fraction(63, 64),
            "unadjusted mixture control")
    return count


def main():
    sizes = check_support()
    tensors = check_tensors()
    roots = {p: [(v, lift(p, v)) for v in range(1, 31) if v % p] for p in PRIMES}
    lifts = sum(map(len, roots.values()))
    shifts = sum(check_shifts(p, v) for p in PRIMES for v, _ in roots[p])
    # Modulo 2 every tested binary value here is even. One digit is insufficient.
    require(polynomial(2, 1, 1, 1) % 2 == polynomial(2, 1, 1, 3) % 2, "binary control")
    conics = check_conics(roots)
    require((tensors, lifts, shifts, conics) == (511, 85, 2720, 26), "test counts")
    require((2**188-13+1)//2 - 6 == 2**187-12, "gap exponent")
    require(3 + 2**210 + 2**(187*350) < 2**65536, "tower comparison")
    print(f"support estimates {sizes}, mixture control 1")
    print(f"tensor supports {tensors}, local lifts {lifts}, shift permutations {shifts}")
    print(f"CRT conics {conics}, negative controls 2, tower comparisons 2")


if __name__ == "__main__":
    main()
