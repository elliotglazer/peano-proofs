"""Compile a finite labelled Fourier certificate to the radical graph (RG4).

Run this file from the repository root. Without a subset the result is an
exact symbolic generator. With a subset or a small example all edges on
those vertices are computed, with an optional exhaustive colouring test.
See research/hadwiger-nelson-radicals.md, Parts I, VI and VII.
"""
import argparse
from fractions import Fraction as F
import json
from math import ceil, isqrt
from pathlib import Path

from hn_compass import Tower
from hn_root_grid import search
from hn_transfer import array, entries, verify
from hn_witness import integer, require


def radical_graph(n, k, rho):
    """Given a verified rational gap, state all the bounds without expanding h."""
    n, k = integer(n), integer(k)
    require(n >= 2 and k >= 2, "dimension and palette")
    require(isinstance(rho, F) and 0 < rho <= 1, "expected a positive rational gap at most one")
    u = ceil(1/rho)
    x = 65536 + 16*n + u
    p = 1 << ((1 << 16)*n*u*u - 1).bit_length()
    t = isqrt(4096*n*u*u - 1) + 1
    return {
        "dimension": n, "excluded_colors": k, "normalised_gap": str(rho),
        "delta": str(F(1, u)), "bound": {
            "u": u, "X": x, "h": "X^(2^23)", "Z": "16*h",
            "recursion": "E(0,x)=x. E(j+1,x)=2^E(j,x).",
            "vertex_count": "E(2,Z)", "coordinate_degree": "E(1,Z)",
            "coefficient_height_and_dyadic_endpoint_data": "E(2,Z)",
        },
        "grid": {"p": p, "T": t, "N": p*t},
        "radical_depth": 1 if n == 2 else 2,
        "generator": [
            "For each list of at most h integer triples (m,a,b) use 1<=m<=2^h "
            "and |a|,|b|<=2^h." + (" Require b=0." if n == 2 else ""),
            "Form s=sqrt(m), r=sqrt(a+b*s) with nonnegative square roots. "
            "Omit lists with a negative radicand.",
            "For each d=1,...,2^h and each indexed product M of one of 1,s,r,s*r "
            "per triple choose a pair of integer coefficients between -2^h and 2^h.",
            "Sum all coefficient pairs times their M and divide by d. "
            "Append each tuple of n-2 levels j/p with integers 0<=j<N.",
            "Take the union, identifying equal points. Join all distinct pairs "
            "whose squared distance is exactly 1.",
        ],
    }


def specification(data, max_assignments=2_000_000, max_work=5_000_000):
    result = verify(data, max_assignments, max_work)
    old = result["graph"]
    result["graph"] = radical_graph(old["dimension"], old["excluded_colors"],
                                    F(old["normalised_gap"]))
    return result


def fits_h(x, value):
    """Compare a nonnegative integer with x^(2^23), using capped squaring."""
    require(integer(x) >= 2 and integer(value) >= 0, "power comparison domain")
    for _ in range(23):
        if value <= x:
            return True
        x = min(value, x*x)
    return value <= x


def fits_literal(x, value):
    """Compare |value| to 2^h without calculating that integer."""
    return fits_h(x, (max(1, abs(integer(value))) - 1).bit_length())


