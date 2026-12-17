"""Exact supplementary checks for Finite Fourier tests for unit-distance graphs.

The three input files use a small, deliberately strict subset of the labelled
certificate format. All calculations use integers and rational numbers.
"""

import argparse
import json
import re
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, isqrt, lcm
from pathlib import Path


INPUT_DIR = Path(__file__).resolve().parents[1] / "research" / "hn-radial"
SIGNS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


class VerificationError(ValueError):
    """An exact comparison or an input constraint failed."""


def require(condition, message):
    if not condition:
        raise VerificationError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate key " + key)
        result[key] = value
    return result


def reject_number(literal):
    raise VerificationError("expected integer or rational string, got " + literal)


def parse_input(text):
    return json.loads(text, object_pairs_hook=unique_object,
                      parse_float=reject_number, parse_constant=reject_number)


def rat(x):
    if type(x) is int:
        return F(x)
    require(type(x) is str and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", x),
            "invalid rational entry")
    return F(x)


def fields(obj, *keys):
    require(type(obj) is dict and set(obj) == set(keys), "wrong object fields")


def array(obj, length):
    require(type(obj) is list and len(obj) == length, "wrong list size or type")
    return obj


def integers(obj, values):
    xs = array(obj, len(values))
    require(all(type(x) is int for x in xs) and tuple(xs) == values,
            "unexpected integer tuple")


@dataclass(frozen=True)
class Case:
    name: str
    k: int
    raw_weights: tuple
    gap: F
    u: int
    radius: int
    m: int
    order: int
    shift: F
    minimum: int
    floor: int
    compact_floor: int
    degree: int


CASES = (
    Case("spatial4-u13.json", 4, (F(4, 25),), F(31, 300), 13, 6, 16, 20,
         F(4, 75), 74, 562790473, 6138259, 624),
    Case("spatial4-u12.json", 4, (F(4, 75),), F(1, 9), 12, 6, 16, 20,
         F(0), 73, 1144934269, 3226879, 576),
    Case("sphere3-u1123.json", 6,
         (F(6, 5) * F(3702473, 10**8), F(6, 5) * F(6645006, 10**8)),
         F(6, 5615), 1123, 32, 512, 80, F(0), 5632, 10690324, 332, 69672),
)


def labelled_score(test, k, raw_weight):
    """Check the original five-site score before averaging its labels."""
    constant = rat(test["constant"])
    terms = []
    for row in array(test["label_pairs"], 11 if k == 4 else 60):
        i, a, j, b, w = array(row, 5)
        require(all(type(t) is int for t in (i, a, j, b)),
                "noninteger site or label")
        require(0 <= i < 5 and 0 <= j < 5 and 0 <= a < k and 0 <= b < k,
                "site or label out of range")
        terms.append((i, a, j, b, rat(w)))
    denominator = lcm(constant.denominator, *(w.denominator for *_, w in terms))
    initial = int(denominator * constant)
    increments = [(i, a, j, b, int(denominator * w)) for i, a, j, b, w in terms]
    for colours in product(range(k), repeat=5):
        score = initial + sum(w for i, a, j, b, w in increments
                              if colours[i] == a and colours[j] == b)
        require(score >= 0, "negative local score")

    # These checks identify the example, including the singled-out label.
    expected = [(i, a, j, a, -raw_weight if i == 0 else raw_weight)
                for i, j in combinations(range(5), 2)
                for a in range(1 if k == 4 else k)]
    if k == 4:
        expected.append((0, 0, 0, 0, raw_weight))
    require(Counter(terms) == Counter(expected), "changed labelled terms")
    require(constant == (0 if k == 4 else raw_weight), "changed local constant")

    pairs = Counter()
    for i, a, j, b, w in terms:
        constant += w / (k*k)
        pairs[i, j] += w * (k * (a == b) - 1) / (k*k)
    return constant, pairs


