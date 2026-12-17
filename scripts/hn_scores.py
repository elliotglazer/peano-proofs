"""Exact checks for the examples and sparse graphs in Labelled Fourier certificates.

The full signed multiplier inequality is checked in hn_profiles.py.
This script imports its constants and checks the separate applications.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial

from hn_profiles import DISTANCES, WEIGHTS, require

THETA = Q(169, 1250)


def six():
    rows = [
        sum((-Q(5*i, 128)**2)**j / factorial(2*j+1) for j in range(17))
        for i in range(129)
    ]
    require(min(rows) > -Q(2173, 10000), "unit distance multiplier")
    require(Q(5, 128)**2/24 + Q(5**34, factorial(35)) < Q(1, 10000), "error")
    require(Q(87, 400) + Q(4, 5*2048) - Q(1, 4) == -Q(411, 12800) < -Q(5, 156),
            "unit distance gap")
    require(Q(5, 4)/Q(5, 156) == 39, "unit distance charge")
    print("Five labels, nodes and minimum index:", len(rows), rows.index(min(rows)))


def labels():
    require((DISTANCES, WEIGHTS) == ((6, 7, 8), (15, -14, 15)), "signed test")
    pairs = list(combinations(range(16), 2))
    vectors = [[8 * (i in a) - 1 for i in range(16)] for a in pairs]
    disjoint = total = 0
    for a, v in zip(pairs, vectors, strict=True):
        for b, w in zip(pairs, vectors, strict=True):
            z = Q(sum(x * y for x, y in zip(v, w, strict=True)), 112)
            overlap = len(set(a) & set(b))
            require(z == Q(4 * overlap - 1, 7) >= -Q(1, 7), "Gram matrix")
            if not overlap:
                require(z == -Q(1, 7), "disjoint pair")
                disjoint += 1
            require(-14 * z <= Q(14, 7), "unrestricted pair")
            total += 1
    require((len(pairs), total, disjoint) == (120, 14400, 10920), "pair counts")
    upper = THETA + Q(-30 + 14, 16 * 7)
    require(upper == -Q(67, 8750), "labelled gap")
    print("Pairs, disjoint pairs, gap:", total, disjoint, -upper)


def vectors():
    error = Q(26, 5)**34 / factorial(35)
    rows = []
    for x, left in [(Q(129, 200), (-173, -175)), (Q(13, 20), (-177, -170))]:
        row = []
        for d, endpoint in zip((6, 8), left, strict=True):
            z = d * x
            require(0 < z <= Q(26, 5), "series range")
            p = sum((-z*z)**j / factorial(2*j + 1) for j in range(17))
            require(endpoint < 1000 * (p-error) < 1000 * (p+error) < endpoint+1,
                    "sinc enclosure")
            require(-1 < p-error and p+error < -Q(1, 6), "vector threshold")
            row.append(p)
        rows.append(row[0] - row[1])
    require(rows[0] > 2 * error and rows[1] < -2 * error, "opposite sides")
    print("Four strict vector bounds and diagonal intersection verified")


def fixed_cost(copies=24):
    """Control the selection and deletion errors uniformly in w >= 1."""
    def exp_lower(x, n):
        return sum(x**j / factorial(j) for j in range(n+1))

    a = Q(13, 50)
    zeta = Q(1, 65536)
    threshold = Q(768, 1000)
    require(Q(77106, 100000) * exp_lower(a, 6) > 1, "lower tail moment")
    exponent = Q(22894, 100000) * (1 - Q(3, 8192)) - threshold*a
    require(exponent * copies / (1+zeta) > Q(7, 10), "all colourings")
    require(exp_lower(Q(694, 1000), 6) > 2, "logarithm")
    require((Q(7, 10) - Q(694, 1000)) * 2**28 > 2, "union slack")
    x = Q(3, 10)
    require(exp_lower(x, 2) > Q(4, 3), "excess summation")
    require(exp_lower(x, 4) + x**5 / (factorial(5)*(1-x/6)) < Q(27, 20),
            "upper degree moment")
    require(2*Q(7, 20) - x*Q(64, copies) <= -Q(1, 10), "degree cap")
    require(exp_lower(Q(48, 10), 8) > 100, "degree decay")
    loss = Q(1, 2**14) + 3*(1+zeta)/(48*100)
    require(loss < Q(1, 1024) and threshold - Q(1, 512) > Q(49, 64),
            "deletion fraction")
    print("Fixed cost, lower tail exponent at least", exponent * copies / (1+zeta))
    print("Expected deletion coefficient below", loss)


def matching_checks():
    from hn_labelled import degree_passes, matching

    require(sum((Q(3**i, factorial(i)) for i in range(11)), Q()) > 20,
            "matching exponential")
    require(1 - Q(1, 20) - Q(1, 256) - Q(1, 4) > Q(694, 1000)
            and sum((Q(694, 1000)**i/factorial(i) for i in range(6)), Q()) > 2,
            "matching fallback")
    for k, w, expected in [(2, 2, 3), (5, 39, 124), (10, 20, 90), (6, 1123, 4023)]:
        x = 1 - Q(1, w)
        d, a, eps, beta = matching(k, 1-x)
        require(d == expected and degree_passes(k, d, x) and
                not degree_passes(k, d-1, x), "strict degree")
        require(eps == Q(1, 2**a) == beta*2*a and
                degree_passes(k, d, x+3*eps), "strict degree with errors")
    print("Strict degree bounds:", 3, 124, 90, 4023)


def four_vertices(weights, activity, scale=6):
    """Check the uncovered probabilities and tilted partition ratio directly."""
    vertices = range(4)
    edges = list(combinations(vertices, 2))
    require(len(weights) == 6 and all(type(w) is int and 0 <= 3*w <= scale
                                      for w in weights), "edge weights")
    require(type(activity) is int and activity > 0 and scale > 0, "parameters")
    # Sum over the empty matching, the six edges and the three perfect matchings.
    # Clear the denominator scale^2. For the tilt, previously seen edges have
    # cost zero. Charge one on the other two edges of the triangle 0,1,2.
    terms = [()] + [(i,) for i in range(6)] + [(0, 5), (1, 4), (2, 3)]
    edges_charged = {1, 3}
    total = tilted = 0
    singles = [0]*4
    pairs = [0]*6
    for indices in terms:
        value = scale**(2-len(indices))
        covered = set()
        for i in indices:
            covered.update(edges[i])
            value *= activity * weights[i]
        require(len(covered) == 2*len(indices), "matching")
        total += value
        tilted += value * 2**(2-len(edges_charged.intersection(indices)))
        for v in vertices:
            if v not in covered:
                singles[v] += value
        for i, (u, v) in enumerate(edges):
            if u not in covered and v not in covered:
                pairs[i] += value
    w = [activity*x*(1 if i in edges_charged else 2)
         for i, x in enumerate(weights)]
    require(tilted == (2*scale)**2 + 2*scale*sum(w) +
            sum(w[i]*w[5-i] for i in range(3)), "tilted ratio")
    for u in vertices:
        incident = [(i, a+b-u) for i, (a, b) in enumerate(edges) if u in (a, b)]
        joint = sum(weights[i]*pairs[i] for i, v in incident)
        require((total-singles[u])*scale == activity*joint, "edge insertion")
        cov = sum(abs(pairs[i]*total - singles[u]*singles[v]) for i, v in incident)
        require(cov <= singles[u]*(total-singles[u]), "absolute covariance bound")
        error = sum(weights[i]*(pairs[i]*total - singles[u]*singles[v])
                    for i, v in incident)
        require(4*abs(error) <= max(weights)*total**2, "fixed point error")


def matching_laws():
    count = 0
    for weights in product(range(3), repeat=6):
        for activity in (1, 29, 10**6):
            four_vertices(weights, activity)
            count += 1
    require(count == 2187, "matching laws")
    print("Four-vertex matching laws:", count)


def placement(s=448, t=1024):
    u = 1024 * 4 * t**2
    size = 2**22 * 4**3 * t**6
    zeta = Q(1, 256 * t**2)
    d = Q(78, 625)
    x = d - 2*zeta
    require(u == 2**32 and size == 2**88, "finite model parameters")
    require(2*(1+THETA)*x > THETA, "density monotonicity")
    lower = Q(16, 15) * ((1+THETA)*x*x - THETA*x) - Q(1, 2*u)
    require(lower > Q(86, 100000), "mass on a large set")
    require(s/(1+zeta) > 447 and 447 * Q(86, 100000) > Q(48, 125),
            "internal edges")
    require((Q(1, 8) - d)*size >= 1, "rounding")
    require(sum(Q(304, 100)**j / factorial(j) for j in range(11)) > Q(8**8, 7**7),
            "entropy")
    require((Q(48, 125)-Q(38, 100))*size > 2, "union bound")
    # For exp(1/8) the tail starting at degree two has successive ratio <= 1/24.
    require(1+Q(1, 8)+Q(1, 128)*Q(24, 23) < Q(17, 15), "degree moment")
    require(4*s*Q(2, 15) - 256 < -17, "degree exponent")
    require(4*s < 447*size, "two disjoint pairs")
    loss = d + Q(1, 2**15) + Q(4, size)
    require(loss < Q(100, 801), "independent fraction")
    require(1 + 1/THETA == Q(1419, 169), "limiting fractional bound")
    print("Maximum degree 2048, independent fraction strictly below", loss)
    print("Whole-space fractional lower bound:", 1 + 1/THETA)


if __name__ == "__main__":
    six()
    labels()
    vectors()
    fixed_cost()
    placement()
    matching_checks()
    matching_laws()
