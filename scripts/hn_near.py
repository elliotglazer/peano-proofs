"""Turn a rational near-unit layout into a labelled certificate and exact graph.

The uniform output is the compass specification. Optional reconstruction
tries to obtain a small exact witness. All comparisons use exact arithmetic.
See research/hadwiger-nelson-shell.md, section 5.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

from hn_compass import compass_graph, subset
from hn_transfer import entries, graph
from hn_witness import integer, rational, require


def agreement_bound(size, edges, k, threshold, limit):
    """Prove a lower bound on weighted monochromatic cost up to colour symmetry."""
    adjacency = [dict() for _ in range(size)]
    for (i, j), value in edges.items():
        adjacency[i][j] = adjacency[j][i] = value
    colors = [-1]*size
    calls = 0

    def visit(used, cost):
        nonlocal calls
        calls += 1
        require(calls <= limit, "node limit in agreement test")
        if cost >= threshold:
            return
        # Cost already incurred plus the best choice at each unassigned site
        # against fixed neighbours. Edges with both ends unassigned cost >= 0.
        options = {}
        lower = cost
        for i, c in enumerate(colors):
            if c >= 0:
                continue
            losses = [F(0)]*min(k, used+1)
            for j, w in adjacency[i].items():
                if colors[j] >= 0:
                    losses[colors[j]] += w
            lower += min(losses)
            options[i] = losses
        if lower >= threshold:
            return
        if not options:
            raise ValueError(f"agreement bound fails on {colors}")
        i = max(options, key=lambda v: (sum(x > 0 for x in options[v]), len(adjacency[v]), -v))
        # Any two unused names are equivalent even for the weighted test.
        for c, loss in enumerate(options[i]):
            if cost+loss < threshold:
                colors[i] = c
                visit(max(used, c+1), cost+loss)
                colors[i] = -1

    visit(0, F(0))
    return calls


def read_input(data, max_vertices):
    n, k = integer(data["dimension"]), integer(data["colors"])
    require(n >= 2 and k >= 2, "dimension or palette")
    points = [tuple(map(rational, row)) for row in entries(data["points"])]
    require(k < len(points) <= max_vertices, "vertex count")
    require(all(len(x) == n for x in points), "dimension mismatch")
    require(len(set(points)) == len(points), "repeated point")
    b = rational(data["agreement"])
    require(b > 0, "need positive agreement threshold")
    require(("width" in data) != ("pairs" in data), "give just one of width or pairs")
    pairs = {}
    if "width" in data:
        width = rational(data["width"])
        require(0 <= width <= F(1, 2), "shell width")
        for i, j in combinations(range(len(points)), 2):
            q = sum((a-c)**2 for a, c in zip(points[i], points[j]))
            if (1-width)**2 <= q <= (1+width)**2:
                pairs[i, j] = F(1)
    else:
        for i, j, weight in entries(data["pairs"]):
            i, j, w = integer(i), integer(j), rational(weight)
            require(0 <= i < j < len(points) and (i, j) not in pairs, "unordered pair")
            require(w > 0, "need positive weights")
            pairs[i, j] = w
    require(pairs, "empty comparison list")
    return n, k, points, b, pairs


def sqrt_ceiling(q, bits):
    den = 1 << bits
    t = isqrt(int(q*den*den))
    return F(t if t*t == q*den*den else t+1, den)


def compile_near(data, max_vertices=200, max_nodes=500000, bits=64, parallel=False, slices=False,
                 powers=False, branches=False, shared=False, chords=False):
    """Use the uniform all-frequency modulus (B2), without a Taylor grid."""
    n, k, pts, b, pairs = read_input(data, max_vertices)
    require(integer(bits) >= 1, "precision")
    W = sum(pairs.values())
    lam = F(k-1, k)
    error = F(0)
    exact = 0
    for (i, j), w in pairs.items():
        q = sum((x-y)**2 for x, y in zip(pts[i], pts[j]))
        require(F(1, 4) <= q <= 4, "distance outside modulus range")
        exact += int(q == 1)
        # |sqrt(q)-1| = |q-1|/(sqrt(q)+1) <= |q-1|.
        error += 2*lam*w*sqrt_ceiling(abs(q-1), bits)
    require(error < b, "distance error uses up the gap")
    nodes = agreement_bound(len(pts), pairs, k, b, max_nodes)
    z, g = (b+error)/2, (b-error)/2
    weight = lam*W
    rho = g/W
    grid = graph(n, k, rho)
    # This equivalent input can also be read by hn_transfer.py directly.
    radial = {
        "dimension": n, "colors": k, "constant": str(z), "unit": str(weight),
        "tests": [{"points": [list(map(str, p)) for p in pts],
                   "constant": str(W/k-b),
                   "pairs": [[i, j, str(lam*w)] for (i, j), w in pairs.items()]}],
    }
    return {
        "input_sha256": sha256(json.dumps(data, sort_keys=True, separators=(",", ":"),
                                         allow_nan=False).encode("utf-8")).hexdigest(),
        "pair_count": len(pairs), "exact_selected_pairs": exact,
        "agreement_bound": str(b), "agreement_nodes": nodes,
        "total_weight": str(W), "bits": bits, "radial_error_bound": str(error),
        "gap": str(g), "radial_lower_bound": str(g), "radial_certificate": radial,
        "graph": compass_graph(grid, parallel, slices, powers, branches, shared, chords)
    }


class Program:
    """Write short integer, rational and quadratic-formula instructions."""
    def __init__(self):
        self.ops = []
        self.ids = {}

    def op(self, *row):
        if row not in self.ids:
            self.ops.append(list(row))
            self.ids[row] = len(self.ops)+1
        return self.ids[row]

    def const(self, m):
        if m < 0:
            return self.op("-", 0, self.const(-m))
        if m < 2:
            return m
        a = self.const(m//2)
        twice = self.op("+", a, a)
        return self.op("+", twice, 1) if m % 2 else twice

    def recognize(self, val, tol, H):
        """Try a rational, then a quadratic for t or t^2, where t is the coordinate."""
        if abs(val) <= tol:
            return 0
        guess = val.limit_denominator(H)
        if abs(guess.numerator) <= H and abs(val-guess) <= tol:
            return self.op("/", self.const(guess.numerator), self.const(guess.denominator))
        for power in (1, 2):
            x = val**power
            lo, hi = sorted(((val-tol)**power, (val+tol)**power))
            r = max(x-lo, hi-x)
            max_change = H*(2*abs(x)+r+1)*r
            u, v = x.numerator, x.denominator
            vv = v*v
            bound = int(vv*max_change)
            for a in range(1, H+1):
                p = a*u*u-H*u*v
                for b in range(-H, H+1):
                    c = (-p+vv//2)//vv
                    possible = abs(c) <= H and abs(p+c*vv) <= bound
                    p += u*v
                    if not possible:
                        continue
                    # Strict sign change isolates one simple root. The sign at the
                    # upper endpoint tells us which square-root branch to take.
                    left, right = (a*lo+b)*lo+c, (a*hi+b)*hi+c
                    if left*right >= 0:
                        continue
                    d = self.op("sqrt", self.const(b*b-4*a*c))
                    num = self.op("+" if right > 0 else "-", self.const(-b), d)
                    out = self.op("/", num, self.const(2*a))
                    if power == 2:
                        out = self.op("sqrt", out)
                        if val < 0:
                            out = self.op("-", 0, out)
                    return out
        return None


def recover(record, height, tolerance, max_nodes=500000, max_vertices=200):
    """Optional shortcut. Failure never weakens the already proved uniform output."""
    require(integer(height) > 0 and tolerance > 0, "recovery parameters")
    test = record["radial_certificate"]["tests"][0]
    program, codes, vertices = Program(), {}, []
    ans = {"height": height, "tolerance": str(tolerance)}
    for row in test["points"]:
        indices = []
        for a in row:
            if a not in codes:
                codes[a] = program.recognize(F(a), tolerance, height)
                if codes[a] is None:
                    return dict(ans, status="no short code found")
            indices.append(codes[a])
        vertices.append(indices)
    code = {"operations": program.ops, "vertices": vertices}
    try:
        result = subset(record, code, max_nodes, max_vertices=max_vertices)
    except (ArithmeticError, ValueError, RecursionError) as error:
        return dict(ans, status="subset check stopped", reason=str(error))
    edges = {tuple(e) for e in result["edges"]}
    result["covers_comparisons"] = all((i, j) in edges for i, j, _ in test["pairs"])
    if result["covers_comparisons"]:
        status = "exact witness"
    elif "subset_test" in result and not result["subset_test"]["colorable"]:
        status = "exact witness by subset search"
    else:
        status = "no exclusion verified on subset"
    return dict(ans, status=status, subset=result)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path, help="rational points plus shell width or weighted pairs")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--parallel", action="store_true", help="use the smaller cutoff in (K14)")
    mode.add_argument("--slices", action="store_true", help="use the dyadic grid in (Y1)-(Y3)")
    mode.add_argument("--powers", action="store_true", help="use the power sum bound in (A1)-(A2)")
    mode.add_argument("--branches", action="store_true", help="use the tree bound in (BB1)-(BB2)")
    mode.add_argument("--shared", action="store_true", help="use the common field graph (BB16)")
    mode.add_argument("--chords", action="store_true", help="use the two chord bound in (CC24)")
    p.add_argument("--bits", type=int, default=64)
    p.add_argument("--max-nodes", type=int, default=500000)
    p.add_argument("--max-vertices", type=int, default=200)
    p.add_argument("--recover-height", type=int, help="try small quadratic and even quartic roots")
    p.add_argument("--tolerance", default="1/1000000000", type=F)
    where = p.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path)
    where.add_argument("--replay", type=Path)
    args = p.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    record = compile_near(data, args.max_vertices, args.max_nodes, args.bits,
                          args.parallel, args.slices, args.powers, args.branches, args.shared, args.chords)
    if args.recover_height is not None:
        record["recovery"] = recover(record, args.recover_height, args.tolerance,
                                     args.max_nodes, args.max_vertices)
    if args.replay:
        saved = json.loads(args.replay.read_text(encoding="utf-8"))
        require(json.dumps(saved, sort_keys=True) == json.dumps(record, sort_keys=True),
                "replay differs from verified result")
        print("replayed", args.replay)
    else:
        out = json.dumps(record, indent=2)+"\n"
        if args.output:
            require(args.output.resolve() != args.input.resolve(), "would overwrite input")
            args.output.write_text(out, encoding="utf-8")
            print("wrote", args.output)
        else:
            print(out, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError, RecursionError) as error:
        raise SystemExit(f"check stopped: {error}") from None