def geometry(test, index):
    """Coordinates are rational multiples of the positive square root of 2."""
    points = []
    for row in array(test["points"], 5):
        coeff = []
        for entry in array(row, 3):
            a, b = array(entry, 2)
            require(rat(a) == 0, "nonzero rational coordinate component")
            coeff.append(rat(b))
        points.append(tuple(coeff))
    expected = [(F(7*index, 16),)*3] + [tuple(F(x, 4) for x in v) for v in SIGNS]
    require(points == expected, "wrong mark or tetrahedron")
    return points


def extract(case, data):
    fields(data, "dimension", "colors", "unit", "field", "constant", "tests", "radial")
    integers([data["dimension"], data["colors"]], (3, case.k))
    require(rat(data["unit"]) == 1, "unit coefficient must be one")
    field = data["field"]
    fields(field, "polynomial", "interval")
    integers(field["polynomial"], (-2, 0, 1))
    integers(field["interval"], (1, 2))
    mesh = data["radial"]
    fields(mesh, "radius", "subdivisions", "terms")
    integers([mesh["radius"], mesh["subdivisions"], mesh["terms"]],
             (case.radius, case.m * case.radius, case.order))

    tests = array(data["tests"], len(case.raw_weights))
    U = F(1, case.k-1)
    coeff = Counter({128: F(1)})
    for index, (test, weight) in enumerate(zip(tests, case.raw_weights)):
        fields(test, "constant", "points", "label_pairs")
        points = geometry(test, index)
        A, pairs = labelled_score(test, case.k, weight)
        U -= A
        for (i, j), s in pairs.items():
            # Squared distance in units 1/128, including any diagonal.
            q = 256 * sum((x-y)**2 for x, y in zip(points[i], points[j]))
            require(q.denominator == 1, "nonintegral radial code")
            coeff[int(q)] -= s
    require(U - rat(data["constant"]) == case.gap, "wrong objective gap")
    base = U + coeff.pop(0, F(0)) - case.shift
    if case.k == 4:
        s = case.raw_weights[0] * F(3, 16)
        expected = {128: 1-6*s, 48: 4*s}
        expected_base = F(1, 3) - 2*s - case.shift
    else:
        b, c = (w*F(5, 6) for w in case.raw_weights)
        expected = {128: 1-6*(b+c), 48: 4*b, 27: c, 251: 3*c}
        expected_base = F(1, 5) - F(8, 5)*(b+c)
    require(base == expected_base and dict(coeff) == expected, "wrong radial data")
    return base, tuple(sorted(coeff.items()))


