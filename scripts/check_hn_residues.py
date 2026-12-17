"""Exact diagnostics for Denominators in local comparisons. Python 3.11+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def check(result, detail):
    if not result:
        raise ValueError(detail)


def clg(x):
    return (x - 1).bit_length()


def parameters(k, d, e, shift=0, defect=F(1, 2)):
    b, m = clg(k), clg(d)
    t = e + m + 6
    r = 2 * (e + 2 * b + m + 16)
    h = r + e + m + 10 + shift
    # Ratios of the analytic costs to 2^(-e), with d^(1/4) <= d.
    boundary = F(2 * d, 1 << (t - e))
    projection = F(512 * d * k * k, 1 << (r // 2 - e))
    pad = F(8 * d, 1 << (h - r - e))
    check(boundary <= F(1, 32), "boundary")
    check(projection <= F(1, 128), "projection")
    check(pad <= F(1, 128), "padding")
    check((1 - defect/k) * (1 - boundary) - (1+defect/k**2)*projection
          - defect*pad >= F(1, 3), "charge")
    check(t + h == 4 * e + 4 * b + 4 * m + 48, "cell count")
    check(h + 3 == 3 * e + 4 * b + 3 * m + 45, "arc count")
    ell = h - m - 8
    check(ell == 3 * e + 4 * b + 2 * m + 34, "packing scale")
    check(ell >= (16 * 96 * (1 + ell) ** 2).bit_length(), "threshold")
    check(F(4 * d, 16 * d * k * k) == F(1, 4 * k * k), "quadrature")
    check(F(8 * d, 32 * d * k * k) == F(1, 4 * k * k), "rational quadrature")
    p = F(1, 4096 * k**4)
    remainder = F(1, 4 * k**2) - F(3, 24 * k**2) - p / (1 - p)
    check(remainder > 0 and remainder**2 > p / (1 - p), "biased chains")
    return 2 * d * (t + h), d * (h + 3), ell


def scalar_tests():
    inputs = list(product((1, 2, 3, 5, 17, 256), (1, 2, 3, 127, 128, 255, 256, 511),
                          (0, 1, 32, 386391)))
    for args in inputs:
        parameters(*args)
    e = 386391
    max_cells = max(parameters(5, d, e)[0] for d in range(1, 257))
    check(max_cells < 2**30 and 14 < e, "tower bound")
    check(2**36 < (24 * 25)**4 < 2**37, "field size")
    print("scalar triples", len(inputs), "max cell-count exponent", max_cells,
          "plane parameters for 128 embeddings", parameters(5, 128, e))


def local_rings():
    pairs = stationary = 0
    for q in (2, 3, 5, 7, 11, 13, 17, 29):
        inv = {x: pow(x, -1, q) for x in range(1, q)}
        sums = Counter(((x + y) % q, (inv[x] + inv[y]) % q) for x in inv for y in inv)
        count = sum(m * m for m in sums.values())
        check(count <= 3 * (q - 1)**2, "fourth moment")
        check(count * q**3 <= 24 * (q - 1)**5, "fourth-moment orbit")
        pairs += (q - 1)**2
        if q > 7:
            continue
        for j in (2, 3):
            n = q**j
            rho = n // q
            for u in range(1, n):
                if u % q == 0:
                    continue
                r = pow(u, -1, n)
                for z in range(q):
                    check((pow(u + rho * z, -1, n) - r + rho * z * r * r) % n == 0,
                          "last-digit expansion")
                    stationary += 1
            for a, b in product(range(q), repeat=2):
                if (a, b) != (0, 0):
                    check(sum((a * u * u - b) % q == 0 for u in inv) <= 2, "root bound")
    print("finite-field pairs", pairs, "lift checks", stationary)


def biased_chain(q, a, reverse=True, fraction=F(0)):
    n, m = q**a, q**(a+1)
    passive = [(q*x, y) for x in range(n) for y in range(n)]
    active = [(x, y) for x in range(m) for y in range(n) if x % q]
    units = [x for x in range(m) if x % q]
    pos = set(active)
    p = F(1, 64)
    gamma = p*fraction
    weights = Counter()
    # An active first coordinate is represented by its numerator modulo q^(a+1).
    for x, y in passive:
        for u in units:
            v = pow(u, -1, m)
            b = ((x + q*u) % m, (y + v) % n)
            c = ((x + u) % m, (y + q*v) % n)
            check(b not in pos and c in pos, "state")
            weights[((x, y), b)] += 1 - 2*p + p*gamma
            weights[((x, y), c)] += p*(1-gamma)
            if reverse:
                weights[(c, (x, y))] += p*(1-gamma)
    if gamma:
        for x, y in active:
            for u in units:
                v = pow(u, -1, m)
                b = ((x + q*u) % m, (y + v) % n)
                check(b in pos, "state")
                weights[((x, y), b)] += p*gamma*F(len(passive), len(active))
    mass = Counter()
    entries = Counter()
    for (s, t), w in weights.items():
        check(weights[(t, s)] == w, "reversibility")
        mass[s] += w / (len(units) * len(passive))
        entries[(s in pos, t in pos)] += w / (len(units) * len(passive))
    check(all(mass[s] == (1-p)/len(passive) for s in passive), "passive marginal")
    check(all(mass[s] == p/len(active) for s in active), "active marginal")
    check(entries[True, True] == p*gamma, "both active")
    check(entries[True, False] == p*(1-gamma), "switches")
    if fraction == 1:
        check(entries[False, False] == (1-p)**2, "independent classes")
    return len(weights)


def valuation_records(a, ap, bound):
    def slot(k, valuation):
        if k > 0 and valuation == -k:
            return range(k+1)
        return (max(k, -valuation),)
    entries = []
    for t in range(-bound, bound+1):
        for b, bp in product(slot(a, t), slot(ap, -t)):
            if not a + ap:
                key = ()
            elif t <= -a:
                key = ("minus", min(a, b))
            elif t >= ap:
                key = ("plus", min(ap, bp))
            else:
                key = ("inside", t)
            entries.append((t, b, bp, key))
    return entries


def packing_test(use_record=True):
    checked = records = 0
    for a, ap in product(range(7), repeat=2):
        data = valuation_records(a, ap, 8)
        costs = {}
        for t, b, bp, key in data:
            c = min(a, b) + min(ap, bp)
            check(costs.setdefault(key, c) == c, "overlap record")
        check(len(costs) == 2 * (a + ap) + 1, "profile count")
        check(all(k <= j+1 for j, k in Counter(costs.values()).items()), "generating bound")
        records += len(costs)
        for (t, b, bp, key), (u, c, cp, key2) in product(data, repeat=2):
            if use_record and key != key2:
                continue
            # The smallest possible valuation of the difference given both
            # triangle inequalities and its reflected valuation v - t - u.
            v = max(-max(b, c), -max(bp, cp) + t + u, min(t, u))
            if t != u:
                check(v == min(t, u), "distinct valuations")
            check(2*v - t - u >= 2*(a+ap) - b - bp - c - cp, "determinant")
            checked += 1
    print("denominator records", records, "ordered local valuation pairs", checked)


def gaussian_test():
    # Exact rational points in Q(i). No floating point geometry is used.
    angles = set()
    for p, q in product(range(-8, 9), repeat=2):
        n = p*p + q*q
        if n:
            angles.add((F(p*p - q*q, n), F(2*p*q, n)))

    def denom(z):
        a, b = z
        v = a.denominator * b.denominator // gcd(a.denominator, b.denominator)
        x, y = int(a*v), int(b*v)
        # Gaussian gcd of (x+iy) and v by Euclidean division.
        s, t = v, 0
        while s or t:
            n = s*s + t*t
            r, h = round(F(x*s+y*t, n)), round(F(y*s-x*t, n))
            x, y, s, t = s, t, x-r*s+h*t, y-r*t-h*s
        return v*v // (x*x + y*y)
    comparisons = earlier = 0
    for p, q, d in product(range(3), range(3), range(1, 13)):
        z = F(p, d), F(q, d)
        h = denom(z)
        seen = []
        for u in sorted(angles):
            y = z[0]+u[0], z[1]+u[1]
            if denom(y) > h:
                continue
            earlier += 1
            # Coprime integer norms suffice for the ideal coprimality test here.
            if gcd(denom(y), h) == 1:
                for v in seen:
                    check((u[0]-v[0])**2+(u[1]-v[1])**2 >= 1, "coprime separation")
                    comparisons += 1
                seen.append(u)
        check(len(seen) <= 6, "coprime neighbours")
    print("Gaussian directions", len(angles), "earlier incidences", earlier,
          "coprime separation checks", comparisons)


def pruning(large_k, charge=F(3, 8)):
    boundary = F(1, 2**19)+F(1, 2**13)
    delta, t, limit, root = ((F(1, 50), F(44, 45), F(1, 256), F(1, 15))
                             if large_k else (F(1, 8), F(6, 7), F(3, 64), F(7, 32)))
    upper = limit+F(1, 2**16)
    check(upper < F(1, 16) and upper < root**2, "first crossing")
    gap = limit-upper**2/2-delta*root-boundary-charge*upper
    check(gap > 0, "pruning loss")
    check(1-delta-boundary-charge*limit >= t, "retained triples")
    check(((1+delta)/t)**2 < 2, "divergence")
    return gap


def powers(shift=0):
    check(64-10-F(3, 2) >= 50, "rare entropy")
    check(F(16, 3)*(F(1, 8)+F(3, 2048)) <= F(7, 10), "valuation probability")
    check(F(7, 3)+1 <= 4 and 2+F(7, 3) <= 5, "valuation tangent")
    check(F(2, 15)/F(6, 7) <= F(1, 5), "information")
    terms = [F((l+1)**5, 2**(l-2)) for l in range(2, 8)]
    check(max(terms) <= 2**(11-shift) and F(9, 8)**5 < 2, "higher powers")
    check(F(4, 3)**5 < 64 and 1+16*2**11 < 2**16, "large residue ratio")
    check(16*3**5*2*F(3, 2) == 11664, "power tail")
    check(63*16+F(11664, 63) <= 2000, "power sum")
    check(2*4*F(3, 2) == 12 and F(3, 2)/96 < 1, "order alone")
    return max(terms)


def thresholds():
    e = 386365+26
    for d in range(1, 257):
        m = (d-1).bit_length()
        h = 3*e+12+3*m+42
        coarse = 2*(m+20)
        check(h >= coarse and h > m+16, "coarsening")
        check(2*d*(coarse+e+m+6) == 2*d*(e+3*m+46), "cell information")
        check(d*(h+3) == d*(3*e+12+3*m+45), "box entropy")
        check(m+16+6 == m+22, "angle budget")
    floors = tuple(int(alpha*e-6*8-30000) for alpha in [F(1, 2), F(6, 5), F(2)])
    check(min(floors) > 65536 and floors[1] == 433621, "observed scale")
    return floors


def entropy_parameters(large_k, adjustment=0):
    delta, t = (F(1, 50), F(44, 45)) if large_k else (F(1, 8), F(6, 7))
    boundary = F(1, 2**19)+F(1, 2**13)
    check(1-boundary-delta >= t and ((1+delta)/t)**2 < 2, "retention")
    check(2*101**2*F(7, 10) < 15000, "binary divergence")
    check(F(10, 9)**5 < 2 and F(8, 7)**4 < 2, "entropy logs")
    check(16-10-F(3, 2) > F(63, 4*1024), "rare small")
    check(16-F(1, 5)-F(3, 2) > F(63, 4)*F(9, 10), "rare middle")
    check(3 <= F(63, 4)*F(9, 10) and F(63, 4)+F(1, 4) == 16, "rare large")
    check(1-F(1, 10)-3*delta >= F(1, 2)-delta, "concave endpoints")
    check(F(1, 2048)+10*boundary < F(1, 512), "lower projection")
    rare, common = (
        ((F(23, 1000), F(1, 15), 350), (F(6, 5), F(74, 100), 15000))
        if large_k else
        ((F(22, 125), F(9, 100), 2700), (F(11, 5), F(197, 200), 15000))
    )
    ratio = F(101, 100)
    for prior, entropy, cap in [(F(1, 1024), F(4, 63), rare), (F(1, 10), F(347, 1000), common)]:
        b = prior+delta+F(1, 2048)
        denom = t-ratio*b
        check(denom > 0, "sharing denominator")
        exact = (ratio*b/denom, entropy/denom, 15000*b/denom)
        check(all(x <= y for x, y in zip(exact, cap)), "upper sharing")
    limit = F(1, 256) if large_k else F(3, 64)
    reverse = F(477, 1000) if large_k else F(89, 250)
    for p, root in [(F(1, 10), 3), (F(1, 2), 1)]:
        b = 1-p-delta*root-F(1, 2048)-(boundary+3*limit/16)/p
        check(b >= reverse, "lost pole endpoint")
    check(ratio*(1+delta)/reverse-1 <= common[0], "lower sharing count")
    check(ratio*F(347, 1000)/reverse <= common[1]-adjustment, "lower sharing entropy")
    coeff = F(49, 40) if large_k else F(15, 8)
    tilt = 4*rare[0]
    check((coeff*F(7, 8))**tilt.denominator > 2**tilt.numerator, "rare tangent")
    check(F(128, 127)**80 < 2 and 4*rare[2] <= 10800, "split tangent")
    c_rare, c_broad = (F(4, 15), F(3, 4)) if large_k else (F(9, 25), F(1))
    check(4*rare[1] <= c_rare <= c_broad, "rare information")
    check(F(1024*3, 2*2**42) <= F(1, 2**28) <= F(1, 4096*2**16), "large prime")
    multiplier = F(81, 80)+ratio/4096
    check(multiplier*common[0]+ratio/4096 <= 3, "common count")
    check(multiplier*common[1] <= c_broad, "common information")
    check(multiplier*15000+F(15000, 4096) <= 15200, "common divergence")
    for c, alpha in [
        (c_rare, F(2) if large_k else F(6, 5)),
        (c_broad, F(6, 5) if large_k else F(1, 2)),
    ]:
        check((3-2*c)/coeff >= alpha and (6*c-2)/coeff <= 6, "order slope")
        check((15203+25+92*c+13*coeff+14288)/coeff < 30000, "order constant")
        check(1+(1+15200+c)/coeff < 16000, "dependent law")
    return coeff, c_rare, c_broad

def euler_checks():
    # For L>=4, r=log_2 L>=2, ceil r <= 1.5 r, ln 2 > 2/3.
    check(1+2*F(3, 2)/F(2, 3) <= 6, "dyadic Euler loss")
    check(F(1, 2)+F(7, 10) < 2 and 42 <= 2**6, "Euler comparison")
    check(2/F(2, 3) == 3, "prime tail")
    # Elementary rational upper bound for ln 2, positivity of exp terms.
    t = F(347, 500)
    check(1+t+t**2/2+t**3/6+t**4/24+t**5/120+t**6/720 > 2, "exp bound")


def controls():
    tests = [(lambda: parameters(5, 128, 1, shift=-1), "padding"),
             (lambda: parameters(5, 128, 1, defect=5), "charge"),
             (lambda: biased_chain(3, 1, reverse=False), "reversibility"),
             (lambda: packing_test(False), "determinant"),
             (lambda: entropy_parameters(False, F(1, 100)), "lower sharing entropy"),
             (lambda: entropy_parameters(True, F(1, 100)), "lower sharing entropy"),
             (lambda: pruning(False, F(1, 2)), "pruning loss"),
             (lambda: powers(1), "higher powers")]
    for fn, expected in tests:
        try:
            fn()
        except ValueError as exc:
            check(str(exc) == expected, "unexpected negative control")
        else:
            raise ValueError("negative control accepted")
    print("negative controls", len(tests), "rejected")


if __name__ == "__main__":
    scalar_tests()
    local_rings()
    sizes = [biased_chain(q, a, fraction=f)
             for q, a in ((2, 1), (2, 2), (3, 1), (3, 2), (5, 1))
             for f in (0, F(1, 2), 1)]
    print("reversible chains", len(sizes), "positive ordered transitions", sum(sizes))
    packing_test()
    gaussian_test()
    euler_checks()
    for k in (2, 5):
        print("pruning margin", pruning(k == 5), "multipliers for k >=", k,
              *map(str, entropy_parameters(k == 5)))
    print("power maximum", powers(), "order floors", thresholds())
    controls()
