"""Verify a Fourier certificate and construct the corresponding finite graph.

The default output describes a graph by its entire finite vertex domain and
unit adjacency rule. --example and --proof attach a fully expanded induced
witness and its exact proof. --sample returns the graph on supplied points.
--walk or --ball searches independently of the example library.
"""

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import ceil, gcd
from pathlib import Path

import hn_coordinates
import hn_find
import hn_matrix
import hn_reflection
import hn_unit
from hn_programs import parse_input, require


EXAMPLES = Path(__file__).resolve().parents[1] / "research" / "hn-unit"


def lg(n):
    return (n-1).bit_length()


def tower(times, top):
    """Representation of exp2 iterated 'times' times, starting at top."""
    return {"twos": times, "top": top}


def within(x, bound):
    value = abs(x)
    for _ in range(bound["twos"]):
        value = lg(max(1, value))
    return value <= bound["top"]


def bounds(d, k, u):
    for x in (d, k, u):
        hn_unit.integer(x)
    require(d >= 2, "dimension")
    out = {"dimension": d, "k": k, "u": u, "induced_chromatic_number": k+1,
           "selected_degree": 2*u*lg(max(4, k)),
           "selected_conflict_strictly_above": str(Q(1, 16*u))}
    out.update(domain(d, u))
    return out


def domain(d, u):
    """Integer parameters of the vertex set, without decimal conversion."""
    hn_unit.integer(d, 2)
    hn_unit.integer(u)
    out = {"dimension": d}
    if d == 2:
        p = 1 << lg(2**25*u*u)
        b = 2**66*u**4
        j = 2**40*b**4*lg(b)**2
        v = tower(2, 2*j)
        out.update(order=v, height_and_endpoints=v, field_degree_per_box=tower(1, 2*j),
                   grid=p, radicands=j+p*p, radicand_limit=tower(1, b**4),
                   denominator_limit=tower(1, b**12), coefficient_limit=tower(1, b**13),
                   vertices=[
                       "Take every list of at most radicands positive integers up to radicand_limit.",
                       "Use the squarefree parts of all subproducts, including 1, as basis indices.",
                       "In each coordinate use the sum of integer coefficients times these square roots.",
                       "Divide by a common positive multiple of grid up to denominator_limit.",
                       "Use all coefficients of absolute value at most coefficient_limit."
                   ])
    else:
        if d == 3:
            h = max(2**664, lg(1024*u))
            v = tower(2, 53000*h)
            limit = tower(2, 52003*h)
        elif d == 4:
            h = 2**14*u*(16+lg(u))
            v = tower(1, 96*h)
            limit = tower(1, 10*h+73+5*lg(u))
        else:
            v = tower(1, d*(2**26*u+32*lg(d)))
            limit = tower(1, 1030+32*lg(d)+17*lg(u)+48*2**20*u)
        out.update(order=v, height_and_endpoints=v, field_degree_per_box=2 if d < 5 else 1,
                   coefficient_limit=limit, denominator_limit=limit,
                   vertices=[
                       "Use all points (a + b sqrt(2))/q for integer vectors a,b and a positive integer q.",
                       "Take all q up to denominator_limit and all entries of magnitude at most coefficient_limit.",
                       "Require b = 0 if d >= 5 and gcd(q, all entries of a and b) = 1."
                   ])
    out["graph"] = ("Identify equal points, including across denominators. "
                    "Join all pairs at squared distance one. This graph is not k-colourable.")
    out["selection"] = ("In the plane use one list and denominator at a time. "
                        "Enumerate nonempty edge subsets meeting the degree and conflict bounds "
                        "by testing all k-labellings. For the induced conclusion restore all "
                        "unit edges and repeatedly discard a vertex if k-colourability still fails.")
    return out


