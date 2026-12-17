"""Check exact finite unit graphs and their optimal monochromatic weight.

Only the Python 3.11+ standard library is used. No search program, approximation
to an algebraic number, claimed edge list or optimization package is trusted.
"""

import argparse
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def parse(raw):
    return json.loads(raw.decode("utf8"), object_pairs_hook=unique)


def integer(n, low=1):
    require(type(n) is int and n >= low, "expected an integer in range")
    return n


def vector(v, n):
    require(type(v) is list and len(v) == n and all(type(x) is int for x in v),
            "expected vector of integers")
    return v


def labels(v, n, palette):
    require(all(0 <= a < palette for a in vector(v, n)), "colour outside palette")
    return v


def unit(d, den, row, other):
    """Use 1, sqrt(3), sqrt(11), sqrt(33) for the planar examples and
    1, sqrt(2) in higher dimensions. Coordinates are in blocks by radical.
    """
    delta = [a-b for a, b in zip(row, other, strict=True)]
    if d == 2:
        # Index multiplication is xor with the repeated factors extracted.
        roots = (1, 3, 11, 33)
        square = [0]*4
        for i in range(4):
            for j in range(4):
                term = sum(delta[2*i+s]*delta[2*j+s] for s in (0, 1))
                square[i ^ j] += roots[i & j]*term
        return square == [den*den, 0, 0, 0]
    return (sum(x*x for x in delta[:d])+2*sum(x*x for x in delta[d:]) == den*den
            and sum(delta[i]*delta[i+d] for i in range(d)) == 0)


def geometry(d, den, points):
    integer(d, 2)
    integer(den)
    require(type(points) is list and points, "empty point list")
    for row in points:
        vector(row, 8 if d == 2 else 2*d)
        if d >= 5:
            require(not any(row[d:]), "rational coordinates required in d >= 5")
    require(len(set(map(tuple, points))) == len(points), "duplicate point")
    return [(i, j) for j in range(len(points)) for i in range(j)
            if unit(d, den, points[i], points[j])]


def lower(n, k, edges, penalties, target, tree):
    """Read vertex choices in preorder. Expand every affordable colour."""
    require(type(tree) is list, "expected a tree")
    stack = iter(tree)
    assigned = {}
    price = dict(zip(edges, penalties, strict=True))

    def visit(used, cost):
        require(len(assigned) < n, "complete colouring below the threshold")
        v = integer(next(stack, None), 0)
        require(v < n and v not in assigned, "invalid tree vertex")
        for colour in range(min(k, used+1)):
            new = cost + sum(price.get((min(v, x), max(v, x)), 0)
                             for x, a in assigned.items() if a == colour)
            if new < target:
                assigned[v] = colour
                visit(max(used, colour+1), new)
                del assigned[v]

    visit(0, 0)
    sentinel = object()
    require(next(stack, sentinel) is sentinel, "unused tree entries")


def upper(n, k, edges, total, target, dual):
    """Verify the dual bound on all edges, even the edges of penalty zero."""
    require(type(dual) is list, "expected a list of weighted colourings")
    mass = 0
    hits = [0]*len(edges)
    for item in dual:
        require(type(item) is list and len(item) == 2, "invalid dual entry")
        factor, word = item
        mass += integer(factor)
        labels(word, n, k)
        for e, (i, j) in enumerate(edges):
            if word[i] == word[j]:
                hits[e] += factor
    require(mass == total, "wrong dual mass")
    require(max(hits) <= target, "dual bound violated")


def simple(obj, edges, price, n, k, target, total):
    """Certify the best fraction using a uniform law on any nonempty subset."""
    if "simple" not in obj:
        if target == 1 and max(price) == 1:
            return {"simple_optimum": str(Fraction(1, total)), "simple_edges": total,
                    "extra_nodes": 0, "extra_words": 0}
        return {}
    part = obj["simple"]
    require(type(part) is dict and set(part) == {"indices", "tree", "blockers"},
            "simple certificate fields")
    indices = part["indices"]
    require(type(indices) is list and indices and
            all(integer(j, 0) < len(edges) for j in indices) and
            len(set(indices)) == len(indices), "invalid edge subset")
    selected = set(indices)
    prices = [int(j in selected) for j in range(len(edges))]
    lower(n, k, edges, prices, 1, part["tree"])
    require(type(part["blockers"]) is list, "blocker list")
    words = [word for _, word in obj["dual"]]+part["blockers"]
    required = set()
    conflicts = []
    for word in words:
        labels(word, n, k)
        bad = {e for e, (i, j) in enumerate(edges) if word[i] == word[j]}
        require(bad, "proper k-colouring in blockers")
        if len(bad) == 1:
            required.update(bad)
        else:
            conflicts.append(bad)
    require(required and required <= selected, "missing singleton conflicts")
    free = set(range(len(edges))) - required
    constraints = [bad for bad in conflicts if bad <= free]
    if len(selected) > len(required):
        for choice in combinations(sorted(free), len(selected)-1-len(required)):
            require(any(bad.isdisjoint(choice) for bad in constraints),
                    "insufficient simple obstruction")
    return {"simple_optimum": str(Fraction(1, len(selected))), "simple_edges": len(selected),
            "extra_nodes": len(part["tree"]), "extra_words": len(part["blockers"])}


def check(obj):
    fields = {"dimension", "denominator", "points", "k", "proper",
              "threshold", "penalties", "tree", "dual"}
    require(type(obj) is dict and set(obj) - {"simple"} == fields, "certificate fields")
    d, den, points = obj["dimension"], obj["denominator"], obj["points"]
    edges = geometry(d, den, points)
    require(edges, "no edges")
    n, k = len(points), integer(obj["k"])
    proper = labels(obj["proper"], n, k+1)
    require(all(proper[i] != proper[j] for i, j in edges), "improper colouring")
    price = vector(obj["penalties"], len(edges))
    target, total = integer(obj["threshold"]), sum(price)
    require(min(price) >= 0 and total >= target, "invalid penalties or threshold")
    lower(n, k, edges, price, target, obj["tree"])
    upper(n, k, edges, total, target, obj["dual"])
    extra = simple(obj, edges, price, n, k, target, total)
    return {**extra, "dimension": d, "denominator": den, "vertices": n, "edges": len(edges),
            "k": k, "chromatic_number": k+1, "optimum": str(Fraction(target, total)),
            "positive_edges": sum(a > 0 for a in price), "penalty_total": total,
            "threshold": target, "nodes": len(obj["tree"]), "words": len(obj["dual"])}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path, nargs="+", help="JSON proof files")
    cli.add_argument("--edges", action="store_true", help="also emit all unit pairs")
    args = cli.parse_args()
    for path in args.input:
        obj = parse(path.read_bytes())
        result = check(obj)
        if args.edges:
            result["pairs"] = geometry(obj["dimension"], obj["denominator"], obj["points"])
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
