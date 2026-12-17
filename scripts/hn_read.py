"""Check the finite graph in an hn_extract report without redoing the search.

This verifies the explicit points, polynomial data, every edge, and the
chromatic number. It does not certify other statements in the report.
"""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import gcd, isqrt
from pathlib import Path

from hn_programs import array, fields, parse_input, require
import hn_unit as check
from hn_witness import sturm


@lru_cache(maxsize=4096)
def squarefree(a):
    check.integer(a)
    require(all(a % (i*i) for i in range(2, isqrt(a)+1)), "nonsquarefree index")
    return a


def clean(p):
    return {k: v for k, v in p.items() if v}


def difference(x, y):
    return clean({a: x.get(a, 0)-y.get(a, 0) for a in x.keys() | y.keys()})


def accumulate(z, x, y):
    for a, u in x.items():
        for b, v in y.items():
            c = gcd(a, b)
            r = a*b//(c*c)
            z[r] = z.get(r, 0)+u*v*c


def sign(z):
    if not z:
        return 0
    # The radicals are distinct positive squarefree integers. Their square
    # roots are Q-linearly independent, so this refinement terminates.
    shift = 1
    while True:
        v = sum(q*isqrt(a << (2*shift)) for a, q in z.items())
        err = sum(map(abs, z.values()))
        if abs(v) > err:
            return 1 if v > 0 else -1
        shift *= 2


def check_scalar(x, description):
    fields(description, "polynomial", "dyadic")
    poly = description["polynomial"]
    require(type(poly) is list and len(poly) >= 2 and poly[-1] and
            all(type(n) is int for n in poly), "integral polynomial")
    lo, hi, q = check.vector(description["dyadic"], 3)
    require(lo < hi and q > 0 and q & (q-1) == 0, "dyadic endpoints")
    a, b = Q(lo, q), Q(hi, q)
    require(sign(difference(x, {1: a})) == 1 and sign(difference(x, {1: b})) == -1,
            "interval misses the coordinate")
    require(sturm(tuple(map(Q, poly)), a, b) == 1, "interval does not isolate a root")
    value = {}
    for t in reversed(poly):
        y = {1: t}
        accumulate(y, value, x)
        value = clean(y)
    require(not value, "polynomial does not vanish")


def expand(d, raw):
    if d != 2:
        require(type(raw) is list, "missing points")
        out = []
        for v in raw:
            den, *coords = check.vector(v, 1+2*d)
            check.integer(den)
            require(d < 5 or not any(coords[d:]), "nonrational point")
            out.append([clean({1: Q(a, den), 2: Q(b, den)})
                        for a, b in zip(coords[:d], coords[d:], strict=True)])
        return out
    fields(raw, "denominator", "radicands", "points")
    den = check.integer(raw["denominator"])
    out = []
    for v in raw["points"]:
        fields(v, "terms", "levels")
        require(v["levels"] == [], "nonplanar data")
        x, y = {}, {}
        for term in v["terms"]:
            r, a, b = check.vector(term, 3)
            require(squarefree(r) not in x, "repeated radical")
            x[r], y[r] = Q(a, den), Q(b, den)
        out.append([clean(x), clean(y)])
    return out


def expand_proof(obj):
    d, den = obj["dimension"], obj["denominator"]
    roots = (1, 3, 11, 33) if d == 2 else (1, 2)
    return [[clean({a: Q(v[i*d+j], den) for i, a in enumerate(roots)}) for j in range(d)]
            for v in obj["points"]]


def unit_edges(points):
    edges = []
    for j, pt in enumerate(points):
        for i in range(j):
            square = {}
            for x, y in zip(points[i], pt, strict=True):
                diff = difference(x, y)
                accumulate(square, diff, diff)
            require(clean(square), "coincident points")
            if clean(square) == {1: 1}:
                edges.append((i, j))
    return edges


def verify(report):
    d = check.integer(report["dimension"], 2)
    k = check.integer(report["k"])
    require(("discovery" in report) != ("expanded" in report), "one explicit graph required")
    if "expanded" in report:
        part = report["expanded"]
        proof = part["proof"]
        result = check.check(proof)
        require(result["dimension"] == d and result["k"] == k, "different dimensions or labels")
        points = expand_proof(proof)
        offered = part["unit_pairs"]
        proper = proof["proper"]
    else:
        part = report["discovery"]
        require("tree" in part, "no obstruction in the sample")
        points = expand(d, part["coordinates"])
        offered = part["edges"]
        proper = part["proper"]
        require(check.integer(part["chromatic_number"]) == k+1, "wrong conclusion")
    n = check.integer(len(points))
    data = array(part["algebraic_coordinates"], n)
    for row, descriptions in zip(points, data, strict=True):
        for x, description in zip(row, array(descriptions, d), strict=True):
            check_scalar(x, description)
    edges = unit_edges(points)
    claimed = [tuple(check.vector(pair, 2)) for pair in array(offered, len(edges))]
    require(edges == sorted(claimed, key=lambda e: (e[1], e[0])), "edge list mismatch")
    check.labels(proper, n, k+1)
    require(all(proper[i] != proper[j] for i, j in edges), "upper colouring")
    if "discovery" in report:
        check.lower(n, k, edges, [1]*len(edges), 1, part["tree"])
    else:
        check.lower(n, k, edges, proof["penalties"], proof["threshold"], proof["tree"])
    degree = [0]*n
    for i, j in edges:
        degree[i] += 1
        degree[j] += 1
    require(check.integer(part["max_degree"]) == max(degree), "degree mismatch")
    return {"dimension": d, "vertices": n, "edges": len(edges), "degree": max(degree),
            "polynomials": n*d, "chromatic_number": k+1}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("reports", type=Path, nargs="+")
    for path in cli.parse_args().reports:
        print(json.dumps(verify(parse_input(path.read_text(encoding="utf8"))), sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, OSError, RecursionError, TypeError, ValueError) as exc:
        raise SystemExit(f"check stopped: {exc}") from None
