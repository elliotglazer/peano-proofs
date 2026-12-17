"""Exact checks for Finite Euclidean Ramsey sets and lacunary distance graphs.

Circle constants in Section 2, finite estimates in Sections 3-5, the
icosahedral calculation in Section 6.2 and the final two separation
bounds. Section 6.1 supplies the planar constants and is checked
separately by hn_g29.py. Python 3.9+, standard library only.

The arrays below transcribe the paper. All grid coordinates, coefficients,
floors and comparison thresholds are integers or fractions.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import isqrt


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


ROUND = 10**10
DELTA = F(1, 20000)
ENERGY = F(399, 500)


# F_1 = cos, F_2 = J_0, F_3 = sinc.  At x = j / denominator the
# polynomial through term k has the form Horner(j^2) / coeff[-1].
@lru_cache(maxsize=64)
def series(n, k, denominator):
    require(n in (1, 2, 3) and k >= 0 and denominator > 0, "series parameters")
    coeff = [(-1)**k]
    for l in range(k, 0, -1):
        coeff.append(-coeff[-1] * (2*l) * (n + 2*l - 2) * denominator**2)
    return tuple(coeff)


def evaluate(coeff, j):
    square = j*j
    value = coeff[0]
    for c in coeff[1:]:
        value = value * square + c
    return value


def rounded(coeff, j):
    return ROUND * evaluate(coeff, j) // coeff[-1]


def partial(n, k, x):
    x = F(x)
    coeff = series(n, k, x.denominator)
    return F(evaluate(coeff, x.numerator), coeff[-1])


def series_tail(n, k, xmax, lower):
    # Term k+1 has the required sign. Decrease from that term onwards
    # follows by bounding the ratio of term k+2 to term k+1.
    require((k % 2 == 1) == lower, "wrong endpoint parity")
    require(xmax*xmax < 2*(k+2)*(n+2*k+2), "series tail not decreasing")


def circle():
    """Energy at 32, also used in the doubling-tail comparison."""
    for n in (1, 2, 3):
        series_tail(n, 79, 32, True)
        series_tail(n, 80, 32, False)
    require(32**2 < 4*80*79, "derivative tail")
    values = []
    slopes = []
    for k in (79, 80):
        a = partial(2, k, 32)
        coeff = series(2, k, 1)
        deriv = tuple(2*(k-i)*c for i, c in enumerate(coeff))
        b = F(evaluate(deriv, 32), 32*coeff[-1])
        values.append(a)
        slopes.append(b + a/64)
    require(values[0] < values[1] and slopes[0] < slopes[1], "Bessel interval")
    energy = (32*max(map(abs, slopes))**2
              + (32 + F(1, 128))*max(map(abs, values))**2)
    require(energy < ENERGY**2 and F(3, 2)*ENERGY**2 < 1, "Bessel energy")

    roots = (F(56568, 10000), F(56569, 10000))
    require(roots[0]**2 < 32 < roots[1]**2, "sqrt(32)")
    cos = [partial(1, k, 32) for k in (79, 80)]
    sin = [32*partial(3, k, 32) for k in (79, 80)]
    for sign, interval, cap in ((1, values, 17), (-1, slopes, 36)):
        deviation = max(abs(r*a - F(9, 16)*(c + sign*s))
                        for r, a, c, s in product(roots, interval, cos, sin))
        require(deviation < F(cap, 10000) < F(1, 200), "phase matching at 32")
    require(F(1, 100) + ENERGY/128 < F(1, 50), "integrated Bessel tail")


# Section 3. The entries are twice the unordered coefficients. We retain
# the half-turn symmetry also on unit pairs, unlike a purely radial test.
HALF = (
    (0,)*18,
    (-107, 0, -1, -21, -24, 34, -28, 16, 0, 0, 79, 21, 59, 56, 116, 52),
    (-98, 0, -114, -200, -115, -35, -86, 152, 0, 0, 184, 134, 147, 200),
    (-39, 0, -190, -200, -106, -104, 123, 173, 0, 0, 177, 134),
    (-20, 0, -164, -169, -110, 123, 117, 200, 0, 0),
    (16, 0, -120, -110, 99, 119, 138, 140),
    (-98, 0, -80, 130, 186, 200),
    (-17, 0, -165, 186),
    (44, -180),
)
RADIAL = {
    0: -319, 1: -489, 3: 1035, 4: -669, 7: 600, 9: -700,
    13: 548, 16: -355, 21: 441, 25: -105, 31: 339, 36: -114,
    43: -139, 49: 16, 57: -90,
}
# Coordinates of 4P_p are (x, sqrt(3)*y) in the strip frame.
VECTORS = tuple((4*(j-4)+2*i-1, 2*i-1) for i in range(2) for j in range(9))


def norm2(v):
    x, y = v
    return x*x + 3*y*y


def strip_data(half=HALF, unit=(-489, -489)):
    table = {}
    require(len(half) == 9, "strip row count")
    for p, row in enumerate(half):
        require(len(row) == 18-2*p, "strip row length")
        for q, c in enumerate(row, p):
            table[p, q] = table[17-q, 17-p] = c
    require(len(table) == 171, "strip coverage")
    require(table[0, 1] == table[16, 17] == 0, "unit entries before insertion")
    table[0, 1], table[16, 17] = unit
    grouped = Counter()
    edges = []
    for (p, q), c in table.items():
        require(table[17-q, 17-p] == c, "strip half-turn")
        i, j = divmod(p, 9)
        u, v = divmod(q, 9)
        d = (i-u)**2 + (i-u)*(j-v) + (j-v)**2
        delta = tuple(a-b for a, b in zip(VECTORS[p], VECTORS[q]))
        require(16*d == norm2(delta), "strip frame")
        if d == 1:
            edges.append((1 << p) | (1 << q))
            target = -489 if (p, q) in ((0, 1), (16, 17)) else 0
            require(c == target, "unit coefficient")
        grouped[d] += c
    require(max(map(norm2, VECTORS)) == 292, "strip radius")
    require(all(tuple(-a for a in VECTORS[p]) == VECTORS[17-p]
                for p in range(18)), "strip reflection")
    require(sum(map(abs, table.values())) == 2*6199, "strip absolute budget")
    require({k: v for k, v in grouped.items() if v} ==
            {k: 2*v for k, v in RADIAL.items()}, "radial coefficients")
    require(len(edges) == 33, "unit pairs")
    return table, edges


def strip_sign(weights=RADIAL):
    """Certify the radial inequality on [0,100] and its entire tail."""
    require(weights.get(0) == -319, "constant term")
    positive = {d: b for d, b in weights.items() if d > 0}
    total = sum(map(abs, positive.values()))
    require(total == 5640, "radial variation")
    tail = 0
    for d, b in positive.items():
        s = 1 + isqrt(isqrt((10**16-1)//d))
        require(d*(s-1)**4 < 10**16 <= d*s**4, "fourth-root rounding")
        tail += abs(b)*s
    require(tail == 35241224 and -319 + ENERGY*tail/10**5 < -F(1, 32),
            "radial tail")
    require(sum(d*abs(b) for d, b in positive.items()) == 2*33982, "curvature")
    k, mesh = 1200, 256
    require(10*9*max(positive)*100**2 <= 9*4*(k+1)**2, "radial factorial tail")
    require(32*total*10*9**(k+1) < 10**(k+1), "radial remainder")
    scale = series(2, k, mesh)
    # 0**0 = 1 includes the constant -319 only at l=0.
    poly = tuple(c * sum(b*d**(k-i) for d, b in weights.items())
                 for i, c in enumerate(scale))

    @lru_cache(maxsize=None)
    def node(j):
        return evaluate(poly, j)

    pending = [(mesh*j, mesh) for j in range(100)]
    pieces = 0
    while pending:
        j, width = pending.pop()
        upper = (8*mesh**2 * max(node(j), node(j+width))
                 + 33982*width**2*scale[-1])
        if 16*upper <= -8*mesh**2*scale[-1]:
            pieces += 1
        else:
            require(width > 1 and width % 2 == 0, "radial mesh exhausted")
            pending.extend(((j, width//2), (j+width//2, width//2)))
    require((pieces, node.cache_info().currsize) == (633, 634), "radial mesh count")
    return pieces


# Ordinary polynomials in tc, t*sqrt(3)*s and z. If the first two
# exponents are r,h then i=r+h in the paper's P_ij.
ONE = {(0, 0, 0): 1}


def multiply(a, b):
    result = Counter()
    for (r, h, j), u in a.items():
        for (s, k, l), v in b.items():
            result[r+s, h+k, j+l] += u*v
    return result


def square(v):
    x, y = v
    linear = {(0, 0, 0): 1, (1, 0, 0): -2*x, (0, 1, 0): -2*y,
              (0, 0, 1): -norm2(v)}
    return multiply(linear, linear)


TERMS = tuple((i, j) for i in range(5) for j in range(5-i) if i+2*j >= 2)


def pair_poly(v, w):
    a = square((v[0]+w[0], v[1]+w[1]))
    poly = multiply(a, a)
    poly.update(ONE)
    for u, c in multiply(square(v), square(w)).items():
        poly[u] -= 2*c
    require(all((r+h, j) in TERMS for (r, h, j), c in poly.items() if c),
            "strip polynomial constant or linear term")
    return poly


def endpoints(coeff):
    """Return 16 times the two endpoint values of the angular majorant."""
    c = [(7*abs(d) if h % 2 else 4*d)*3**(h//2)
         for h, d in enumerate(coeff)]  # 4 C_h
    i = len(c)-1
    if i == 0:
        return 4*c[0], 4*c[0]
    if i == 1:
        return 2*abs(c[0])+4*c[1], 4*abs(c[0])+2*c[1]
    if i == 2:
        return 4*c[2]+2*c[1], 4*c[0]+2*c[1]
    if i == 3:
        return 4*(abs(c[2])+c[3]), 4*(abs(c[0])+c[1])
    require(i == 4, "angular degree")
    return (4*max(c[4], 0)+2*c[3]+max(c[2], 0),
            4*max(c[0], 0)+2*c[1]+max(c[2], 0))


def strip_profiles():
    """For each sign of b, generate both affine bounds for each red set."""
    table, edges = strip_data()
    poly = {}
    for (p, q), c in table.items():
        if c:
            expansion = pair_poly(VECTORS[p], VECTORS[q])
            poly[p, q] = tuple((h, c*u) for h, u in expansion.items() if u)
    lines = tuple(127 << j for j in (0, 1, 2, 9, 10, 11))
    data = []
    for mask in range(1 << 18):
        if any(mask & edge == edge for edge in edges):
            continue
        admissible = all(mask & line for line in lines)
        selected = [p for p in range(18) if mask & (1 << p)]
        total, coeff = 0, Counter()
        for key in combinations_with_replacement(selected, 2):
            total += table[key]
            for h, c in poly.get(key, ()):
                coeff[h] += c
        profiles = []
        for sign in (1, -1):
            # Store signed coefficients for the scaled lower bound:
            # +64*A = 32*(2A), followed by the -16*U terms.
            bounds = [(32*total, 32*total)]
            for i, j in TERMS:
                factor = sign**(4-i-j)
                u0, u1 = endpoints(factor*coeff[i-h, h, j] for h in range(i+1))
                bounds.append((-u0, -u1))
            profiles.append(tuple(zip(*bounds)))
        data.append((admissible, total, profiles))
    scores = [total for ok, total, _ in data if ok]
    require(len(data) == 1278 and len(scores) == 751, "strip independent sets")
    require(min(scores) == 2, "strip minimum")
    return data


MESH = 200*256
DISK_FLOORS = (9282, -2250, -3040)


def radial_factors(a, b):
    """Positive factors in 64*399^8*MESH^8 times D_e."""
    require(0 <= a < b <= 209*256, "radial interval")
    require(not a < MESH < b, "crossed sign change")
    d = min(abs(MESH**2-a*a), abs(MESH**2-b*b))
    u = max(abs(MESH**2-a*a), abs(MESH**2-b*b))

    def factors(x, y):
        return (399**8*y**4,) + tuple(
            399**(8-i-2*j)*MESH**(i+2*j)*x**i*y**(4-i-j) for i, j in TERMS)

    return factors(a, d), factors(b, u)


def disk_integrals(data):
    result = []
    require(len(TERMS) == 13, "disk polynomial count")
    for a, b, parts, sign in ((0, 191, 256, 0), (191, 200, 32, 0), (200, 209, 32, 1)):
        allowed = [p[sign] for ok, _, p in data if ok or a >= 191]
        require(len(allowed) == (751 if a == 0 else 1278), "wrong radial family")
        require(all(len(pair) == 2 and all(len(row) == 14 for row in pair)
                    for pair in allowed), "disk profile dimensions")
        profiles = tuple(zip(*allowed))
        step = (b-a)*256//parts
        require(step*parts == (b-a)*256, "radial grid")
        acc = 0
        for j in range(a*256, b*256, step):
            low, high = radial_factors(j, j+step)

            def value(row):
                return sum(c*(l if c >= 0 else r) for c, l, r in zip(row, low, high))

            # Minimum separately at x=c^2=0 and x=c^2=1.
            acc += ((j+step)**2-j*j) * sum(min(map(value, rows)) for rows in profiles)
        result.append(F(acc, 128*399**8*MESH**10))
    return tuple(result)


def check_disk(values, floors=DISK_FLOORS):
    require(len(values) == 3 and all(isinstance(x, F) for x in values),
            "disk integral inputs")
    computed = tuple(x*10**6 // 1 for x in values)
    require(computed == floors, "disk lower-bound floors")
    require(sum(values) > F(1, 300) and F(sum(floors), 10**6) > F(1, 300),
            "disk integral")
    radius = F(399, 4)
    require(F(73, 4) < (9*radius/200)**2, "strip containment")
    require((F(209, 200)**2-1)**4 < 1, "boundary polynomial")
    require(F(6199, 128*2**20) < F(1, 32), "rotation error")
    require(F(6*6199, 2**24) < F(1, 300), "localization error")
    require(radius < 100 and F(2, 64) < (100-radius)**2, "centre rounding")
    return computed


# Table 1. Columns: q, 1000*w_2, 1000*w_3, and the two floors in Sect. 4.
RATES = (
    (2, 1255, 1641, 178938, 266467),
    (3, 1409, 2124, 117844, 13571),
    (4, 1536, 2486, 4085, 21402),
    (5, 1627, 2835, 106062, 34272),
    (6, 1709, 3093, 59889, 15732),
    (7, 1781, 3280, 23497, 5619),
    (8, 1834, 3478, 31523, 1356),
    (12, 2015, 4003, 12215, 5049),
    (16, 2136, 4301, 5115, 1584),
    (32, 2410, 4874, 5284, 1758),
    (40, 2491, 5004, 7110, 2529),
    (64, 2650, 5215, 2493, 1047),
    (128, 2849, 5402, 4287, 1011),
    (244, 3000, 5495, 1003, 893),
    (256, 3010, 5500, 667, 837),
    (4096, 3350, 5595, 2135, 775),
    (20000, 3421, 5600, 1518, 827),
    (10**8, 3481, 5601, 1316, 976),
)


def tau(n, numerator, denominator=1):
    require(n in (2, 3) and numerator > 0 and denominator > 0, "tail scale")
    if n == 3:
        return F(numerator, denominator)
    return F(isqrt(10**16*numerator // denominator), 10**8)


@lru_cache(maxsize=2)
def grid_moments(n):
    series_tail(n, 121, 64, True)
    coeff = series(n, 121, 64)
    return tuple(F(rounded(coeff, j), ROUND) for j in range(4097))


def envelope_gap(n, q, w):
    """Exact V_1 and the earlier-scale correction, without rounding V_j."""
    require(n in (2, 3) and isinstance(q, int) and q >= 2, "ratio")
    require(isinstance(w, (int, F)), "exact weight")
    w = F(w)
    require(1 < w < tau(n, q), "unbounded tail")
    a, size = 64, 4096
    f = grid_moments(n)
    cap = (ENERGY if n == 2 else 1) / (1-w/tau(n, q))
    error = F(1, 8*n*a*a)
    v = [None]*(size+1)
    v[size] = -cap / tau(n, 64)
    right = f[size] - w*cap/tau(n, q*size, a)
    for j in range(size-1, 0, -1):
        if q*j < size:
            tail = min(f[j], f[j+1]) + w*v[q*j]
        else:
            # The left endpoint at j becomes the right endpoint at j-1.
            left = f[j] - w*cap/tau(n, q*j, a)
            tail = min(left, right)
            right = left
        v[j] = min(v[j+1], tail-error)
    require(F(1)/(w-1) > DELTA and v[1] < 0, "prefix or empty sum")
    return 1/(w-1) - F(q*q, 2*n*a*a)/(w*q*q-1) + v[1]


def rate_row(row):
    q, w2, w3, floor2, floor3 = row
    result = []
    for n, base, target in ((2, w2, floor2), (3, w3, floor3)):
        gap = envelope_gap(n, q, F(base, 1000))
        floor = 10**7*gap // 1
        require(gap > DELTA, f"insufficient Table 1 gap n={n}, q={q}")
        require(floor == target, f"Table 1 floor n={n}, q={q}: {floor}")
        result.append(floor)
    return tuple(result)


def rates(rows=RATES):
    expected = (2, 3, 4, 5, 6, 7, 8, 12, 16, 32, 40, 64, 128, 244,
                256, 4096, 20000, 10**8)
    require(tuple(row[0] for row in rows) == expected, "Table 1 coverage")
    floors = tuple(v for row in rows for v in rate_row(row))
    require(len(floors) == 36 and min(floors) == 667 > 500, "Table 1 minimum")
    return floors


# Section 5. Columns after dimension: w, t, l_0, D, phase minimum,
# prefix floors in hundredths, and the tail floor in hundredths.
DOUBLING = {
    2: (F(13, 10), F(92, 100), 5, F(460, 100), -45850879,
        (331, 280, 309, 270, 284), 8),
    3: (F(43, 25), F(86, 100), 6, F(380, 100), -37766521,
        (173, 140, 177, 144, 120, 112), 9),
}
PHASE_SIZE, PHASE_SCALE = 4096, 10**7


def machin():
    def arctan(q, k):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(k+1))

    low = 16*arctan(5, 7) - 4*arctan(239, 8)
    high = 16*arctan(5, 8) - 4*arctan(239, 7)
    require(F(355, 113)-F(1, 10**6) < low < high < F(355, 113), "Machin bound")
    require(2*high + F(2*PHASE_SIZE, 10**6) < 8, "phase cell width")
    require(2*F(9, 16)**2 < 1, "phase amplitude")


def phase_nodes(n):
    require(n in (2, 3), "phase dimension")
    size, scale = PHASE_SIZE, PHASE_SCALE
    require(710*(size-1) < 7*113*size, "phase argument")
    denom = 113*size
    series_tail(1, 29, 7, True)
    series_tail(3, 29, 7, True)
    cosine = series(1, 29, denom)
    sinc = series(3, 29, denom)
    nodes = []
    for j in range(size):
        a = 710*j
        sn = F(a*evaluate(sinc, a), denom*sinc[-1])
        if n == 2:
            cs = F(evaluate(cosine, a), cosine[-1])
            g = F(9, 16)*(sn+cs)
        else:
            g = sn
        nodes.append(scale*(g - F(8, size)) // 1)
    return tuple(nodes)


def phase_bound(nodes, t, cap, target):
    size, scale = PHASE_SIZE, PHASE_SCALE
    require(isinstance(t, F) and all(isinstance(g, int) for g in nodes),
            "exact phase input")
    require(len(nodes) == size and 0 < t < 1, "phase partition")
    lower = [(-scale) // (1-t)]*size
    a, b = t.numerator, t.denominator
    for _ in range(90):
        prev = lower
        lower = [min(0, g + a*min(prev[(2*j) % size], prev[(2*j+1) % size]) // b)
                 for j, g in enumerate(nodes)]
    minimum = min(lower)
    require(minimum == target, f"phase floor: {minimum}")
    require(F(minimum, scale) >= -cap, "phase cap")
    return minimum


def prefix_bounds(n, w, t, length, cap):
    require(n in (2, 3) and all(isinstance(x, F) for x in (w, t, cap)),
            "exact prefix input")
    series_tail(n, 121, 64, True)
    require(32 <= 2**length <= 64, "prefix range")
    size = 256
    coeff = series(n, 121, size)
    tail = cap if n == 3 else cap + F(1, 50)/(1-t)
    error = [sum((4*w)**i for i in range(k)) / (8*n*size**2)
             for k in range(1, length+1)]
    profile = [[] for _ in range(length+1)]
    for j in range(size, 2*size+1):
        y = F(j, size)
        total = 1/(w-1) - y*y/(2*n*(4*w-1))
        for h in range(length):
            total += w**h * F(rounded(coeff, j << h), ROUND)
            profile[h].append(total-error[h])
        profile[-1].append(total-error[-1]-t**length*tail/tau(n, j, size))
    minima = tuple(min(values) for values in profile)
    require(min(minima) > F(1, 25), "doubling interpolation")
    return tuple(100*x // 1 for x in minima)


def doubling(n, spec):
    w, t, length, cap, target, prefixes, last = spec
    require(all(isinstance(x, F) for x in (w, t, cap)), "exact doubling input")
    require(n in (2, 3) and 1 < w and 0 < t < 1, "doubling parameters")
    require(w*w <= (2 if n == 2 else 4)*t*t, "geometric multiplier")
    require(w**(-6)/25 > DELTA, "doubling shift")
    require(w**(8 if n == 2 else 9) > 2**(3 if n == 2 else 7), "Soifer exponent")
    constant = ENERGY if n == 2 else F(1)
    require(constant/((1-t)*tau(n, 128)) < 1/(w-1)-DELTA, "doubling far tail")
    minimum = phase_bound(phase_nodes(n), t, cap, target)
    results = prefix_bounds(n, w, t, length, cap)
    require(results == prefixes+(last,), f"prefix floors n={n}: {results}")
    return minimum, results


# Section 6.2. Work in Z[phi] with pairs (a,b) representing a+b*phi.
def golden_norm2(v):
    return (sum(a*a+b*b for a, b in v), sum(2*a*b+b*b for a, b in v))


def icosahedron():
    points = []
    for s, t in product((-1, 1), repeat=2):
        v = ((0, 0), (s, 0), (0, t))
        points.extend(v[i:]+v[:i] for i in range(3))
    require(len(set(points)) == 12, "icosahedron sites")
    # The denominator squared is 4*phi^2 = 4+4*phi.
    # (2+phi)/(4+4*phi) = (3-phi)/4 = (5-sqrt(5))/8.
    require(all(golden_norm2(v) == (2, 1) for v in points), "icosahedron radius")
    edges = []
    for i, j in combinations(range(12), 2):
        diff = [(a-c, b-d) for (a, b), (c, d) in zip(points[i], points[j])]
        if golden_norm2(diff) == (4, 4):
            edges.append((1 << i) | (1 << j))
    require(len(edges) == 30, "icosahedron chords")
    counts = Counter()
    for mask in range(4096):
        occupied = sum(mask & e == e for e in edges)
        size = bin(mask).count("1")
        require(size <= 3+occupied, "icosahedron edge penalty")
        if occupied == 0:
            counts[size] += 1
    require(counts == {0: 1, 1: 12, 2: 36, 3: 20}, "icosahedron independence")
    return tuple(counts[i] for i in range(4))


LAMBDA = F(618, 100000)
BETA = F(986, 1000)
T = F(999, 1000)
EPS = F(196, 100000)
RHO_LO = F(587785, 10**6)
MIN_PROFILE = F(-195892571896, 10**14)


def spatial_grid(p=RHO_LO):
    # S_63 rounded down for the positive coefficients, S_64 rounded
    # down plus one rounding unit for the negative coefficient.
    size = 512
    require(isinstance(p, F) and 0 < p < 1 and 0 < T < 1, "sinc arguments")
    series_tail(3, 63, 32, True)
    series_tail(3, 64, 32, False)
    x = series(3, 63, size)
    px = series(3, 63, size*p.denominator)
    tx = series(3, 64, size*T.denominator)
    scale = LAMBDA.denominator
    require(scale % BETA.denominator == 0, "profile coefficient scale")
    a, b = LAMBDA.numerator, BETA.numerator*(scale//BETA.denominator)

    def profile(j):
        return (scale*rounded(x, j) + a*rounded(px, p.numerator*j)
                - b*(rounded(tx, T.numerator*j)+1))

    low, index = min((profile(j), j) for j in range(32*size+1))
    return F(low, scale*ROUND), index


def spatial_bounds(value, index, p=RHO_LO):
    require(isinstance(p, F) and isinstance(value, F), "exact spatial input")
    upper = p+F(1, 10**6)
    require(0 < p < upper and 5-8*upper**2 > 0 and
            (5-8*upper**2)**2 < 5 < (5-8*p**2)**2, "icosahedron radius bracket")
    require(0 < BETA < T < 1, "tail cancellation")
    far = (1-BETA/T+LAMBDA/p)/32 + (1-T)*BETA/T
    require(far < F(1723, 10**6) < EPS, "sinc far tail")
    require((value, index) == (MIN_PROFILE, 2381), "sinc minimum")
    error = 32*LAMBDA/10**6 + (1+LAMBDA+BETA)/(24*512**2)
    require(error < F(515, 10**9) and value-error > -EPS, "sinc interpolation")
    ratio = (EPS+LAMBDA/4)/(1+LAMBDA-BETA+EPS)
    cost = (1+5*LAMBDA/2)/(EPS+LAMBDA/4)
    require(ratio == F(701, 4428), "spatial density coefficient")
    require(cost == F(203090, 701) < 290, "spatial defect coefficient")
    return ratio, 290


# Section 6.1 is checked by hn_g29.py. Only its resulting a,C enter here.
PLANAR = (F(1000000018, 4000716307), 77000)
SEPARATIONS = {
    2: (F(40005, 10000), F(400055, 100000), 10**5, F(1, 10**10), 10**26),
    3: (F(631, 100), F(6311, 1000), 10**4, F(1, 10**6), 10**11),
}


def separation(n, constants, parameters):
    a, cost = constants
    w, v, length, xi, ratio = parameters
    require(all(isinstance(x, (int, F)) for x in (a, cost, w, v, xi))
            and isinstance(length, int) and isinstance(ratio, int),
            "exact product input")
    require(0 < a < 1 and cost > 0 and 1 < w < v and length > 0 and xi > 0
            and ratio > 1, "product parameters")
    m = a*(1+F(1, length))**n
    b = 1/(v*m*m)
    if n == 2:
        q_beta, l_beta = isqrt(ratio), 317
        require(q_beta**2 == ratio and length < l_beta**2, "product radicals")
        require(4 < b < F(4001, 1000), "planar B")
        target = F(4, 10**6)
    else:
        require(n == 3 and 6 < b < F(632, 100), "spatial B")
        q_beta, l_beta = ratio, length
        target = F(1, 10000)
    require(1 < b < q_beta, "product denominator")
    z = b*l_beta/(q_beta-b)
    require(b*(z+l_beta)/q_beta == z, "product recurrence")
    slack = 1-v*m-cost*(z+xi)
    require(slack > target, f"product slack n={n}")
    return slack


def main():
    circle()
    print("Circle energy and matching at x=32 verified")
    pieces = strip_sign()
    profiles = strip_profiles()
    floors = check_disk(disk_integrals(profiles))
    print("Strip: radial intervals", pieces, "independent", len(profiles),
          "admissible", sum(item[0] for item in profiles))
    print("Disk: lower floors x 10^6", floors, "sum", sum(floors), "> 10^6/300")
    entries = rates()
    print("Table 1: gaps", len(entries), "minimum floor x 10^7", min(entries))
    machin()
    for n in (2, 3):
        phase, prefixes = doubling(n, DOUBLING[n])
        print("Doubling: n", n, "phase minimum", phase,
              "prefix and tail floors x 100", prefixes)
    counts = icosahedron()
    value, index = spatial_grid()
    spatial = spatial_bounds(value, index)
    print("Icosahedron: independent counts", counts, "sinc minimum", value, "at", index)
    for n, data in ((2, PLANAR), (3, spatial)):
        slack = separation(n, data, SEPARATIONS[n])
        print("Separation: n", n, "q", SEPARATIONS[n][-1], "slack floor x 10^9",
              slack*10**9 // 1)


if __name__ == "__main__":
    main()