def compile_certificate(raw, limit=2_000_000, work=5_000_000):
    obj = parse_input(raw.decode("utf8"))
    require(type(obj) is dict, "expected object")
    if "labels" in obj:
        d, k, a, g, record = hn_matrix.verify(obj, limit)
    elif "penalties" in obj:
        row = hn_unit.check(obj)
        d, k, a, g = row["dimension"], row["k"], Q(1), Q(row["optimum"])
        record = {"format": "weighted_graph", "zero_symbol": True, "checked": row}
    else:
        spec = hn_reflection.compile_certificate(raw, limit, work)
        d, k, a, g = (spec["dimension"], spec["excluded_colours"], Q(spec["a"]), Q(spec["g"]))
        record = spec["checked"]
    require(0 < g <= a, "gap")
    return {"input_sha256": sha256(raw).hexdigest(), "certificate": record,
            "unit": str(a), "gap": str(g), "normalised_gap": str(g/a),
            **bounds(d, k, ceil(a/g))}


def primitive(q, v):
    factor = gcd(q, *v)
    return [q//factor] + [x//factor for x in v]


def sample(spec, pts, vertices=3000):
    d = spec["dimension"]
    if d == 2:
        compat = {"p": spec["grid"], "dimension": d, "excluded_colours": spec["k"],
                  "graph": {"radicand_count": spec["radicands"],
                            "radicand_exponent": spec["radicand_limit"]["top"],
                            "denominator_exponent": spec["denominator_limit"]["top"],
                            "coefficient_exponent": spec["coefficient_limit"]["top"]}}
        return hn_reflection.exact_subset(compat, pts, nodes=0, vertices=vertices)
    require(type(pts) is list and 1 <= len(pts) <= vertices, "vertex limit")
    vertices = []
    for row in pts:
        q, *v = hn_unit.vector(row, 1+2*d)
        require(q > 0 and primitive(q, v) == row, "denominator or content")
        require(d < 5 or not any(v[d:]), "rational case")
        require(within(q, spec["denominator_limit"]) and
                all(within(t, spec["coefficient_limit"]) for t in v), "point too large")
        vertices.append((q, v))
    require(len(set(map(tuple, pts))) == len(pts), "duplicate point")
    edges = []
    for j, (s, right) in enumerate(vertices):
        for i in range(j):
            q, left = vertices[i]
            if hn_unit.unit(d, q*s, [s*x for x in left], [q*y for y in right]):
                edges.append([i, j])
    return {"coordinates": pts, "vertices": len(pts), "edges": edges}


def describe(spec, pts):
    coords = hn_coordinates.from_points(spec["dimension"], pts)
    for row in coords:
        for entry in row:
            require(all(within(t, spec["height_and_endpoints"])
                        for t in entry["polynomial"]+entry["dyadic"]), "coordinate data too large")
            bound = spec["field_degree_per_box"]
            deg = len(entry["polynomial"])-1
            require(deg <= bound if type(bound) is int else within(deg, bound), "degree")
    return coords


def attach(spec, obj, vertices=3000):
    row = hn_unit.check(obj)
    d = spec["dimension"]
    require((d, spec["k"]) == (row["dimension"], row["k"]), "wrong proof parameters")
    den = obj["denominator"]
    if d == 2:
        basis = [1, 3, 11, 33]
        points = [{"terms": [[r, v[2*i], v[2*i+1]] for i, r in enumerate(basis)],
                   "levels": []} for v in obj["points"]]
        expanded = sample(spec, {"denominator": den, "radicands": [3, 11], "points": points}, vertices)
    else:
        expanded = sample(spec, [primitive(den, p) for p in obj["points"]], vertices)
    checked = hn_unit.geometry(d, den, obj["points"])
    require(sorted(map(tuple, expanded["edges"])) == sorted(checked), "pair lists differ")
    degrees = [0]*row["vertices"]
    for i, j in checked:
        degrees[i] += 1
        degrees[j] += 1
    # One forced monochromatic edge suffices for this optional test.
    also_sparse = max(degrees) <= spec["selected_degree"] and row["edges"] < 16*spec["u"]
    return {"proof": obj, "checked": row, "unit_pairs": checked,
            "algebraic_coordinates": describe(spec, expanded["coordinates"]),
            "max_degree": max(degrees), "certified_for_selected_bounds": also_sparse}


def discover(spec, points, nodes=2_000_000, vertices=3000, graph=None):
    if graph is None:
        graph = sample(spec, points, vertices)
    pairs = graph["edges"]
    answer = hn_find.extract(graph["vertices"], pairs, spec["k"], nodes)
    answer["sample_vertices"] = graph["vertices"]
    answer["sample_edges"] = len(pairs)
    if "tree" not in answer:
        return answer
    indices = answer["vertices_in_sample"]
    if spec["dimension"] == 2:
        chosen = dict(points, points=[points["points"][i] for i in indices])
    else:
        chosen = [points[i] for i in indices]
    final = sample(spec, chosen, vertices)
    require(sorted(map(list, answer["edges"])) == sorted(final["edges"]), "induced graph check")
    answer["coordinates"] = chosen
    answer["algebraic_coordinates"] = describe(spec, chosen)
    degrees = [0]*len(indices)
    for i, j in final["edges"]:
        degrees[i] += 1
        degrees[j] += 1
    answer["max_degree"] = max(degrees)
    answer["certified_for_selected_bounds"] = (
        max(degrees) <= spec["selected_degree"] and len(final["edges"]) < 16*spec["u"])
    return answer


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path)
    cli.add_argument("--limit", type=int, default=2_000_000)
    cli.add_argument("--work", type=int, default=5_000_000)
    extra = cli.add_mutually_exclusive_group()
    extra.add_argument("--walk", type=int, nargs="+", metavar="N",
                       help="search a unit walk: denominator, steps, planar radicals")
    extra.add_argument("--ball", type=int, nargs="+", metavar="N",
                       help="search a coefficient ball: denominator, squared radius, planar radicals")
    cli.add_argument("--hamming", type=int, metavar="C",
                     help="in a rational walk keep extended Hamming words with first C entries nonpositive")
    cli.add_argument("--nodes", type=int, default=2_000_000, help="colour search work limit")
    cli.add_argument("--vertices", type=int, default=3000, help="walk or coefficient ball vertex limit")
    extra.add_argument("--example", action="store_true", help="attach a matching library proof")
    extra.add_argument("--proof", type=Path, help="attach a checked hn_unit certificate")
    extra.add_argument("--sample", type=Path, help="expand just the unit pairs on given points")
    where = cli.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path, help="write a new report")
    where.add_argument("--replay", type=Path, help="compare a saved report byte for byte")
    args = cli.parse_args()
    require(args.hamming is None or args.walk, "--hamming requires --walk")
    raw = args.input.read_bytes()
    report = compile_certificate(raw, args.limit, args.work)
    if args.walk:
        require(len(args.walk) >= 2, "supply denominator and walk length")
        q, steps, *roots = args.walk
        points, graph = hn_find.walk(report["dimension"], q, steps, roots, args.vertices,
                                     args.work, args.hamming)
        found = discover(report, points, args.nodes, args.vertices, graph)
        report["discovery"] = dict(found, walk=args.walk, directions=graph["directions"])
        if args.hamming is not None:
            report["discovery"]["hamming"] = args.hamming
    elif args.sample or args.ball:
        if args.sample:
            points = parse_input(args.sample.read_text(encoding="utf8"))
            report["sample"] = sample(report, points)
            report["sample"]["algebraic_coordinates"] = describe(report, points)
        else:
            require(len(args.ball) >= 2, "supply denominator and squared radius")
            q, radius2, *roots = args.ball
            points = hn_find.ball(report["dimension"], radius2, q, roots, args.vertices)
            report["discovery"] = discover(report, points, args.nodes, args.vertices)
            report["discovery"]["ball"] = args.ball
    elif args.proof or args.example or report["certificate"]["format"] == "weighted_graph":
        proof = args.proof
        if args.example:
            proof = EXAMPLES / ("d%d-k%d.json" % (report["dimension"], report["k"]))
            require(proof.is_file(), "no matching library example")
        report["expanded"] = attach(report, hn_unit.parse(proof.read_bytes() if proof else raw),
                                    args.vertices)
    output = (json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+"\n").encode("ascii")
    if args.replay:
        require(output == args.replay.read_bytes(), "replay differs")
        print("Verified", args.input.name, report["input_sha256"], "u", report["u"])
    elif args.output:
        with args.output.open("xb") as f:
            f.write(output)
        print("Wrote", args.output)
    else:
        print(output.decode("ascii"), end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, OSError, RecursionError, TypeError, ValueError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
