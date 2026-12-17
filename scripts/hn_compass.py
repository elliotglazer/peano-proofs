"""Compile a radial certificate to a graph on straightedge and compass points.

Optionally evaluate a small program and list the induced graph on its
selected points. Python 3.9+, standard library only. See the compass note.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from math import isqrt
from pathlib import Path

from hn_root_grid import search, within
from hn_transfer import array, entries, verify
from hn_witness import integer, require


def specification(data, max_assignments=2000000, max_work=5000000, parallel=False, slices=False,
                  powers=False, branches=False, shared=False, chords=False):
    record = verify(data, max_assignments, max_work)
    record["graph"] = compass_graph(record["graph"], parallel, slices, powers, branches, shared, chords)
    return record


def compass_graph(grid, parallel=False, slices=False, powers=False, branches=False, shared=False, chords=False):
    """Use the same checked gap and dimension as a verified root grid."""
    n, X = grid["dimension"], grid["bound"]["X"]
    require(sum(map(bool, (slices, parallel, powers, branches, shared, chords))) <= 1,
            "select one graph specification")
    slices = slices or powers or branches or shared or chords
    j = 5 if slices or n % 2 == 0 else 6
    vertices = grid["vertices"]
    if slices or parallel:
        ell = (X-1).bit_length()
        bound = {"X": X, "j": j, "ell": ell, "Y": (1 << 56)*ell**2,
                 "formula": "ell=ceil(log2 X), Y=2^56 ell^2, I=E(j,Y-1)"}
        level, base = j+1, "Y"
        if powers or branches or shared:
            j = 4 if powers else 3
            bound = {"X": X, "j": j, "Z_exponent": 1 << 22,
                     "formula": f"Z=X^(2^22), I=E({j},Z-1)"}
            if shared:
                bound["h"] = "E(2,Z-2)"
            level, base = j+1, "Z"
        if chords:
            j, level, base = 2, 3, "Z"
            bound = {"X": X, "j": j, "Z_exponent": 1024,
                     "formula": "Z=X^1024, I=E(2,Z-4)", "h": "E(1,floor(Z/8))"}
        if slices:
            u = X-65536-16*n
            p = 1 << ((1 << 16)*n*u*u-1).bit_length()
            T = 1+isqrt(4096*n*u*u-1)
            bound["slices"] = {"u": u, "p": p, "T": T, "N": p*T}
            vertices = ("First two coordinates in the program set. For each remaining "
                        "coordinate use the levels m/p with 0 <= integer m < N.")
    else:
        bound = {"X": X, "j": j, "formula": "I=E(j,X^3600)"}
        level, base = j+2, "X"
    result = {
        "dimension": n, "excluded_colors": grid["excluded_colors"],
        "normalised_gap": grid["normalised_gap"], "delta": grid["delta"],
        "recursion": "E(0,x)=x. E(j+1,x)=2^E(j,x).",
        "bound": bound,
        "coordinates": "All real values obtainable from registers 0 and 1 by at most I "
                       "field operations and nonnegative square roots. Skip undefined "
                       "operations. Each coordinate may use a different program.",
        "vertices": vertices, "edges": grid["edges"],
        "vertex_bound": f"E({level},{base})",
        "coordinate_degree_bound": f"E({level},{base})",
        "height_and_isolating_endpoint_bound": f"E({level+1},{base})",
    }
    if shared or chords:
        result["coordinates"] = (
            "Per planar coordinate, sum at most 2^h real values. Start at 0 and 1 "
            "and use a common program of at most h field operations and nonnegative "
            "square roots. Each summand can copy that program's registers, use up to "
            "h further field operations without roots and select a register. Skip "
            "undefined operations. The full program fits I instructions."
        )
        result["coordinate_degree_bound"] = f"E({level-1},Z)"
        result["height_and_isolating_endpoint_bound"] = f"E({level},Z)"
    return result


class Tower:
    """Formal pairs a+b*sqrt(r_i) with values in the chosen real embedding.

    The radicands may be dependent. We never assume uniqueness of the pair.
    Every stored radicand is strictly positive in the real embedding.
    """
    def __init__(self, max_roots):
        self.r = []
        self.max_roots = max_roots

    @staticmethod
    def pair(i, a, b):
        return a if b == 0 else (i, a, b)

    @staticmethod
    def level(x):
        return x[0] if type(x) is tuple else -1

    @staticmethod
    def split(x, i):
        return x[1:] if type(x) is tuple and x[0] == i else (x, F(0))

    def add(self, x, y):
        if not x:
            return y
        if not y:
            return x
        i = max(self.level(x), self.level(y))
        if i < 0:
            return x+y
        a, b = self.split(x, i)
        c, d = self.split(y, i)
        return self.pair(i, self.add(a, c), self.add(b, d))

    def neg(self, x):
        if type(x) is tuple:
            i, a, b = x
            return self.pair(i, self.neg(a), self.neg(b))
        return -x

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        if not x or not y:
            return F(0)
        i = max(self.level(x), self.level(y))
        if i < 0:
            return x*y
        a, b = self.split(x, i)
        c, d = self.split(y, i)
        real = self.add(self.mul(a, c), self.mul(self.mul(b, d), self.r[i]))
        imag = self.add(self.mul(a, d), self.mul(b, c))
        return self.pair(i, real, imag)

    def norm(self, i, a, b):
        return self.sub(self.mul(a, a), self.mul(self.mul(b, b), self.r[i]))

    @lru_cache(maxsize=8192)
    def sign(self, x):
        if type(x) is not tuple:
            return (x > 0)-(x < 0)
        i, a, b = x
        left, right = self.sign(a), self.sign(b)
        if not left:
            return right
        if not right or right == left:
            return left
        return left*self.sign(self.norm(i, a, b))

    def inverse(self, x):
        require(self.sign(x) != 0, "division by zero")
        if type(x) is not tuple:
            return F(1)/x
        i, a, b = x
        v = self.norm(i, a, b)
        if self.sign(v) == 0:
            # x is nonzero, so the other factor a-b*sqrt(r_i) is zero.
            return self.inverse(self.add(a, a))
        reciprocal = self.inverse(v)
        return self.pair(i, self.mul(a, reciprocal), self.neg(self.mul(b, reciprocal)))

    def sqrt(self, x):
        s = self.sign(x)
        require(s >= 0, "negative radicand")
        if s == 0:
            return F(0)
        if type(x) is not tuple:
            p, q = isqrt(x.numerator), isqrt(x.denominator)
            if p*p == x.numerator and q*q == x.denominator:
                return F(p, q)
        for i, r in enumerate(self.r):
            if r == x:
                return self.pair(i, F(0), F(1))
        require(len(self.r) < self.max_roots, "radical limit")
        self.r.append(x)
        return self.pair(len(self.r)-1, F(0), F(1))

    def evaluate(self, ops):
        values = [F(0), F(1)]
        for line in entries(ops):
            op, *refs = line
            require(op in ("+", "-", "*", "/", "sqrt"), "unknown instruction")
            require(len(refs) == (1 if op == "sqrt" else 2), "wrong arity")
            require(all(0 <= integer(j) < len(values) for j in refs), "register index")
            x = values[refs[0]]
            if op == "sqrt":
                values.append(self.sqrt(x))
            else:
                y = values[refs[1]]
                if op == "/":
                    values.append(self.mul(x, self.inverse(y)))
                else:
                    values.append({"+": self.add, "-": self.sub, "*": self.mul}[op](x, y))
        return values

    def squared_distance(self, x, y):
        total = F(0)
        for a, b in zip(x, y):
            d = self.sub(a, b)
            total = self.add(total, self.mul(d, d))
        return total


def slice_level(field, x, bounds):
    """Locate a dyadic level by exact comparison, even if x uses dependent roots."""
    p, N = bounds["p"], bounds["N"]
    if type(x) is not tuple:
        a = p*x
        require(a.denominator == 1 and 0 <= a < N, "outside dyadic levels")
        return int(a)
    lo, hi = 0, N
    while lo < hi:
        m = (lo+hi)//2
        sign = field.sign(field.sub(x, F(m, p)))
        if sign == 0:
            return m
        if sign < 0:
            hi = m
        else:
            lo = m+1
    raise ValueError("outside dyadic levels")


def program_fits(bound, length):
    """Check the cutoffs without evaluating the tower or a huge power."""
    if length <= bound["X"]:
        return True
    if bound.get("Z_exponent") == 1024:
        # h = 2^floor(Z/8).  Compare 8 ceil(log2(length)) to X^1024.
        need = 8 * (length-1).bit_length()
        value = bound["X"]
        for _ in range(10):
            if value >= need:
                return True
            value *= value
        return value >= need
    if "Z_exponent" in bound:
        # In shared mode a short program is the entire common prefix.
        # The selected value is then a sum with one term.
        shared = "h" in bound
        for _ in range(2 if shared else bound["j"]):
            if length <= 1:
                return True
            length = (length-1).bit_length()
        # Compare against Z-1, or against Z-2 in shared mode.
        length += int(shared)
        value = bound["X"]
        for _ in range(22):
            if value > length:
                return True
            value *= value
        return value > length
    argument = bound["Y"]-1 if "Y" in bound else bound["X"]**3600
    return within(argument, length, bound["j"])


def subset(record, program, max_nodes=0, max_ops=1000, max_roots=16, max_vertices=200):
    """record is the freshly checked output of specification()."""
    spec = record["graph"]
    n, k = spec["dimension"], spec["excluded_colors"]
    bound = spec["bound"]
    ops, points = array(program["operations"]), array(program["vertices"])
    require(len(ops) <= max_ops, "instruction limit")
    require(1 <= len(points) <= max_vertices, "vertex limit")
    require(max_nodes >= 0, "negative search limit")
    require(program_fits(bound, len(ops)), "program longer than graph cutoff")
    field = Tower(max_roots)
    values = field.evaluate(ops)
    rows = []
    for row in entries(points):
        require(len(row) == n, "point dimension")
        require(all(0 <= integer(j) < len(values) for j in row), "point index")
        rows.append([values[j] for j in row])
    edges = []
    for i, x in enumerate(rows):
        for j in range(i+1, len(rows)):
            v = field.squared_distance(x, rows[j])
            require(field.sign(v) > 0, "duplicate vertex")
            if field.sign(field.sub(v, F(1))) == 0:
                edges.append([i, j])
    out = {"scope": "induced subgraph on the program vertices",
           "operations": ops, "vertices": points, "edges": edges}
    if "slices" in bound:
        out["level_indices"] = [[slice_level(field, x, bound["slices"]) for x in row[2:]]
                                for row in rows]
    if max_nodes:
        coloring, count = search(len(rows), edges, k, max_nodes)
        out["subset_test"] = {"colors": k, "colorable": coloring is not None,
                              "coloring": coloring, "search_nodes": count}
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path, help="raw radial input")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--parallel", action="store_true", help="use the smaller cutoff in (K14)")
    mode.add_argument("--slices", action="store_true", help="use the dyadic grid in (Y1)-(Y3)")
    mode.add_argument("--powers", action="store_true", help="use the power sum bound in (A1)-(A2)")
    mode.add_argument("--branches", action="store_true", help="use the tree bound in (BB1)-(BB2)")
    mode.add_argument("--shared", action="store_true", help="use the common field graph (BB16)")
    mode.add_argument("--chords", action="store_true", help="use the two chord bound in (CC24)")
    p.add_argument("--program", type=Path, help="optional finite subset of compass points")
    p.add_argument("--test-nodes", type=int, default=0, help="colour the subset up to symmetry")
    p.add_argument("--max-ops", type=int, default=1000)
    p.add_argument("--max-roots", type=int, default=16)
    p.add_argument("--max-vertices", type=int, default=200)
    p.add_argument("--max-assignments", type=int, default=2000000)
    p.add_argument("--max-work", type=int, default=5000000)
    where = p.add_mutually_exclusive_group()
    where.add_argument("--output", type=Path)
    where.add_argument("--replay", type=Path)
    args = p.parse_args()
    require(not args.test_nodes or args.program, "colouring test requires a program")
    data = json.loads(args.input.read_text(encoding="utf-8"))
    record = specification(data, args.max_assignments, args.max_work, args.parallel,
                           args.slices, args.powers, args.branches, args.shared, args.chords)
    if args.program:
        example = json.loads(args.program.read_text(encoding="utf-8"))
        record["subset"] = subset(record, example, args.test_nodes, args.max_ops,
                                  args.max_roots, args.max_vertices)
    if args.replay:
        saved = json.loads(args.replay.read_text(encoding="utf-8"))
        require(json.dumps(saved, sort_keys=True) == json.dumps(record, sort_keys=True),
                "replay differs from computed result")
        print("replayed", args.replay)
    else:
        out = json.dumps(record, indent=2)+"\n"
        if args.output:
            for path in (args.input, args.program):
                require(not path or args.output.resolve() != path.resolve(), "would overwrite input")
            args.output.write_text(out, encoding="utf-8")
            print("wrote", args.output)
        else:
            print(out, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError, RecursionError) as error:
        raise SystemExit(f"check stopped: {error}") from None
