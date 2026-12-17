"""Test points, edges and small induced subgraphs of the compiled root grid.

Use the verified radial input, not an untrusted graph size. Each real
coordinate may have its own integer polynomial and isolating interval.
Only the requested finite subset is expanded. See the accompanying note.
"""
import argparse
from fractions import Fraction as F
from itertools import product
import json
from math import gcd, lcm, prod
from pathlib import Path

from hn_transfer import array, entries, verify
from hn_witness import add, at, gcd as pgcd, integer, rational, require, scale, sturm, trim


def within(bound_arg, value, steps=11):
    """Test value <= E_steps(bound_arg) by applying ceiling binary logs."""
    for _ in range(steps):
        if value <= bound_arg:
            return True
        value = (value-1).bit_length()
    return value <= bound_arg


def radical(integer_poly):
    """Return the squarefree part over Q, preserving all distinct roots."""
    p = trim(F(a) for a in integer_poly)
    require(len(p) >= 2, "need a nonconstant polynomial")
    derivative = trim(i*p[i] for i in range(1, len(p)))
    g = pgcd(p, derivative)
    if len(g) == 1:
        return p
    result = [F(0)]*(len(p)-len(g)+1)
    while len(p) >= len(g):
        j = len(p)-len(g)
        result[j] = p[-1]/g[-1]
        p = add(p, (F(0),)*j+scale(-result[j], g))
    require(not p, "exact squarefree division")
    return tuple(result)


class Real:
    def __init__(self, desc, X):
        if type(desc) is dict:
            coeff = trim(integer(a) for a in array(desc["polynomial"]))
            self.lo, self.hi = map(rational, array(desc["interval"]))
        else:
            x = rational(desc)
            coeff = (-x.numerator, x.denominator)
            self.lo, self.hi = x-1, x+1
        self.desc = desc
        self.degree = len(coeff)-1
        require(self.degree >= 1, "need a nonconstant polynomial")
        self.height = max(map(abs, coeff))
        self.lead = abs(coeff[-1])
        require(within(X, max(self.height, self.degree)), "outside graph cutoff")
        self.p = radical(coeff)
        require(self.lo < self.hi and sturm(self.p, self.lo, self.hi) == 1,
                "isolate one distinct real root")
        self.left_positive = at(self.p, self.lo) > 0
        self.a, self.b = self.lo, self.hi
        if len(self.p) == 2:
            self.a = self.b = -self.p[0]/self.p[1]
        self.refine(16)

    def refine(self, steps):
        for _ in range(steps):
            if self.a == self.b:
                break
            t = (self.a+self.b)/2
            v = at(self.p, t)
            if not v:
                self.a = self.b = t
            elif (v > 0) == self.left_positive:
                self.a = t
            else:
                self.b = t

    def same(self, other, reflect=False):
        """Compare to other or its negative, including unrelated polynomial codes."""
        if self is other and not reflect:
            return True
        a, b = (-other.b, -other.a) if reflect else (other.a, other.b)
        if self.b < a or self.a > b:
            return False
        lo, hi = (-other.hi, -other.lo) if reflect else (other.lo, other.hi)
        lo, hi = max(self.lo, lo), min(self.hi, hi)
        p = tuple(-v if i % 2 else v for i, v in enumerate(other.p)) if reflect else other.p
        g = pgcd(self.p, p)
        return len(g) >= 2 and lo < hi and sturm(g, lo, hi) == 1


def unit(left, right, max_bits=65536):
    """Exactly decide squared distance one without a compositum algorithm."""
    require(len(left) == len(right), "dimensions differ")
    terms = [(x, y) for x, y in zip(left, right) if not x.same(y)]
    if not terms:
        return False
    roots = list(dict.fromkeys(a for pair in terms for a in pair))
    D = lcm(*(r.lead for r in roots))
    # A root and its negative generate the same field. Count a representative
    # only once in the product bound, keeping all roots for interval work.
    generators = []
    for x in roots:
        if not any(x.same(y) or x.same(y, True) for y in generators):
            generators.append(x)
    degree = prod(r.degree for r in generators)
    U = D*D*(1+sum((2+x.height+y.height)**2 for x, y in terms))
    loss = (degree-1)*U.bit_length()
    used = 0
    while True:
        lo = hi = F(-1)
        for x, y in terms:
            l, r = x.a-y.b, x.b-y.a
            lo += 0 if l <= 0 <= r else min(l*l, r*r)
            hi += max(l*l, r*r)
        if lo > 0 or hi < 0:
            return False
        width = (hi-lo)*D*D
        if not width:
            return True
        if loss < width.denominator.bit_length() and (
                width.numerator << loss) < width.denominator:
            return True
        require(used < max_bits, "root refinement budget exhausted")
        steps = min(max_bits-used, max(16, used))
        for r in roots:
            r.refine(steps)
        used += steps


def isolate(p, height):
    """List disjoint open intervals with non-root endpoints."""
    stack = [(F(-height-2), F(height+2))]
    while stack:
        a, b = stack.pop()
        count = sturm(p, a, b)
        if count == 1:
            yield [str(a), str(b)]
        elif count > 1:
            mid = (a+b)/2
            while at(p, mid) == 0:
                mid = (a+mid)/2
            stack.extend([(mid, b), (a, mid)])


