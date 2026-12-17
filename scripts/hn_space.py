"""Construct or check the specifications in Finite unit-distance graphs
of chromatic number nine in Euclidean three-space, Corollary 2 and §12.

An optional candidate uses the format of hn_sparse with one extra integer
vertical_denominator. Each vertical index j represents j / vertical_denominator.
No operation in a candidate test needs the full graph bound.
"""
import argparse
from fractions import Fraction as F
from itertools import count
import json
from math import ceil, factorial, floor, gcd, isqrt
from pathlib import Path

from hn_radicals import exact_subset, read, replay
from hn_sparse import decode
from hn_transfer import array, entries
from hn_witness import integer, require


W = F(1011, 512)
# Columns a,d,r, t/log(2) (None denotes t=1/20), s in (57).
ROWS = (
    (F(19, 16), F(5, 2), F(17, 1024), 7, F(1, 64)),
    (F(61, 8), F(16), F(1025, 1024), 1, F(1)),
    (F(960), F(2048), 19*W/20, None, F(15, 8)),
)


def parameters(k):
    require(integer(k) in (7, 8), "spatial theorem needs seven or eight labels")
    return (4, 160) if k == 7 else (9, 384)


def capped(level, x, b):
    """Return min(b,F_level(x)). All arguments and results are integers."""
    require(0 <= integer(level) <= 9 and integer(x) >= 2 and integer(b) >= 2,
            "hierarchy domain")
    if x >= b:
        return b
    if level == 0:
        return b if x >= (b-1).bit_length() else 1 << x
    steps = x
    while steps and x < b:
        x = capped(level-1, x, b)
        steps -= 1
    return x


def analytic_checks():
    """Constants from the sphere projection bounds and positive-width strip."""
    # Near/far splitting at 2H, normalized height density 1/2.
    require(4**2 >= 4*3 and 4+4 <= 8 <= 3**2, "two-step kernel")
    # Latitude: the near and far bounds are 3H and 2H.
    require(2*(3+2) <= 4**2 and F(20, 4)+30 <= 40, "latitude")
    require((1+1152*2**20)*F(1, 2**34)+F(8, 2**6) <= 1, "cap selection")
    require(F(1, 32)-F(1, 2**10) > F(1, 64), "reservations")
    require(64*(F(21, 2**20)+F(1, 2**10)) < 1, "joint rounding")
    for k in (7, 8):
        require(F(16*(2+2*k+6), 4096) < 1, "doubled spatial cutoff")
    # beta = 256a. Bound the derivative on P >= P0/2.
    derivative = 3*(3+3+6)+2*(8+8)
    require(derivative == 68 and 2*derivative <= 256, "displaced determinant")
    require(2*derivative**2 <= 256**2 and (F(4, 3)**3)*4 <= 4**2,
            "inverse root and integral")
    require(1024//16 == 64 and 4*16+5+128 <= 256 and 4*256 == 32**2,
            "strip product error")
    require(5+1-40 == -34, "fourth-root exponent")
    require(F(1, 2**34)+F(32, 2**16)+F(36, 1024) < 1, "pair average")


def schedule_check(k):
    """Verify the finite arithmetic at the outer rows of the majorants."""
    level, exponent = parameters(k)
    increments = ((F(1, 16)**3)**2 / 2**42)**2, ((F(1, 2**80)**2) / 2**20)**2
    require(increments == (F(1, 2**132), F(1, 2**360)), "initial increments")
    L, cost = k*2**30+1, 2**20
    rows = [increments[0]] if k == 7 else [*increments, increments[0]]
    iterations = cost*(sum(ceil(1/x)+3 for x in rows)+L+2)
    require(iterations < 2**exponent, "outer iteration bound")
    require(max(4, 0 if k == 7 else 6+1+2) == level, "depth")
    require(F(1, 16)+F(1, 32) == F(3, 32), "grid mass lost")
    require(F(2)-F(3, 32)-F(5, 4) == F(21, 32), "local margin")
    require(F(12, 3*2**16) <= F(1, 128) and F(1, 4)-F(1, 128) == F(31, 128),
            "radial margin")
    require(F(5, 4)-F(1, 4) == 1 and F(3, 32) < 1, "normalized gap")
    return iterations


