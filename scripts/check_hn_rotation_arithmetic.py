"""Exact diagnostics for Obstructions to short rotation averages.

Run with Python 3.11 or newer.  Standard library only.  No input files.
The finite examples exercise identities and exceptional cases.  They do
not replace the uniform arguments in the paper.
"""

from fractions import Fraction as Rat
from itertools import product
from math import isqrt, prod


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


REJECTIONS = []


def expect_failure(check, message):
    try:
        check()
    except ArithmeticError:
        REJECTIONS.append(message)
        return
    raise ArithmeticError("negative control was accepted: " + message)


def valuation(x, p):
    if x == 0:
        return float("inf")
    a, b = Rat(x).as_integer_ratio()
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def residue(x, q):
    a, b = Rat(x).as_integer_ratio()
    return a * pow(b, -1, q) % q


def ceil_log(n):
    require(n > 0, "positive integer required")
    return (n - 1).bit_length()


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def on_cube(x):
    return [prod(1 + a * b for a, b in zip(x, s, strict=True))
            for s in product((1, -1), repeat=len(x))]


def independent(basis, row):
    """Test independence over Q and add an independent row to basis."""
    v = list(map(Rat, row))
    for j, r in sorted(basis.items()):
        if v[j]:
            v = [x - v[j] * y for x, y in zip(v, r, strict=True)]
    if not any(v):
        return False
    j = next(i for i, x in enumerate(v) if x)
    basis[j] = [x / v[j] for x in v]
    return True


def check_overlap_levels():
    # Uniform finite Cartesian boxes.  The overlap at a translation is
    # the fraction of starting points for which no coordinate leaves.
    count = 0
    for lengths in ((2, 2), (2, 4, 3), (3, 3, 3), (4, 3, 5, 2)):
        vectors = [(prod(Rat(n-abs(v), n)
                         for n, v in zip(lengths, direction, strict=True)),
                    direction)
                   for direction in product((-1, 0, 1), repeat=len(lengths))
                   if any(direction)]
        basis = {}
        kept = [prob for prob, v in sorted(vectors, reverse=True)
                if independent(basis, v)]
        levels = sorted({Rat(0), Rat(1), *(p for p, _ in vectors)})
        integral = Rat(0)
        for a, b in zip(levels, levels[1:]):
            subspace = {}
            for prob, v in vectors:
                if prob >= b:
                    independent(subspace, v)
            require(sum(prob >= b for prob in kept) == len(subspace),
                    "greedy basis at a level")
            integral += (b*b-a*a)*len(subspace)
            count += 1
        require(integral == sum(prob**2 for prob in kept),
                "integral of dimensions")
        require(integral <= prod(lengths).bit_length()-1,
                "weighted entropy bound")
    require(Rat(5, 4)**3 < 2 and Rat(63, 64)*16 == Rat(63, 4), "entropy constants")
    return count


def check_layers():
    words = list(product((-1, 0, 1), repeat=5))
    families = [
        [(0, 0, 0, 0, 0), (1, 1, 1, 0, 0), (-1, 1, 1, 0, 0)],
        [(0, 0, 0, 0, 0), (1, 1, 1, 1, 0), (-1, 1, 1, 1, 0),
         (1, -1, 1, 1, 0), (1, 1, -1, 1, 0)],
        [(0, 0, 0, 0, 0)]
        + [tuple(1 if j != k else -1 for j in range(5)) for k in range(5)]
        + [(1, 1, 1, 1, 1), (-1, -1, 1, 1, 1)],
    ]
    cases = lower = 0
    for family in families:
        full = {}
        for x in family:
            independent(full, on_cube(x))
        gap = len(full).bit_length() + 1
        for a in range(gap):
            layers = {}
            for x in family:
                weight = sum(map(abs, x))
                if weight % gap == a:
                    independent(layers.setdefault(weight, {}), on_cube(x))
            joined = {}
            for layer in layers.values():
                for row in layer.values():
                    require(independent(joined, row), "layers not in direct sum")
            for x in words:
                row = on_cube(x)
                if not independent(joined.copy(), row):
                    hit = [w for w, layer in layers.items()
                           if not independent(layer.copy(), row)]
                    require(len(hit) == 1 and hit[0] >= sum(map(abs, x)),
                            "unselected row uses incompatible layers")
                    lower += int(hit[0] > sum(map(abs, x)))
                cases += 1
    require(lower > 0, "missing lower-degree neutral cases")
    return cases, lower