def subgrid(n, X, B, max_vertices, max_polynomials):
    """All points using any nonzero polynomial of degree and height <= B."""
    require(type(B) is int and B >= 1 and within(X, B), "subgrid cutoff")
    count = 0
    roots = []
    for d in range(1, B+1):
        count += B*(2*B+1)**d
        require(count <= max_polynomials, "polynomial limit")
        for low in product(range(-B, B+1), repeat=d):
            for leading in range(1, B+1):
                coeff = list(low)+[leading]
                if gcd(*coeff) != 1:
                    continue
                for interval in isolate(radical(coeff), B):
                    x = Real({"polynomial": coeff, "interval": interval}, X)
                    if not any(x.same(y) for y in roots):
                        roots.append(x)
                        require(len(roots)**n <= max_vertices, "vertex limit")
    return list(product(roots, repeat=n))


def points(n, X, data, max_vertices):
    require(1 <= len(array(data["vertices"])) <= max_vertices, "vertex count")
    out = []
    for row in entries(data["vertices"]):
        require(len(row) == n, "point dimension")
        x = [Real(a, X) for a in row]
        require(not any(all(a.same(b) for a, b in zip(x, y)) for y in out),
                "duplicate vertex")
        out.append(x)
    return out


def search(n, edges, k, max_nodes):
    """Proper colouring up to permutation, branching by saturation degree."""
    require(k >= 1 and max_nodes > 0, "search parameters")
    neighbors = [set() for _ in range(n)]
    for i, j in edges:
        require(0 <= i < j < n, "edge indices")
        neighbors[i].add(j)
        neighbors[j].add(i)
    calls = 0
    colors = [-1]*n

    def visit(used):
        nonlocal calls
        calls += 1
        require(calls <= max_nodes, "node limit")
        remaining = [i for i, c in enumerate(colors) if c < 0]
        if not remaining:
            return list(colors)
        blocked = {i: {colors[j] for j in neighbors[i] if colors[j] >= 0}
                   for i in remaining}
        i = max(remaining, key=lambda v: (len(blocked[v]), len(neighbors[v]), -v))
        # The unused names are interchangeable. Try at most one fresh name.
        for c in range(min(k, used+1)):
            if c not in blocked[i]:
                colors[i] = c
                ans = visit(max(used, c+1))
                if ans is not None:
                    return ans
                colors[i] = -1
        return None

    coloring = visit(0)
    return coloring, calls


def induced(record, verts, max_bits, max_assignments=0, max_nodes=0):
    """The record is obtained internally by verifying the raw certificate."""
    spec = record["graph"]
    edges = [[i, j] for i in range(len(verts)) for j in range(i+1, len(verts))
             if unit(verts[i], verts[j], max_bits)]
    answer = {
        "input_sha256": record["input_sha256"], "dimension": spec["dimension"],
        "ambient_cutoff": spec["bound"], "scope": "induced subgraph on the listed points",
        "vertices": [[x.desc for x in row] for row in verts], "edges": edges,
    }
    require(max_assignments >= 0 and max_nodes >= 0 and not (max_assignments and max_nodes),
            "use one nonnegative search limit")
    k = spec["excluded_colors"]
    if max_assignments:
        require(k**len(verts) <= max_assignments, "assignment limit")
        coloring = next((list(c) for c in product(range(k), repeat=len(verts))
                         if all(c[i] != c[j] for i, j in edges)), None)
        answer["subset_test"] = {"colors": k, "colorable": coloring is not None,
                                 "coloring": coloring}
    elif max_nodes:
        coloring, calls = search(len(verts), edges, k, max_nodes)
        answer["subset_test"] = {"colors": k, "colorable": coloring is not None,
                                 "coloring": coloring, "search_nodes": calls}
    return answer


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path, help="raw radial certificate")
    choice = p.add_mutually_exclusive_group(required=True)
    choice.add_argument("--points", type=Path, help="JSON vertex descriptions")
    choice.add_argument("--subgrid", type=int, help="use all roots up to this smaller cutoff")
    p.add_argument("--output", type=Path)
    p.add_argument("--max-polynomials", type=int, default=100000)
    p.add_argument("--max-vertices", type=int, default=200)
    p.add_argument("--max-bits", type=int, default=65536)
    test = p.add_mutually_exclusive_group()
    test.add_argument("--test-assignments", type=int, default=0,
                      help="exhaustive test of the excluded palette, limit on assignments")
    test.add_argument("--test-nodes", type=int, default=0,
                      help="test up to colour symmetry, limit on visited nodes")
    args = p.parse_args()
    record = verify(json.loads(args.input.read_text(encoding="utf-8")))
    n, X = record["graph"]["dimension"], record["graph"]["bound"]["X"]
    if args.points:
        data = json.loads(args.points.read_text(encoding="utf-8"))
        verts = points(n, X, data, args.max_vertices)
    else:
        verts = subgrid(n, X, args.subgrid, args.max_vertices, args.max_polynomials)
    result = induced(record, verts, args.max_bits, args.test_assignments, args.test_nodes)
    out = json.dumps(result, indent=2) + "\n"
    if args.output:
        for path in (args.input, args.points):
            require(not path or args.output.resolve() != path.resolve(), "would overwrite input")
        args.output.write_text(out, encoding="utf-8")
        print(len(verts), "vertices", len(result["edges"]), "edges")
    else:
        print(out, end="")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError) as error:
        raise SystemExit(f"check stopped: {error}") from None
