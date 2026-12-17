"""Exact scalar and finite-model checks for integer-sphere averaging (3.11+)."""

from fractions import Fraction as F
from math import comb, gcd, lcm


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def constants():
    # Upper bounds for 1/sqrt(2), 1/(2**(3/2)-1) and sum 2**(-l/4).
    require(2 * 71**2 > 100**2 and 8 * 55**2 > 155**2, "tail radicals")
    require(29 * 45 > 1000 and 7**4 < 2 * 6**4, "series lower bound")
    require(32 * 3**2 < 18**2 and 8 * 180**2 < 512**2, "dyadic bins")
    require(F(1, 1024) + F(6 * 512, 2**20) < F(1, 128), "mean")
    require(F(3, 128) + F(5, 2**60) < F(1, 32), "graph")
    checks = 0
    for d in (5, 6, 7, 9, 16, 63, 128):
        for u in (1, 2, 7, 123, 2**40, 2**256 - 1):
            p = 2**160 * d**5 * u**2
            # Squared to avoid fractional powers.
            require((2**(10*d + 30)*u)**2 * d**d <= p**(d-4), "arc")
            require(p**(12*(d-2)) >= d**d * (2**57 * u**4)**2, "atoms")
            require(F(32, 2**30) + F(8*d*u, p**2) < F(1, 1024), "rounding")
            require(1029 + 17*(u-1).bit_length() + 48*2**20*u <= 2**26*u,
                    "bit bound")
            checks += 1
    return checks


def norm_counts(q, d):
    # Number of representations of each residue by d squares modulo q.
    row = [1] + [0]*(q-1)
    for _ in range(d):
        row = [sum(row[(a-x*x) % q] for x in range(q)) for a in range(q)]
    return row

def local_factors():
    # Complete orthogonality at q gives the sum of the primitive contributions
    # at divisors of q. Compute the latter by subtraction, without complex floats.
    checks = 0
    for d in (5, 6):
        prim = {}
        for q in range(1, 97):
            row = norm_counts(q, d)
            require(sum(row) == q**d, "number of residues")
            phi = sum(gcd(a, q) == 1 for a in range(q))
            divisors = [j for j in range(1, q) if q % j == 0]
            for n, count in enumerate(row):
                c = F(count, q**(d-1)) - sum(prim[j, n % j] for j in divisors)
                prim[q, n] = c
                require(c**2 <= phi**2 * F(gcd(q, 2), q)**d, "Gauss bound")
                if q % 4 == 2:
                    require(c == 0, "zero factor")
                for j in divisors:
                    k = q // j
                    if gcd(j, k) == 1:
                        require(c == prim[j, n % j] * prim[k, n % k], "CRT")
                checks += 1
    return checks


def chain(steps, skip=0):
    scales = []
    previous = 1
    for ell in range(1, steps.bit_length() + 1):
        x = 2**ell
        c = lcm(*range(1, x+1))
        require((previous * comb(x, x//2)) % c == 0, "central binomial")
        require(c <= 2**(2*x), "lcm size")
        previous = c
        scales.append((ell, 2**(5*ell//4), c))
    den = [None, 1]
    for j in range(1, steps):
        d = den[-1]
        for ell, h, c in scales:
            if j % h == 0 and ell != skip:
                d *= c
        den.append(d)
    return den, scales

def schedule():
    n = 777
    den, scales = chain(n)
    checks = 0
    require(den[-1] <= 2**(48*n), "total bits")
    for ell, h, c in scales:
        for i in range(1, n-h+1):
            require(den[i+h] % (c * den[i]) == 0, f"window {ell}, {i}")
            checks += 1
    # Negative controls. Dropping scale ell=3 permits a repeated 1/7 phase.
    bad, _ = chain(9, skip=3)
    xi = F(bad[9], 7)
    require(all((xi / bad[i]).denominator == 7 for i in range(1, 10)),
            "lost-scale control")
    # A single parity character detects an even sphere at every even radius.
    # For an exact n it has value (-1)^(sum n_i) = (-1)^(sum n_i^2).
    radius, d = 64, 5
    sums = []
    for sign in (1, -1):
        row = [1]+[0]*(radius**2)
        for _ in range(d):
            next_row = row.copy()
            for x in range(1, radius+1):
                mult = 2*sign**x
                for y in range(radius**2+1-x*x):
                    next_row[y+x*x] += mult*row[y]
            row = next_row
        sums.append(row[-1])
    require(sums[0] == sums[1] > 0, "exact parity")
    # Rounded multiplier is at most 2*d/(radius*distance(alpha,Z^d)),
    # using distance >= 1/2 at (1/2,...,1/2).
    require(F(4*d, radius) < F(1, 2), "single-radius obstruction")
    return checks


def main():
    print("Scalar parameter pairs:", constants())
    print("Primitive local coefficients:", local_factors())
    print("Refinement windows:", schedule())
    print("Lost scale and parity controls: passed")


if __name__ == "__main__":
    main()