def check_tensors():
    vectors = [(1, 0), (1, 1), (1, -1)]
    functionals = [(1, 1), (1, -1), (0, 1), (1, 0)]
    masses = [3, 2, 4, 3]
    require(max(masses) * 3 == sum(masses), "atom condition")
    evaluations = [[dot(x, a) * dot(y, b)
                    for a, b in product(functionals, repeat=2)]
                   for x, y in product(vectors, repeat=2)]
    weights = [a * b for a, b in product(masses, repeat=2)]

    def mass(row):
        return sum(w for w, v in zip(weights, row, strict=True) if v)

    cost = [Rat(144, mass(row)) for row in evaluations]
    columns = list(zip(*evaluations, strict=True))
    cases = 0
    for coefficients in product((-1, 0, 1), repeat=9):
        values = [dot(col, coefficients) for col in columns]
        if any(values):
            total = sum(c for a, c in zip(coefficients, cost, strict=True) if a)
            require(mass(values) * total >= 144, "reciprocal probability bound")
            cases += 1
    # A concentrated law violates the hypothesis.  Two products each
    # evaluate nontrivially everywhere, but their difference does not.
    bad = [(19, (1, 0)), (1, (0, 1))]

    def prob(v):
        return Rat(sum(k for k, f in bad if dot(f, v)), 20)

    expect_failure(lambda: require(prob((0, 2)) * sum(1 / prob(x)
                   for x in vectors[1:]) >= 1, "concentrated tensor law"),
                   "concentrated tensor law")
    return cases


def check_powers():
    count = 0
    samples = [(2, 1, 2, 3, 3), (2, 7, 4, 9, 3), (21, 2, 1, 5, 3),
               (3, 1, 1, 2, 3), (3, 13, 3, 14, 7), (2, 7, 6, 11, 11)]
    for d, a, b, q, ell in samples:
        x, y = Rat(1), Rat(0)
        for k in range(19):
            require(x*x + d*y*y == 1, "norm equation")
            require(min(valuation(x, ell), valuation(y, ell)) ==
                    -k * valuation(q, ell), "projected valuation")
            x, y = (a*x - b*d*y) / q, (b*x + a*y) / q
            count += 1
    # Three distinct square classes in binary rank two.  Pairwise
    # independence suffices for the second moment, despite a relation.
    signs = [(x, y, x*y) for x, y in product((1, -1), repeat=2)]
    moments = 0
    for word in product(range(-3, 4), repeat=3):
        require(sum(dot(s, word)**2 for s in signs) == 4*dot(word, word),
                "second moment")
        moments += 1
    return count, moments


def check_residue_bounds():
    cases = 0
    for a, b in product(range(1, 6), repeat=2):
        for c in range(1, 4):
            h = 12
            n = a + b
            w = (h - c.bit_length()) // n
            if w < 1:
                continue
            inputs = range(1 << w)
            hits = sum((c*x**a*y**b + x + y + 1) % (1 << h) == 0
                       for x, y in product(inputs, repeat=2))
            require(hits <= n * (1 << w), "interpolation count")
            cases += 1
    recurrences = 0
    for a, q in product(range(-9, 10), range(2, 15)):
        # Q^m U_m(a/(2Q)) and 2 Q^m T_m(a/(2Q)).
        s, t, u, v = 1, a, 2, a
        for j in range(24):
            require((s - pow(a, j, q)) % q == 0, "sine polynomial")
            if j:
                require((u - pow(a, j, q)) % q == 0, "cosine polynomial")
            s, t, u, v = t, a*t-q*q*s, v, a*v-q*q*u
            recurrences += 1

    def no_relation(numbers):
        for coefficients in product(range(-5, 6), repeat=len(numbers)):
            if any(coefficients):
                require(dot(numbers, coefficients) % 1024 != 0, "short relation")

    no_relation((1, 7, 49))
    expect_failure(lambda: no_relation((1, 2, 3)), "short relation")
    return cases, recurrences


