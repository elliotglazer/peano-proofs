"""Check a labelled certificate and describe the graph V_{d,u} of Reflection parity.

This emits a finite radical-box generator. With --subset or --example it
also expands and tests an induced subgraph in one box. Python 3.11+ with
the standard library. All arithmetic used by the tests is exact.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json
from math import ceil, gcd, isqrt, lcm
from pathlib import Path

import hn_labelled
import hn_transfer
from hn_programs import parse_input, rat
from hn_radicals import small_example
from hn_root_grid import search
from hn_witness import integer, require


def simplex(data, limit, work):
    checked = hn_transfer.verify(data, limit, work)
    d, k = data["dimension"], data["colors"]
    a = rat(data["unit"]) * k / (k - 1)
    total = Q(0)
    for cfg in data["tests"]:
        _, weights = hn_transfer.local_test(cfg, k, len(cfg["points"]), limit)
        # Sum of absolute entries of the simplex Gram matrix is 2k.
        total += 2 * k * sum(map(abs, weights.values()))
    return d, k, a, Q(checked["gap"]), total, {
        "format": "radial",
        "assignments": checked["local_assignments"],
        "radial_diagonal_increase": checked["radial"]["increase"],
    }


def patterns(data, limit):
    """Majorize the excess over each allowed score by agreement at unit pairs."""
    require(data["means"] == "*", "the unit transfer requires unrestricted means")
    checked = hn_labelled.verify(data, limit)
    d, k = data["dimension"], data["colours"]
    matrices = [hn_labelled.matrix(rows, k) for rows in data["matrices"]]
    total = a = Q(0)
    diagnostics = []
    for cfg in data["patterns"]:
        sites = [tuple(map(rat, x)) for x in cfg["sites"]]
        pairs = [(i, j) for i, j in combinations(range(len(sites)), 2)
                 if sum((x-y)**2 for x, y in zip(sites[i], sites[j], strict=True)) == 1]
        terms = [(i, j, matrices[h], rat(w)) for i, j, h, w in cfg["terms"]]
        total += sum(abs(w) * sum(sum(map(abs, row)) for row in mat)
                     for i, j, mat, w in terms)

        def score(word):
            return sum((w * mat[word[i]][word[j]] for i, j, mat, w in terms), Q(0))

        require(k**len(sites) <= limit, "exhaustive charge check exceeds assignment limit")
        allowed = product(range(k), repeat=len(sites)) if cfg["allowed"] == "*" else cfg["allowed"]
        top = max(map(score, allowed))
        charge = Q(0)
        for word in product(range(k), repeat=len(sites)):
            excess = score(word) - top
            count = sum(word[i] == word[j] for i, j in pairs)
            if count:
                charge = max(charge, excess/count)
            else:
                require(excess <= 0, "positive score excess on a proper assignment")
        diagnostics.append({"unit_pairs": len(pairs), "allowed_maximum": str(top),
                            "charge_per_pair": str(charge), "assignments": k**len(sites)})
        a += charge * len(pairs)
    # Subtract the scores and add charge * I_k. Splitting terms between
    # the two orders of each pair does not increase this norm bound.
    return d, k, a, Q(checked["gap"]), total + k*a, {
        "format": "labelled", "patterns": diagnostics,
    }


def parameters(d, k, a, g, total):
    require(integer(d) >= 2 and integer(k) >= 1, "dimension or palette")
    require(all(isinstance(q, Q) for q in (a, g, total)), "exact input required")
    require(a >= g > 0 and total >= 0, "invalid cost, gap or norm bound")
    u = ceil(a/g)
    B = 2**64 * d**2 * u**4
    b = (B-1).bit_length()
    J = 2**40 * B**4 * b*b
    p = 1 << (2**24*d*u*u - 1).bit_length()
    T = 1 + isqrt(128**2 * d*u*u - 1)
    N = p*T
    M = 1 + total/a
    cutoff = ceil(1024*d*N*u*M)
    # Bound ceil(log(2*N**d)) without expanding N**d.
    t = 1 + d*(N-1).bit_length()
    return {
        "dimension": d, "excluded_colours": k, "a": str(a), "g": str(g),
        "normalised_gap": str(g/a), "u": u,
        "p": p, "T": T, "N": N,
        "euclidean_test": {
            "coefficient_norm_upper": str(M), "H0_upper": cutoff,
            "frequency_count_upper": 1 + d*cutoff**2,
            "map_count_upper": ceil(2**21*M*M*u*u*t),
            "diagonal_increase": str(a/(64*u)),
            "table_threshold": str(Q(63, 64*u)),
        },
        "graph": {
            "B": B, "b": b, "J": J, "Z": 2*J, "radicand_count": J+p*p,
            "radicand_exponent": B**4,
            "denominator_exponent": B**12,
            "coefficient_exponent": B**13,
            "generator": [
                "Use all lists of at most J+p^2 positive integers at most 2^(B^4).",
                "Take the squarefree parts A of all subproducts, including 1.",
                "For D divisible by p with 1 <= D <= 2^(B^12), use all integral coefficients of modulus at most 2^(B^13).",
                "Take (sum x_a sqrt(a)/D, sum y_a sqrt(a)/D, z_3/p, ..., z_d/p) with sums over A.",
                "Identify equal points throughout the union and include every unit pair."
            ],
            "order_height_and_dyadic_data": "2^(2^Z)",
            "individual_polynomial_degree": "2^Z",
            "common_field_degree_per_box": "2^Z",
            "union": "The induced graph is not k-colourable.",
            "one_box": {
                "induced_chromatic_number_after_minimal_deletion": k+1,
                "selected_edges_maximum_degree": 2*u*(max(4, k)-1).bit_length(),
                "selected_edges_conflict_fraction_strictly_above": str(Q(1, 16*u)),
            },
        },
    }


def compile_certificate(raw, limit=2_000_000, work=5_000_000):
    data = parse_input(raw.decode("utf8"))
    require(type(data) is dict and ("colors" in data) != ("colours" in data),
            "select exactly one certificate format")
    if "colors" in data:
        d, k, a, g, total, record = simplex(data, limit, work)
    else:
        d, k, a, g, total, record = patterns(data, limit)
    return {"input_sha256": sha256(raw).hexdigest(),
            "checked": record, **parameters(d, k, a, g, total)}


def within_power(value, exponent):
    # Include the exact endpoint 2**exponent without expanding it.
    return (max(1, abs(integer(value)))-1).bit_length() <= exponent


def squarefree_part(value, max_trials):
    require(integer(value) > 0, "nonpositive radicand")
    t = 2
    while t*t <= value:
        require(t <= max_trials, "squarefree decomposition work limit")
        while value % (t*t) == 0:
            value //= t*t
        t += 1
    return value


def classes(radicals, max_trials=100000):
    group = {1}
    for value in radicals:
        a = squarefree_part(value, max_trials)
        group.update({a*b//gcd(a, b)**2 for b in group})
    return group


def add_squared(bucket, delta):
    for a, x in delta.items():
        for b, y in delta.items():
            t = gcd(a, b)
            key = a*b//(t*t)
            bucket[key] = bucket.get(key, 0) + x*y*t


def distance_coefficients(left, right, step):
    """Coefficients of D^2 times squared distance. step is D/p."""
    (first, x), (second, y) = left, right
    result = {1: step**2*sum((a-b)**2 for a, b in zip(x, y, strict=True))}
    for axis in (0, 1):
        delta = {i: first.get(i, (0, 0))[axis] - second.get(i, (0, 0))[axis]
                 for i in first.keys() | second.keys()}
        add_squared(result, {i: v for i, v in delta.items() if v})
    return {key: z for key, z in result.items() if z}


def example(spec):
    old = small_example(spec["dimension"], spec["excluded_colours"], spec["p"])
    (m, r, zero), = old["triples"]
    require(zero == 0 and gcd(m, r) == 1 and classes([m, r]) == {1, m, r, m*r},
            "example needs two independent, coprime squarefree generators")
    roots = (1, m, r, m*r)
    rows = [{"terms": [[roots[i], a, b] for i, a, b in v["terms"]], "levels": v["levels"]}
            for v in old["points"]]
    return {"radicands": [m, r], "denominator": old["denominator"], "points": rows}


def exact_subset(spec, data, nodes=100000, vertices=200, roots=14, trials=100000):
    """Verify membership in one box, compute the full induced graph and test it."""
    require(type(data) is dict and set(data) == {"radicands", "denominator", "points"},
            "expected radicands, denominator and points")
    graph = spec["graph"]
    k, p, d = spec["excluded_colours"], spec["p"], spec["dimension"]
    C = graph["coefficient_exponent"]
    require(nodes >= 0 and trials >= 0, "negative limit")
    rad = data["radicands"]
    require(type(rad) is list and len(rad) <= min(graph["radicand_count"], roots),
            "radicand count or work limit")
    require(all(within_power(x, graph["radicand_exponent"]) for x in rad), "large radicand")
    basis = classes(rad, trials)
    den = integer(data["denominator"])
    D = lcm(den, p)
    require(den > 0 and within_power(D, graph["denominator_exponent"]), "denominator")
    points = data["points"]
    require(type(points) is list and 1 <= len(points) <= vertices, "vertex limit")
    rows = []
    for point in points:
        require(type(point) is dict and set(point) == {"terms", "levels"}, "point format")
        levels, terms = point["levels"], point["terms"]
        require(type(levels) is list and len(levels) == d-2 and
                all(within_power(z, C) for z in levels), "vertical coefficients")
        require(type(terms) is list, "horizontal coefficients")
        coeff = {}
        for row in terms:
            require(type(row) is list and len(row) == 3, "term format")
            a, x, y = map(integer, row)
            require(a in basis and a not in coeff, "absent or duplicate square class")
            x, y = x*(D//den), y*(D//den)
            require(within_power(x, C) and within_power(y, C), "coefficient out of range")
            coeff[a] = (x, y)
        rows.append((coeff, levels))
    edges = []
    degrees = [0]*len(rows)
    for i, j in combinations(range(len(rows)), 2):
        squared = distance_coefficients(rows[i], rows[j], D//p)
        require(bool(squared), "coincident points")
        if squared == {1: D*D}:
            edges.append([i, j])
            degrees[i] += 1
            degrees[j] += 1
    result = {"scope": "induced graph on the listed points",
              "coordinates": data, "box_denominator": D, "field_degree": len(basis),
              "vertices": len(rows), "edges": edges, "maximum_degree": max(degrees)}
    if nodes:
        coloring, visits = search(len(rows), edges, k, nodes)
        count = k
        if coloring is None:
            count += 1
            coloring, more = search(len(rows), edges, count, nodes)
            visits += more
        if coloring is not None:
            require(len(coloring) == len(rows) and set(coloring) <= set(range(count)) and
                    all(coloring[i] != coloring[j] for i, j in edges), "bad search certificate")
        result["search"] = {"k": k, "k_colourable": count == k,
                            "colouring": coloring, "colours_tested_through": count,
                            "nodes": visits}
        if count > k:
            require(bool(edges), "impossible empty obstruction")
            result["at_least_one_conflict_fraction"] = str(Q(1, len(edges)))
            if coloring is not None:
                result["chromatic_number"] = count
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="radial or unrestricted-mean labelled input")
    subset = parser.add_mutually_exclusive_group()
    subset.add_argument("--subset", type=Path, help="one finite subgraph description")
    subset.add_argument("--example", action="store_true", help="expand the (2,3) or (3,4) example")
    parser.add_argument("--limit", type=int, default=2_000_000, help="assignment limit")
    parser.add_argument("--work", type=int, default=5_000_000, help="radial Taylor work limit")
    parser.add_argument("--nodes", type=int, default=100000, help="per colouring test, 0 skips it")
    parser.add_argument("--vertices", type=int, default=200)
    parser.add_argument("--roots", type=int, default=14)
    parser.add_argument("--trials", type=int, default=100000, help="trial divisor limit")
    where = parser.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path, help="write a new JSON report")
    where.add_argument("--replay", type=Path, help="compare to a saved JSON report byte for byte")
    args = parser.parse_args()
    result = compile_certificate(args.input.read_bytes(), args.limit, args.work)
    if args.subset or args.example:
        chosen = parse_input(args.subset.read_text(encoding="utf8")) if args.subset else example(result)
        result["subset"] = exact_subset(result, chosen, args.nodes, args.vertices,
                                        args.roots, args.trials)
    text = json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n"
    if args.replay:
        require(text.encode("ascii") == args.replay.read_bytes(), "different replay")
        print("Verified", args.input.name, result["input_sha256"], "u", result["u"])
    elif args.output:
        with args.output.open("x", encoding="ascii", newline="\n") as out:
            out.write(text)
        print("Wrote", args.output)
    else:
        print(text, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, OSError, ValueError, TypeError, KeyError, RecursionError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
