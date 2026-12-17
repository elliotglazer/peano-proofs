"""Stream the universal graph in hn_extract; the first rows are a sample only.

A row has a primitive common denominator and a sorted list of nonzero blocks.
Each block is a positive squarefree integer followed by the coefficients
multiplying its square root on each axis. Edges are reported at their later end.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations, islice
import json
from math import gcd, isqrt, lcm
from pathlib import Path

from hn_coordinates import describe
from hn_extract import compile_certificate, domain, lg, within
from hn_programs import require
from hn_read import accumulate, check_scalar, clean, difference
from hn_reflection import classes
from hn_unit import integer


def shell(length, total):
    """All length-tuples of integers with l1 norm total."""
    if not total:
        yield (0,)*length
    elif length:
        for a in range(-total, total+1):
            for rest in shell(length-1, total-abs(a)):
                yield (a,)+rest


def bases(spec, stage):
    d = spec["dimension"]
    if d > 2:
        yield (1, 2) if d < 5 else (1,)
        return
    high = stage**2
    if not within(high, spec["radicand_limit"]):
        high = 1 << spec["radicand_limit"]["top"]
    # Square factors, repetitions and ones may be dropped. Using the
    # original integers as generators is harmless and avoids factoring a range.
    found = set()
    for size in range(min(high-1, stage, spec["radicands"])+1):
        for generators in combinations(range(2, high+1), size):
            basis = tuple(sorted(classes(generators, isqrt(high)+1)))
            if basis not in found:
                found.add(basis)
                yield basis


def stages(spec, h):
    d, bound = spec["dimension"], spec["coefficient_limit"]
    if d == 2:
        # h <= 2^(radicands+1) C. The displayed bound is itself a power of two.
        return lg(h) <= spec["radicands"]+1+bound["top"]
    length = d*(2 if d < 5 else 1)
    return within((h+length-1)//length, bound)


def vertices(spec):
    """Every vertex once, also for the union of different planar fields."""
    d = spec["dimension"]
    seen = set()
    h = 1
    while stages(spec, h):
        for basis in bases(spec, h):
            for q in range(1, h+1):
                den = lcm(q, spec["grid"]) if d == 2 else q
                if not within(den, spec["denominator_limit"]):
                    continue
                for norm in range(h+1):
                    if d != 2 and max(q, norm) < h:
                        continue
                    for row in shell(len(basis)*d, norm):
                        if gcd(q, *row) != 1 or not within(max(map(abs, row))*(den//q),
                                                          spec["coefficient_limit"]):
                            continue
                        blocks = tuple((a,)+row[i*d:(i+1)*d] for i, a in enumerate(basis)
                                       if any(row[i*d:(i+1)*d]))
                        key = (q, blocks)
                        if d == 2:
                            if key in seen:
                                continue
                            seen.add(key)
                        yield key
        h += 1


def step(x, y):
    square = {}
    for a, b in zip(x, y, strict=True):
        z = difference(a, b)
        accumulate(square, z, z)
    require(clean(square), "duplicate point")
    return clean(square) == {1: 1}


def stream(spec, degree=64):
    """Emit exact points, root data and all edges to preceding points."""
    d = spec["dimension"]
    points = []
    for q, blocks in vertices(spec):
        point, algebraic = [], []
        for j in range(1, d+1):
            terms = {row[0]: row[j] for row in blocks if row[j]}
            scalar = {a: Q(b, q) for a, b in terms.items()}
            entry = describe(q, terms, degree)
            check_scalar(scalar, entry)
            limit = spec["height_and_endpoints"]
            require(all(within(t, limit) for t in entry["polynomial"]+entry["dyadic"]),
                    "coordinate size")
            point.append(scalar)
            algebraic.append(entry)
        neighbors = [j for j, p in enumerate(points) if step(p, point)]
        yield {"index": len(points), "denominator": q, "blocks": blocks,
               "algebraic_coordinates": algebraic, "earlier_neighbours": neighbors}
        points.append(point)


def plane_five():
    # The quantitative input is the paper theorem. Obtain every size used
    # in the iterator from the same integer formulas as for the small examples.
    b = 66+4*259025
    spec = domain(2, 1 << 259025)
    top = 41+4*b+2*lg(b)
    require(spec["order"]["twos"] == 2 and spec["order"]["top"] < (1 << top)
            and top == 4144745, "planar exponent")
    summary = {"premise": "Angular bands, Theorem 1 (paper proof)",
               "dimension": 2, "k": 5, "log2_u": 259025,
               "order_strictly_below": {"twos": 3, "top": top}}
    return spec, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="a finite Fourier or graph certificate")
    source.add_argument("--plane-five", action="store_true", help="use the planar paper theorem")
    parser.add_argument("--count", type=int, default=16, help="number of rows to request")
    parser.add_argument("--degree", type=int, default=64, help="degree limit for the polynomial routine")
    args = parser.parse_args()
    integer(args.count)
    integer(args.degree)
    if args.plane_five:
        spec, premise = plane_five()
    else:
        spec = compile_certificate(args.input.read_bytes())
        premise = {k: spec[k] for k in ("input_sha256", "dimension", "k", "normalised_gap", "order")}
    print(json.dumps({"prefix_length_requested": args.count, **premise}, sort_keys=True))
    for row in islice(stream(spec, args.degree), args.count):
        print(json.dumps(row, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, OSError, RecursionError, TypeError, ValueError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
