"""Exact diagnostics for the strengthened rotation obstruction estimates.

Python 3.11+, standard library, no input files. Sample computations exercise
identities and excluded cases. Uniform estimates are proved in the article.
"""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


rejections = []


def reject(function, description):
    try:
        function()
    except ArithmeticError:
        rejections.append(description)
        return
    raise ArithmeticError("accepted negative control " + description)


def clog(n):
    check(n > 0, "logarithm input")
    return (n - 1).bit_length()


def v2(a):
    if not a:
        return 10**6  # strictly beyond the finite examples using v2
    if isinstance(a, Q):
        return v2(a.numerator) - v2(a.denominator)
    return (a & -a).bit_length() - 1


def shell(p):
    # (p-sqrt(2))^2 <= a^2+c^2 <= (p+sqrt(2))^2
    for a, c in product(range(-p-1, p+2), repeat=2):
        if (a*a + c*c - p*p - 2)**2 <= 8*p*p:
            yield a, c


def axis_sign(p, a, c, d, j, k):
    # Sum over the odd characters modulo 2p as pairs of opposite roots.
    check(a*a+c*c == d*d, "invalid rational direction")
    w = (a*j - c*k, c*j + a*k)
    for z in w:
        if z % p:
            m = 2**v2(z)
            check(m < p and (z * (p//m)) % (2*p) == p,
                  "odd character cancellation")
    is_axis = j % p == k % p == 0
    retained = w[0] % p == w[1] % p == 0
    check(retained == is_axis, "axis determinant")
    if retained:
        check((sum(w)//p) % 2 == 1, "wrong sign on the axes")


def rational_and_entropy():
    count = axes = 0
    for p in (4, 8, 16, 32):
        seen = 0
        for j, k in shell(p):
            norm = j*j + k*k
            on_axis = j % p == k % p == 0
            check((norm == p*p) == on_axis, "dyadic shell")
            check((v2(norm) >= 2*v2(p)) == on_axis,
                  "rounded product valuation")
            seen += on_axis
            for a, c, d in ((1, 0, 1), (0, -1, 1), (3, 4, 5),
                            (-5, 12, 13), (15, -20, 25), (7, 24, 25)):
                axis_sign(p, a, c, d, j, k)
                count += 1
        check(seen == 4, "number of axes")
        axes += seen
    reject(lambda: axis_sign(8, 2, 0, 2, 8, 0), "even unreduced denominator")
    check(Q(5, 4)**3 < 2 and Q(3, 2) + 1 + Q(1, 3) == Q(17, 6),
          "entropy constants")
    check(Q(63, 2*2**17) < Q(1, 6) and Q(32, 2**17) < 1,
          "error in the integrated and integral bounds")
    check(sum(Q(7, 10)**j/factorial(j) for j in range(4)) > 2,
          "logarithm upper bound")
    check((1-Q(8, 512*9))/9 > Q(11, 100), "third-root count")
    check(Q(77, 50) == 14*Q(11, 100)
          and Q(77, 50) == Q(21, 5)*Q(11, 30)
          and Q(77, 50) > (Q(21, 5)*Q(7, 24))**2,
          "tensor constants")
    check((Q(44, 25)**2-Q(1, 81))/12 > Q(1, 4),
          "integer atom moment")
    check(14*(1-Q(2, 2**17)) > Q(27, 2)
          > max(Q(47, 5)*Q(7, 5), (Q(47, 5)*Q(3, 8))**2),
          "dyadic tensor constants")
    check(((16*(1-Q(2, 2**17)))**2-1)/12 > 16, "split moment")
    check(2*Q(7, 8)**2 > 1, "overlap conversion")
    return count, axes


def squarefree_part(n):
    a = 2
    while a*a <= n:
        while n % (a*a) == 0:
            n //= a*a
        a += 1
    return n


def prime_factors(n):
    a = 2
    while a*a <= n:
        if n % a == 0:
            yield a
            while n % a == 0:
                n //= a
        a += 1
    if n > 1:
        yield n


def primary(x, q):
    den = x.denominator
    d = 1
    while den % q == 0:
        d *= q
        den //= q
    return Q(x.numerator*pow(den, -1, d) % d, d)


def reflection_characters():
    # The unit z cancels. The list entries below are their real coordinates.
    directions = [Q(1), Q(3, 5), Q(-4, 5), Q(0)]
    checks = split = same_prime = 0
    for den in (15, 30, 60, 210):
        for a in range(1, den):
            t = Q(den-a, den)
            f = squarefree_part(den*den - (den-a)**2)
            P = 4*(t*t-1)
            for q in ([3] if f == 1 else prime_factors(f)):
                c = Q(5) if f == 1 else Q(5, q)
                split += f == 1
                same_prime += q == 5
                check(all(primary(c*U*P, q) == 0 for U in directions),
                      "failure of angular annihilation")
                z = primary(c/den, q)
                check(z.denominator >= 2 and
                      Q(z.denominator//2, z.denominator) >= Q(1, 3),
                      "need a multiple away from the fit")
                checks += 1
    check(split and same_prime, "missing angular cases")
    reject(lambda: check(primary(Q(1, 5)*Q(3, 5)*Q(-20, 9), 5) == 0,
                         "uncleared angular factor"), "uncleared angular factor")
    return checks, split, same_prime


def moment_support():
    for B in (2**256, 2**256+2, 2**891, 2**913+6):
        c = clog(B)
        for degree in (2, B):
            m = degree*B**10//(16*c)
            check(32*c*m >= degree*B**10, "number of moments")
            check(2*m*3*c+8*c+2 <= (degree-1)*B**10,
                  "fraction of admissible frequencies")
            check(32+5+3 == 40 and B**6 > 24*2**32,
                  "cardinality factors")
    # The modular collision count is the number of tuples returning
    # to a prescribed sum after subtracting an independent sum.
    cases = 0
    for values in ((0, 1, 3), (1, 2, 3, 4), (0, 9, 18, 27)):
        for m in range(1, 6):
            counts = [0]*27
            for t in product(values, repeat=m):
                counts[sum(t) % 27] += 1
            support = comb(len(values)+m-1, m)
            check(sum(z*z for z in counts)*support >= sum(counts)**2,
                  "multiset moment lower bound")
            cases += 1
    return cases


def reflection_bounds(d, u, profiles=50):
    B = 2**64*d*d*u**4
    b = clog(B)
    L = B**3*b  # Lambda in the article, not the progression length
    J = 2**40*B**4*b*b
    check(b >= 66 and J <= B**5 and 1+18+clog(L) < 4*(b-1),
          "sample cardinality and logarithmic size")
    check((17+7)*L + 11*B*B*b + 4010*B*b + 6 + 2*b < 25*L,
          "angular denominator budget")
    check(3+20000*B < (Q(2**16, 10000)-6)*L, "private prime decay")
    check(6*B**10 < B**100, "private prime union")
    check(70*b+2 < 2**16*L and B % 4096 == 0, "ordinary fit threshold")
    check(2500*B*(25*L+7)+70*b+2+25*L < 65536*(B-1)*L,
          "simultaneous approximation exponents")
    check(1-Q(1, 2)*Q(44, 7*128)**2 > Q(99, 100)
          and Q(99, 100)*2500 > 4096*Q(3, 5), "angular support constants")
    check(B//4096 > b+4 and 4*(1+J+B) <= (B**3-B)**2,
          "box rank and geometric factor")
    check((65536+16384+160+35)*L+6+2*b < 83000*L,
          "sharper denominator estimate")
    log_list = B*(2+11*b)+J*b
    rest = b+64*B*L+4010*B**2*b+B*(3+2*b+4*log_list)
    check(log_list <= 2*J*b and rest < 10*B*J*b
          and 12+5*b < B*J*b, "other denominator factors")
    lead = (B//2)*J*65536*L
    total = (B//2)*J*83000*L+11*B*J*b
    check(lead == 2**55*B**8*b**3 and 10*total < 13*lead
          and (Q(33, 32)*Q(13, 10))**2 < 2, "half-bit width")
    check(2**49*L - 2**14*L > 2 and
          (2**29-2**21)*B**4*b > 2, "empirical conditioning")
    k, H, l = B*B, B, 2**16*L
    M = profiles*(25*L+20)
    F = 10 + 25*L + clog(M)
    r0 = clog(J+1) + clog(H+1)
    C = profiles*(k*r0+F+k+2)
    r, g = 5000*b, 1280*L
    check(2*M > profiles*F, "torus concentration")
    check(comb(profiles, 2)*B**3 < B**4 and
          comb(profiles, 2)*4*b < r, "Vandermonde quotient")
    check(F < 25*L+5*b and r0 <= 7*b and C < 1251*L,
          "relation encoding")
    check(F+k+k*H*2000*b < 2026*L, "coefficient height at two")
    check(r+(profiles-1)*(r+g) < 62721*L and
          l - 62721*L > 2026*L, "inverse determinant loss")
    check(g-C > 1900*b+clog(profiles) and 2000*b > 1900*b+clog(J),
          "simultaneous failure bound")
    check(3 < B**900, "combined exceptions")
    return b


def check_towers():
    # At this u no large exponentials need to be materialised.
    U = 4187011283
    b = 66 + 4*U
    check(U//12 > 2**28+4 and Q(7, 24)*16 > 3,
          "bounded powers comparison")
    check(U > 2**31 and b == 16748045198 and b-12 > 2**33,
          "signed and deterministic rank comparisons")
    check(4*b > 2**35 and 41+4*b+2*clog(b) == 66992180901 < 2**36
          and b < 2**clog(b), "sample and upper comparisons")
    cases = [reflection_bounds(d, u) for d, u in
             ((2, 1), (3, 1), (7, 5), (8, 17), (15, 257), (2**17, 2**80))]
    reject(lambda: reflection_bounds(2, 1, 60), "too many sparse profiles")
    check(comb(7, 3) < 50 and 31*32 > 512, "seven-index antichain")
    check(1-Q(2, 2**17)-Q(2, 2**132)-Q(1, 1024) > Q(511, 512)
          and Q(511, 512*8) > Q(1, 16), "angular gains")
    return len(cases), b, 41 + 4*b + 2*clog(b)


def all_angular():
    budgets = 0
    for d, u in ((2, 1), (2, 2), (4, 32), (2**30, 2**80)):
        B = 2**64*d*d*u**4
        b = clog(B)
        p = 2**24*d*u*u
        n, s = p*p, 2**52*u**4
        lam = B**3*b
        check(n*2**16 == B and n < B and s <= B, "dyadic parameters")
        N0 = B**3//(64*b)
        check(128*b*N0 >= B**3, "prime set count")
        log_G = n*(2+11*b)
        check(s*(3+2*b+4*log_G) <= 50*B**2*b, "first available rotations")
        cost = (Q(4*n, B**2) +
                comb(n, 2)*(Q(128*b, B**3)+Q(9, B**2)))
        check(cost < Q(1, 2**24), "omitted angle mass")
        bits = 24*lam + 7*n*B**2*b + n*(11*B**2+4010*B)*b + 50*B**2*b
        check(bits + 6 + 2*b + n < 25*lam, "all angular denominators")
        check(6 < B, "conditional failure budget")
        check(2 + b + 4*(4+75*b) + 2 < B//(128*(2048*u)**2),
              "empirical angular tests")
        M = B**600
        count = (4*B**10+1)**2*4*p*(600*b+1)*M
        check(count*B**100 < (2*B**400+1)**2 and B*n*9 < B**3,
              "dyadic entry counts")
        budgets += 1
    check(1 - Q(2, 2**17) - Q(1, 1024) - Q(24, 2**24) >
          Q(511, 512), "full-product discrepancy")

    # The large primes need no extra factors only on collision-free choices.
    total = skipped = 0
    for B in (2, 3, 4):
        n = B**3
        terms = [n*n+j*j for j in range(n)]
        primes = set(q for z in terms for q in prime_factors(z))
        extra = 1
        for q in primes:
            if q > B**2:
                hits = sum(z % q == 0 for z in terms)
                check(hits <= 2*n//q+2, "two residue classes")
            else:
                power = q
                while any(z % (q*power) == 0 for z in terms):
                    power *= q
                extra *= power**2
        denominator = prod(terms)*extra
        for x, y in product(terms, repeat=2):
            if any(x % q == y % q == 0 for q in primes if q > B**2):
                skipped += 1
                continue
            check(denominator % (x*y) == 0, "retained common product")
            total += 1
        if B == 2:
            reject(lambda: check(denominator % terms[1]**2 == 0,
                                 "repeated private prime"), "angular collision")
    return budgets, total, skipped


def determinant(A):
    n = len(A)
    return sum((-1)**sum(i > j for i, j in combinations(p, 2)) *
               prod(A[row][col] for row, col in enumerate(p))
               for p in permutations(range(n)))


def vandermonde_cases():
    matrices = minors = 0
    for ns, ws in [((0,), (0,)), ((1, 4), (1, 3)),
                   ((0, 1, 3), (0, 1, 2)), ((1, 4, 6), (1, 3, 7)),
                   ((0, 16, 24, 31), (0, 4, 8, 12))]:
        n = len(ns)
        val = Q(prod(j-i for i, j in combinations(ns, 2)),
                prod(map(factorial, range(n))))
        check(val.denominator == 1, "Vandermonde constant integrality")
        r, g = v2(val)+2, max(1, clog(max(ws)+1))
        zs = [1+(w << r) for w in ws]
        A = [[z**e for e in ns] for z in zs]
        det = determinant(A)
        V = prod(y-x for x, y in combinations(zs, 2))
        check(det % V == 0 and (det//V - val) % (2**r) == 0,
              "alternant quotient")
        check(v2(det) == v2(V) + v2(val), "quotient digit loss")
        matrices += 1
        for i, j in product(range(n), repeat=2):
            M = [row[:j]+row[j+1:] for row in A[:i]+A[i+1:]]
            c = determinant(M)
            check(v2(c) - v2(det) > -r-(n-1)*(r+g),
                  "cofactor digit loss")
            minors += 1
    check(determinant([[1, 1], [1, 1]]) == 0, "duplicate probe")
    reject(lambda: check(len({w % 4 for w in (0, 1, 4)}) == 3,
                         "coincident residues"), "coincident residues")
    # Distinct integer zeros can occupy just one residue class.
    r, g, l = 6, 3, 24
    roots = (0, 2, 5)
    hits = {w % 2**g for w in range(2**(l-r*len(roots)))
            if prod((w-t)*2**r for t in roots) % 2**l == 0}
    check(hits == set(roots), "residue class count")
    # Conditional randomization preserves the joint law on odd parts.
    modulus = 64
    points = list(product(range(1, modulus, 2), repeat=2))
    for w in range(modulus):
        image = {tuple(a*pow(1+4*w, v, modulus) % modulus
                       for a, v in zip(x, (2, 3))) for x in points}
        check(len(image) == len(points), "odd-unit permutation")
    return matrices, minors, len(hits)


def support_and_fields():
    vertices = pairs = 0
    for ell in (3, 7, 11, 19, 23, 31, 43, 71):
        circle = [(x, y) for x, y in product(range(ell), repeat=2)
                  if (x*x+y*y-1) % ell == 0]
        check(len(circle) == ell+1, "finite circle cardinality")
        chords = {a: 0 for a in circle}
        for (x, y), (a, b) in product(circle, repeat=2):
            z = ((x-a) % ell, (y-b) % ell)
            if z in chords:
                chords[z] += 1
            pairs += 1
        check(len(set(chords.values())) == 1 and max(chords.values()) <= 2,
              "uniform chord representations")
        vertices += len(circle)
        if ell >= 7:
            check(Q(ell+2, ell) < Q(6, 5)**2 and Q(1, ell) < Q(2, 5)**2,
                  "uniform finite denominator")
        check(8*sum(1 for _ in range((ell-1)//2)) < 4*ell,
              "Parseval square sum")
    check(512 < 2**17, "support integrality")
    check(Q(28, 2**17) < (1-Q(28, 30))**2, "seven-cell integration")
    ranges = [(3, 32, Q(1, 2)), (32, 100, Q(9, 10)),
              (100, 201, Q(191, 200))]
    for lo, upper, gap in ranges:
        # upper bounds (ell+1)/u^2. The worst p is 2^17 u^2.
        room = 1 - Q(lo+1, lo**2) - gap
        check(room > 0 and room**2 > Q(2*upper, 3*2**17),
              "finite-circle gap")
        check(gap**2 >= Q(upper, 256)+Q(1, 8), "prime exclusion")
    reject(lambda: check(Q(19, 20)**2 >= Q(233, 256), "rounded gap"),
           "insufficient finite-field gap")
    return vertices, pairs, len(ranges)


# Basis 1,pi,pi^2,pi^3 followed by their multiples by tau, where
# pi=1-zeta, pi^4=-2+4pi-6pi^2+4pi^3, tau^2=1+tau.
one = (1, 0, 0, 0, 0, 0, 0, 0)
uniformizer = (0, 1, 0, 0, 0, 0, 0, 0)
tau = (0, 0, 0, 0, 1, 0, 0, 0)


def scale(n, a):
    return tuple(n*x for x in a)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b, strict=True))


def times(a, b):
    rows = [[0]*7 for _ in range(2)]
    for j, x in enumerate(a):
        if not x:
            continue
        for k, y in enumerate(b):
            if not y:
                continue
            t = j//4 + k//4
            i = j % 4 + k % 4
            rows[t % 2][i] += x*y
            if t == 2:
                rows[1][i] += x*y
    for row in rows:
        for k in (6, 5, 4):
            for j, c in enumerate((-2, 4, -6, 4)):
                row[k-4+j] += c*row[k]
    return tuple(rows[0][:4]+rows[1][:4])


def power(x, n):
    result = one
    for _ in range(n):
        result = times(result, x)
    return result


def value(a):
    return min(4*v2(x)+j % 4 for j, x in enumerate(a))


def residue(a):
    return (a[0] % 2, a[4] % 2)


def field_product(x, y):
    a, b = x
    c, d = y
    return ((a*c+b*d) % 2, (a*d+b*c+b*d) % 2)


def dyadic_ring():
    zeta = add(one, scale(-1, uniformizer))
    i = power(zeta, 2)
    sqrt2 = add(zeta, power(zeta, 7))
    sqrt5 = add(scale(2, tau), scale(-1, one))
    check(power(i, 2) == scale(-1, one)
          and power(sqrt2, 2) == scale(2, one)
          and power(sqrt5, 2) == scale(5, one), "local generators")
    check(value(uniformizer) == 1 and value(add(one, i)) == 2
          and value(scale(2, one)) == 4, "normalization")
    count = 0
    for x, y in product(list(product((0, 1), repeat=8))[1:], repeat=2):
        z = times(x, y)
        check(value(z) == value(x)+value(y), "dyadic multiplication")
        check(residue(z) == field_product(residue(x), residue(y)),
              "residue multiplication")
        count += 1
    changes = set()
    for k, t in product((1, 3, 5, 7), (tau, add(one, scale(-1, tau)))):
        Z = power(zeta, k)
        images = (power(Z, 2), add(Z, power(Z, 7)), add(scale(2, t), scale(-1, one)))
        signs = tuple(1 if a == b else -1 if a == scale(-1, b) else 0
                      for a, b in zip(images, (i, sqrt2, sqrt5)))
        check(all(signs) and value(add(one, scale(-1, Z))) == 1, "sign images")
        changes.add(signs)
    check(len(changes) == 8, "all sign changes")
    for x in ((1, 0), (0, 1), (1, 1)):
        check(sum((-1)**(x[0]*a+x[1]*b) for a, b in
                  ((0, 1), (1, 0), (1, 1))) == -1, "residue character sum")
    return count, len(changes)


def dyadic_classes():
    # Bit 0 denotes -1, bit 1 denotes 2, bit 2 denotes 5.
    def class_at_two(d):
        a = v2(d)
        return 2*(a % 2) + {1: 0, 7: 1, 5: 4, 3: 5}[(d >> a) % 8]

    for n, m in product(range(1, 65), repeat=2):
        check(class_at_two(n*m) == (class_at_two(n)^class_at_two(m)),
              "class multiplication")
    families = four = two = 0
    for bits in product((0, 1), repeat=7):
        span = {0}
        for j, bit in enumerate(bits, 1):
            if bit:
                span |= {w ^ j for w in span}
        chars = [a for a in range(8) if a & 1 and
                 all((a & x).bit_count() % 2 == 0 for x in span)]
        check(bool(chars) == (1 not in span), "local conjugation")
        check(any(not (a & 4) for a in chars) ==
              (1 not in span and 5 not in span), "trivial residue action")
        families += 1
        four += bool(chars)
        two += any(not (a & 4) for a in chars)
    # x^2+y^2 has valuation 0 or 1 after a primitive Gaussian scaling.
    for a, b in product(range(-24, 25), repeat=2):
        if a or b:
            check(v2(a*a+b*b) == 2*min(v2(a), v2(b)) + (v2(a) == v2(b)),
                  "Gaussian valuation")
    reject(lambda: check(class_at_two(7) != 1, "split class"),
           "overlooked dyadic splitting")
    return families, four, two


def small_fields():
    # Rows in order of the second coordinate, horizontal indices 0..10.
    table = (
        "40121341210", "03012103024", "20341210341",
        "12403123032", "21230342403", "32123034120",
        "40214303212", "23031430421", "10304214042",
        "21430121430", "04213012103",
    )

    def validate(p, k, color):
        grid = [(x, y) for y in range(p) for x in range(p)]
        steps = [(x, y) for x, y in grid if (x*x+y*y-1) % p == 0]
        check(len(steps) == p+1, "step enumeration")
        check(all(0 <= color(x, y) < k for x, y in grid), "label range")
        for a, b in steps:
            check(all(color(x, y) != color((x+a) % p, (y+b) % p)
                      for x, y in grid), "monochromatic modular edge")
        return len(steps)*len(grid)

    check(len(table) == 11 and all(len(s) == 11 for s in table), "table shape")
    totals = [
        validate(3, 3, lambda x, y: (x+y) % 3),
        validate(7, 4, lambda x, y: (0, 1, 2, 0, 1, 2, 3)[(x+2*y) % 7]),
        validate(11, 5, lambda x, y: int(table[y][x])),
        validate(19, 5, lambda x, y: (4*(x+6*y) % 19)//4),
    ]
    reject(lambda: validate(11, 5, lambda x, y: int(table[y][x]) if x or y else 0),
           "one bad digit in the colouring")

    def allowed(d, primes):
        return d % 8 == 7 and all(pow(d, (p-1)//2, p) == p-1 for p in primes)

    candidates = [d for d in range(1, 167) if allowed(d, (3, 7))]
    check(candidates == [47, 143] and
          not any(allowed(d, (3, 7, 11)) for d in candidates)
          and allowed(167, (3, 7, 11, 19)), "quadratic residue restrictions")
    return totals


def enlarged_prime():
    cases = 0
    for u, extra in ((1, 0), (2, 1), (13, 9), (2**60, 0), (2**100, 4095)):
        X = 2**40*u + extra
        p = 2**26*u*u
        Nmax = 100*p*u
        J, L, N1 = X**16, X**4, X**8
        e = X**2//4
        # R0=2^e, m=R0^2. The prime-count inequality follows from
        # 2R0(1+2e)+(2+2e) <= R0(4+6e) < 2 R0^2.
        check(42*clog(X) < e and 2*e+1 < X**2-1,
              "large prime interval")
        check(clog(4+6*e) < e+1 and 2*clog(X**4) < e, "binomial comparison")
        logP = L*(4*clog(X)+1)
        logd = 2*e+1+4+logP
        logC = 5*N1*logP
        logM = logC+logd+8*X**2+1
        logQ = 2*logM+logd+8*X**2+3
        check(logP < X**5 and logd < X**6 and logC < X**14 and
              logM < X**15 and logQ < X**16, "enlarged denominators")
        check(logd+3*X**33+24 < X**34 and J*(logQ+30*X**2)+clog(p) < X**33,
              "horizontal cutoff and common denominator")
        logR = 2 + X**2 + logd
        tests = 12*N1*logP + 4*(2+logR+4*clog(X))+2*(3+clog(p))
        check(tests*64 < X**14, "angular mesh count")
        check(Nmax < X**4 and 2*(J*Nmax)**2 < X**42,
              "no modular wrap in induced graph")
        cases += 1
    return cases


def projection_modulus(height, ell, p):
    check(2*(height-1)**2 < ell and p*p < ell, "projection modulus")


def induced_graph():
    pairs = edges = 0
    for p in (2, 4, 8, 16):
        ell = 65537
        height = 2*p+3
        projection_modulus(height, ell, p)
        for x, y in product(range(1-height, height), repeat=2):
            pairs += 1
            if (x*x+y*y-p*p) % ell == 0:
                check(sorted((abs(x), abs(y))) == [0, p], "non-axis edge")
                for s in range(2*height):
                    check(((s+x+y)//p - s//p) % 2 == 1,
                          "induced graph colouring")
                edges += 1
    check((3**2-2**2) % 5 == 0, "aliased edge example")
    reject(lambda: projection_modulus(4, 5, 2), "wrap in the projection")
    return pairs, edges


def telescope(s, b):
    check(1 <= s < 2**b, "number of active indices")
    main = error = Q(0)
    for l in range(b+2):
        q = Q(1, 2**(l+1))
        main += (1-q)**s - (1-2*q)**s
        term = s*q*(1-q/2)**(s-1)
        check(term <= 4*((1-q/4)**s-(1-q/2)**s), "derivative comparison")
        error += term
    check(main == (1-Q(1, 2**(b+2)))**s > Q(3, 4), "main telescope")
    check(error <= 4, "error telescope")


def private_bounds():
    for s in range(1, 257):
        telescope(s, s.bit_length())
    reject(lambda: telescope(16, 4), "missing endpoint scale")
    check(Q(4*22, 7*2**12) < Q(1, 256), "individual error")
    check(Q(3, 4)*(1-Q(2, 2**17))-Q(10, 256) > Q(2, 3),
          "combined discrepancy")
    return s


def main():
    print("rational tests and axes:", *rational_and_entropy())
    print("angular probes, square cases, common primes:", *reflection_characters())
    print("modular moment comparisons:", moment_support())
    print("RF budgets and two bit bounds:", *check_towers())
    print("all-angle budgets, retained and discarded pairs:", *all_angular())
    print("alternants, cofactors, saturated classes:", *vandermonde_cases())
    print("finite circle points, pairs, ranges:", *support_and_fields())
    print("dyadic products and sign changes:", *dyadic_ring())
    print("local families and colouring cases:", *dyadic_classes())
    print("small-field directed edges:", *small_fields())
    print("enlarged prime budgets:", enlarged_prime())
    print("projected differences and axis steps:", *induced_graph())
    print("dyadic telescopes:", private_bounds())
    check(len(set(rejections)) == 10, "negative control count")
    print("negative controls rejected:", len(set(rejections)))


if __name__ == "__main__":
    main()