def sampling_checks(rows=ROWS):
    """Rational bounds on the exponents and the loss after deletion."""
    log2_upper = F(347, 500)
    require(sum(log2_upper**j/factorial(j) for j in range(5)) > 2, "log 2")
    rate = F(223, 100)
    require(W == 2-F(104, 4096), "mean")
    require((rate-F(16, 15)*3*log2_upper)*2**16 > 2, "union bound")
    require(F(7*2**32*2**16, 15*4096**2) > 3, "total edge count")
    require(F(1, 64)-F(1, 8192)-F(1, 65) > F(1, 2**14), "degree tail")
    require(2**(32-14) > 15+32, "Markov loss at the first exponent")
    result = []
    for a, d, r, m, s in rows:
        require(1 <= a <= 2**16 and 1 <= d and 0 < s < 2, "row range")
        require(all(2**32 % c.denominator == 0 for c in (a, d)), "integrality")
        require(65*a/31 <= d, "expected degree")
        if m is None:
            t = F(1, 20)
            exponent = a*((t-t*t/2)*W-t*r)
        else:
            require(integer(m) > 0, "tilt")
            exponent = a*((1-F(1, 2**m))*W-m*log2_upper*r)
        require(exponent > rate, "lower tail")
        fraction = (4096*r-1)/4097
        require(fraction > s, "trimmed fraction")
        result.append({
            "q_over_U": str(a), "degree_bound_over_U": str(d),
            "tilt": "1/20" if m is None else f"{m}*log(2)",
            "r": str(r), "lower_bound_on_rate": str(exponent),
            "fraction_after_deletion_times_U_at_least": str(fraction),
            "claimed_fraction_times_U": str(s),
        })
    return result


def specification(k):
    level, exponent = parameters(k)
    analytic_checks()
    return {
        "dimension": 3, "excluded_colors": k, "critical_chromatic_number": k+1,
        "hierarchy": "F(0,x)=2^x. F(i+1,x) iterates F(i,.) x times from x.",
        "U": f"F({level},2^{exponent})",
        "outer_iteration_bound": schedule_check(k),
        "periodic_conflict_lower_bound": "2/U",
        "grid": {"p": "2^18 U^2", "T": "ceil(sqrt(12288 U^2))", "N": "p T"},
        "certificate": {
            "location": "space.pdf section 11, equations (47)-(53)",
            "sites": "{j/p : j=0,...,N-1}^3", "gap": "1/U",
            "unit_coefficient": "(k-1)W/k", "retained_mass_W": ["1-3/(32U)", "1"],
            "local_margin_at_least": "21/(32U)", "radial_margin_at_least": "31/(128U)",
            "normalized_gap": "1/(U W)", "ceiling_reciprocal": "U",
        },
        "graph": {
            "coordinates": "space.pdf section 12, equations (54)-(55), one shared list",
            "H": "(65584+U)^(2^23)", "Z": "16 H",
            "vertices": "2^(2^Z)", "coordinate_degree": "2^Z",
            "height_and_dyadic_endpoint_data": "2^(2^Z)",
            "common_bound": f"F({level},2^{exponent}+1)",
            "simple_graph_choices": sampling_checks(),
            "enumeration": "Take first_witness(k,row) for row 1, 2 or 3.",
            "critical_graph": "Add every unit pair and delete vertices preserving the obstruction.",
        },
    }


class NodeLimit(RuntimeError):
    """A stopped search is inconclusive."""


def counterexample(n, edges, k, target, max_nodes=None):
    """Find an assignment with fewer than target agreements, or exhaust the tree.

    Edges are assumed checked, distinct and loopless. Vertex choice depends
    only on equality of labels, so one fresh name suffices at every node.
    """
    require(n >= 0 and k >= 1 and target >= 1, "colouring parameters")
    neighbours = [set() for _ in range(n)]
    for x, y in edges:
        neighbours[x].add(y)
        neighbours[y].add(x)
    stack = [([-1]*n, 0, 0)]
    nodes = 0
    while stack:
        colors, used, cost = stack.pop()
        nodes += 1
        if max_nodes is not None and nodes > max_nodes:
            raise NodeLimit("colouring node limit reached")
        free = [i for i in range(n) if colors[i] == -1]
        if not free:
            return colors
        seen = {i: [colors[j] for j in neighbours[i] if colors[j] >= 0]
                for i in free}
        i = max(free, key=lambda v: (len(set(seen[v])), len(neighbours[v]), -v))
        for label in reversed(range(min(k, used+1))):
            new_cost = cost + seen[i].count(label)
            if new_cost < target:
                assignment = colors.copy()
                assignment[i] = label
                stack.append((assignment, max(used, label+1), new_cost))
    return None


def critical_core(n, unit_pairs, k, max_nodes=None):
    """Return original indices and a proper (k+1)-colouring in that order."""
    keep = list(range(n))

    def coloring(vertices):
        pos = {v: j for j, v in enumerate(vertices)}
        edges = [(pos[i], pos[j]) for i, j in unit_pairs if i in pos and j in pos]
        return counterexample(len(vertices), edges, k, 1, max_nodes)

    require(coloring(keep) is None, "induced graph is colourable")
    for v in range(n):
        smaller = [x for x in keep if x != v]
        if coloring(smaller) is None:
            keep = smaller
    colors = coloring(keep[1:])
    require(colors is not None, "deletion failed")
    return {"indices": keep, "chromatic_number": k+1, "coloring": [k, *colors]}


