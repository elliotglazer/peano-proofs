"""Integer box tests for Local packing and the density of monochromatic unit pairs.

Compute one displacement weight by rational arithmetic, check a sparse
certificate, or return the symbolic parameters for the planar application.
Python 3.11+, standard library. No floating point or stored program input.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from math import isqrt
from pathlib import Path

import hn_reflection
from hn_programs import fields, parse_input
from hn_witness import integer, require


ENERGY_EXPONENT = 4_187_011_257


def in_shell(p, w):
    """Test |norm(w) - p| <= sqrt(d), including both endpoints."""
    d = len(w)
    require(integer(p) > 0 and p*p > d >= 2, "invalid shell")
    squared = sum(integer(x)**2 for x in w)
    return (all(abs(x) <= p for x in w)
            and (squared-p*p-d)**2 <= 4*d*p*p)


def precision(p, denominator):
    require(integer(p) >= 2 and integer(denominator) >= 1, "invalid precision parameters")
    return (2**20*denominator*(p+1)**2 - 1).bit_length()


def root(v, bits):
    require(Q(0) <= v <= 1, "radical outside [0,1]")
    return Q(isqrt((v.numerator << (2*bits))//v.denominator), 1 << bits)


def small_angle(v, bits):
    """Truncated arcsin(sqrt(v)), for rational v in [0,1/2]."""
    require(0 <= v <= Q(1, 2) and integer(bits) > 0, "inverse sine domain")
    term, total = Q(1), Q(0)
    for j in range(bits):
        total += term/(2*j+1)
        term *= v*(2*j+1)/(2*j+2)
    return root(v, bits)*total


def intervals(p, a, b):
    """Yield exact endpoints in v=sin^2(t) and two affine factors."""
    def pieces(x):
        if x:
            yield x-1, x, 1-x, p
        if x < p:
            yield x, x+1, 1+x, -p
    for x0, x1, A, B in pieces(a):
        for y0, y1, C, F in pieces(b):
            low = max(p*p-x1*x1, y0*y0)
            high = min(p*p-x0*x0, y1*y1)
            if low < high:
                yield Q(low, p*p), Q(high, p*p), A, B, C, F


def approximate(p, x, y, denominator, extra_bits=0):
    """A rational b within 1/(4*denominator) of the angular mass."""
    bits = precision(p, denominator) + integer(extra_bits)
    require(extra_bits >= 0, "negative extra precision")
    a, b = abs(integer(x)), abs(integer(y))
    if not in_shell(p, (a, b)):
        return Q(0)
    pi = 6*small_angle(Q(1, 4), bits)

    def primitive(v, A, B, C, F):
        angle = (small_angle(v, bits) if 2*v <= 1 else
                 pi/2-small_angle(1-v, bits))
        return (A*C*angle + B*C*root(v, bits) - A*F*root(1-v, bits)
                + Q(B*F, 2)*v)

    area = Q(0)
    for low, high, *coeff in intervals(p, a, b):
        area += primitive(high, *coeff) - primitive(low, *coeff)
    return (2**((a == 0)+(b == 0)))*area/(2*pi)


def coefficient(u, x, y):
    require(integer(u) > 0, "nonpositive u")
    p = (2**25)*u*u
    denominator = (2**22)*p*u
    b = approximate(p, x, y, denominator)
    value = max(0, (denominator*b)//1-1)
    require(0 <= value <= 2**23*u, "coefficient bound")
    return {"u": u, "p": p, "D": denominator, "h": 8192*p, "step": [x, y],
            "m": value, "bits": precision(p, denominator)}


def planar():
    """Store exponents only. No attempt to materialize 2**ENERGY_EXPONENT."""
    t = ENERGY_EXPONENT + 26
    p, h, D = 25+2*t, 38+2*t, 47+3*t
    b = 66+4*t
    log_z_bound = 41+4*b+2*(b-1).bit_length()
    return {
        "source": "Local packing, Theorem 1 and Corollaries 2 and 8",
        "scope": "symbolic generator with a paper proof of the labelling inequality",
        "dimension": 2, "excluded_colours": 5,
        "log2": {
            "reciprocal_energy_bound": ENERGY_EXPONENT,
            "u": t, "p": p, "D": D, "h": h, "sites": 2*h,
            "coefficient_upper": t+23, "matrix_denominator_upper": D+2*h,
            "B": b, "precision_denominator": 20+D+2*p+1,
        },
        "integer_test": {
            "displacements": "integer pairs w in [-p,p]^2 with (|w|^2-p^2-2)^2 <= 8p^2",
            "weight": "coefficient(u, w[0], w[1])['m']",
            "sites": "I = {0,...,h-1}^2",
            "cost": "sum m_w times agreeing ordered pairs x,x+w in I, divided by D*h^2",
            "cost_strictly_above": "(1-29/2^20)/u",
            "threshold": "253/(256u)",
        },
        "graph": {
            "Z": "2^41 B^4 (log2 B)^2", "log2_Z_strict_upper": log_z_bound,
            "order_height_and_isolation": "2^(2^Z)",
            "individual_and_one_box_field_degree": "2^Z",
            "selected_edges_maximum_degree": "6u",
            "selected_edges_conflict_fraction_strictly_above": "1/(16u)",
            "induced_chromatic_number": 6,
            "construction": "Reflection parity, section 8.4, one box and minimal deletion",
        },
    }


def verify(raw, limit=2_000_000):
    """Sparse extension at the end of section 8.1, with arbitrary pair weights."""
    data = parse_input(raw.decode("utf8"))
    fields(data, "dimension", "colours", "u", "points", "edges")
    d, k, u = map(integer, (data["dimension"], data["colours"], data["u"]))
    points, edges = data["points"], data["edges"]
    require(d >= 2 and k >= 1 and u >= 1, "dimension, colours or u")
    require(type(points) is list and len(points) >= 2, "missing vertices")
    p = 1 << (2**24*d*u*u-1).bit_length()
    N = p*(1+isqrt(128**2*d*u*u-1))
    for point in points:
        require(type(point) is list and len(point) == d and
                all(0 <= integer(x) < N for x in point), "site outside the grid")
    require(len(set(map(tuple, points))) == len(points), "repeated site")
    require(type(edges) is list and edges, "missing pairs")
    pairs, mass = set(), 0
    for edge in edges:
        require(type(edge) is list and len(edge) == 3, "edge format")
        i, j, w = map(integer, edge)
        require(0 <= i < j < len(points) and w > 0 and (i, j) not in pairs,
                "ordered indices, distinct pairs and positive mass required")
        pairs.add((i, j))
        delta = tuple(b-a for a, b in zip(points[i], points[j], strict=True))
        require(in_shell(p, delta), "pair outside the shell")
        mass += w

    # All costs are invariant under a global colour permutation.
    # Fix the first label, retaining all equality patterns.
    count = k**(len(points)-1)
    require(count <= integer(limit), "assignment limit")
    if k == 1:
        least = mass
    else:
        least = mass
        for word in product(range(k), repeat=len(points)-1):
            c = (0,)+word
            score = sum(w for i, j, w in edges if c[i] == c[j])
            require(256*u*score >= 253*mass, "labelling below the threshold")
            least = min(least, score)
    gap = Q(least, mass)
    require(gap >= Q(253, 256*u), "insufficient minimum")
    # Only the graph bound depends on the parameters of the transfer.
    graph = hn_reflection.parameters(d, k, Q(1), Q(1, u), Q(0))["graph"]
    return {"dimension": d, "excluded_colours": k, "u": u, "p": p, "N": N,
            "input_sha256": sha256(raw).hexdigest(),
            "box": {"scope": "sparse weighted pairs, section 8.1",
                    "sites": len(points), "pairs": len(edges), "weight_sum": mass,
                    "assignments_with_first_label_fixed": count,
                    "minimum": str(gap), "threshold": str(Q(253, 256*u)),
                    "periodic_lower": str(gap-Q(1, 2048*u))},
            "graph": graph}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--planar", action="store_true", help="symbolic bounds for five colours")
    mode.add_argument("--weight", type=int, nargs=3, metavar=("U", "X", "Y"),
                      help="one integer coefficient, with literal positive integer U")
    mode.add_argument("--verify", type=Path, help="sparse box test with integer weights")
    parser.add_argument("--limit", type=int, default=2_000_000, help="assignment limit")
    parser.add_argument("--example", action="store_true",
                        help="also test a small subgraph for dimensions and palettes (2,3), (3,4)")
    out = parser.add_mutually_exclusive_group()
    out.add_argument("--output", type=Path, help="write a fresh JSON file")
    out.add_argument("--replay", type=Path, help="check against a saved JSON file")
    args = parser.parse_args()
    require(not args.example or args.verify, "--example needs --verify")
    if args.planar:
        result = planar()
    elif args.weight:
        result = coefficient(*args.weight)
    else:
        result = verify(args.verify.read_bytes(), args.limit)
        if args.example:
            subset = hn_reflection.exact_subset(result, hn_reflection.example(result))
            require(subset.get("chromatic_number") == result["excluded_colours"]+1,
                    "example did not verify")
            result["subset"] = subset

    text = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)+"\n"
    if args.output:
        with args.output.open("x", encoding="ascii", newline="\n") as handle:
            handle.write(text)
        print("Wrote", args.output)
    elif args.replay:
        require(text.encode("ascii") == args.replay.read_bytes(), "different replay")
        print("Verified", args.replay.name, sha256(text.encode("ascii")).hexdigest())
    else:
        print(text, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, OSError, ValueError, TypeError, KeyError, RecursionError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