def mesh_bounds(m, N, L, base, terms):
    """Sinc series on j/m. Return the minimum lower node and both bounds there."""
    require(m > 0 and N > 0 and L >= 2 and L % 2 == 0, "invalid mesh or order")
    require(terms and all(q > 0 and v > 0 for q, v in terms),
            "the examples require positive sinc coefficients")
    scale = 128*m*m
    require(max(q for q, v in terms)*N*N <= scale*2*(L+1)*(3+2*L),
            "Taylor order too small")
    d = lcm(base.denominator, *(w.denominator for q, w in terms))
    top = factorial(2*L+1)
    V = d*top*scale**L
    # Multiply by V before using Horner's rule. The final degree-L term
    # is positive. Deleting just that term gives the lower polynomial.
    coeff = []
    for h in range(L+1):
        z = sum(int(d*w)*(-q)**h for q, w in terms)
        coeff.append(z*(top//factorial(2*h+1))*scale**(L-h))
    coeff[0] += int(base*V)
    descending = coeff[-2::-1]

    def lower(j):
        y = 0
        square = j*j
        for a in descending:
            y = y*square + a
        return y

    y, j = min((lower(j), j) for j in range(N+1))
    return j, F(y, V), F(y+coeff[-1]*j**(2*L), V)


def verify_case(case, data):
    base, terms = extract(case, data)
    m, N, L = case.m, case.m*case.radius, case.order
    j, low, high = mesh_bounds(m, N, L, base, terms)
    require(j == case.minimum and low*10**10//1 == high*10**10//1 == case.floor,
            "mesh minimum or Taylor floor mismatch")
    radii = {128: F(1), 48: F(3, 5), 27: F(9, 20), 251: F(7, 5)}
    require(all(128*radii[q]**2 <= q for q, v in terms), "invalid lower radius")
    A = sum(v/radii[q] for q, v in terms)
    D = sum(q*v for q, v in terms) / (128*3)
    if case.k == 4:
        s = case.raw_weights[0] * F(3, 16)
        target = ((F(51, 50), F(173, 600)) if s == F(3, 100)
                  else (F(151, 150), F(191, 600)))
    else:
        target = (F(240461177, 262500000), F(1343389453, 4800000000))
    require((A, D) == target, "tail or derivative constant mismatch")
    gap_here = case.gap-case.shift
    require(A/case.radius <= base-gap_here, "tail not certified")
    require(low-D/(8*m*m) > gap_here, "chord error exhausts gap")
    if case.u == 13:
        require(low > F(9, 160) and high < F(57, 1000)
                and high+case.shift < F(1, 9), "fixed multiplier bound failed")

    # Reproduce the one-sided checker's more conservative dyadic bound too.
    den = 2**32
    dyadic_D = sum(v*F(isqrt(q*den**2//128)+1, den)**2 for q, v in terms)/3
    margin = low - gap_here - dyadic_D/(8*m*m)
    require(dyadic_D >= D and margin*10**9//1 == case.compact_floor,
            "compact interval margin mismatch")
    rho = case.gap*F(case.k-1, case.k)
    u = (rho.denominator+rho.numerator-1)//rho.numerator
    degree = 24*(case.k**u-1).bit_length()
    require((u, degree) == (case.u, case.degree), "graph parameter mismatch")
    return (f"{case.name}  {len(case.raw_weights)*case.k**5} assignments, "
            f"{N+1} nodes, minimum at {j}, rho={rho}, u={u}, degree<={degree}")


def sinc_bounds(q, x, order):
    """Direct rational sums for J_3(x sqrt(q/128)) at one frequency."""
    require(order % 2 == 0 and order >= 2 and q >= 0 and isinstance(x, F),
            "bad sinc input")
    y = x*x*q/128
    require(y <= 2*(order+1)*(3+2*order), "sinc tail is not decreasing")
    lower = sum((-y)**i/factorial(2*i+1) for i in range(order))
    return lower, lower + y**order/factorial(2*order+1)


# The centre is in position 4. The last four positions, if present, are
# the 7/4 dilates in the order of the first four positions.
FOUR_ROWS = ("12341", "11341", "11342")
SIX_ROWS = ("113411111", "123451234", "123415555", "123412234",
            "123412243", "123412224", "123411234")
Q_TYPES = (128, 48, 27, 251, 147, 392)
PAIR_FLOORS = (890974, 251336193, 482070628, 174424691, 14971459, 255927597)
FREQUENCIES = ((45540, 885245), (109994, 10276), (171494, 104479))


def agreement_masks(rows, k):
    """For each edge and each row count agreements over all common permutations."""
    require(k in (4, 6), "unexpected palette")
    sites = [tuple(4*t for t in v) for v in SIGNS] + [(0, 0, 0)]
    if k == 6:
        sites += [tuple(7*t for t in v) for v in SIGNS]
    require(len(rows) == (3 if k == 4 else 7), "wrong number of assignment rows")
    palette = set(str(i) for i in range(1, k+1))
    require(all(type(row) is str and len(row) == len(sites)
                and set(row) <= palette for row in rows), "invalid label row")
    orders = [p+(4,)+tuple(5+i for i in p) for p in permutations(range(4))]
    masks = []
    for i, j in combinations(range(len(sites)), 2):
        q = sum((x-y)**2 for x, y in zip(sites[i], sites[j]))
        counts = tuple(sum(row[p[i]] == row[p[j]] for p in orders) for row in rows)
        masks.append((q, counts))
    return masks


def verify_masks(masks, weights, probabilities):
    require(min(weights) >= 0 and sum(weights) == 1,
            "signed or unnormalized assignment masses")
    require(len(masks) == (10 if len(probabilities) == 2 else 36),
            "missing pair comparisons")
    for q, counts in masks:
        require(len(counts) == len(weights) and q in probabilities,
                "malformed pair comparison")
        observed = sum(w*n for w, n in zip(weights, counts))/24
        require(observed == probabilities[q], "agreement law mismatch")


def verify_four():
    # Signed series for x cos(x)-sin(x) at the two ends of the root bracket.
    for x, target in ((F(449, 100), -14943), (F(9, 2), 28949)):
        for L in (19, 20):
            value = sum((-1)**i*2*i*x**(2*i+1)/factorial(2*i+1)
                        for i in range(1, L+1))
            require(value*10**6//1 == target, "sinc derivative sign mismatch")
    intervals = []
    for q, target in ((128, 8707831), (48, 35244543)):
        bounds = tuple((1+3*x)/4 for x in sinc_bounds(q, F(9, 2), 20))
        require(all(x*10**8//1 == target for x in bounds),
                "four-colour transform mismatch")
        intervals.append(bounds)

    # Minimality decreases the upper bound at the unit radius. A Lipschitz
    # loss suffices at both ends of the other radius and for the unit lower bound.
    (p0, p1), (q0, q1) = intervals
    loss = F(3, 400)
    require(p0-loss > F(79, 1000) and p1 < F(88, 1000) < F(1, 11)
            and (4*p1-1)/3 < -F(1, 5), "unit probability bound failed")
    require(q0-loss > F(344, 1000) and q1+loss < F(360, 1000),
            "centre probability bound failed")
    masks = agreement_masks(FOUR_ROWS, 4)
    for i, j in product((79, 88), (344, 360)):
        p, q = F(i, 1000), F(j, 1000)
        r = 6*p
        z = (4*q-1+r)/2
        require(0 < z < r < 1, "invalid four-label vertex masses")
        verify_masks(masks, (1-r, z, r-z), {128: p, 48: q})


def dual_bounds(frequencies):
    require(len(frequencies) == 3 and all(type(t) is int and t >= 0
            and type(w) is int and w > 0 for t, w in frequencies),
            "invalid frequency data")
    require(sum(w for t, w in frequencies) == 10**6, "dual mass is not one")
    lower, upper = {}, {}
    for q in Q_TYPES:
        values = [(F(w, 10**6), sinc_bounds(q, F(t, 10**4), 80))
                  for t, w in frequencies]
        lower[q] = sum(w*b[0] for w, b in values)
        upper[q] = sum(w*b[1] for w, b in values)
    B = (F(1, 5)+upper[128],
         4*upper[48]-6*lower[128]-F(8, 5),
         upper[27]+3*upper[251]-6*lower[128]-F(8, 5))
    require(tuple(x*10**10//1 for x in B) == (10691690, -12869, -13716),
            "dual floor mismatch")
    require(B[0] < F(10692, 10**7) < F(6, 5*1122) and max(B[1:]) < 0,
            "dual bound insufficient")
    return tuple(tuple((1+5*side[q])/6 for q in Q_TYPES)
                 for side in (lower, upper))


def six_masses(row):
    p, a, d, e, c, f = row
    r = 6*p
    alpha = 1+r-4*a
    beta = 1+r-d-3*e
    z4 = 4*(c-r)
    S = 1-r-alpha-beta-z4
    z3 = (6*(f-r-beta)-S)/2
    T = S-z3
    z1 = (4*(d-r/2-alpha)-4*z4-2*z3-T)/2
    return r, alpha, beta, z1, T-z1, z3, z4


def verify_six(rows=SIX_ROWS, frequencies=FREQUENCIES):
    endpoints = dual_bounds(frequencies)
    for row in endpoints:
        require(tuple(v*10**9//1 for v in row) == PAIR_FLOORS,
                "six-label agreement floors differ")
    masks = agreement_masks(rows, 6)
    lo = tuple(map(F, ("0.005", "0", "0", "0.25", "0.4", "0.27", "0.038")))
    hi = tuple(map(F, ("0.006", "0.000002", "0.000002", "0.28", "0.43", "0.28", "0.039")))
    corners = [tuple(F(v+bit, 10**9) for v, bit in zip(PAIR_FLOORS, bits))
               for bits in product((0, 1), repeat=6)]
    for row in list(endpoints)+corners:
        weights = six_masses(row)
        require(all(a < x < b for a, x, b in zip(lo, weights, hi)),
                "nine-site assignment mass outside its enclosure")
        verify_masks(masks, weights, dict(zip(Q_TYPES, row)))
    require(2**2902 < 6**1123 < 2**2903 and 2**4063 < 6**1572 < 2**4064,
            "degree comparisons failed")


def check_windows():
    for b in range(1, 101):
        def h(i):
            return (i+1)*(b-i) if 0 <= i < b else 0

        M = b+1
        norm = sum(h(i)**2 for i in range(b))
        D = F(5, M*M+1)
        require(6*sum(h(i) for i in range(b)) == M*(M**2-1)
                and 30*norm == M*(M**4-1), "taper moment mismatch")
        for d in range(b+3):
            loss = 1-F(sum(h(i)*h(i+d) for i in range(b)), norm)
            require(0 <= loss <= D*d*d and (d != 1 or loss == D),
                    "taper overlap bound failed")
        first = sum(abs(h(i+1)**2-h(i)**2) for i in range(-1, b))
        second = sum(abs(h(i+1)**2+h(i-1)**2-2*h(i)**2)
                     for i in range(-1, b+1))
        require(first**2 <= 8*D*norm**2 and second <= 8*D*norm,
                "taper difference bound failed")
        if b <= 12:
            for u, v in product(range(-4, 5), repeat=2):
                changes = [h(y-u)**2+h(y+v)**2-2*h(y)*h(y+v-u)
                           for y in range(-9, b+9)]
                if u == v:
                    require(sum(changes) == 0, "signed diagonal error")
                else:
                    bound = 2*norm*D*((u-v)**2+4*abs(u*v))
                    require(sum(map(abs, changes)) <= bound, "pair error too large")


def check_circle():
    for h in (13, 14):
        terms = [F((-9)**j, factorial(j)**2) for j in range(h+1)]
        require(abs(sum(terms)) < F(150646, 10**6)
                and abs(sum(w*j/3 for j, w in enumerate(terms))) < F(276684, 10**6),
                "circle partial sums failed")
    energy = 6*((F(276684)+F(150646, 12))**2 + F(145, 144)*150646**2)
    require(energy < F(16, 25)*10**12, "circle energy bound failed")


def is_psd(matrix, strict=False):
    """Symmetric rational elimination. A zero pivot needs a zero active row."""
    n = len(matrix)
    require(all(len(row) == n for row in matrix), "nonsquare matrix")
    a = [[F(v) for v in row] for row in matrix]
    require(all(a[i][j] == a[j][i] for i, j in combinations(range(n), 2)),
            "nonsymmetric matrix")
    for i, row in enumerate(a):
        pivot = row[i]
        if pivot < 0 or (pivot == 0 and (strict or any(row[i:]))):
            return False
        if pivot:
            for j in range(i+1, n):
                if a[j][i]:
                    factor = a[j][i]/pivot
                    for k in range(i+1, n):
                        a[j][k] -= factor*row[k]
    return True


def triangle_matrix(b, gap):
    """N_0 M in the article, with the parabolic product window."""
    require(b >= 2, "box misses triangle steps")
    sites = list(product(range(b), repeat=2))
    h = [(i+1)*(b-i) for i in range(b)]
    rho = F(sum(x*y for x, y in zip(h, h[1:])), sum(x*x for x in h))
    entries = {(0, 0): 1-gap}
    for x, y in ((1, 0), (0, 1), (1, -1)):
        entries[x, y] = entries[-x, -y] = F(1, 6)/rho**(abs(x)+abs(y))
    return [[entries.get((a-x, b0-y), 0) for x, y in sites] for a, b0 in sites]


def check_triangle():
    require(is_psd(triangle_matrix(2, F(1, 4))), "quarter-gap Gram failed")
    for b in range(2, 7):
        require(not is_psd(triangle_matrix(b, F(1, 2))),
                "spurious extremal Gram certificate")
    edges = list(combinations(range(4), 2))
    edges.remove((0, 3))
    shifted = [[F(4, 15) if i == j else
                F(1, 6) if tuple(sorted((i, j))) in edges else 0
                for i in range(4)] for j in range(4)]
    require(is_psd(shifted, strict=True), "triangle finite section failed")
    W = (F(1, 2)+F(1, 2)+F(1, 4))/3
    require((F(11, 15)-(1-W))/(2*W) == F(9, 50), "box fraction mismatch")
    require(min(sum(c[i] == c[j] for i, j in edges)
                for c in product(range(2), repeat=4)) == 1, "triangle cost mismatch")


def check_spindle():
    coeffs = [(1, 0, -1, 0), (1, -1, 0, 0), (1, -1, 0, 0), (0, -1, 0, 0),
              (0, 0, -1, 1), (0, 0, -1, 1), (0, 0, 0, 1)]

    def entry(i, j):
        x, y = coeffs[i], coeffs[j]
        return 4*sum(a*b for a, b in zip(x, y))-sum(x)*sum(y)

    edges = [(i, j, entry(i, j)) for i, j in combinations(range(7), 2) if entry(i, j)]
    require(Counter(w for i, j, w in edges) == Counter({4: 8, 8: 2, 1: 1})
            and sum(entry(i, i) for i in range(7)) == 46, "spindle Gram weights")
    # In order 0,u,v,u+v,u',v',u'+v'. The rational and sqrt(33)
    # parts of 12 times the squared length follow from the rotation.
    sites = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0),
             (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, 1)]
    symbol = Counter()
    for i, j in combinations(range(7), 2):
        d = tuple(x-y for x, y in zip(sites[i], sites[j]))
        a, b, c, t = d
        rational = (12*sum(x*x for x in d) + 12*(a*b+c*t)
                    + 20*(a*c+b*t) + 10*(a*t+b*c))
        radical = 2*(a*t-b*c)
        require((rational, radical) != (0, 0), "coincident spindle sites")
        require(((rational, radical) == (12, 0)) == (entry(i, j) != 0),
                "spindle unit pair mismatch")
        if entry(i, j):
            symbol[max(d, tuple(-x for x in d))] += entry(i, j)
    steps = [(1, 0, 0, 0), (0, 1, 0, 0), (1, -1, 0, 0),
             (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, -1)]
    target = dict.fromkeys(steps, 8)
    target[(1, 1, -1, -1)] = 1
    require(dict(symbol) == target, "spindle Laurent identity")
    require(min(sum(w for i, j, w in edges if c[i] == c[j])
                for c in product(range(3), repeat=7)) == 1, "spindle minimum")


def no_cheaper_colouring(n, edges, k, upper):
    """Search for a strict improvement, identifying unused label permutations."""
    earlier = [[] for _ in range(n)]
    for i, j in edges:
        earlier[max(i, j)].append(min(i, j))
    colours = []

    def search(used, cost):
        if len(colours) == n:
            return False
        neighbours = earlier[len(colours)]
        for c in range(min(k, used+1)):
            new = cost + sum(colours[i] == c for i in neighbours)
            if new < upper:
                colours.append(c)
                if not search(max(used, c+1), new):
                    return False
                colours.pop()
        return True

    return search(0, 0)


def check_kneser():
    five = list(combinations(range(5), 2))
    terms = [(i, j, -1 if set(x) & set(y) else 2)
             for i, x in enumerate(five) for j, y in enumerate(five[:i])]
    least = min(12+sum(w for i, j, w in terms if c[i] == c[j])
                for c in product(range(3), repeat=10))
    require(least == 0, "ten-site inequality failed")
    six = list(combinations(range(6), 2))
    pairs = list(combinations(range(15), 2))
    disjoint = [(i, j) for i, j in pairs if not set(six[i]) & set(six[j])]
    require(len(disjoint) == 45, "wrong disjointness graph")
    totals = Counter()
    atoms = 0
    for i, j in disjoint:
        four = set(six[i]) | set(six[j])
        for v in set(range(6))-four:
            atoms += 1
            support = [l for l, x in enumerate(six) if set(x) <= four | {v}]
            for l, t in combinations(support, 2):
                totals[l, t] += F(4 if (l, t) in disjoint else -2, 3*90)
    require(atoms == 90 and all(totals[e]+F(1, 3) ==
            (F(7, 9) if e in disjoint else 0) for e in pairs), "endpoint cancellation")
    colours = [min(i, 2) for i, j in six]
    require(sum(colours[i] == colours[j] for i, j in disjoint) == 3
            and no_cheaper_colouring(15, disjoint, 3, 3), "wrong three-label minimum")
    require(all(min(six[i][0], 3) != min(six[j][0], 3)
                for i, j in disjoint), "four-label assignment failed")


def check_bipyramid():
    # Code (x,a,y,h,b) represents (x+a*sqrt(29/128), y/sqrt(12),
    # h*sqrt(29/48)+b*sqrt(3/128)). Squared distances are in Q(sqrt(29/128)).
    points = [(0, 0, 0, -1, 0), (F(1, 2), 0, 0, 1, 0), (-F(1, 2), 0, 0, 1, 0)]
    expected = {(1, 2)}
    for s, tip in ((1, 1), (-1, 2)):
        base = list(range(len(points), len(points)+3))
        points.append((F(s, 4), 0, 2, 0, 0))
        points.extend((F(s, 4), t, -1, 0, -s*t) for t in (1, -1))
        expected.update(combinations(base, 2))
        expected.update(product((0, tip), base))
    edges = set()
    for i, j in combinations(range(9), 2):
        x, a, y, h, b = (u-v for u, v in zip(points[i], points[j]))
        rational = x*x + F(29*a*a+3*b*b, 128) + F(y*y, 12) + F(29*h*h, 48)
        radical = 2*x*a + F(h*b, 2)
        require((rational, radical) != (0, 0), "coincident bipyramid points")
        if (rational, radical) == (1, 0):
            edges.add((i, j))
    require(edges == expected and len(edges) == 19, "incorrect induced bipyramid")
    four = (4, 4, 4, 1, 2, 3, 1, 2, 3)
    five = (4, 4, 5) + four[3:]
    require(sum(four[i] == four[j] for i, j in edges) == 1
            and no_cheaper_colouring(9, edges, 4, 1)
            and all(five[i] != five[j] for i, j in edges), "bipyramid colouring")


def verify_all(input_dir):
    messages = []
    for case in CASES:
        data = parse_input((input_dir / case.name).read_text(encoding="utf-8"))
        messages.append(verify_case(case, data))
    verify_four()
    verify_six()
    messages.append("Dual bounds passed for 4 and 6 colours. "
                    "All 36 pairs passed at 64 corners and both Taylor endpoints.")
    check_windows()
    check_circle()
    check_triangle()
    check_spindle()
    check_kneser()
    check_bipyramid()
    messages.append("Window, circle, triangle, spindle, ten-site and bipyramid checks passed.")
    return messages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=INPUT_DIR,
                        help="directory containing the three labelled JSON certificates")
    options = parser.parse_args()
    try:
        messages = verify_all(options.input_dir)
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    print("\n".join(messages))


if __name__ == "__main__":
    main()