def normalize(candidate):
    require(type(candidate) is dict and set(candidate) ==
            {"coordinates", "edges", "vertical_denominator"}, "candidate format")
    r = integer(candidate["vertical_denominator"])
    require(r > 0 and r & (r-1) == 0, "vertical denominator")
    coords, edges = candidate["coordinates"], array(candidate["edges"])
    require(type(coords) is dict and set(coords) == {"denominator", "triples", "points"},
            "coordinate fields")
    points, triples = array(coords["points"]), array(coords["triples"])
    require(len(points) >= 2 and edges, "empty candidate")
    b = max(2, len(triples), 2*len(edges), abs(integer(coords["denominator"])).bit_length())
    for m, a, c in entries(triples):
        b = max(b, *(abs(integer(x)).bit_length() for x in (m, a, c)))
    levels = []
    for point in points:
        require(type(point) is dict and set(point) == {"levels", "terms"}, "point format")
        j, = array(point["levels"])
        require(integer(j) >= 0, "negative level")
        levels.append(j)
        for index, a, c in entries(point["terms"]):
            require(integer(index) >= 0, "monomial index")
            b = max(b, abs(integer(a)).bit_length(), abs(integer(c)).bit_length())
    g = gcd(r, *levels)
    r //= g
    points = [dict(p, levels=[j//g]) for p, j in zip(points, levels)]
    b = max(b, r, max(levels)//g)
    return dict(coords, points=points), r, edges, b


def verify_at(k, row, candidate, value, max_nodes=None):
    """Check (60) using a callback value(b) = min(b,U)."""
    require(1 <= integer(row) <= 3, "row")
    if max_nodes is not None:
        require(integer(max_nodes) > 0, "node bound")
    _, d, _, _, s = ROWS[row-1]
    coords, r, edges, b = normalize(candidate)
    n, v = len(coords["points"]), value(b)
    require(2 <= integer(v) <= b, "capped value")
    require(r <= 2**18*v*v, "vertical denominator too large")
    T = 1+isqrt(12288*v*v-1)
    spec = {"dimension": 3, "excluded_colors": k, "bound": {"X": 65584+v},
            "grid": {"p": r, "N": r*T}}
    induced = exact_subset(spec, coords, max_nodes=0, max_vertices=n,
                           max_roots=2*len(coords["triples"]))
    units = set(map(tuple, induced["edges"]))
    degrees = [0]*n
    prev = (-1, -1)
    for i, j in entries(edges):
        pair = (integer(i), integer(j))
        require(prev < pair and pair in units, "edge order, repetition or nonunit pair")
        prev = pair
        degrees[i] += 1
        degrees[j] += 1
    require(max(degrees) <= floor(d*v), "degree bound")
    target = ceil(s*len(edges)/v)
    require(counterexample(n, edges, k, target, max_nodes) is None, "conflict bound fails")
    return {"coordinates": coords, "vertical_denominator": r, "edges": edges,
            "row": row, "maximum_degree": max(degrees),
            "monochromatic_edges_at_least": target,
            "critical_graph": critical_core(n, units, k, max_nodes)}


def verify(k, row, candidate, max_nodes=None):
    level, exponent = parameters(k)
    return verify_at(k, row, candidate, lambda b: capped(level, 2**exponent, b), max_nodes)


def first_witness(k, row=1, start=1, stop=None, max_nodes=None):
    """Search [start,stop). With no cutoffs and start 1, §12 gives termination
    in the unbounded integer model. A bounded interval may return None.
    """
    parameters(k)
    require(1 <= integer(row) <= 3, "row")
    require(integer(start) >= 1 and (stop is None or integer(stop) >= start), "code range")
    if max_nodes is not None:
        require(integer(max_nodes) > 0, "node bound")
    for code in (count(start) if stop is None else range(start, stop)):
        r = code & -code
        payload = (code//r)//2
        try:
            candidate = decode(payload, 3)
            if len(candidate["coordinates"]["points"]) <= k:
                continue
            candidate["vertical_denominator"] = r
            answer = verify(k, row, candidate, max_nodes)
        except ValueError:
            continue
        return {"code": code, "witness": answer}
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k", type=int, choices=(7, 8))
    parser.add_argument("--row", type=int, choices=(1, 2, 3), default=1)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--candidate", type=Path)
    mode.add_argument("--codes", nargs=2, type=int, metavar=("START", "STOP"))
    parser.add_argument("--max-nodes", type=int, default=2_000_000,
                        help="limit per colouring test")
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    try:
        record = specification(args.k)
        if args.candidate:
            record["checked"] = verify(args.k, args.row, read(args.candidate), args.max_nodes)
        if args.codes:
            result = first_witness(args.k, args.row, *args.codes, max_nodes=args.max_nodes)
            record["search"] = {"range": args.codes, "row": args.row, "result": result}
        if args.replay:
            replay(record, read(args.replay))
            print("Verified", args.replay.name, "U =", record["U"],
                  "and three degree and conflict estimates")
        else:
            print(json.dumps(record, indent=2, ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError, ArithmeticError, NodeLimit) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
