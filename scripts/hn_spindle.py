"""Check an entire labelled unit-distance witness over Q(sqrt(2), sqrt(23))."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path

from hn_labelled import natural, verify
from hn_programs import array, fields, parse_input, rat, require

DATA = Path(__file__).resolve().parents[1] / "research" / "hn-labelled"
BASIS = (1, 2, 23, 46)
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def load(name):
    return parse_input((DATA / (name + ".json")).read_text(encoding="utf8"))


def coord(terms):
    require(type(terms) is dict and set(terms) <= {str(r) for r in BASIS}, "radicand")
    return tuple(rat(terms.get(str(r), 0)) for r in BASIS)


def squared(x, y):
    result = [Q(0)] * 4
    for u, v in zip(x, y, strict=True):
        delta = [a-b for a, b in zip(u, v, strict=True)]
        for i, a in enumerate(delta):
            for j, b in enumerate(delta):
                result[i ^ j] += a * b * gcd(BASIS[i], BASIS[j])
    return tuple(result)


def proper(colours, edges):
    return all(colours[i] != colours[j] for i, j in edges)


def check(data, rules):
    fields(data, "vertices", "edges", "classes", "five_colouring")
    points = [[coord(a) for a in array(v, 3)] for v in array(data["vertices"], 8)]
    edges = []
    for i, j in combinations(range(len(points)), 2):
        d = squared(points[i], points[j])
        require(d != ZERO, "coincident vertices")
        if d == ONE:
            edges.append((i, j))
    require([tuple(natural(a) for a in array(e, 2)) for e in array(data["edges"], 18)]
            == edges, "induced edges")
    colours = [natural(c) for c in array(data["five_colouring"], len(points))]
    require(set(colours) == set(range(5)) and proper(colours, edges), "five colours")
    count = 0
    for trial in product(range(4), repeat=len(points)):
        require(not proper(trial, edges), "four-colourable")
        count += 1

    # Project the allowed relation from the verified pair test, in both orders.
    report = verify(rules)
    require(report["dimension"] == 3 and rules["means"] == "*", "wrong problem")
    classes = [natural(x) for x in array(data["classes"], report["colours"])]
    require(set(classes) == set(range(4)), "classes")
    pair, = array(rules["patterns"], 1)
    a, b = pair["sites"]
    require(sum((rat(x)-rat(y))**2 for x, y in zip(a, b, strict=True)) == 1,
            "wrong length")
    require(pair["allowed"] != "*", "unrestricted labels")
    expected = {(i, j) for i, x in enumerate(classes)
                for j, y in enumerate(classes) if x != y}
    require(set(map(tuple, pair["allowed"])) == expected, "relation")
    return len(points), len(edges), count, len(expected)


if __name__ == "__main__":
    print("Vertices, induced edges, failed four-colourings, allowed ordered pairs:",
          *check(load("spindle"), load("twins")))
