"""Verify a rational, matrix-valued Fourier certificate for Euclidean patterns.

See research/hn-labelled/README.md. Only the Python 3.11+ standard library
is needed. This checker verifies sufficient conditions. Failure, including
a resource limit or a coarse mesh, does not imply feasibility.
"""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from math import ceil, factorial, isqrt
from pathlib import Path

from hn_programs import array, fields, is_psd, parse_input, rat, require


def natural(x, positive=False):
    require(type(x) is int and x >= int(positive), "expected a natural number")
    return x


def sequence(items):
    require(type(items) is list and items, "expected a nonempty list")
    return items


def distribution(items, k):
    v = [rat(x) for x in array(items, k)]
    require(min(v) >= 0 and sum(v) == 1, "not a probability vector")
    return v


def matrix(rows, k):
    return [[rat(x) for x in array(row, k)] for row in array(rows, k)]


def norm_bound(a):
    """For a symmetric matrix this is also an operator norm bound."""
    return max(sum(map(abs, row)) for row in a)


def axpy(a, b, scale):
    for i, row in enumerate(b):
        for j, x in enumerate(row):
            a[i][j] += scale * x


def positive_on_E(a, margin=Q(0)):
    """Restrict a - margin I to the basis e_i-e_last. Its Gram matrix is I+J."""
    n = len(a) - 1
    return is_psd([
        [a[i][j] - a[n][j] - a[i][n] + a[n][n] - (1 + int(i == j)) * margin
         for j in range(n)]
        for i in range(n)
    ])


def sym(a):
    return [[(x + a[j][i]) / 2 for j, x in enumerate(row)] for i, row in enumerate(a)]


def copy_matrix(a):
    return [row[:] for row in a]


def local_data(config, n, k, matrices, by_square, trial_limit):
    """Return the ordered list of exact pattern scores and a norm allowance."""
    fields(config, "sites", "allowed", "terms")
    sites = [tuple(rat(t) for t in array(v, n)) for v in sequence(config["sites"])]
    count = len(sites)
    require(len(set(sites)) == count, "repeated site")
    norm = Q(0)
    terms = []
    require(type(config["terms"]) is list, "expected a list of terms")
    for item in config["terms"]:
        i, j, index, scale = array(item, 4)
        require(natural(i) < count and natural(j) < count, "site out of range")
        require(natural(index) < len(matrices), "matrix out of range")
        a = matrices[index]
        weight = rat(scale)
        squared = sum((x - y)**2 for x, y in zip(sites[i], sites[j]))
        axpy(by_square[squared], sym(a), weight)
        terms.append((i, j, a, weight))
        norm += abs(weight) * sum(sum(map(abs, row)) for row in a)

    if config["allowed"] == "*":
        require(k**count <= trial_limit, "local enumeration limit")
        labels = product(range(k), repeat=count)
    else:
        allowed = sequence(config["allowed"])
        require(len(allowed) <= trial_limit, "local enumeration limit")
        labels = [tuple(natural(v) for v in array(word, count)) for word in allowed]
        require(len(set(labels)) == len(labels), "duplicate labelling")
        require(all(max(word) < k for word in labels), "label out of range")
    scores = []
    for word in labels:
        score = sum((w * a[word[i]][word[j]] for i, j, a, w in terms), Q(0))
        scores.append(score)
    return scores, norm, count


def multiplier(n, squared_argument, order):
    """Taylor polynomial of the spherical cosine mean in angular units."""
    term = value = Q(1)
    for j in range(order):
        term *= -squared_argument / (2 * (j + 1) * (n + 2*j))
        value += term
    return value