def check_lifts():
    # An illustrative simultaneous lift with an earlier phase h/13.
    # All arithmetic is modulo 13Q, with Q possible lifts.
    Q = 1024
    n = 13*Q
    numbers = (1, 7, 49)
    count = 0
    for h in (0, 1, 3, 5):
        choices = [tuple(k*(h+13*j) % n for k in numbers) for j in range(Q)]
        require(all((row[0]*Q-h*Q) % n == 0 for row in choices),
                "earlier phase changed")
        for target in product(range(0, n, n//4), repeat=3):
            error = min(max(abs((a-b+n//2) % n - n//2)
                            for a, b in zip(z, target, strict=True))
                        for z in choices)
            require(error * 8 <= n, "simultaneous lift")
            count += 1
    return count


def check_parameters():
    # Large powers of two in denominator budgets are represented by
    # their exponents.  Use both the general and planar lower endpoints.
    R = 1 << 16
    cases = [(R**440, R**32, R, R**300, R**46, R**400-1, R**348, R**366)]
    for bits in (256, 891):
        B = 1 << bits
        cases.extend([
            (B**17, 7, B, B**6, B**3 // 4096, B**10, B**9 // 128, B**9 // 8),
            (B**17, 9, B, B**8, isqrt(B), B**10, B**9 // 128, B**9 // 10),
            (B**17, B, B, B**5, B**3 // 4096, B**10, B**8 // 128, B**8 // 2),
        ])
    for J, k, H, P, log_D, length, upper, lower in cases:
        F = 4 * (10 + log_D + ceil_log(2*P) + 1)
        r = ceil_log(J + 1) + ceil_log(H + 1)
        C = P * (k*r + F + k + 2)
        b = (length - F - k - 1) // (k*H)
        require(C < upper and b > lower, "union bound constants")
        require(F + k + k*H*b < length, "binary interpolation precision")
        require(b - C > 1001*ceil_log(H) + ceil_log(2*k*H), "failure probability")
        require(F - 2*(10 + log_D) > ceil_log(P*(F+2)), "torus box")
    B, M, p = 1 << 891, 1 << 2357, 1 << 25
    require(4096 * ((4010*B + 13*M)*891*p**2+31+p*p) < B**3,
            "full product denominator bit budget")
    require(16*4096*819 < 1 << (819//24), "angular exponent margin")
    require(4*p*p*B**2 < M, "auxiliary exception")
    require(25*4*p*(600*891+1)*B**120 < B**200, "binary norm count")
    require(Rat(8*22, 7*64*1024) < Rat(1, 2048), "target tolerance")
    require(819 * 3 - 16 == 2441 and 72 * 3 == 216, "rank parameters")
    require(Rat(77, 50)/Rat(21, 5) == Rat(11, 30)
            and Rat(77, 50) > (Rat(21, 5)*Rat(7, 24))**2, "power denominators")
    require(Rat(1, 2) - 2*Rat(1, 6) - Rat(1, 12) == Rat(1, 12),
            "tower exponent")
    require(4187011283 // 12 > 2**28+4 and 4187011283 // 6 > 2**29+12
            and 2*4187011283 > 2**32+12, "tower comparisons")
    require(128 * 4 < 2**17, "integral support rounding")
    return len(cases)


def check_circles():
    vertices = edges = terms = 0
    for p in (3, 7, 11, 19, 31, 43):
        def norm(z):
            return dot(z, z) % p

        points = [z for z in product(range(p), repeat=2) if norm(z) == 1]
        graph = {z: [(x, y) for x, y in points if
                     norm((z[0]-x, z[1]-y)) == 1] for z in points}
        vertices += len(points)
        edges += sum(map(len, graph.values())) // 2
        colour = {}
        for z in points:
            if z in colour:
                continue
            stack = [z]
            colour[z] = 0
            while stack:
                a = stack.pop()
                for x in graph[a]:
                    if x not in colour:
                        colour[x] = 1 - colour[a]
                        stack.append(x)
                    require(colour[x] != colour[a], "unit chord inside colour")
        weights = {z: 1 + min(z[0], p-z[0]) for z in points}
        sides = [sum(weights[z]**2 for z in points if colour[z] == c)
                 for c in (0, 1)]
        require(2*max(sides) >= sum(weights[z]**2 for z in points),
                "independent side")
        # An exact model of the character test.  Scaled by the common
        # denominator 6 sum(weights), the multiplier masses at 0, 1 and
        # 1+i are 1, 2 and 3.  Only the middle one has norm one.
        g = {(0, 0): sum(weights.values())}
        for (x, y), c in weights.items():
            g[(x, y)] = -4*c
            g[((x-y) % p, (x+y) % p)] = 3*c
        selected = [z for z in points if colour[z] == sides.index(max(sides))]
        constant = sum(weights[a]*weights[b] *
                       g.get(((a[0]-b[0]) % p, (a[1]-b[1]) % p), 0)
                       for a, b in product(selected, repeat=2))
        require(constant >= max(sides)*g[(0, 0)], "off-diagonal sign")
        terms += len(selected)**2
    return vertices, edges, terms


def check_reduction():
    ell = 11
    P = 2 * 3 * 5 * 7
    r = pow(-ell, -1, 8*P)
    if r % ell == 0:
        r += 8*P
    d = r * ell
    require(d % (8*P) == 8*P - 1 and valuation(d, ell) == 1, "ramification")
    M = 1 + 5*ell
    for j in range(6):
        v = Rat(ell*j, M)
        x, y = (1-v*v)/(1+v*v), 2*v/(1+v*v)
        require((residue(x, ell), residue(y, ell)) == (1, 0), "angular axis")
    for b in range(-9, 10):
        q = 1 + d*b*b
        x, y = Rat(1-d*b*b, q), Rat(2*b, q)
        require(x*x + d*y*y == 1, "biquadratic norm")
        require(residue(x, ell) == 1 and valuation(y, ell) >= 0, "reduction")
    expect_failure(lambda: require(residue(Rat(4, 5), ell) == 0, "off axis"),
                   "off-axis factor")

    def colour(x):
        x %= ell
        return x % 2 if x != ell-1 else 2

    count = 0
    for x, y in product(range(ell), repeat=2):
        for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            require((colour(x) + colour(y) - colour(x+a) - colour(y+b)) % 3,
                    "monochromatic axis step")
            count += 1
    return count


def check_local_precision():
    P = 2*3*5*7
    ell = 11
    r0 = pow(-ell, -1, 8*P)
    d = ell * (r0 if r0 % ell else r0 + 8*P)
    count = 0
    N = 4
    for q in (2, 3, 5, 7):
        r = 1
        if q == 2:
            for a in range(3, 5*N):
                if (r*r+d) % (1 << (a+1)):
                    r += 1 << (a-1)
        else:
            for a in range(1, 5*N):
                r += q**a * ((-(r*r+d)//(q**a) * pow(2*r, -1, q)) % q)
        modulus = q**(5*N)
        require((r*r+d) % modulus == 0, "split primary component")
        for m, v in product(range(1, N+1), range(1, 12)):
            if v % q == 0:
                continue
            Z = v*q**m
            # Here the denominator is 1+d t^2.  A perturbation in r^2
            # also enters.  Compute r to extra precision before evaluating.
            r1 = r
            for a in range(5*N, 8*N):
                if q == 2:
                    if (r1*r1+d) % (1 << (a+1)):
                        r1 += 1 << (a-1)
                else:
                    r1 += q**a * ((-(r1*r1+d)//(q**a)*pow(2*r1, -1, q)) % q)
            t = (Z-1)*pow(r1*(Z+1), -1, modulus) % modulus
            x = Rat(1-d*t*t, 1+d*t*t)
            y = Rat(2*t, 1+d*t*t)
            require(valuation(x+r1*y-Z, q) >= 5*N-1, "first projection")
            require(valuation(x-r1*y-Rat(1, Z), q) >= 3*N-1,
                    "inverse projection")
            count += 1
    return count


def check_unit_residues():
    count = 0
    for p, h in product((2, 3, 5, 7), range(2, 5)):
        q = p**h
        units = [v for v in range(q) if v % p]
        inverses = {pow(v, -1, q) for v in units}
        require(inverses == set(units), "inversion on units")
        for v in units:
            require((v + q//p) % q in inverses, "top digit shift")
            count += 1
    return count


def root_minus_two(p, h):
    r = next(x for x in range(1, p) if (x*x+2) % p == 0)
    power = p
    for _ in range(1, h):
        digit = -(r*r+2)//power * pow(2*r, -1, p) % p
        r += power * digit
        power *= p
    require((r*r+2) % power == 0, "root lift")
    return r


def check_separate_primes():
    primes = (17, 19)
    H = 3
    mods = [q**(H+2) for q in primes]
    roots = [root_minus_two(q, H+2) for q in primes]
    t = []
    for j, q in enumerate(primes):
        a, b = mods[j], mods[1-j]
        t.append(((1+q) * b * pow(roots[j]*b, -1, a)) % (a*b))
    checks = 0
    for j, q in enumerate(primes):
        # The rational lifts model the two projections to precision H+2.
        r = roots[j]
        beta = [Rat(1+r*u, 1-r*u) for u in t]
        for powers in product(range(-H, H+1), repeat=2):
            for sign in (-1, 1):
                x = prod(c**(sign*k) for c, k in zip(beta, powers, strict=True))
                y = beta[j]**(sign * powers[j])
                require(valuation(x, q) == -sign*powers[j], "projected power")
                require(valuation(x-y, q) >= 2, "interference from another power")
                checks += 1
        for m in range(1, H+1):
            u = q**m * beta[j]**m / 40
            residues = {residue(a*u, q) for a in range(q)}
            require(len(residues) == q, "digit lift")
    x = Rat(1, 3)
    expect_failure(lambda: require(valuation(x*Rat(7, 2)-x, 3) >= 0,
                                   "uncontrolled interaction"),
                   "missing cross-congruence")
    for s in range(1, 1025):
        q = Rat(1, 1 << s.bit_length())
        require((1-q)**s - (1-2*q)**s >= Rat(1, 12), "dyadic bound")
    require(Rat(3, 4)*(1 - Rat(2, 2**17)) - Rat(10, 256) > Rat(2, 3),
            "combined discrepancy")
    return checks, s


def prime_divisors(n):
    require(n > 0, "factorization input")
    q = 2
    while q*q <= n:
        if n % q == 0:
            yield q
            while n % q == 0:
                n //= q
        q += 1 if q == 2 else 2
    if n != 1:
        yield n


def check_fields():
    split = ramified = polynomials = 0
    for d in range(2, 10001):
        if any(d % (q*q) == 0 for q in prime_divisors(d)):
            continue
        root = isqrt(d)
        if d % 4 == 3:
            x = root - root % 2
        else:
            x = root + 1
            if x % 2 != int(d % 4 == 2):
                x += 1
        N = abs(x*x - d)
        require(N % 4 == 3 and max(N-4, 0)**2 <= 16*d, "short norm")
        ell = next(q for q in prime_divisors(N) if q % 4 == 3)
        if d % ell:
            require((x*x - d) % ell == 0 and x % ell, "simple split root")
            split += 1
        else:
            require(valuation(d, ell) == 1, "simple ramification")
            ramified += 1
    require(split and ramified, "missing field cases")

    # P(T)=T^n-2, with T P'(T)-nP(T)=2n.  Locate the least real
    # root between successive multiples of 1/M using signs only.
    for n in range(2, 6):
        M = 8
        A = 2*n
        j = next(k for k in range(-2*M, 2*M)
                 if (k**n-2*M**n)*((k+1)**n-2*M**n) < 0)
        a = 4*A*M
        b = 1-4*A*(j+2)
        N = b**n-2*(-a)**n
        require(N < 0 and N % (4*A) == 1, "negative norm")
        ell = next(q for q in prime_divisors(-N) if q % 4 == 3)
        x = -b * pow(a, -1, ell) % ell
        require((x**n-2) % ell == 0 and n*x**(n-1) % ell, "simple root")
        polynomials += 1
    # The same sign argument is impossible for T^2+1.
    expect_failure(lambda: require(a*a+b*b < 0, "no real root"),
                   "polynomial without a real root")
    return split, ramified, polynomials


def check_angular_parity():
    count = exceptions = 0

    def coefficients(m, a, b, D):
        A = D*D - a*a + m*b*b
        B = -2*a*D
        norm = A*A + B*B
        return (Rat(2*D*(D*A-a*B), norm)-1, Rat(2*D*b*B, norm),
                Rat(-2*D*(D*B+a*A), norm), Rat(2*D*b*A, norm))

    def integral(values):
        require(all(x.denominator % 2 for x in values), "even coordinate")

    for m, h in product((2, 3, 5, 7, 9, 12, 17, 20), range(1, 7)):
        D = 1 << h
        bad = 0
        for a, b in product(range(D), repeat=2):
            if (a*a-m*b*b) % D == 0:
                bad += 1
                continue
            coeffs = coefficients(m, a, b, D)
            integral(coeffs)
            x, y, z, w = coeffs
            require(x*x+z*z+m*(y*y+w*w) == 1 and x*y+z*w == 0,
                    "angular norm")
            require(residue(x+z+(m % 2)*(y+w), 2) == 1, "binary image")
            count += 1
        require(bad*bad <= 16*m*((h+1)*D)**2, "exceptional pair count")
        exceptions += bad
    expect_failure(lambda: integral(coefficients(7, 0, 2, 2)),
                   "unrestricted angular parameter")
    return count, exceptions


def check_radial_and_local_bounds():
    require(Rat(1, 64) + Rat(5, 4)*Rat(49, 64)**2 < Rat(3, 4),
            "Bessel energy at one")
    require(Rat(3, 4)*Rat(5, 4) < 1, "derivative energy")
    c = Rat(101, 100)
    require(c*c*(2**17-2) > 2**17 and ((1+c)*c)**2 * 2 < 9,
            "radial modulus")
    cases = 0
    for u in (1, 2, 3, 31, 1000, 1 << 100):
        X = (1 << 40)*u
        xlog = ceil_log(X)
        L, N, J = X**4, X**8, X**16
        K = 128*X*X
        pmax = (1 << 26)*u*u
        # Use logarithmic upper bounds.  Do not materialize A or P.
        log_A = X**2
        log_P = L*(4*xlog+1)
        log_d = log_P+2*(log_A//4)+5
        log_C = 5*N*log_P
        log_M = log_d+log_C+8*log_A+1
        log_Q = 2*log_M+log_d+8*log_A+3
        require(log_P < X**5 and log_d < X**6 and log_C < X**14
                and log_M < X**15 and log_Q < X**16, "draw denominators")
        require(2 + 2*(log_A//4) < log_A and log_A//4 > 42*xlog, "prime range")
        require(log_A > 2+8*xlog and log_A > ceil_log(pmax),
                "angular and grid sizes")
        require(J*(log_Q+30*log_A)+ceil_log(pmax) < X**33,
                "common coordinate denominator")
        require(2*J*ceil_log(pmax*100*u) < X**17, "count of grid sums")
        require(3*N-1 > 32*X*X+1 and K > 93*X*X+3 and N+K < 3*N,
                "local precision and exceptional lines")
        # Since A >= X, the angular cost is at most 640/X^3.
        require(Rat(640, X**3)+Rat(20*K*L, N)+Rat(2, X**4) < Rat(1, X),
                "local telescoping error")
        log_R = 2+log_A+log_d
        tests = 12*N*log_P+4*(2+log_R+4*xlog)+2*(3+ceil_log(pmax))
        require(64*tests < X**14 and (tests+4)*8*X*X < J,
                "empirical union bound")
        s = 32*J//L
        require(3+32*xlog < s//3, "fresh prime union with (3/4)^s")
        require(Rat(134, X)+Rat(7, 4*256*u) < Rat(1, 128*u),
                "uniform error budget")
        require(Rat(6, X)+Rat(7, 4*256*u)+Rat(128, 1024) < Rat(1, 4),
                "minimum primary count")
        require(3*X**33+24+log_d < X**34, "ordinary cutoff")
        cases += 1
    return cases


def check_horizontal():
    # At k and j*k+alpha test closeness to integers by squaring
    # positive real expressions.  All comparisons are exact.
    cases = 0
    for (d, ell), Q in product(((7, 7), (15, 3), (47, 47), (55, 11)),
                               (1, 2, 4, 8)):
        H = 2048*Q
        alpha = ((ell-1)//2 * pow(Q, -1, ell)) % ell
        for k in range(1, H+1):
            m = (isqrt(4*d*k*k)+1)//2
            if (m*H-1)**2 <= d*(k*H)**2 <= (m*H+1)**2:
                break
        else:
            raise ArithmeticError("pigeonhole approximation failed")
        positive = d*k*k > m*m
        target = isqrt(d*alpha*alpha)//ell + int(positive)
        lo, hi = 0, 2*H*(isqrt(d)+1)+2
        while hi-lo > 1:
            j = (lo+hi)//2
            below = d*(ell*j*k+alpha)**2 < ((target+j*m)*ell)**2
            if below == positive:
                lo = j
            else:
                hi = j
        shifted = d*((ell*lo*k+alpha)*H)**2
        desired = ell*(target+lo*m)*H
        require(max(0, desired-ell)**2 <= shifted <= (desired+ell)**2,
                "ordinary witness approximation")
        require(lo*k <= H*(2*H*(isqrt(d)+1)+1), "witness size")
        cases += 1

    # A prime-order character on 1/Q times the integers has an
    # ordinary centred lift and several nonzero residual components.
    ell = 23
    primes = (2, 3, 5, 7, 13)
    Q = prod(primes)
    A = (ell-1)//2
    j = A*pow(Q, -1, ell) % ell
    residual = Rat(j*Q-A, ell)
    require(residual.denominator == 1, "ordinary lift")
    require(Rat(A, ell*Q)+residual/Q == Rat(j, ell), "decomposition")
    hits = sum(residue(residual, q) != 0 for q in primes)
    require(hits == len(primes), "missing residual component")
    expect_failure(lambda: require(hits <= 1, "prime-order shortcut"),
                   "one primary component after lifting")
    return cases, hits


def main():
    print("overlap levels in greedy bases:", check_overlap_levels())
    print("separated layers (rows, neutral lower rows):", *check_layers())
    print("nonzero tensor combinations:", check_tensors())
    print("power projections and sign moments:", *check_powers())
    print("polynomial residue examples and recurrences:", *check_residue_bounds())
    print("simultaneous phase lifts:", check_lifts())
    print("progression parameter sets:", check_parameters())
    print("finite unit circles (vertices, chords, test pairs):", *check_circles())
    print("three-colour reduction (oriented edges):", check_reduction())
    print("local precision pairs:", check_local_precision())
    print("unit residue shifts:", check_unit_residues())
    print("separate prime projections and dyadic choices:", *check_separate_primes())
    print("quadratic fields (split, ramified) and polynomials:", *check_fields())
    print("angular parity checks and exceptional pairs:", *check_angular_parity())
    print("radial and local parameter sets:", check_radial_and_local_bounds())
    print("ordinary witnesses and residual components:", *check_horizontal())
    require(len(set(REJECTIONS)) == 7, "negative control coverage")
    print("negative controls rejected:", len(set(REJECTIONS)))


if __name__ == "__main__":
    main()
