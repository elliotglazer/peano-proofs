"""Exact scalar replay for finite character averages and multiquadratic graphs.

Python 3.11+, standard library, no arguments. Sections 2-9 of the paper, including
the two-embedding average and the final transfer bounds. Arithmetic is integral or rational.
Large powers are compared using their exponents. Small modular, chord and
reflection examples are diagnostics, independent of the universal proofs.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod
from typing import NamedTuple


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


def rejects(why, function, *args):
    """The invalid input has to fail for the specified reason."""
    try:
        function(*args)
    except ArithmeticError as error:
        if str(error) != why:
            raise
    else:
        raise ArithmeticError("unrejected control " + why)


B0 = 1 << 256
B_LOG_RATIO = F(1, 1 << 200)


def dominates(label, c, d, *terms):
    """Check c B^d > sum a B^j uniformly on B >= B0.

    After division by B^d every nonnegative summand decreases or is
    constant. In logarithmic bounds we may use ceil(log2 B) <= B.
    """
    check(c > 0 and all(a >= 0 and 0 <= j <= d for a, j in terms),
          "majorant degrees")
    check(c*B0**d > sum(a*B0**j for a, j in terms), label)


def denominator(cap=6, prime_cut=8, power_factor=16):
    """Section 2. Put b = ceil(log2 B). Then b^2 <= 2^-200 B.

    The latter follows from B > 2^(b-1) and (b+1)^2 <= 2 b^2 for b >= 256.
    Use 2 < e and pi < 4 throughout.
    """
    check(B0 >= 2**16 and 256**2 <= B_LOG_RATIO*2**255
          and 257**2 <= 2*256**2, "base logarithm")
    dominates("linear case", cap, 9, (3, 1))
    # R = r = B, t = 4 B^2, s = 4 B^3 in the companion mean value bound.
    dominates("2 B^12 exp(-4B)", 4, 1, (1, 0), (12*B_LOG_RATIO, 1))
    dominates("mean value constant", 6, 7, (4, 7), (1, 5), (1, 0))
    # Grid denominator 2^14 B^6 L^(B+1). Test aliasing and smallest box.
    dominates("power sums on grid", 2**14, 6, (8, 3), (100, 4))
    check(4-F(2, 4) >= 3 and 3-F(8, 100) >= 1,
          "translation and box losses")
    dominates("packing", 1, 8, (6, 7), (24, 4), (7, 1), (4, 2))
    check(F(1, 4) >= F(1, 8) and F(4, 100) <= 1, "common shift class")

    # log2(1/sigma) <= B^8+3 B+3. With p <= 2/sigma, sigma L/p >= 8.
    sigma = ((1, 8), (3, 1), (3, 0))
    dominates("spacing length", 1, 10, (4, 0), *sigma, *sigma)
    check(16//2 >= 8 and F(4, 16)+F(2, 8) <= F(1, 2)
          and 4*2*2 == 16, "spacing rearrangement")
    # 1 + B 2^B <= 2^(2B) from 1+B <= 2^B.
    check(B0 >= 4, "spacing step")
    dominates("old bounds in descent", 3, 1, (1, 0), (1, 1))
    # B updates by 2^(3B) sigma^-2.
    dominates("descent size", 4, 9, (3, 2), (2, 9), (6, 2), (6, 1))
    dominates("spacing radius", 1, 10, (2, 1), (4, 9), (4, 0), *sigma)
    # B^3 (q + 2 pi B U) < 16 B^4 U. The block loss is at most 16 B^2 C/L.
    dominates("linear remainder", cap, 9, (4, 9), (4, 1), (4, 0))
    dominates("complete sum", 1, 10, (cap, 9), (5, 1), (4, 0))

    # For p > B^prime_cut the degree is < p and both prime estimates
    # are strictly below B^-3. For smaller p, c <= 1+4b.
    check(prime_cut >= 2*(3+1) and prime_cut >= 3+1, "prime cutoff")
    check(4-3 >= 1, "interpolation nodes")
    # a <= 2 B(1+4b) + 2b + 1 <= 13 B b.
    check(2*(1+4)+2+1 <= power_factor, "prime power cutoff")


def rational_line(list_power=17, slope_power=8):
    """Section 3. Estimate log2 W, L, Q and the empirical error."""
    check(16*8*B_LOG_RATIO < F(1, 4), "log W")
    dominates("log L", 2, 10, (F(1, 4)+F(1, 4)+1, 10), (1, 1))
    dominates("log Q", 3, 10, (2, 10), (6, 0), (2, 1))
    check(2**16 < B0**3 and 2**15 >= 4, "line tolerances")
    # D_g <= 2^9 Q^B B^3, even after rounding.
    check(64*5+1 <= 2**9, "grid rounding")
    dominates("log grid", 4, 11, (9, 0), (3, 11), (3, 1))
    # Independent bounded real samples. At t=beta/16 the two terms
    # t beta/4 - 2 t^2 give beta^2/128, with the same bound for either sign.
    check(F(1, 16*4)-F(2, 16**2) == F(1, 128), "scalar tail")
    check((2**15)**2//128 == 2**23 and list_power-6 >= 11, "sample exponent")
    dominates("union bound", 2**23, 11, (2, 0), (2, 1), (4, 11))
    check(2*2*4 <= 16 and F(2, 4)+F(16, 64) < 1,
          "interpolation of grid means")

    # A = 64 B^2. 1-cos(phi) >= 2 phi^2/pi^2 implies a phi,b phi <= pi/16.
    check(8**2 == 64 and 2*8 >= 16, "angular radius")
    check(F(4, 16)**2/2 <= F(1, 2) and F(4, 16)**2/6 <= F(1, 2),
          "sine and cosine lower bounds")
    check(4*2*F(1, 2)**2 >= 2 and 4*2*2 <= 16, "derivative bounds")
    # 32 pi B^2 |lambda| m / Q, with |lambda| <= C A^B and m <= 2^B C.
    check(2*16 == 32 and 32*4 == 2**7, "mesh Lipschitz constant")
    dominates("integral mesh", 1, 10, (7, 0), (5, 1), (12, 9),
              (6, 1), (2, 2), (1, 1))
    # Two endpoints and a single variation. The nonnegative cosine
    # expansion makes P' monotone. Use 1/P' <= 1/2 and 2 pi >= 1.
    check(F(3, 2) <= 2, "integration by parts")
    check(slope_power >= 5 and 2*64 <= 3*B0**(slope_power-5),
          "ordinary slope")


def evaluate(poly, x):
    result = 0
    for coefficient in reversed(poly):
        result = result*x + coefficient
    return result


def local_shifts(p, a, poly, b):
    """Compare all lifted residues against the linear Taylor term."""
    modulus, step = p**a, p**(a-b)
    derivative = [i*y for i, y in enumerate(poly)][1:]
    for x in range(step):
        base, slope = evaluate(poly, x), evaluate(derivative, x)
        for h in range(0, modulus, step):
            check((evaluate(poly, x+h)-base-h*slope) % modulus == 0,
                  "nonlinear prime power shift")
    return modulus


def check_prime_powers():
    count = 0
    for p, a in product((2, 3, 5), range(2, 6)):
        # Include x^p and x^p+p x, whose derivatives vanish modulo p.
        for poly in ((0, 0, 1), (1, -4, 1, 5), (0,)*p+(1,),
                     (0, p)+(0,)*(p-2)+(1,)):
            count += local_shifts(p, a, poly, a//2)
    return count


def chebyshev(degree):
    polys = [(1,), (0, 1)]
    for j in range(2, degree+1):
        prior = polys[j-2]+(0, 0)
        twice = (0,)+tuple(2*v for v in polys[j-1])
        polys.append(tuple(x-y for x, y in zip(twice, prior, strict=True)))
    return polys


def polynomial(ts, a, b):
    lower = ts[abs(a-b)]+(0,)*(2*min(a, b))
    return tuple(2*(x-y) for x, y in zip(ts[a+b], lower, strict=True))


def exact_fit(d0, Q, degree, theta, slope):
    check(Q % d0 == 0, "divisibility by d0")
    check((theta*(Q//d0)-slope/F(d0*Q**(degree-1))) % 1 == 0,
          "subgroup fit")


def check_subgroups():
    """Small integers test the algebra only, including the degree D-1 site."""
    n, d0, q, slope = 4, 3, 5, F(-11, 7)
    A = 64*(2*n)**2
    ts = chebyshev(2*n)
    count = 0
    for a, b in product(range(1, n+1), repeat=2):
        D = a+b
        poly = polynomial(ts, a, b)
        check(len(poly) == D+1 and poly[D] == 2**D, "leading coefficient")
        m = q*poly[D]
        L = 2*d0*m
        Q, shift = A*L, (A-2)*L
        # I(k) = Q^D P((shift + k)/Q).
        lift = [sum(poly[j]*Q**(D-j)*comb(j, i)*shift**(j-i)
                    for j in range(i, D+1)) for i in range(D+1)]
        check(lift[D] == 2**D and L % (d0*m) == 0, "integral lift")
        theta = F(7, m)+slope/Q**D
        exact_fit(d0, Q, D, theta, slope)
        for k in (0, 1, m-1, L-m-1, L-m, L-1):
            t, value = F(shift+k, Q), evaluate(lift, k)
            check(1-F(2, A) <= t < 1-F(1, A), "cosine endpoints")
            check(value == Q**D*evaluate(poly, t) and abs(value) <= 4*Q**D,
                  "homogeneous identity")
            check((value-evaluate(lift, k+m)) % m == 0, "residue split")
            check(theta*value == F(7*value, m)+slope*evaluate(poly, t),
                  "residual ordinary phase")
            for j in range(D):
                y = F(-13, d0)*2*evaluate(ts[j], t)
                check((y*d0*Q**(D-1)) % 1 == 0, "lower degree lattice")
                check((theta*(y*Q**D)-slope*y) % 1 == 0, "lower degree fit")
                count += 1
    return count


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def difference(z, w):
    return z[0]-w[0], z[1]-w[1]


def check_chords():
    """Gaussian rational rotations, including degeneracies and negative powers."""
    count = 0
    ts = chebyshev(80)
    rotations = [(1, 0), (-1, 0), (0, 1), (0, -1),
                 (F(3, 5), F(4, 5)), (F(-5, 13), F(-12, 13))]
    for base in rotations:
        t, y = base
        check(t*t+y*y == 1, "unit rotation")
        powers = {0: (1, 0)}
        for h in range(1, 81):
            x1, y1 = powers[h] = multiply(powers[h-1], base)
            powers[-h] = (x1, -y1)
            check(x1 == evaluate(ts[h], t), "cosine recurrence")
        for j in range(1, 10):
            quotient = sum(powers[j-1-2*l][0] for l in range(j))
            check(quotient*y == powers[j][1], "sine quotient identity")
        for q, s, i in product((1, 2, 3), range(5), range(-5, 11)):
            center, delta = 1+q*s, q*(i-s)
            z, w = powers[center+delta], powers[center-delta]
            check((z[0]+w[0], z[1]+w[1])
                  == multiply(powers[center], (2*evaluate(ts[abs(delta)], t), 0)),
                  "reflection identity")
            count += 1
        for q, d, k, l in product((1, 2, 3), range(1, 6), range(8), range(8)):
            if k == l or (k-l) % 2:
                continue
            r, c = q*abs(k-l)//2, (k+l)//2
            a, b, mid = 1+q*k, 1+q*l, 1+q*c
            x, z = 2*powers[d][1], 2*powers[r][1]
            P = evaluate(polynomial(ts, d, r), t)
            sign = 1 if k > l else -1
            check(x*z == -P, "chord product")
            check(difference(powers[a+d], powers[a-d])
                  == multiply(powers[a], (0, x)), "first chord")
            check(multiply((x, 0), difference(powers[a], powers[b]))
                  == multiply(powers[mid], (0, -sign*P)), "second chord")
            count += 1
    return count


NU = F(31, 32)
LOSS = F(3, 32)
MEAN = F(141, 1000)
NEAR = F(82, 1000)
COST = F(158, 100)


def progression(mean=MEAN, near=NEAR, cost=COST, bound=F(13, 12)):
    """Section 4. Fractional powers are cleared by positive integer powers."""
    check(1-NU == F(1, 32) and 36-32 == 4, "selected progression")
    # N >= 2^62 alpha^-4, q(N-1) < n. Use q >= 1 and N >= N0.
    N0 = 2**62
    check(N0*(F(1, 48)-F(2, 128)) > 4, "strong threshold margin")
    check(N0 <= 2*(N0-1) and F(2, 48)+1 <= 2, "strong threshold range")
    check(1+8*(F(N0, 128)+1) <= 16*N0, "propagated norm")
    slack = F(1, 2**40)
    check(F(128*12, N0) <= slack, "block length rounding")
    # If the average w were >= mean, the triangle inequality would fail.
    check(128*((1+slack)*(1-mean))**32 < 1, "mean modulus loss")
    check(13**31 < 12**32 and 1 < 13**15*LOSS**16, "large moduli")
    # (x-1)(1+x^-31) increases since x^32 - 30x + 31 >= 2x for x >= 1.
    check(bound**32 > 12 and 32-30 == 2 and 1-32+31 == 0
          and (bound-1)*(1+bound/12) < LOSS, "table-free estimate")

    check(1+F(48, N0) < F(101, 100), "short bin rounding")
    check(near > 0 and (3*48)**16 * F(101, 4800)**31 < near**16, "near diagonal")
    # D' = 2048g. For g <= N/2^20, D'/N <= 1/512.
    rounding = F(2, 1000)
    length = 2*1024//128+1
    product_limit = F(171, 10)
    check(F(2048, 2**20) <= rounding and length == 17
          and (1+rounding)*(length+rounding) <= product_limit,
          "midpoint product")
    check(1-2*NU == F(-15, 16) and
          128**32 * product_limit**31 <= cost**32 * 2048**30,
          "midpoint factor")
    rare = F(1, 1000)
    check(128*(1+2**20) < rare*N0, "large modulus discard")
    discarded = near+cost*(mean+LOSS)+rare
    check(discarded < F(46, 100) and (F(1, 2)-discarded)/2 >= F(1, 64),
          "first surviving mass")
    # At most N choices of d, 128 blocks, two parities and two sides.
    check(128*2*2 == 512 and 64**2*512 == 2**21, "group projection")
    check(N0 >= 2**22 and F(1, 2**22)/2 >= F(1, 2**24)
          and 4+3*32+1 == 101, "diagonals and multiplicity")
    return discarded


def reflection(width, strong, restrict=False, one_seed=False):
    """Exhaust the permitted paths, translated so the first center is zero."""
    if not strong:
        return 0, 0
    start = min(strong)
    centers = tuple(s-start for s in strong)
    # For singleton sets take a modulus larger than the entire block.
    g = gcd(*centers) if len(strong) > 1 else 128*width
    block = range(-start, width-start)
    targets = {i for i in block if i % g == 0}
    interval = block if restrict else range(-width, 3*width+1)
    dist = {s: 0 for s in ((0,) if one_seed else centers)}
    pending = deque(dist)
    while pending:
        i = pending.popleft()
        for s in centers:
            j = 2*s-i
            if j in interval and j not in dist and abs(i-s) <= 2*width:
                dist[j] = dist[i]+1
                pending.append(j)
    check(set(dist).intersection(block) == targets, "reflection coverage")
    longest = max(dist[i] for i in targets)
    check(longest <= 4*width, "reflection length")
    if len(strong) > 1:
        check(any((s//g) % 2 for s in centers), "odd seed")
        # Follow the actual folding rule after each residue reflection.
        L = max(centers)
        for x, s in product(range(-L, L+1), centers):
            value = 2*s-x
            check(-L <= value <= 3*L, "unfolded range")
            for _ in range(2):
                if 0 <= value <= L:
                    break
                endpoint = L if value > L else 0
                check(abs(value-endpoint) <= 2*L, "folding radius")
                value = 2*endpoint-value
            check(0 <= value <= L and any((value-sign*(2*s-x)) % (2*L) == 0
                  for sign in (1, -1)), "representative up to sign")
    return len(targets), longest


def check_reflections():
    cases = points = longest = 0
    for width in range(1, 12):
        for size in range(width+1):
            for centers in combinations(range(width), size):
                count, length = reflection(width, centers)
                cases += 1
                points += count
                longest = max(longest, length)
    check(cases == 2**12-2, "all center subsets")
    return cases, points, longest


def side(k, g, u, modulus=2):
    """A missing side denotes a fixed class."""
    h = k % (modulus*g)
    mate = (2*u-h) % (modulus*g)
    return None if h == mate else int(h < mate)


def check_involution(g, u, modulus=2):
    sides = [side(k, g, u, modulus) for k in range(2*g)]
    check({k for k, mark in enumerate(sides) if mark is None} == {u, u+g},
          "involution fixed classes")
    count = 0
    for k, l in product(range(2*g), repeat=2):
        if sides[k] is None or sides[k] != sides[l] or (k-l) % 2:
            continue
        check(((k+l)//2-u) % g != 0, "occupied second midpoint")
        count += 1
    return count


def check_involutions():
    return sum(check_involution(g, u) for g in range(1, 25) for u in range(g))


def check_multiplicities():
    """Exercise the whole index map at a non-divisible toy length.

    Occupancy is assigned directly. There is no synthetic assertion about
    character mass, geometric frequencies or the large-N estimates.
    """
    N, q, a = 769, 5, 2
    n = 1+a+q*(N-1)
    block = [128*i//N for i in range(N)]
    m = (q*N+47)//48
    check(2*q*((N+127)//128)+2 <= m <= 2*n, "toy reflection threshold")
    marks = []
    for i, j in enumerate(block):
        first = (j*N+127)//128
        g = (0, N, 1, 2, 3, 4)[j % 6]
        marks.append(0 if g == 0 else side(i, g, first))
    groups = defaultdict(list)
    for i in range(N):
        if marks[i] is None:
            continue
        for ii in range(i-2, -1, -2):
            if marks[ii] is None or 24*(i-ii) < N:
                continue
            k, d = (i+ii)//2, q*(i-ii)//2
            if marks[k] is not None:
                groups[d, block[k], k % 2, marks[k]].append(k)
    check(0 < len(groups) <= 512*N, "toy group count")
    triples = Counter()
    for (d, j, _, _), positions in groups.items():
        check(len(positions) == len(set(positions)), "first pair indices")
        for k, l in product(positions, repeat=2):
            if k == l:
                continue
            c, r = (k+l)//2, q*abs(k-l)//2
            check((k+l) % 2 == 0 and block[c] == j and marks[c] is not None,
                  "second pair indices")
            check(1 <= r <= n and m <= d <= n and d+r <= 2*n, "toy exponents")
            triples[a+q*c, d, r] += 1
    check(triples and set(triples.values()) == {2}, "ordered triple multiplicity")
    return len(groups), len(triples)


class Scale(NamedTuple):
    """Represent 2^b (du)^j. Use below() for coefficientwise comparison."""
    b: int
    j: int

    def __mul__(self, other):
        return Scale(self.b+other.b, self.j+other.j)

    def __pow__(self, k):
        return Scale(self.b*k, self.j*k)

    def below(self, other, strict=False):
        return self.j <= other.j and (self.b < other.b if strict else self.b <= other.b)

    def log_at(self, log_du):
        return self.b+self.j*log_du


def dyad(b):
    return Scale(b, 0)


def budget(label, exponent, *terms):
    """Check sum c B^j R^k < B^exponent, R=B^(1/16) and B>=2^256.

    Normalize before calculating. Each term is nonincreasing after division.
    The argument via (b+1)^16 <= 2b^16 for b >= 256 yields ceil(log B) <= R.
    """
    check(256**16 <= 2**255 and 257**16 <= 2*256**16, "log induction")
    gaps = [(c, 16*(exponent-j)-k) for c, j, k in terms]
    check(all(c >= 0 and gap >= 0 for c, gap in gaps), label)
    check(sum(F(c, 2**(16*gap)) for c, gap in gaps) < 1, label)


def parameters(tower=52):
    """Section 5. Use v = d u, so d,u <= v. Dimensions and u are integral."""
    v = Scale(0, 1)
    eta = dyad(-8)*v**-1
    alpha = dyad(-5)*eta**2
    check((dyad(-2)*eta)**2 == dyad(1)*alpha, "Cauchy threshold")
    n = dyad(62)*alpha**-36
    B = dyad(1)*n
    rho = dyad(-24)*alpha**101
    M = dyad(10)*rho**-1
    eps0 = dyad(16)*B**-3
    H, J, Z = B**80, B**17, (dyad(12)*v)**1224
    Hc = dyad(4)*n*H
    check(alpha.below(dyad(-1)) and dyad(256).below(B), "base hypotheses")
    check(n == Scale(818, 72) and B == Scale(819, 72), "degree schedule")
    check(rho == Scale(-2145, -202) and M == Scale(2155, 202)
          and M.b >= 2 and M.below(B**3), "rotation schedule")
    check(eps0 == Scale(-2441, -216) and eps0.below(dyad(-2)*rho, True),
          "line threshold")
    check(Hc == dyad(3)*B**81 and Hc.below(B**82), "angular cap")
    check(dyad(4)*M**-1 == dyad(-6)*rho and F(1, 64)+F(1, 4) < 1,
          "bad pair mass")

    # p < 2^25 d u^2 and T <= 128 sqrt(d) u + 1 <= 256 v.
    p_hi, T_hi = Scale(25, 2), Scale(8, 1)
    check(128+1 <= 2**8 and ((p_hi*T_hi)**16).below(B)
          and (v**16).below(B), "grid, period and dimension caps")
    for d, u in product((2, 3, 4, 7, 11, 16, 65), (1, 2, 3, 5, 256, 257)):
        lower = (2**24)*d*u*u
        p = 1 << (lower-1).bit_length()
        T = isqrt(d*(128*u)**2-1)+1
        check(lower <= p < 2*lower and (T-1)**2 < d*(128*u)**2 <= T**2
              and (p*T)**16 <= 2**819*(d*u)**72, "rounding examples")

    check(J == Scale(13923, 1224) and Z == dyad(765)*J, "size exponent")
    log_du = 1+2_524_327_656_534+32
    log_z = Z.log_at(log_du)
    check(log_z == 1224*(log_du+12) == 3_089_777_051_652_696, "log Z")
    check(log_z < 2**tower, "tower")
    return log_z


def embeddings(success_factor=16, fit_power=80):
    """Section 5. Bound d,u,p,N,ceil(log B) by R = B^(1/16)."""
    # In the quadratic case sum |tau x|^2 = 2(a^2+b^2+m(c^2+d^2)).
    # Thus the forward map has norm <= 2p and its inverse norm <= 1.
    check(2 <= 2**2 and 2*2 <= 4, "coordinate operator norms")
    # P+1 <= 4 B^400, so B^1200(1+t^2) <= 17 B^2000 per embedding.
    budget("angular denominator", 4010, (17**2, 4000, 0))
    # log2(4(10 B p Hc+1)^4) <= 18 + 336 R.
    check(10+1 <= 2**4 and 4*(1+1+82) == 336, "angular grid")
    budget("angular union bound", 1, (18*2**29, 0, 2), (336*2**29, 0, 3))
    check(128*2048**2 == 2**29 and F(1, 8192)*4 == F(1, 2048),
          "angular tolerance")
    # Replace pi by 4. 32 Hc (2pi/P + 4p B^-600) plus 8pi*2/B,
    # multiplied by 4096 u, is below one. The component losses add.
    # At most two summands of norm <= Hc, |z| <= 2 and |e'| <= 8.
    # The two means have difference Lipschitz <= 2 * 2 * 8.
    check(2*2*8 <= 32 and 2*2*8*2 <= 64, "Lipschitz constants")
    budget("angular approximation", 0, (4096*128, -318, 1),
           (4096*128, -518, 2), (4096*64, -1, 1))
    check(F(1, 4096)+F(2, 8192) < F(1, 1024), "angular error")
    check(F(1, 1024)+F(1, 1024) < F(1, 128), "radial error")

    # In coefficient absolute sums with sqrt(m) replaced by p, each
    # numerator and denominator before conjugation is <= 5 M^2 p^2.
    # The same argument works for |j|<=M. Arc length <= 2 / 4 < pi/2.
    check((1+2**2)**2 <= 256 and F(2, 4) < 1, "cleared arc")
    budget("column entries", 13, (256, 12, 4))
    budget("coefficient determinant", 66, (factorial(5), 65, 0))
    budget("inverse cofactors", 66, (factorial(4)*2**4, 65, 0))
    check((success_factor+1+3)//4 >= 5 and success_factor <= 16,
          "success pigeonhole")
    check(5*5*2 <= 128, "fit norm factor")
    budget("fit norm", fit_power, (128, 66+8, 2))
    budget("test count", 1, (9, 0, 2))
    # Four determinants and four fourth powers of M!, log M <= 3 log B.
    check(4*66 == 264 and 4*4*3 == 48, "common divisor factors")
    budget("log d0", 10, (4*(8020+4), 1, 3), (4*(13+48), 3, 3),
           (4*(4+264), 0, 3))


def turn(column, turns):
    """A quarter-turn acts on each real/imaginary coordinate pair."""
    values = tuple(column)
    for _ in range(turns):
        values = tuple(v for i in range(0, len(values), 2)
                       for v in (-values[i+1], values[i]))
    return values


def unit(m, a, b=0):
    """Direct evaluation of C(a+b sqrt(m)), without using the arc matrix."""
    a, b = F(a), F(b)
    square = isqrt(m)**2 == m
    if square:
        a, b = a+b*isqrt(m), F(0)
    x, y = a*a+m*b*b, 2*a*b
    A, B = 1+x, 2*a*b
    denominator = A*A-m*B*B
    check(denominator > 0, "quadratic denominator")
    real = ((1-x)*A+m*y*B)/denominator
    real_root = (-y*A-(1-x)*B)/denominator
    imag = (2*a*A-2*m*b*B)/denominator
    imag_root = (2*b*A-2*a*B)/denominator
    check(real**2+imag**2+m*(real_root**2+imag_root**2) == 1
          and real*real_root+imag*imag_root == 0, "unit in both embeddings")
    return (real, imag) if square else (real, imag, real_root, imag_root)


def arc_coefficients(m, M, turns):
    """Rows of E from expanding the conjugated numerators in low-degree order."""
    r = isqrt(m)
    if r*r == m:
        rows = [
            ((1+m)*M**2, 2*r*M, 1),
            ((1-m)*M**2, -2*r*M, -1),
            (2*r*M**2, 2*M, 0),
        ]
    else:
        rows = [
            ((1+m)**2*M**4, 0, 2*(1-m)*M**2, 0, 1),
            ((1-m*m)*M**4, 0, 2*m*M**2, 0, -1),
            (0, 2*(1-m)*M**3, 0, 2*M, 0),
            (0, -4*M**3, 0, 0, 0),
            (2*(1+m)*M**4, 0, -2*M**2, 0, 0),
        ]
    return [rows[0], *zip(*(turn(col, turns) for col in zip(*rows[1:])))]


def invert(matrix):
    """Exact determinant and inverse by Gauss-Jordan reduction."""
    n = len(matrix)
    data = [[F(x) for x in row]+[F(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    det = F(1)
    for k in range(n):
        pos = next((i for i in range(k, n) if data[i][k]), None)
        check(pos is not None, "singular arc")
        if pos != k:
            data[pos], data[k] = data[k], data[pos]
            det = -det
        pivot = data[k][k]
        det *= pivot
        data[k] = [x/pivot for x in data[k]]
        for i in range(n):
            if i != k and data[i][k]:
                factor = data[i][k]
                data[i] = [x-factor*y for x, y in zip(data[i], data[k], strict=True)]
    return det, [row[n:] for row in data]


def arc_tests():
    """Toy p=4, M=28. Square and nonsquare m, all four arcs, all node sets."""
    p, M = 4, 28
    counts = Counter()
    for m in (1, 2, 4, 5, 8, 9, 12):
        size = 3 if isqrt(m)**2 == m else 5
        all_units = set()
        for ell in range(4):
            E = arc_coefficients(m, M, ell)
            det_E = invert(E)[0]
            expected = 4*M**3 if size == 3 else 64*(1+m)*M**10
            check(det_E == expected, "arc determinant")
            den = expected*factorial(M)**4
            columns, clear = [], []
            for j in range(M//4):
                v = turn(unit(m, F(j, M), 1), ell)
                all_units.add(v)
                col = (1,)+v
                D = evaluate(E[0], j)
                check(0 < D <= 256*p**4*M**4, "toy column denominator")
                check(tuple(evaluate(row, j) for row in E) == tuple(D*x for x in col),
                      "column clearing")
                columns.append(col)
                clear.append(D)
            for js in combinations(range(M//4), size):
                A = list(zip(*(columns[j] for j in js)))
                det, inverse = invert(A)
                vandermonde = prod(y-x for x, y in combinations(js, 2))
                check(det*prod(clear[j] for j in js) == det_E*vandermonde,
                      "Vandermonde product")
                check(all(den % c.denominator == 0 for row in inverse for c in row),
                      "common inverse denominator")
                counts[size] += 1
        check(len(all_units) == M, "disjoint arcs")
    return counts[3], counts[5]


def field_product(m, x, y):
    """Quadratic case in the ordered basis 1, i, sqrt(m), i sqrt(m)."""
    a, b = multiply(x[:2], y[:2]), multiply(x[2:], y[2:])
    c, d = multiply(x[:2], y[2:]), multiply(x[2:], y[:2])
    return (a[0]+m*b[0], a[1]+m*b[1], c[0]+d[0], c[1]+d[1])


def coordinates(sign=-1):
    """A nontrivial affine inverse, also allowing the successful diagonal."""
    m, p, M = 2, 2, 32
    z = (F(1, p), F(1, p), 0, 0)
    w = (0, 0, F(1, p), 0)
    ratio = (0, 0, F(1, 2), F(-1, 2))
    check(field_product(m, z, ratio) == w, "basis ratio")
    nodes = (0, 1, 3, 5, 7)
    values = [unit(m, F(j, M), 1) for j in nodes]
    A = list(zip(*[(1,)+v for v in values]))
    _, inverse = invert(A)
    x = tuple(sum(t*y for t, y in zip(row[1:], ratio, strict=True)) for row in inverse)
    check(all(x) and sum(x) == 0, "affine coordinates")
    E = arc_coefficients(m, M, 0)
    d0 = 2*abs(invert(E)[0].numerator)*factorial(M)**4
    check(all((d0*t) % 1 == 0 for t in x), "coordinate denominator")
    for U in (values[0], turn(values[2], 1)):
        total = tuple(sum(sign*t*(U[i]-v[i]) for t, v in zip(x, values, strict=True))
                      for i in range(4))
        check(field_product(m, z, total) == w, "affine chord sign")
        # Evaluate exact slopes of a rational form on the individual chords.
        def form(y):
            return 3*y[0]-2*y[1]+5*y[2]+7*y[3]
        slopes = [form(field_product(m, z, tuple(U[i]-v[i] for i in range(4))))
                  for v in values]
        check(-sum(r*t for r, t in zip(slopes, x, strict=True)) == form(w),
              "affine slope reconstruction")
    return x


def circle_comparison():
    """Replay the scalar margins of the cited circle estimate."""
    series = [F((-9)**j, 4**j*factorial(j)**2) for j in range(8)]
    derivatives = [F(2*j, 3)*v for j, v in enumerate(series)]
    for terms, cap in ((series, 261), (derivatives, 340)):
        # Alternating tails at x=3. The two term ratios are
        # 9/(4(j+1)^2) and 9/(4j(j+1)), both decreasing for j>=2.
        check(max(abs(sum(terms[:j+1])) for j in (6, 7)) < F(cap, 1000),
              "circle values at 3")
    energy = 3*((F(340, 1000)+F(261, 6000))**2+F(37, 36)*F(261, 1000)**2)
    check(energy < F(2, 3) and F(2, 3)*F(3, 2) <= 1, "circle energy")
    # Geometric mean of sqrt(2) and 1+sqrt(2).
    check(2+F(3, 2) < 2**2 and F(3, 2)**2 > 2, "radial modulus")


def tables(mesh_power=24):
    """Section 6. Rounding, quadrature and the weight margins."""
    check(mesh_power % 2 == 0 and 2**mesh_power >= 8, "horizontal retention")
    check(F(1, 2)**2 <= 1-F(1, 2) and 1+F(1, 2) <= 2**2, "radius ratio")
    # With two factors and two approximations the loss is
    # 2/(128u) + 4 sqrt(Delta)/|h|, and |h|>=s/2 on s>=p^-1/2.
    check(F(2, 128) == F(1, 64) and (2*2*2)**2*F(5, 4) < 10**2,
          "horizontal error")
    # For j=floor(1/(2t^2)), t<=1/2, j>=1/(4t^2). Integrating the tail
    # min(1,4d/x^2) on either side of x=2 sqrt(d) costs 4 sqrt(d).
    check(2+F(4, 2) == 4 and F(2, 1024) == F(1, 512),
          "moment tail and Bernstein error")
    error = F(1, 512)+F(1, 128)+F(1, 64)+F(40, 2**(mesh_power//2))
    check(error < F(5, 128), "table error")
    check(F(5, 128)+F(1, 64) < F(1, 16) and 1-F(5, 128) == F(123, 128),
          "weight normalization")
    return error


def moments():
    """Recover the radial moment by a separate mixed-moment expansion."""
    def rising(a, n):
        return prod(a+i for i in range(n))

    count = 0
    for d, j in product((2, 3, 4, 5, 8, 65), range(1, 9)):
        total = 0
        for r in range(j+1):
            numerator = sum(comb(r, h)*rising(F(1, 2), h)*rising(F(1, 2), r-h)
                            for h in range(r+1))
            total += (-1)**r*comb(j, r)*F(numerator, rising(F(d, 2), r))
        check(total == F(d-2, d-2+2*j), "mixed moments")
        count += 1
    return count


def rounding():
    """Small exact laws including negative, omitted and square-radius cases."""
    p, T = 8, 4
    samples = [(3, 4), (-3, 0, 4), (1, 2, 2), (0, 0, 1), (1, 0, 12, 12)]
    cases = Counter()
    for raw in samples:
        length = isqrt(sum(x*x for x in raw))
        y = tuple(F(x, length) for x in raw)
        check(sum(t*t for t in y) == 1, "unit samples")
        laws = []
        for t in y:
            k = (p*t)//1
            a = p*t-k
            laws.append([(k, 1-a)]+([(k+1, a)] if a else []))
        mass = delta = wrap = 0
        for sample in product(*laws):
            indices, weights = zip(*sample)
            prob = prod(weights)
            mass += prob
            wrap += F(sum(map(abs, indices)), p*T)*prob
            horizontal = sum(t*t for t in indices[:2])
            m = p*p-sum(t*t for t in indices[2:])
            delta += prob*F(abs(horizontal-m), p*p)
            if not horizontal:
                cases["zero"] += 1
            elif m <= 0:
                cases["vertical"] += 1
            else:
                cases["square" if isqrt(m)**2 == m else "quadratic"] += 1
                if 2*abs(m-horizontal) <= horizontal:
                    check(F(1, 4) <= F(m, horizontal) <= 4, "toy radius")
        check(mass == 1 and wrap == sum(map(abs, y))/T, "rounded shift law")
        check(delta <= F(1, p)+F(len(raw), 4*p*p), "rounding variance")
    check(set(cases) == {"zero", "vertical", "square", "quadratic"}, "omissions")
    return sum(cases.values())


def matching(agreement=F(19, 20)):
    """Section 6. Bounds uniform in d,u,k, with k<=u in the degree claim."""
    # ceil(log K) <= 2u, D1 <= 4u^2. z0=2^36 u^3,
    # z0+D1+2 <= 2^37 u^3, t <= 2^26 u^2 after rounding.
    check(4096*256**3 == 2**36 and 2**36+4+2 <= 2**37,
          "matching activity")
    check(8**2*2**37*256 <= (2**26-1)**2 and
          Scale(52, 4).below(Scale(819, 72)), "matching copies")
    # s >= 64(z0+D1+2)/epsilon, zeta = 1/(256 s).
    check(F(1, 256*64)+F(1, 2*64) < F(1, 4), "tilted average degree")
    check(F(1, 256)+F(1, 4) < 1 and 4096//4 == 32**2,
          "partition function errors")
    check(F(3, 32)+F(1, 64) < F(3, 4), "strict log increase")
    # First nine positive terms of exp(3), then ln 2 = 2 atanh(1/3).
    exp3_lo = sum(F(3**j, factorial(j)) for j in range(9))
    ln2_hi = F(2, 3)+F(2, 81)+F(2, 5*3**5)/(1-F(1, 9))
    rate = agreement*123/128-F(1, 256)-F(3, 16)
    check(exp3_lo > 20 and agreement <= F(19, 20), "exponential bound")
    check(rate > F(694, 1000) > ln2_hi, "degree margin")
    return rate


def size():
    """Growth of W(a) and Section 7. All logs of sizes are binary."""
    # log b_* <= 4 p^2 log B + J log B.
    budget("rotation list length", 18, (4, 0, 3), (1, 17, 1))
    # h zeta >= 2^(B^20)/(512 B^2), whereas
    # log |W(hN)| <= (2 s b_*+d)(B^20+2) <= 6 B^21 2^(B^18).
    check(6*512 < 2**12, "box prefactor")
    budget("box growth", 20, (1, 18, 0), (23, 0, 1), (12, 0, 0))
    # log(1+4 s^2 b_*^4) <= 3 + 2 log B + 4 B^18.
    budget("log D_*", 30, (1, 0, 1), (3, 28, 0), (4010, 1, 3),
           (13, 3, 3), (3, 1, 0), (2, 1, 1), (4, 19, 0))
    budget("conjugate sizes", 32, (1, 0, 0), (1, 30, 0), (1, 0, 1),
           (1, 18, 0), (1, 20, 0))
    # D_* < 2^h and |sigma(D_*x)| < 2^h. Separation >= 2^(-(h+1)s_F).
    # Endpoint numerators need at most (h+1)s_F+h+4 bits in the exponent.
    check(2 < 2**3 and 2+5 <= 8 and 1+2 <= 8, "isolating data")
    # 3+log d+32 log B+J+p^2 < 3 J <= Z, using J+p^2 <= 2J.
    budget("count prefactor", 17, (3, 0, 0), (33, 0, 1))
    check(17*72 == 1224 and 12*1224-17*819 == 765 and 3 <= 2**765,
          "field and order exponents")


def merging():
    """Check nonwrapping masses under a noninjective two-block placement."""
    indices = list(product(range(2), repeat=5))

    def point(t):
        return t[0]-t[2], t[1]-t[3], t[4]

    counts = Counter(map(point, indices))
    check(len(counts) < len(indices), "coincident points")
    checks = 0
    for slot, h, v in product((0, 1), ((1, 0), (0, 1), (-1, 0)), (-1, 0, 1)):
        step = [0]*5
        step[2*slot:2*slot+2] = h
        step[4] = v
        direction = point(step)
        retained = Counter()
        for t in indices:
            end = tuple(t[i]+step[i] for i in range(5))
            if all(0 <= x < 2 for x in end):
                retained[point(t)] += 1
                check(tuple(y-x for x, y in zip(point(t), point(end))) == direction,
                      "unwrapped displacement")
        check(len(indices)-sum(retained.values()) <=
              len(indices)*F(sum(map(abs, step)), 2), "wrap bound")
        for start, count in retained.items():
            end = tuple(x+y for x, y in zip(start, direction))
            check(count <= min(counts[start], counts[end])
                  and count**2 <= counts[start]*counts[end], "geometric mean mass")
            checks += 1
    # Normalize a sample of aggregate weights and round, including a small edge.
    weights = [F(1, 10000), F(3, 17), F(2, 9), F(1, 3)]
    weights = [w/sum(weights) for w in weights]
    denominator = 64*len(weights)
    units = [int(w*denominator) for w in weights]
    residual = [i for i, w in enumerate(weights) if (w*denominator) % 1]
    for i in residual[:denominator-sum(units)]:
        units[i] += 1
    check(sum(units) == denominator and
          sum(abs(w-F(k, denominator)) for w, k in zip(weights, units)) <= F(1, 64),
          "rational edge weights")
    return checks


def placements(duplicate=False):
    """Translate copies of a weighted path, then enumerate all matchings."""
    first, second = (1, 0), (F(3, 5), F(4, 5))
    basis = (first, first if duplicate else second)
    origins = {(i+j*second[0], j*second[1]) for i, j in product(range(2), repeat=2)}
    s = len(basis)
    entries = Counter()
    for v, x in product(basis, origins):
        path = [tuple(a+k*b for a, b in zip(x, v)) for k in range(3)]
        for k, weight in enumerate((F(1, 3), F(2, 3))):
            edge = tuple(sorted(path[k:k+2]))
            check(sum((b-a)**2 for a, b in zip(*edge)) == 1, "translated length")
            entries[edge] += weight/(2*s)
    check(max(entries.values()) <= F(1, 2*s), "direction collision")
    rows = Counter()
    for (x, y), weight in entries.items():
        rows[x] += weight
        rows[y] += weight
    check(max(rows.values()) <= 1 and sum(rows.values()) == len(origins),
          "mass of translated copies")

    vertices = set(rows)
    edges = list(entries)
    # Simulate a history with one old monochromatic edge. Tilt the remaining
    # monochromatic entries by 1/20, a rational test factor.
    color = {x: int(x[1] > 0) for x in rows}
    mono = {e for e in edges if color[e[0]] == color[e[1]]}
    active = mono-{min(mono)}
    check(0 < len(active) < len(mono) < len(edges), "nontrivial history")
    tilt = F(1, 20)
    A2 = {e: w*(tilt if e in active else 1) for e, w in entries.items()}
    z, total, tilted, moment, count = 3, 0, 0, 0, 0
    free, joint = Counter(), Counter()
    for mask in range(1 << len(edges)):
        chosen = [e for i, e in enumerate(edges) if (mask >> i) & 1]
        covered = {v for edge in chosen for v in edge}
        if len(covered) != 2*len(chosen):
            continue
        count += 1
        weight = prod(z*entries[e] for e in chosen)
        total += weight
        tilted += prod(z*A2[e] for e in chosen)
        moment += weight*tilt**len(active.intersection(chosen))
        for x in vertices-covered:
            free[x] += weight
            for y in vertices-covered:
                joint[x, y] += weight
    check(0 < tilted == moment < total, "tilted partition identity")
    for x in vertices:
        covariance = sum(abs(total*joint[x, y]-free[x]*free[y]) for y in vertices-{x})
        check(covariance <= free[x]*(total-free[x]), "matching covariance")
        check(total-free[x] == z*sum(w*joint[e] for e, w in entries.items() if x in e),
              "insertion at uncovered endpoints")
    return len(vertices), len(entries), count


def radical_norm(independent_six=False):
    """Test the sign argument with the dependent radicands 2,3,6,8."""
    def mul(x, y):
        out = [0]*4
        for i, j in product(range(4), repeat=2):
            common = i & j
            out[i ^ j] += x[i]*y[j]*(1, 2, 3, 6)[common]
        return tuple(out)

    # D x = 5 + sqrt(8) + 3 sqrt(3) - sqrt(6), D = 7.
    poly = [(1, 0, 0, 0)]
    for a, b in product((-1, 1), repeat=2):
        minus_root = (-5, -2*a, -3*b, 1 if independent_six else a*b)
        out = [(0, 0, 0, 0)]*(len(poly)+1)
        for i, coef in enumerate(poly):
            out[i] = tuple(x+y for x, y in zip(out[i], mul(minus_root, coef)))
            out[i+1] = tuple(7*x for x in coef)
        poly = out
    check(all(c[1:] == (0, 0, 0) for c in poly), "sign dependence")
    coeffs = tuple(c[0] for c in poly)
    check(coeffs[-1] == 7**4 and coeffs[0] != 0, "integer norm")
    return coeffs


def several(rescale=2):
    """Section 8. Length squares a/b with positive integers a,b<=A."""
    # x=2^24 d A v^2. p0 < 2x, p >= rescale^2 A x.
    # Therefore p >= A(p0+1) and T >= T0. Also p0 ell >= 2^24 d v^2.
    check(rescale**2 >= 4 and rescale >= 1, "extra grid unit")
    check(2**24 >= 8 and 2*F(5, 4) < 4, "rescaled retention")
    error = F(1, 512)+F(1, 128)+F(1, 64*rescale)+F(40, 2**12)
    check(error < F(5, 128) and error+F(1, 64) < F(1, 16),
          "simultaneous cost error")
    check(1-F(5, 128) == F(123, 128) and 4096*rescale == 8192,
          "cost and size schedules")
    for d, A, v in product((2, 3, 9, 17), (1, 2, 3, 5, 13), (1, 11, 257)):
        x = 2**24*d*A*v**2
        p0 = 1 << (x-1).bit_length()
        p = 1 << (2**24*d*(rescale*A*v)**2-1).bit_length()
        T0 = isqrt((128*A*v)**2*d-1)+1
        T = isqrt((128*rescale*A*v)**2*d-1)+1
        check(A*(p0+1) <= p and T0 <= T and p0*T0 <= p*T, "rescaled examples")
    return error


def length_examples(omit_denominator=False):
    """Exhaust small vertical indices, including repeated ratios a/b."""
    A, p0, p = 5, 8, 128
    check(A*(p0+1) <= p, "toy scale")
    count = 0
    for a, b in product(range(1, A+1), repeat=2):
        # Smallest integer h_max >= p0 sqrt(a/b).
        h_max = isqrt((p0*p0*a-1)//b)+1
        check((h_max-1)**2*b < p0*p0*a <= h_max**2*b and b*h_max <= p,
              "horizontal numerator")
        lam = F((1 if omit_denominator else b)*p0, p)
        for t in range(-h_max, h_max+1):
            square = F(a, b)-F(t*t, p0*p0)
            if square <= 0:
                continue
            m = p0*p0*a*b-b*b*t*t
            check(1 <= m <= p*p and lam**2*square == F(m, p*p),
                  "rescaled radical")
            count += 1
    return count


def signed_costs(remove_signs=False):
    """Real Fourier weights on Z/4, using the unitary transform of sqrt(lambda)e_c."""
    cases = negative = 0
    for labels in product(range(2), repeat=4):
        modes = []
        for freq in range(4):
            z = []
            for color in (0, 1):
                # Both the unitary prefactor and sqrt(lambda) are 1/2 here.
                entries = [turn((F(1, 4), F(0)), (-freq*x) % 4)
                           for x in range(4) if labels[x] == color]
                z.append(tuple(sum(v[r] for v in entries) for r in (0, 1)))
            modes.append(z)
        check(sum(a*a+b*b for z in modes for a, b in z) == 1, "unitary mass")
        for a, b, c in product(range(2), repeat=3):
            C = ((a, b), (b, c))
            coefficients = [sum(C[i][j]*sum(z[i][r]*z[j][r] for r in (0, 1))
                                for i, j in product(range(2), repeat=2))
                            for z in modes]
            mass = sum(map(abs, coefficients))
            # Largest absolute eigenvalue is (a+c+sqrt((a-c)^2+4 b^2))/2.
            check(mass <= 1 or 2*mass <= a+c
                  or (2*mass-a-c)**2 <= (a-c)**2+4*b*b, "operator norm")
            if min(coefficients) < 0:
                negative += 1
            if remove_signs:
                coefficients = list(map(abs, coefficients))
            for h in range(4):
                cost = F(sum(C[labels[x]][labels[(x+h) % 4]] for x in range(4)), 4)
                reconstructed = sum(z*turn((1, 0), (h*f) % 4)[0]
                                    for f, z in enumerate(coefficients))
                check(reconstructed == cost, "signed expansion")
            cases += 1
    check(negative > 0, "negative Fourier coefficient")
    return cases, negative


def certificate_grid(dilation=4096, period=64, target=F(1, 16)):
    """Section 9. Scale out d, A, v >= 1 from the upper error bounds."""
    check(4096*64 == 2**18 and 2*F(1, 128) <= F(1, 64), "grid count")
    check(F(1, period) <= F(1, 64), "wrap allowance")
    check(F(1, 64)+F(1, period)+F(1, 64) <= F(3, 64), "periodic bracket")
    relative = F(1, 4096)+F(1, dilation)
    check(relative <= F(1, 2048) < F(1, 2), "dilation")
    check(4*relative < target**2, "radial bracket")
    check(F(32, 256) == F(1, 8) and F(8, 64) == F(1, 8)
          and 1-2*F(1, 8) > F(1, 2), "spectral grid")
    # Verify the simplex change of coefficients on diagonal and off-diagonal.
    for k in range(2, 65):
        for pair in (0, 1):
            G = F(k*pair-1, k-1)
            check(F(k, k-1)*pair == G+F(1, k-1), "simplex coefficient")


def spectrum():
    """Check the three-distance bound of Profiles, Example 11.

    Evaluate with integer homogeneous polynomials, denominator 97! 256^96.
    Multiplication by 16 is left on the left-hand side of the node test.
    """
    den = factorial(97)*256**96
    coefficients = [(-1)**j * (factorial(97)//factorial(2*j+1)) * 256**(96-2*j)
                    for j in range(49)]
    nodes = []
    for h in range(769):
        total = sum(s*evaluate(coefficients, (d*h)**2)
                    for d, s in ((6, 15), (7, -14), (8, 15)))
        check(1000*total > -2161*den, "sinc polynomial")
        nodes.append(total)
    check(nodes.index(min(nodes)) == 164, "sinc minimum")
    error = F(24**98, factorial(99))
    derivative = F(15*36+14*49+15*64, 48)
    check(error < F(1, 10**16) and derivative < 46, "sinc remainder")
    check(F(2161, 16000)+F(44, 16)*error+F(46, 8*256**2) < F(169, 1250),
          "sinc between nodes")
    check((F(15, 6)+F(14, 7)+F(15, 8))/48 < F(169, 1250), "sinc tail")
    return len(nodes)


def intersecting(auxiliary=F(7, 16), denominator=7, gap_factor=F(15, 56)):
    """Check the matrix certificate for labels consisting of two elements."""
    labels = tuple(map(frozenset, combinations(range(16), 2)))
    k = len(labels)
    check(k == 120, "number of labels")
    a = F(15, 7)
    row_sums = set()
    for U in labels:
        row = F(0)
        for V in labels:
            t = len(U & V)
            C, G = F(t, 2), F(4*t-1, denominator)
            # Centre the indicator vectors and divide by their squared norm.
            check(G == (t-4*F(1, 8)+16*F(1, 8)**2)/F(7, 4), "Gram identity")
            check(C == (7*G+1)/8 and 0 <= C <= int(t > 0), "label cost")
            check(F(1, 8)+2*auxiliary*G >= 0, "unrestricted auxiliary")
            check(a*C/2 == F(15, 16)*G+F(15, 112), "spectral costs")
            row += C
        row_sums.add(row)
    check(row_sums == {15}, "cost norm")
    check(2*auxiliary == F(14, 16), "negative coefficient")
    check(gap_factor == 2*F(15, 112), "zero frequency")
    g = gap_factor-F(169, 1250)-F(1, 8)
    check(g == F(67, 8750) and g/a == F(67, 18750), "normalized gap")
    u = -(a // -g)
    v = max(k, 15*u)
    degree = 2*u*(k-1).bit_length()
    check((u, v, degree, 16*u) == (280, 4200, 3920, 4480), "graph parameters")
    check(27 < 6**2 and 3*(4-1) > 8 and 4**3 <= k, "cube comparison")
    return k*k, g/a, degree


def controls():
    tests = [
        ("linear remainder", denominator, 4),
        ("prime cutoff", denominator, 6, 7),
        ("prime power cutoff", denominator, 6, 8, 8),
        ("nonlinear prime power shift", local_shifts, 2, 3, (0, 0, 1), 2),
        ("sample exponent", rational_line, 16),
        ("ordinary slope", rational_line, 17, 5),
        ("subgroup fit", exact_fit, 3, 3*19, 2, F(1, 20), 0),
        ("mean modulus loss", progression, F(140, 1000)),
        ("near diagonal", progression, MEAN, F(81, 1000)),
        ("midpoint factor", progression, MEAN, NEAR, F(157, 100)),
        ("table-free estimate", progression, MEAN, NEAR, COST, F(108, 100)),
        ("reflection coverage", reflection, 4, (0, 1), True),
        ("reflection coverage", reflection, 4, (0, 1), False, True),
        ("involution fixed classes", check_involution, 4, 0, 1),
        ("tower", parameters, 51),
        ("success pigeonhole", embeddings, 15),
        ("fit norm", embeddings, 16, 74),
        ("singular arc", invert, ((1, 1), (2, 2))),
        ("affine chord sign", coordinates, 1),
        ("table error", tables, 22),
        ("degree margin", matching, F(9, 10)),
        ("direction collision", placements, True),
        ("sign dependence", radical_norm, True),
        ("extra grid unit", several, 1),
        ("rescaled radical", length_examples, True),
        ("signed expansion", signed_costs, True),
        ("dilation", certificate_grid, 1024),
        ("wrap allowance", certificate_grid, 4096, 32),
        ("radial bracket", certificate_grid, 4096, 64, F(1, 32)),
        ("unrestricted auxiliary", intersecting, F(1, 2)),
        ("Gram identity", intersecting, F(7, 16), 8),
        ("zero frequency", intersecting, F(7, 16), 7, F(15, 112)),
    ]
    for test in tests:
        rejects(*test)
    return len(tests)


def main():
    denominator()
    rational_line()
    discard = progression()
    log_z = parameters()
    embeddings()
    circle_comparison()
    error, rate = tables(), matching()
    size()
    local, lower = check_prime_powers(), check_subgroups()
    chords = check_chords()
    cases, targets, longest = check_reflections()
    sides = check_involutions()
    groups, triples = check_multiplicities()
    rational, quadratic = arc_tests()
    solution = coordinates()
    radial, rounded = moments(), rounding()
    retained = merging()
    vertices, edges, matchings = placements()
    coeffs = radical_norm()
    multi, lengths = several(), length_examples()
    pairs, signed = signed_costs()
    certificate_grid()
    nodes = spectrum()
    matrix_tests, gap, degree = intersecting()
    negative = controls()
    check((local, lower, chords) == (17280, 480, 3600), "phase diagnostics")
    check((cases, targets, longest) == (4094, 38653, 9), "reflection diagnostics")
    check((sides, groups, triples) == (80656, 23655, 11652), "pair diagnostics")
    check((rational, quadratic) == (420, 336), "arc diagnostics")
    check((radial, rounded, retained) == (48, 25, 144), "rounding diagnostics")
    check((vertices, edges, matchings) == (12, 12, 248), "placement diagnostics")
    check(coeffs == (-2888, 4256, 3332, -6860, 2401), "integer norm diagnostics")
    check((lengths, pairs, signed) == (425, 128, 42), "several lengths diagnostics")
    check(negative == 32, "negative diagnostics")
    print("denominator, rational line, progression OK; discard <=", discard)
    print("prime shifts", local, "lower sites", lower, "chords", chords)
    print("reflection sets", cases, "targets", targets, "max steps", longest)
    print("same-side pairs", sides, "groups", groups, "double triples", triples)
    print("arc inverses: rational", rational, "quadratic", quadratic)
    print("inverse example", " ".join(map(str, solution)))
    print("moments", radial, "roundings", rounded, "nonwrapping counts", retained)
    print("toy vertices", vertices, "edges", edges, "matchings", matchings)
    print("integer norm polynomial, low to high", coeffs)
    print("table error <= (%s)/u; degree rate %s > 347/500" % (error, rate))
    print("rescaled radicals", lengths, "cost tests", pairs, "with negatives", signed)
    print("several lengths error <= (%s) L_C/v" % multi)
    print("sinc nodes", nodes, "label pairs", matrix_tests, "gap", gap, "degree", degree)
    print("test input d=2, log2(u)=2524327656566, log2 Z", log_z, "< 2^52; E4(52)")
    print("negative controls", negative, "OK")


if __name__ == "__main__":
    main()
