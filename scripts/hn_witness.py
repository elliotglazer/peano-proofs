"""Check a finite signed Fourier transfer and construct its algebraic graph.

Python 3.9+, standard library only. See research/hadwiger-nelson-witness.md.
Rational numbers are integers or strings. No floating-point arithmetic is used.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json
from math import isqrt, lcm, prod
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def integer(x):
    # Avoid converting a valid large integer to decimal for an unused error.
    if type(x) is not int:
        raise ValueError(f"expected integer, got {x!r}")
    return x


def rational(q):
    if type(q) not in (int, str):
        raise ValueError(f"expected exact rational, got {q!r}")
    return F(q)


# Polynomials are stored in increasing coefficient order, zero as ().
def trim(a):
    b = list(a)
    while b and b[-1] == 0:
        b.pop()
    return tuple(b)


def add(p, q):
    r = list(p) + [F(0)] * max(0, len(q) - len(p))
    for j, x in enumerate(q):
        r[j] += x
    return trim(r)


def scale(a, p):
    return trim(a * x for x in p)


def rem(p, q):
    require(q, "division by zero polynomial")
    while len(p) >= len(q):
        p = add(p, (F(0),) * (len(p) - len(q)) + scale(-p[-1] / q[-1], q))
    return p


def gcd(p, q):
    while q:
        p, q = q, rem(p, q)
    return p


def mul(p, q):
    if not p or not q:
        return ()
    b = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            b[i+j] += x*y
    return trim(b)


def at(p, x):
    t = F(0)
    for a in reversed(p):
        t = t*x + a
    return t


def sturm(p, lo, hi):
    """Count distinct real roots on an interval with non-root endpoints."""
    require(p and at(p, lo) and at(p, hi), "endpoint or zero polynomial")
    seq = [p]
    q = trim(i * p[i] for i in range(1, len(p)))
    while q:
        seq.append(q)
        q = scale(-1, rem(seq[-2], q))

    def variations(x):
        signs = [z > 0 for z in (at(q, x) for q in seq) if z]
        return sum(u != v for u, v in zip(signs, signs[1:]))
    return variations(lo) - variations(hi)


class Root:
    """Evaluate in a real algebraic embedding. Irreducibility is unnecessary."""

    def __init__(self, data):
        self.polynomial = trim(map(rational, data["polynomial"]))
        self.lo, self.hi = map(rational, data["interval"])
        require(self.lo < self.hi and len(self.polynomial) >= 2, "root data")
        deriv = trim(i*c for i, c in enumerate(self.polynomial) if i)
        require(len(gcd(self.polynomial, deriv)) == 1, "use a squarefree polynomial")
        require(sturm(self.polynomial, self.lo, self.hi) == 1, "isolate one root")
        # Rational interval arithmetic filters most nonzero tests cheaply.
        a, b = self.lo, self.hi
        sign = at(self.polynomial, a) > 0
        for _ in range(80):
            mid = (a+b)/2
            value = at(self.polynomial, mid)
            if not value:
                a = b = mid
                break
            if (value > 0) == sign:
                a = mid
            else:
                b = mid
        self.narrow = a, b

    def element(self, x):
        return rem(trim(map(rational, x if type(x) is list else [x])),
                   self.polynomial)

    @lru_cache(maxsize=4096)
    def zero(self, x):
        if not x:
            return True
        if len(x) == 1:
            return False
        a, b = self.narrow
        u = v = F(0)
        for t in reversed(x):
            values = (u*a, u*b, v*a, v*b)
            u, v = min(values)+t, max(values)+t
        if u > 0 or v < 0:
            return False
        p = gcd(x, self.polynomial)
        return len(p) > 1 and sturm(p, self.lo, self.hi) == 1


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def cleaned(counts):
    return {k: v for k, v in counts.items() if v}


def endpoint(u, v):
    return (u, v) if u <= v else (v, u)


def l1(x):
    return sum(map(abs, x))


def square_length(x):
    return sum(a*a for a in x)


def overlaps(b):
    h = [(i+1)*(b-i) for i in range(b)]
    return h, [sum(h[i]*h[i+d] for i in range(b-d)) for d in range(b)]


class Transfer:
    def __init__(self, data):
        self.data = data
        self.n, self.k = integer(data["dimension"]), integer(data["colors"])
        require(self.n >= 2 and self.k >= 2, "dimension and colors must be >= 2")
        self.root = Root(data["field"])
        self.basis = [tuple(self.root.element(q) for q in x) for x in data["basis"]]
        self.rank = len(self.basis)
        require(self.rank >= 1 and all(len(x) == self.n for x in self.basis),
                "lattice basis shape")
        self.zero = (0,) * self.rank
        self.gram = []
        for i, row in enumerate(self.basis):
            for j in range(i+1):
                a = ()
                for x, y in zip(row, self.basis[j]):
                    a = add(a, mul(x, y))
                a = rem(a, self.root.polynomial)
                if a:
                    self.gram.append((i, j, scale(1 if i == j else 2, a)))

        self.z, self.a = rational(data["constant"]), rational(data["unit"])
        self.local = []
        self.gap = self.a/(self.k-1) - self.z
        self.assignments = 0
        for config in data["tests"]:
            count = integer(config["sites"])
            require(count > 0, "empty configuration")
            A = rational(config["constant"])
            pairs = []
            for i, j, weight in config["pairs"]:
                require(0 <= integer(i) < count and 0 <= integer(j) < count,
                        "pair outside configuration")
                pairs.append((i, j, rational(weight)))
            denom = lcm(A.denominator, *(w.denominator for i, j, w in pairs))
            base = int(denom*((self.k-1)*A - sum(w for _, _, w in pairs)))
            bonuses = [(i, j, int(self.k*denom*w)) for i, j, w in pairs]
            for colors in product(range(self.k), repeat=count):
                score = base + sum(w for i, j, w in bonuses if colors[i] == colors[j])
                if score < 0:
                    raise ValueError(f"local inequality fails on {colors}")
                self.assignments += 1
            self.local.append((count, A, pairs))
            self.gap -= A
        require(self.gap > 0, "nonpositive objective gap")
        self.atoms = []
        self.images = []
        self.entries = None
        coeff = defaultdict(F)
        coeff[self.zero] = self.z

        def cosine(difference, weight):
            coeff[difference] += weight/2
            coeff[neg(difference)] += weight/2

        first = None
        for atom in data["sample"]:
            weight = rational(atom["weight"])
            require(weight > 0, "nonpositive sample weight")
            step = self.vector(atom["step"])
            require(self.root.zero(add(self.norm2(step), (F(-1),))), "nonunit step")
            cosine(step, self.a*weight)
            images = atom["images"]
            require(len(images) == len(self.local), "missing image of a test")
            sites = [self.zero, step]
            placement = []
            for (count, _, pairs), image in zip(self.local, images):
                require(len(image) == count, "wrong image size")
                points = [self.vector(u) for u in image]
                sites.extend(points)
                placement.append(points)
                for i, j, value in pairs:
                    cosine(sub(points[j], points[i]), -value*weight)
            # The joint distance table fixes all data up to one isometry.
            shape = [self.norm2(sub(x, y)) for i, x in enumerate(sites) for y in sites[:i]]
            if first is None:
                first = shape
            for x, y in zip(first, shape):
                require(self.root.zero(add(x, scale(-1, y))), "image distorts distances")
            self.atoms.append((weight, step))
            self.images.append(placement)
        require(sum(w for w, _ in self.atoms) == 1, "weights must sum to one")
        self.symbol = cleaned(coeff)

    def vector(self, a):
        require(len(a) == self.rank, "incorrect lattice dimension")
        return tuple(map(integer, a))

    @lru_cache(maxsize=8192)
    def norm2(self, a):
        out = ()
        for i, j, v in self.gram:
            if a[i] and a[j]:
                out = add(out, scale(a[i]*a[j], v))
        return out

    def point(self, v):
        result = []
        for i in range(self.n):
            p = ()
            for j, a in enumerate(v):
                p = add(p, scale(a, self.basis[j][i]))
            result.append([str(x) for x in p] or ["0"])
        return result

    def check_squares(self):
        """Compare every Laurent coefficient, including off the proposed support."""
        self.entries = None
        pairs = defaultdict(F)
        right = defaultdict(F)
        for square in self.data["squares"]:
            w = rational(square["weight"])
            require(w >= 0, "negative square weight")
            terms = [(rational(c), self.vector(u)) for c, u in square["terms"]]
            for c, u in terms:
                for d, v in terms:
                    right[sub(u, v)] += w*c*d
                    pairs[endpoint(u, v)] += w*c*d
        require(self.symbol == cleaned(right), "sum-of-squares identity fails")
        self.entries = cleaned(pairs)

    def gram_test(self, width, limit):
        """Build the canonical rational matrix and test PSD by Schur complements."""
        self.entries = None
        require(width >= 1 and width**self.rank <= limit, "Gram size limit")
        require(all(all(abs(x) < width for x in v) for v in self.symbol),
                "Gram box misses a coefficient")
        points = list(product(range(width), repeat=self.rank))
        h, autocorr = overlaps(width)
        entries = {v: a/prod(autocorr[abs(x)] for x in v)
                   for v, a in self.symbol.items()}
        mat = [[entries.get(sub(v, u), F(0)) for v in points] for u in points]
        for i, row in enumerate(mat):
            pivot = row[i]
            if not pivot:
                require(not any(row[i:]), "zero pivot with a nonzero row")
                continue
            require(pivot > 0, "negative Gram pivot")
            for j in range(i+1, len(points)):
                factor = mat[j][i]/pivot
                if factor:
                    for k in range(i+1, len(points)):
                        mat[j][k] -= factor*row[k]
        # Restore the taper. Sums along differences now equal the symbol.
        pairs = defaultdict(F)
        sizes = {u: prod(h[x] for x in u) for u in points}
        for u in points:
            for d, value in entries.items():
                v = plus(u, d)
                if v in sizes:
                    pairs[endpoint(u, v)] += sizes[u]*sizes[v]*value
        self.entries = cleaned(pairs)
        return len(points)

    def endpoints(self):
        """Try to place whole local tests on the Gram support."""
        require(self.entries is not None, "verify the symbol first")
        support = sorted({p for pair in self.entries for p in pair})
        available = set(support)
        pairs = defaultdict(F, self.entries)
        value = sum(A for _, A, _ in self.local)
        for (weight, _), placement in zip(self.atoms, self.images):
            for (_, _, test), positions in zip(self.local, placement):
                for p in support:
                    move = sub(p, positions[0])
                    image = [plus(v, move) for v in positions]
                    if all(v in available for v in image):
                        break
                else:
                    return None
                for i, j, coeff in test:
                    pairs[endpoint(image[i], image[j])] += weight*coeff
        for (u, v), w in cleaned(pairs).items():
            d2 = self.norm2(sub(u, v))
            if self.root.zero(d2):
                value += w
            elif self.root.zero(add(d2, (F(-1),))):
                value -= w/(self.k-1)
            else:
                value += max(w, -w/(self.k-1))
        return (support, value) if value < 0 else None

    def periodic_side(self):
        cost = sum(w*l1(v) for w, v in self.atoms)
        return 1 + int(self.k*max(self.a, 0)*cost / ((self.k-1)*self.gap))

    def taper_cost(self):
        """Bound the total error by this constant times 5/((side+1)^2+1)."""
        cost = F()
        for (weight, step), placement in zip(self.atoms, self.images):
            cost += weight * max(self.a, 0) * square_length(step)/(self.k-1)
            for (_, _, pairs), points in zip(self.local, placement):
                # Choose the origin of the entire test, never of individual pairs.
                cost += weight * min(sum(
                    abs(a) * (square_length(sub(points[i], points[j]))
                              + 4*l1(sub(points[i], p))*l1(sub(points[j], p)))
                    for i, j, a in pairs if i != j) for p in points)
        return cost

    def box(self, taper_limit):
        require(self.entries is not None, "verify the symbol first")
        side = self.periodic_side()
        method = "periodic"
        cost = self.taper_cost()
        taper = max(1, isqrt(int(5*cost/self.gap)))
        while 5*cost >= self.gap*((taper+1)**2+1):
            taper += 1
        if taper < side:
            side, method = taper, "taper"
        if not self.local:
            # With no local pairs one can evaluate the overlap exactly.
            for b in range(2, min(taper_limit+1, side)):
                _, a = overlaps(b)
                rho = sum(w*prod(F(a[abs(x)], a[0]) if abs(x) < b else F(0)
                                 for x in v) for w, v in self.atoms)
                if self.z - self.a*rho/(self.k-1) < 0:
                    side, method = b, "exact taper"
                    break
        return side, method

    def expand_support(self, points, vertex_limit, difference_limit, edge_limit):
        """Merge coincident positions and check every pair exactly."""
        require(len(points) <= vertex_limit, "vertex limit exceeded")
        require(len(points)*(len(points)-1)//2 <= difference_limit,
                "difference limit exceeded")
        reps = []
        for u in points:
            if not any(self.root.zero(self.norm2(sub(u, v))) for v in reps):
                reps.append(u)
        edges = []
        for i, j in combinations(range(len(reps)), 2):
            if self.root.zero(add(self.norm2(sub(reps[i], reps[j])), (F(-1),))):
                edges.append((i, j))
                require(len(edges) <= edge_limit, "edge limit exceeded")
        return {"field": self.data["field"], "vertices": list(map(self.point, reps)),
                "edges": edges, "induced": True}

    def expand(self, side, vertex_limit, difference_limit, edge_limit):
        """Take the exact image of an integer box. Return an induced graph."""
        size = side**self.rank
        require(size <= vertex_limit, "vertex limit exceeded, use compact mode")
        require((2*side-1)**self.rank <= difference_limit, "difference limit exceeded")
        unit, duplicates = [], []
        for d in product(range(1-side, side), repeat=self.rank):
            if d <= self.zero:
                continue
            q = self.norm2(d)
            if self.root.zero(q):
                duplicates.append(d)
            elif self.root.zero(add(q, (F(-1),))):
                unit.append(d)

        def index(x):
            i = 0
            for v in x:
                i = side*i + v
            return i

        def pairs(d):
            for x in product(*(range(max(0, -a), min(side, side-a)) for a in d)):
                yield index(x), index(plus(x, d))

        parent = list(range(size))

        def rep(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for d in duplicates:
            for i, j in pairs(d):
                a, b = rep(i), rep(j)
                parent[max(a, b)] = min(a, b)
        vertices = []
        ids = {}
        for i, x in enumerate(product(range(side), repeat=self.rank)):
            if rep(i) == i:
                ids[i] = len(vertices)
                vertices.append(self.point(x))
        edges = set()
        for d in unit:
            for i, j in pairs(d):
                a, b = ids[rep(i)], ids[rep(j)]
                require(a != b, "unit loop")
                edges.add((min(a, b), max(a, b)))
                require(len(edges) <= edge_limit, "edge limit exceeded")
        return {"field": self.data["field"], "vertices": vertices,
                "edges": sorted(edges), "induced": True}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate", type=Path)
    p.add_argument("--output", type=Path, help="write the compact graph description")
    p.add_argument("--graph", type=Path, help="write all distinct points and induced edges")
    p.add_argument("--mode", choices=["auto", "endpoints", "box"], default="auto",
                   help="try finite Gram placement, require it, or use the lattice box")
    p.add_argument("--gram-side", type=int,
                   help="check a tapered Gram matrix instead of supplied squares")
    p.add_argument("--gram-limit", type=int, default=500)
    p.add_argument("--taper-limit", type=int, default=64)
    p.add_argument("--vertex-limit", type=int, default=30000)
    p.add_argument("--difference-limit", type=int, default=500000)
    p.add_argument("--edge-limit", type=int, default=300000)
    args = p.parse_args()
    t = Transfer(json.loads(args.certificate.read_text(encoding="utf-8")))
    if args.gram_side is not None:
        order = t.gram_test(args.gram_side, args.gram_limit)
        print("canonical Gram matrix is positive semidefinite, order", order)
    else:
        t.check_squares()
        print("verified Laurent squares", len(t.data["squares"]))
    placement = t.endpoints() if args.mode != "box" else None
    require(placement or args.mode != "endpoints", "direct placement did not certify")
    summary = {"dimension": t.n, "excluded_colors": t.k,
               "gap": str(t.gap), "rank": t.rank}
    if placement:
        support, bound = placement
        summary.update(method="endpoints", vertex_bound=len(support),
                       endpoint_upper_bound=str(bound))
    else:
        side, method = t.box(args.taper_limit)
        summary.update(method=method, vertex_bound=side**t.rank, side=side)
    print("local assignments", t.assignments, "sample size", len(t.atoms))
    print(json.dumps(summary, sort_keys=True))
    for path in (args.output, args.graph):
        if path:
            require(path.resolve() != args.certificate.resolve(), "refusing to overwrite input")
    if args.output and args.graph:
        require(args.output.resolve() != args.graph.resolve(), "choose two different output files")
    if args.output:
        compact = dict(summary, field=t.data["field"], basis=t.data["basis"])
        if placement:
            compact["support"] = support
        args.output.write_text(json.dumps(compact, indent=2) + "\n", encoding="utf-8")
    if args.graph:
        limits = args.vertex_limit, args.difference_limit, args.edge_limit
        graph = t.expand_support(support, *limits) if placement else t.expand(side, *limits)
        print("distinct points", len(graph["vertices"]), "unit edges", len(graph["edges"]))
        args.graph.write_text(json.dumps(graph, separators=(",", ":")) + "\n", encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, KeyError, TypeError, ValueError, OSError) as error:
        raise SystemExit(f"check stopped: {error}") from None