def tail_bound(n, r, end):
    """r is the squared length. end is the angular frequency cutoff."""
    a = isqrt((end**2 * r.numerator) // r.denominator)
    b, c = (4, isqrt(a)) if n == 2 else (n - 2, a)
    return min(Q(1), Q(b, max(1, c)))


def spectral(base, by_square, n, grid, trial_limit):
    fields(grid, "end", "steps", "terms")
    end = natural(grid["end"], True)
    steps = natural(grid["steps"], True)
    order = natural(grid["terms"])
    require(max(end.bit_length(), steps + 1, 2 * order + 2) <= trial_limit,
            "grid limit")
    terms = [(r, a) for r, a in sorted(by_square.items()) if r and norm_bound(a)]
    require(2**len(terms) <= trial_limit, "tail enumeration limit")
    tail = [tail_bound(n, r, end) for r, a in terms]
    for signs in product((-1, 1), repeat=len(terms)):
        a = copy_matrix(base)
        for (_, b), sign, bound in zip(terms, signs, tail):
            axpy(a, b, sign * bound)
        require(positive_on_E(a), "tail matrix")

    h = Q(end, steps)
    margin = sum((norm_bound(a) * (
        (r * end**2)**(order + 1) / factorial(2 * order + 2)
        + r * h**2 / (8*n)) for r, a in terms), Q(0))
    for j in range(steps + 1):
        a = copy_matrix(base)
        for r, b in terms:
            axpy(a, b, multiplier(n, r * (j*h)**2, order))
        require(positive_on_E(a, margin), "grid matrix at node " + str(j))
    value = copy_matrix(base)
    for _, b in terms:
        axpy(value, b, Q(1))
    require(positive_on_E(value), "matrix at zero")
    return value, {"squared_lengths": [str(r) for r, _ in terms],
                   "tail_bounds": list(map(str, tail)), "tail_corners": 2**len(terms),
                   "angular_grid_nodes": steps + 1, "margin": str(margin)}


def tangent_bound(d, symbol, tangent, means, scores):
    # Concavity on the simplex follows from positivity on E, including
    # when the tangent point is outside the prescribed subpolytope.
    k = len(d)
    h = [sum(a * b for a, b in zip(row, tangent)) for row in symbol]
    offset = sum(a * b for a, b in zip(tangent, h))
    gradients = [d[j][j] - 2*h[j] for j in range(k)]

    def affine(p):
        return offset + sum(a*b for a, b in zip(p, gradients, strict=True))

    if type(means) is dict:
        fields(means, "joint")
        totals = []
        for vertex in sequence(means["joint"]):
            fields(vertex, "m", "laws")
            value = affine(distribution(vertex["m"], k))
            for law, row in zip(array(vertex["laws"], len(scores)), scores, strict=True):
                probs = distribution(law, len(row))
                value += sum(a*b for a, b in zip(row, probs, strict=True))
            totals.append(value)
        return {"region": "joint", "objective_upper_bound": str(max(totals))}

    local = sum(max(row) for row in scores)
    if means == "*":
        bound = offset + max(gradients)
    else:
        bound = max(affine(distribution(v, k)) for v in sequence(means))
    return {"region": "product", "local_upper_bound": str(local),
            "mean_upper_bound": str(bound), "objective_upper_bound": str(local + bound)}


def ceil_sqrt(x):
    a = isqrt(x.numerator // x.denominator)
    return a + int(a*a < x)


def degree_passes(k, d, x):
    """Exact test of k^2 x^d < 1, with no floating point operations."""
    require(type(k) is int and k > 0 and type(d) is int and d > 0 and
            isinstance(x, Q) and 0 <= x <= 1, "matching arguments")
    return k*k * x.numerator**d < x.denominator**d


def matching(k, alpha):
    """Return d, a, epsilon and beta for Theorem 10 of the labelled paper."""
    require(type(k) is int and k > 0 and isinstance(alpha, Q)
            and 0 < alpha <= 1, "matching arguments")
    w = ceil(1/alpha)
    # The simple bound (a=3) always works, even for a very small gap.
    simple = 2*w*(max(4, k)-1).bit_length(), 3, Q(1, 256*w), Q(1, 12*w)
    x = 1-alpha
    # Limit the sizes of the optional integer powers.
    budget = min(16384, 500000 // (x.denominator.bit_length() + 96))
    lo, hi = 0, min(simple[0], budget)
    if not hi or not degree_passes(k, hi, x):
        return simple
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if degree_passes(k, mid, x):
            hi = mid
        else:
            lo = mid
    for a in range(3, 97):
        eps = Q(1, 2**a)
        # exp(-a) < eps and exp(eps/2) < 1+eps.
        if x + 3*eps < 1 and degree_passes(k, hi, x + 3*eps):
            return hi, a, eps, eps/(2*a)
    return simple


def pair_report(data, scores, gap, n, k, matrices):
    """Specialize the prescribed-cost lemma to arbitrary lists of pair rules."""
    lengths = set()
    charges = []
    for config, row in zip(data["patterns"], scores, strict=True):
        x, y = config["sites"]
        lengths.add(sum((rat(a)-rat(b))**2 for a, b in zip(x, y, strict=True)))
        terms = [(i, j, matrices[h], rat(w)) for i, j, h, w in config["terms"]]

        def score(word):
            return sum((w*a[word[i]][word[j]] for i, j, a, w in terms), Q(0))

        total = max(score(c) for c in product(range(k), repeat=2))
        charges.append(total - max(row))
    mass = sum(charges)
    require(mass >= gap, "inconsistent charge sum")
    w = ceil(mass/gap)
    t = max(16, ceil_sqrt(Q(w)))
    k0 = max(4, k)
    base_degree = w*(k0-1).bit_length()
    alpha = gap/mass
    degree, a, eps, beta = matching(k, alpha)
    z = 4096/eps**3
    t_match = ceil_sqrt(64*(z + degree + 2)/eps)
    lo = max(1, ceil_sqrt(1/min(lengths)))
    hi = max(1, ceil_sqrt(max(lengths)))
    base = 65536 + 16*n + len(lengths) + 1024*k0*t*t + lo + hi
    irrational = sum(isqrt(r.numerator)**2 != r.numerator or
                     isqrt(r.denominator)**2 != r.denominator for r in lengths)
    return {
        "w": w, "K": k0, "t": t, "minimum_violation": str(Q(49, 64*w)),
        "weights_in_pattern_order": [str(x/mass) for x in charges],
        "degree": 64*base_degree,
        "matching": {
            "alpha": str(alpha), "degree": degree, "a": a,
            "epsilon": str(eps), "minimum_violation": str(beta),
            "t": t_match, "X": base + 1024*k0*(t_match**2 - t**2),
        },
        "L": lo, "M": hi, "X": base,
        "squared_lengths": [str(r) for r in sorted(lengths)],
        "h": "X^(2^34)", "order_bound": "2^(2^(h^4))",
        "degree_over_Q": "2^(h + b)", "b": irrational,
        "coordinate_operations": "2^(h^4)", "integer_bits": "h",
        "scope": "Per length with the given weights, or total degree in a separate graph.",
    }


def verify(data, trial_limit=100000):
    fields(data, "dimension", "colours", "D", "matrices", "patterns", "means",
           "tangent", "gap", "grid")
    n = natural(data["dimension"], True)
    k = natural(data["colours"], True)
    require(n >= 2, "dimension must be at least two")
    gap = rat(data["gap"])
    require(gap > 0, "strict gap required")
    d = matrix(data["D"], k)
    require(d == sym(d), "D must be symmetric")
    matrices = [matrix(a, k) for a in sequence(data["matrices"])]
    tangent = distribution(data["tangent"], k)
    by_square = defaultdict(lambda: [[Q(0)] * k for _ in range(k)])
    scores = []
    sites = tests = checked = 0
    allowance = Q(2)
    for config in sequence(data["patterns"]):
        row, norm, count = local_data(config, n, k, matrices, by_square, trial_limit)
        scores.append(row)
        allowance += norm
        tests += count * (count - 1)
        sites += count
        checked += len(row)
    base = copy_matrix(d)
    axpy(base, by_square[Q(0)], Q(1))
    symbol, report = spectral(base, by_square, n, data["grid"], trial_limit)
    objective = tangent_bound(d, symbol, tangent, data["means"], scores)
    require(Q(objective["objective_upper_bound"]) <= -gap, "insufficient objective gap")
    result = {
        "dimension": n, "colours": k, "local_assignments": checked,
        **objective,
        "gap": str(gap), "spectral": report,
        "finite_model": {
            "paper": "Labelled Fourier certificates and finite Euclidean obstructions",
            "rotation_count": "Q in Section 6.1, or 1 if s = 0",
            "s": tests, "sites": sites, "C": str(allowance),
            "epsilon": str(min(Q(1, 8), gap / (8 * allowance))),
            "N": 1 + ceil(128 * allowance / gap),
            "order_bound": "p * N^p with p = 1 + sites * rotation_count",
            "scope": "No colouring has its sampled mean and pattern laws in the given domain.",
        },
    }
    if data["means"] == "*" and all(len(c["sites"]) == 2 for c in data["patterns"]):
        result["pair_bound"] = pair_report(data, scores, gap, n, k, matrices)
    return result


def read_case(path, trial_limit=100000):
    raw = path.read_bytes()
    result = verify(parse_input(raw.decode("utf8")), trial_limit)
    result["input_sha256"] = sha256(raw).hexdigest()
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path)
    cli.add_argument("--replay", type=Path, help="compare the canonical output bytes")
    cli.add_argument("--limit", type=int, default=100000, help="local list or mesh limit")
    args = cli.parse_args()
    try:
        report = read_case(args.input, args.limit)
        text = json.dumps(report, sort_keys=True, indent=2, ensure_ascii=True) + "\n"
        if args.replay:
            require(args.replay.read_bytes() == text.encode("ascii"), "different replay")
    except (ValueError, OSError, ArithmeticError) as error:
        cli.error(str(error))
    if args.replay:
        print("Verified", args.input.name, report["input_sha256"], "gap", report["gap"])
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
