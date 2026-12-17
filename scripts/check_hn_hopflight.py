"""Integer checks for Rotations with squarefree norms and finite distance graphs
in three dimensions. No arguments. Python 3.11+ standard library.

The finite product in the divisor estimate is an input to the proof. The
budget checks and small-modulus experiments are supplementary diagnostics.
They do not check the analytic or geometric arguments.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, isqrt, prod


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def rejects(label, func, *args):
    try:
        func(*args)
    except ArithmeticError as exc:
        require(str(exc) == label, "wrong control failure")
        return
    raise ArithmeticError("control accepted: " + label)


def primes(bound):
    sieve = bytearray(b"\x01") * (bound + 1)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p*p:bound+1:p] = bytes(1 + (bound-p*p)//p)
    return [p for p in range(2, bound + 1) if sieve[p]]


def multiply(values):
    """Balanced product, to avoid repeated multiplication of huge integers."""
    items = list(values)
    while len(items) > 1:
        if len(items) % 2:
            items.append(1)
        items = [items[i] * items[i+1] for i in range(0, len(items), 2)]
    return items[0] if items else 1


def divisor_products():
    bound = 1 << 20
    pp = primes(bound)
    require(len(pp) == 82025, "prime enumeration")
    # The ratios of successive terms decrease. For p >= bound no exponent
    # gives more than exponent zero. Test all the remaining local maxima.
    powers = [j**20 for j in range(64)]
    exps = []
    for p in pp:
        j = 0
        while powers[j+2] > p*powers[j+1]:
            j += 1
        require(j >= 1 and powers[j+1] > p*powers[j], "left of maximum")
        require(powers[j+2] <= p*powers[j+1], "right of maximum")
        exps.append(j)
    require(sum(exps) == 82644, "exponent count")
    num = multiply(j+1 for j in exps)**20
    den = multiply(p**j for p, j in zip(pp, exps, strict=True))
    return num, den


def divisor_test(num, den, exponent):
    require(num < (den << (20*exponent)), "divisor constant")


def energy(t=F(621, 250)):
    a, b = F(321, 400), F(3, 5)
    r, C = 2**1600, 2**3232
    require(16*b-3*1600*(a-F(4, 5)) <= -2, "incidence contraction")
    require(2 + 2**17*r*r + 2**20*(32*r)**2 < C//2,
            "surface constants")
    require(all(1/(1-x)+1/(2*x-1) <= 8 for x in (a, b)),
            "layer constants")
    require((7 + 3232)*5 <= 2*8100 and
            F(5, 2)*(a+b-1) >= 1, "layer iteration")
    fixed = 1/(a+b-1)
    require(fixed == F(400, 161) and (1-b)/a < F(1, 2),
            "fixed point")
    exponent = F(2)
    for _ in range(4, 17):
        exponent = (1+(1-b)*exponent)/a
    require(exponent >= fixed-(fixed-2)/8192 > t,
            "moment exponent")
    require(8*27*16**3*2**32 <= 2**60,
            "box covering")


def product_crosscheck(num, den):
    """A second sieve and telescoping products by increment in exponent."""
    n = 1 << 20
    least = [0]*(n+1)
    primes_seen = []
    for i in range(2, n+1):
        if not least[i]:
            least[i] = i
            primes_seen.append(i)
        for p in primes_seen:
            if p > least[i] or p*i > n:
                break
            least[p*i] = p
    j, numer, denom, total = 1, 1, 1, 0
    while (j+1)**20 > 2*j**20:
        top = ((j+1)**20-1)//(j**20)
        layer = [p for p in primes_seen if p <= top]
        total += len(layer)
        numer, rem = divmod(numer*(j+1)**len(layer), j**len(layer))
        require(rem == 0, "integral level")
        denom *= multiply(layer)
        j += 1
    require(len(primes_seen) == 82025 and total == 82644 and j == 29,
            "level counts")
    require(num == numer**20 and den == denom, "level products")
    require(den << 130598 <= num < den << 130599, "product enclosure")


def prime_average(h):
    """The two weighted integrals and a rational log enclosure."""
    partial = sum(F((-1)**(j+1), 3**j*j) for j in range(1, 10))
    lo, hi = F(28767, 100000), F(28769, 100000)
    require(lo < partial - F(1, 3**10*10) < partial < hi, "log(4/3)")
    E, c = F(21, 10*h), F(517, 50)
    require(F(7, 25) < lo-E/9 and hi+E/9 < 1 and
            3-c*hi-c*E/36 > 0, "weighted prime mean")
    require(c > F(49, 50)*F(103, 10) + F(12, 50), "crossing chance")


def budgets(h, target=14):
    """Rational scalar bounds at h, with logarithmic sizes in bits."""
    require(h >= 32, "floor")
    X = 1 << h
    # Letters other than X in this tuple are exponents of X.
    y, L, lower, Z, A, H, R, K = 12, 9096, 9090, 641, 7210, 1810, 19500, 320
    m = 1768
    prime_average(h)
    require(103*m > 10*18180 and 18180+y == 2*L and
            2*lower == 18180, "norm support")
    require(200*m*(m-1) < X**9 and 100*y <= 4096, "distinct prime draws")
    # log n >= 288 in the factorial estimates and >= 624000 for R.
    require(9*h >= 288 and 100*10*288 < 2**144 and
            100*(2*288+6) < 2**288-1, "higher powers")
    require(R*h >= 624000 and 4*(R*h)**2 < (1 << (R*h//2)) and
            R*h+1 < (1 << (R*h-2)), "prime R")

    # Farey estimates. A power of X is compared via binary exponents.
    nu = F(63, 256)
    require(F(5, 4)-nu-F(1, 512) == F(513, 512) and
            1-nu-F(1, 512) == F(385, 512), "Euler exponents")
    require(512*4*4*513**2*2 < 2**33 and X**(9*385) > (8*m)**512,
            "Euler majorant")
    require((8*10**4 + 4 + 2**17)*2**33 <= 2**53,
            "integral constants")
    require(2*(9748*h)+4 < R*h and 1+(1352+8360)*h < 9748*h and
            1+8360*h < lower*h, "rational spacing")
    require(9748-1352 >= 8360 and 8360*nu > 2057 and
            h*(8360*nu-2040) > 62, "integral tails")
    require(1+(3*2700+1)*h < 9748*h and (2700*nu-650)*h > 70 and
            2700*h*18 < X**2, "arbitrary-frequency tail")
    require(640-1352 < -650 and 640+2701-9748 < -650 and
            16*2+8+1 < X, "large prime linear form")
    require(256*4096*h*m*factorial(m)*25**m < X**620 * 7**m,
            "norm family density")
    require((2**48)*4096*h*m*4*m < X**3 and
            A*h < X, "common factors")

    approx = 2*(2**13)*(1+650*h)
    require(approx+16 < X**4 and 2*650-300 == 1000 and
            3*Z+2*1000-2*2040 < -120 and Z+650 <= 1352 and
            2**21 < X and 3 < X, "two Fourier approximations")
    require(4*64+12 < 128*3 and 128+129 < X,
            "cap and angular tail")
    circle = 6550 + F(2*(R+1)*h, 20)
    require(3+6531+F(4, 20) < 6550 and 2*9216 < X**3,
            "circle and discarded classes")
    boxes = (99+140*h+3*(R+1)*h+8100+F(3, 2)*circle
             - F(621, 250)*((R-7)*h-4))
    require(boxes < 13720*h, "large coefficients")
    require(13720+620-14390 <= -49 and 24+1 < 13720 and
            (R-2*L)*h > 6 and (R-2*A)*h > 5, "assignments")
    require((2*lower-14390)*h > 4 and
            (R-14390)*h > 4+14+7 and
            70*factorial(4)*2 <= 2**14, "shear")
    require(14390-lower < 7195 and 2*7195 == 14390 and
            4000 < X**(A-7195), "skew denominator")

    # Conditional Plancherel, then averaging an incomplete lift.
    require(2*640 <= 1352 and 1340+y <= 1352 and 1340 <= H and
            1352*h+1 < X and 3*1352 <= 4080, "divisor selection")
    require(128*32*18 < X and 5-640 <= -633 and 5-1340 <= -1330 and
            2*(-639) > -1352 and 2 < X**6, "modular means")
    require(8*(3+2*X) < 32*X and 4*H > A, "short lift collision")
    require(H+A+1-lower <= -69 and 200 < X**9 and
            Z+A+1-lower <= -69, "slow phase")
    require(32*2**m < 2**(2*887) and 2**887 < 16*X**(665-633) and
            4**4*3**2*16 < X**(633-620-10),
            "incomplete modular sum")
    require(8*10*3**2 < X**7//4 and 10 < X**2,
            "small denominator integral")
    passes = 704*h*X
    require(1000+y <= 1028 and passes < X**3 and 3+y-100 <= -31 and
            5+(636+2*(Z+1028))*h < R*h, "odd passes")
    require(F(1, X**2)+2*(F(1, X**31)+F(Z*h+1, passes)) < F(2, X),
            "pass stopping")
    N = 2**18*X**2
    require(4*(4*N+1)**7*X**2 < N**8 and 4*N+1 < X**y and
            992*X**2 < N and 16*N**4 < X**11, "annuli span and norms")
    outer = ((2*N+3)**4 - (N-3)**4)**2
    inner = ((2*N-3)**4 - (N+3)**4)**2
    require((outer-inner)*N <= 22500*N**8 and
            2*(100+1) < N, "volume")
    require(6+(5*K+3*Z)*h < R*h and
            6+(17+3*K+3*Z)*h < R*h and
            6+(K+2*(1028+2*K))*h < R*h and
            6+(K+Z+2*(1000+2*K+Z))*h < R*h,
            "pair spacing")
    require(factorial(6)*64 < X**(104-6*17) and
            3*6*factorial(5)*32 < X**(K-6*17-8) and
            factorial(18) < X**(K-18*17), "interpolation")
    require(2*(K+Z)*h+34*h+2 < X and
            F(1, X**31)+F(337*h+2, passes)+F(2, X**2) < F(1, 2*X),
            "stopping estimates")
    require(K+3 < R and 3*X+40*16+4 < X**2 and
            6*128 < 1024, "signed and exact errors")
    require(4+10+1+52+4*h < R*h, "largest exact atom")
    require(F(3, 128)+F(5, 256*2**52)+F(1, 512) < F(1, 32),
            "weight rounding budget")

    # Logs of common denominators for coordinates and probabilities.
    require(X**6+F(2*X**y, 6*h) <= F(34*X**y, 100*h), "prime count")
    passes_log = F(34*X**y, 100*h)*2*passes*2056*h
    other_Q = ((R+1)*h + 2000*h*X**3 + 11*h*X**11 + y*h*X**y)
    other_D = (1 + 4*(R*h+2) + 8*(2*h+21) + 4*(L*h+2)
               + 9*h + 2000*h*X**3)
    require(max(other_Q, other_D) < X**13, "remaining factors")
    log_Q, log_D = passes_log+other_Q, passes_log+other_D
    require(128*(passes_log+X**13) < X**target, "common denominators")
    log_A = log_Q + 4 + (9+2*h) + (8+52+4*h)
    log_W = 6*(log_A+2)
    require(64*(log_A+2) < X**target and 8*log_W < X**target and
            2*log_A+3 < X**target and log_W+log_D < X**target and
            9+h+2*log_W < X**target,
            "weighted box and representation")


def norm(v):
    return sum(x*x for x in v)


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def hopf(v, c):
    """Pure part of v c bar(v) for a pure vector c."""
    a, x, y, z = v
    r, s, t = c
    cross = (y*t-z*s, z*r-x*t, x*s-y*r)
    d = 2*a*a-norm(v)
    e = 2*dot(v[1:], c)
    return tuple(d*c[i] + e*v[1+i] + 2*a*cross[i] for i in range(3))


def mod(v, n, scale=1):
    return tuple((scale*x) % n for x in v)


def orbit_data(m, c, fixed_norm=None):
    return Counter(mod(hopf(v, c), m, pow(norm(v), -1, m))
                   for v in product(range(m), repeat=4)
                   if gcd(m, norm(v)) == 1 and
                   (fixed_norm is None or norm(v) % m == fixed_norm))


def full_orbit(m, c, fixed_norm=None):
    counts = orbit_data(m, c, fixed_norm)
    support = {t for t in product(range(m), repeat=3)
               if (norm(t)-norm(c)) % m == 0 and gcd(m, *t) == 1}
    require(set(counts) == support and len(set(counts.values())) == 1,
            "full primitive orbit")


def isotropic(p):
    return [v for v in product(range(p), repeat=4) if norm(v) % p == 0
            and any(v)]


def short_lifts(p, H, q=7):
    """Compare direct division by p with the linear lifting formula."""
    residues = isotropic(p)
    require(len(residues) == p**3+p**2-p-1, "rank-one count")
    energies, total = 0, 0
    image = Counter()
    for v in residues:
        a = hopf((v[0], *(-x for x in v[1:])), (1, 2, 0))
        if any(x % p for x in a):
            for M in range(1, p):
                image[mod(a, p, pow(M, -1, p))] += 1
        counts = Counter()
        for w in product(range(H), repeat=4):
            n = norm(tuple(x + q*p*y for x, y in zip(v, w, strict=True)))
            M = (norm(v)//p + 2*q*dot(v, w)) % p
            require(n % p == 0 and n//p % p == M, "lift congruence")
            counts[M] += 1
            total += 1
        if H == p:
            require(len(counts) == p and all(c == H**3 for c in counts.values()),
                    "full residue box")
        if H == 2:
            require(len(set(counts[m] for m in range(p))) != 1,
                    "short incomplete box")
        energies += sum(c*c for c in counts.values())
    require(len(set(image.values())) == 1 and len(image) == p*p-1 and
            all(norm(x) % p == 0 and any(x) for x in image),
            "uniform pure cone")
    diagonal = sum(1 for x, y in product(range(H), repeat=2)
                   if (x-y) % p == 0)**4
    require(energies*p <= len(residues)*(diagonal*p+2*(H**8-diagonal)),
            "collision with the diagonal kept")
    return total


def orbits():
    count = 0
    for m in (3, 5, 7, 9, 11):
        for c in ((1, 0, 0), (1, 1, 1), (1, 2, 0)):
            full_orbit(m, c)
            count += 1
            if gcd(m, norm(c)) == 1:
                full_orbit(m, c, fixed_norm=m-1)
                count += 1

    # Lower bound on the dyadic orbit, where full transitivity is not used.
    for m in (2, 4, 8, 16):
        for c in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
            counts = orbit_data(m, c)
            require(len(set(counts.values())) == 1 and 8*len(counts) >= m*m,
                    "dyadic orbit")
            count += 1
    return count


def divisors_and_fibers():
    """Small support sizes in both Plancherel estimates in Lemma 10."""
    tests = 0
    for m in (2, 3, 4, 5, 6, 8, 9, 12, 16):
        ps = [p for p in primes(m) if m % p == 0]
        units = [r for r in range(m) if gcd(m, r) == 1]
        for c in ((1, 0, 0), (1, 1, 1), (1, 2, 0)):
            by_norm = {r: Counter() for r in units}
            for v in product(range(m), repeat=4):
                r = norm(v) % m
                if r in by_norm:
                    by_norm[r][mod(hopf(v, c), m, pow(r, -1, m))] += 1
            all_units = sum(by_norm.values(), Counter())
            for d in range(2, m+1):
                if m % d:
                    continue
                # Lower digits fixed modulo m/d in the orbit modulo m.
                fibers = Counter(mod(t, m//d) for t in all_units)
                factors = prod(F(p, p-1) for p in ps if p > 2 and d % p == 0)
                if d % 2 == 0:
                    factors *= 96
                require(len(set(fibers.values())) == 1 and
                        d*d <= min(fibers.values())*factors, "conditional law")
                tests += 1

            for r in units:
                fixed = by_norm[r]
                count = sum(fixed.values())
                predicted = m**3*prod(F(p*p-1, p*p) for p in ps if p > 2)
                require(count == predicted, "norm count")
                index = prod(4 if p == 2 else 2 for p in ps
                             if p == 2 or norm(c) % p == 0)
                require(len(set(fixed.values())) == 1 and
                        len(all_units) <= index*len(fixed), "centralizer index")
                # Multiplication by r is a permutation on the output residues.
                require(max(fixed.values())*len(all_units) <= count*index,
                        "norm fiber")
                tests += 1
    return tests


def shell():
    """Small exact instance of the stopping, reweighting and shell count."""
    pool = (5, 7, 11, 13, 17)
    sigma = sum(F(1, p) for p in pool)
    m, lower = 3, 40
    weights, stopped = Counter(), F(0)
    for factors in product(pool, repeat=m):
        n, j = 1, 0
        while n <= lower:
            n *= factors[j]
            j += 1
        if len(set(factors[:j])) == j:
            stopped += F(1, sigma**m * prod(factors))
    for j in range(1, m+1):
        for factors in product(pool, repeat=j):
            n = prod(factors)
            if lower < n <= lower*max(pool) and len(set(factors)) == j:
                weights[j, n] += F(1, sigma**j*n)
    require(sum(weights.values()) >= stopped > F(1, 2), "shell stopping")
    # Compute exact four-square counts without a formula.
    top = lower*max(pool)
    radius = isqrt(top)
    two = Counter(x*x+y*y for x, y in product(range(-radius, radius+1),
                                              repeat=2))
    for (j, n), mass in weights.items():
        require(mass == F(factorial(j), sigma**j*n), "ordered masks")
        count = sum(value*two[n-a] for a, value in two.items())
        high = 1 << (n-1).bit_length()
        scale = F(high*high*sigma**j, factorial(j))
        require(high//2 < n <= high and
                F(n, 64) <= count <= 2**40*n and
                scale/256 <= count/mass <= 2**40 * scale,
                "shell weight")
    return len(weights)


def common_denominator():
    # Rounding may delete pairs but cannot add a pair outside the support.
    count = 0
    for raw in product(range(5), repeat=4):
        total = sum(raw)
        if not total:
            continue
        law = [F(t, total) for t in raw]
        for D in (1, 3, 11):
            nums = [int(D*q) for q in law]
            missing = D-sum(nums)
            fractions = [i for i, q in enumerate(law) if D*q > nums[i]]
            for i in fractions[:missing]:
                nums[i] += 1
            require(sum(nums) == D and
                    all(not t or q for t, q in zip(nums, law, strict=True)) and
                    sum(abs(F(t, D)-q) for t, q in zip(nums, law, strict=True))
                    <= F(len(law), D), "weight rounding")
            count += 1
    return count


def main():
    num, den = divisor_products()
    product_crosscheck(num, den)
    rejects("level products", product_crosscheck, num+1, den)
    divisor_test(num, den, 6531)
    divisor_test(num, den, 6530)
    rejects("divisor constant", divisor_test, num, den, 6529)
    print("Divisor product: 82025 primes, sum of exponents 82644,",
          "6530 and 6531 pass. Second sieve agrees, floor log2 = 130598.")
    energy()
    rejects("moment exponent", energy, F(5, 2))
    floors = (32, 33, 64, 256)
    rejects("floor", budgets, 31)
    rejects("common denominators", budgets, 32, 13)
    for h in floors:
        budgets(h)
    print("Budget checks: h =", floors, "and moment exponent 621/250.")
    print("Shell products:", shell(), "and rounded probability laws:",
          common_denominator())
    print("Conditional law and fixed-norm tests:", divisors_and_fibers())
    tests = orbits()
    rejects("full primitive orbit", full_orbit, 3, (1, 1, 1), 1)
    lifts = sum(short_lifts(p, H) for p in (3, 5) for H in (2, p))
    print("Orbit tests:", tests, "and short lifts:", lifts)
    print("Controls rejected: product +1, 6529, 5/2, h=31, budget 13,",
          "fixed determinant on a nonzero isotropic axis.")


if __name__ == "__main__":
    main()
