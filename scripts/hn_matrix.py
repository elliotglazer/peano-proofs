"""Verify a labelled Fourier inequality with general rational matrices.

Sites may be polynomials over the rationals in an isolated real algebraic
number. The sign convention is that of (25)-(27) in the quaternion paper.
The tests are sufficient. A rejection may mean only that a grid is too coarse.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, isqrt

from hn_labelled import (axpy, copy_matrix, matrix, multiplier, natural,
                         norm_bound, positive_on_E, sequence, sym)
from hn_programs import array, fields, rat, require
from hn_transfer import distance_data
from hn_witness import Root, add, mul, rem, scale


def square_matrix(n, a=Q(0)):
    return [[a if i == j else Q(0) for j in range(n)] for i in range(n)]


def linear(rows):
    """Solve a square system with augmented last column, or report singularity."""
    n = len(rows)
    for j in range(n):
        i = next((i for i in range(j, n) if rows[i][j]), None)
        if i is None:
            return None
        rows[i], rows[j] = rows[j], rows[i]
        pivot = rows[j][j]
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j], strict=True)]
    return [row[-1] for row in rows]


def minimum(m, d):
    """Minimize x'Mx - diag(D)'x on the simplex. Singular faces can be skipped."""
    k = len(m)
    if (m[0][0] >= 0 and all(d[i][i] == d[0][0] for i in range(k)) and
            all(m[i][j] == (m[0][0] if i == j else 0)
                for i in range(k) for j in range(k))):
        return m[0][0]/k-d[0][0], [Q(1, k)]*k
    best = None
    for r in range(1, k+1):
        for s in combinations(range(k), r):
            a = [[2*m[i][j] for j in s]+[Q(-1), d[i][i]] for i in s]
            solution = linear(a + [[Q(1)]*r + [Q(0), Q(1)]])
            if solution is None or min(solution[:-1]) < 0:
                continue
            x = [Q(0)]*k
            for i, v in zip(s, solution[:-1], strict=True):
                x[i] = v
            value = sum(x[i]*(sum(m[i][j]*x[j] for j in s)-d[i][i]) for i in s)
            if best is None or value < best[0]:
                best = (value, x)
    require(best is not None, "missing simplex vertex")
    return best


def coordinate(root, value):
    entries = value if type(value) is list else [value]
    return root.element([str(rat(x)) for x in entries])


def squared(root, p, q):
    poly = ()
    for a, b in zip(p, q, strict=True):
        delta = add(a, scale(-1, b))
        poly = add(poly, mul(delta, delta))
    return rem(poly, root.polynomial)


def radius_key(root, symbols, r):
    for prev in symbols:
        if root.zero(add(prev, scale(-1, r))):
            return prev
    return r


def local(root, d, k, cfg, symbols, budget):
    fields(cfg, "A", "points", "terms")
    sites = [tuple(coordinate(root, t) for t in array(pt, d))
             for pt in sequence(cfg["points"])]
    n = len(sites)
    require((k == 1 or n < budget.bit_length()) and k**n <= budget, "assignment work limit")
    for i, j in combinations(range(n), 2):
        require(not root.zero(squared(root, sites[i], sites[j])), "coincident sites")
    require(type(cfg["terms"]) is list, "expected local terms")
    terms = []
    for t in cfg["terms"]:
        i, j, block = array(t, 3)
        require(natural(i) < n and natural(j) < n, "term index")
        b = matrix(block, k)
        terms.append((i, j, b))
        key = radius_key(root, symbols, squared(root, sites[i], sites[j]))
        if key not in symbols:
            symbols[key] = square_matrix(k)
        # A single oriented term represents B/2 in one order, B'/2 in the other.
        axpy(symbols[key], sym(b), Q(-1))
    bound = rat(cfg["A"])
    for word in product(range(k), repeat=n):
        require(bound+sum(b[word[i]][word[j]] for i, j, b in terms) >= 0,
                "failed local inequality")
    return bound, k**n


def tail(d, r, end):
    """r is a rational lower bound for a length. The grid uses angular units."""
    a = int(end*r)
    if d == 2:
        return min(Q(1), Q(4, max(1, isqrt(a))))
    if a == 0:
        return Q(1)
    cost = min(Q(1), Q(d-2, a))
    if d >= 5:
        cost = min(cost, Q(2*(d-2)*(d-4), a*a))
    return cost


def radial_psd(a, error=Q(0)):
    if all(v == (a[0][0] if i == j else 0)
           for i, row in enumerate(a) for j, v in enumerate(row)):
        return len(a) == 1 or a[0][0] >= error
    return positive_on_E(a, error)


def radial(root, d, base, symbols, grid, limit):
    fields(grid, "end", "steps", "terms", "bits")
    end, steps, order, bits = (natural(grid[name], True)
                               for name in ("end", "steps", "terms", "bits"))
    require(max(end.bit_length(), steps+1, 2*order+2, 2*bits) <= limit, "grid limit")
    data = distance_data(root, {r: b for r, b in symbols.items()
                                if r and norm_bound(b)}, bits)
    # The same PSD test at every endpoint includes zero. Also check the exact
    # matrix value at zero used by the simplex calculation.
    zero = copy_matrix(base)
    margin = outside = Q(0)
    step = Q(end, steps)
    for b, sq, lo, hi, err in data:
        require(lo > 0, "raise the length precision")
        size = norm_bound(b)
        axpy(zero, b, Q(1))
        outside += size*tail(d, lo, end)
        margin += size*(err*end + sq*step**2/(8*d)
                        + (sq*end**2)**(order+1)/factorial(2*order+2))
    require(radial_psd(zero), "zero frequency")
    require(radial_psd(base, outside), "tail matrix")
    if data:
        for j in range(steps+1):
            a = copy_matrix(base)
            for b, sq, _, _, _ in data:
                axpy(a, b, multiplier(d, sq*(step*j)**2, order))
            require(radial_psd(a, margin), "grid matrix at node "+str(j))
    return zero, {"radii": len(data), "nodes": (steps+1 if data else 0),
                  "tail_cost": str(outside), "grid_cost": str(margin)}


def verify(data, limit=2_000_000):
    fields(data, "dimension", "labels", "field", "D", "unit", "gap", "tests", "grid")
    d, k = natural(data["dimension"]), natural(data["labels"], True)
    require(d >= 2 and k < limit.bit_length(), "dimension or simplex limit")
    df = data["field"]
    fields(df, "polynomial", "interval")
    root = Root({"polynomial": [str(rat(x)) for x in sequence(df["polynomial"])],
                 "interval": [str(rat(x)) for x in array(df["interval"], 2)]})
    a, g = rat(data["unit"]), rat(data["gap"])
    require(a >= g > 0, "unit weight or gap")
    b = matrix(data["D"], k)
    require(sym(b) == b, "D must be symmetric")
    symbols = {(): copy_matrix(b), (Q(1),): square_matrix(k, a)}
    require(type(data["tests"]) is list, "local tests")
    local_sum, count = Q(0), 0
    for cfg in data["tests"]:
        value, visits = local(root, d, k, cfg, symbols, limit-count)
        local_sum += value
        count += visits
    zero, spectral = radial(root, d, symbols[()], symbols, data["grid"], limit)
    objective, witness = minimum(zero, b)
    require(objective-local_sum >= g, "simplex gap")
    return d, k, a, g, {"format": "matrix", "assignments": count,
                        "face_minimum_less_local_bounds": str(objective-local_sum),
                        "minimizer": list(map(str, witness)), **spectral}