def small_example(n, k, p):
    """Two simplices with a shared tip. The base coordinates are explicit."""
    require((n, k) in ((2, 3), (3, 4)), "no built-in subset for this dimension and palette")
    require(integer(p) > 0 and p % 2 == 0, "need an even grid denominator")
    # Base-four digits specify 1, s, r, s*r in this order.
    if n == 2:
        triples, denominator = [[3, 11, 0]], 12
        points = [{"terms": [], "levels": []}]
        for sign in (1, -1):
            points.append({"terms": [[0, 6*sign, 0], [2, 0, 6]], "levels": []})
            for face in (1, -1):
                points.append({"terms": [[0, 3*sign, 0], [1, 0, sign*face],
                                         [2, 0, 3], [3, -face, 0]], "levels": []})
    else:
        triples, denominator = [[2, 87, 0]], 48
        points = [{"terms": [], "levels": [p//2]}]
        for sign in (1, -1):
            points.append({"terms": [[0, 24*sign, 0], [2, 0, 8]], "levels": [p//2]})
            for face, level in ((2, p//2), (-1, 0), (-1, p)):
                points.append({"terms": [[0, 12*sign, 0], [1, 0, 3*sign*face],
                                         [2, 0, 4], [3, -face, 0]], "levels": [level]})
    return {"triples": triples, "denominator": denominator, "points": points}


def exact_subset(spec, subset, max_nodes=100_000, max_vertices=200, max_roots=16):
    """Decode one common-list subset of a freshly checked graph and find its edges."""
    x = spec["bound"]["X"]
    n, k = spec["dimension"], spec["excluded_colors"]
    p, levels = spec["grid"]["p"], spec["grid"]["N"]
    require(max_nodes >= 0 and max_roots >= 0, "negative work bound")
    require(type(subset) is dict and set(subset) == {"triples", "denominator", "points"},
            "expected triples, denominator and points")
    triples, points = array(subset["triples"]), array(subset["points"])
    require(fits_h(x, len(triples)), "too many triples")
    require(1 <= len(points) <= max_vertices, "vertex limit")
    d = integer(subset["denominator"])
    require(d > 0 and fits_literal(x, d), "denominator out of range")
    field = Tower(max_roots)
    factors = []
    for m, a, b in entries(triples):
        require(all(fits_literal(x, v) for v in (m, a, b)) and m >= 1, "triple out of range")
        require(n > 2 or b == 0, "nested planar radical")
        s = field.sqrt(F(m))
        r = field.sqrt(field.add(F(a), field.mul(F(b), s)))
        factors.append((F(1), s, r, field.mul(s, r)))
    rows = []
    for point in points:
        require(type(point) is dict and set(point) == {"terms", "levels"}, "point format")
        height = array(point["levels"])
        require(len(height) == n-2 and all(0 <= integer(j) < levels for j in height),
                "vertical grid")
        coords = [F(0), F(0)]
        used = set()
        for index, a, b in entries(point["terms"]):
            require(integer(index) >= 0 and index.bit_length() <= 2*len(triples), "monomial index")
            require(index not in used, "repeated coefficient")
            used.add(index)
            require(fits_literal(x, a) and fits_literal(x, b), "coefficient out of range")
            value = F(1)
            for choices in factors:
                value = field.mul(value, choices[index % 4])
                index //= 4
            for pos, coeff in enumerate((a, b)):
                coords[pos] = field.add(coords[pos], field.mul(F(coeff, d), value))
        rows.append(coords + [F(j, p) for j in height])
    edges = []
    for i, row in enumerate(rows):
        for j in range(i+1, len(rows)):
            squared = field.squared_distance(row, rows[j])
            require(field.sign(squared) > 0, "coincident points")
            if field.sign(field.sub(squared, F(1))) == 0:
                edges.append([i, j])
    result = {"scope": "induced subgraph on the listed points only",
              "coordinates": subset, "vertices": len(rows), "edges": edges}
    if max_nodes:
        coloring, visited = search(len(rows), edges, k, max_nodes)
        result["search"] = {"colors": k, "colorable": coloring is not None,
                            "coloring": coloring, "nodes": visited}
    return result


def read(path):
    def unique(pairs):
        data = dict(pairs)
        require(len(data) == len(pairs), "duplicate JSON key")
        return data

    def bad_number(number):
        raise ValueError(f"use integers and quoted rational numbers, got {number}")

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique,
                      parse_float=bad_number, parse_constant=bad_number)


def replay(record, saved):
    require(json.dumps(saved, sort_keys=True) == json.dumps(record, sort_keys=True),
            "replay differs from computed result")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path, help="raw labelled radial certificate")
    sample = cli.add_mutually_exclusive_group()
    sample.add_argument("--subset", type=Path, help="small common-list radical subset, in JSON")
    sample.add_argument("--example", action="store_true", help="expand the 2D/3-label or 3D/4-label example")
    cli.add_argument("--max-assignments", type=int, default=2_000_000)
    cli.add_argument("--max-work", type=int, default=5_000_000)
    cli.add_argument("--max-nodes", type=int, default=100_000, help="zero disables the subset colouring test")
    cli.add_argument("--max-vertices", type=int, default=200)
    cli.add_argument("--max-roots", type=int, default=16)
    where = cli.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path, help="write to a new file")
    where.add_argument("--replay", type=Path, help="compare an existing file to the recomputed record")
    args = cli.parse_args()
    data = read(args.input)
    result = specification(data, args.max_assignments, args.max_work)
    graph = result["graph"]
    if args.subset or args.example:
        example = (read(args.subset) if args.subset else
                   small_example(graph["dimension"], graph["excluded_colors"], graph["grid"]["p"]))
        result["subset"] = exact_subset(graph, example, args.max_nodes,
                                         args.max_vertices, args.max_roots)
    if args.replay:
        replay(result, read(args.replay))
        print("replayed", args.replay)
    else:
        output = json.dumps(result, indent=2, allow_nan=False) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="\n") as file:
                file.write(output)
            print("wrote", args.output)
        else:
            print(output, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError, RecursionError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
