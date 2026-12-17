"""Finite checks for the straightedge and compass transfer.

These test the implementation and selected identities, not the paper theorem.
"""
from fractions import Fraction as F
from itertools import combinations
import json
from math import factorial, prod
from pathlib import Path
import unittest

from hn_compass import Tower, specification, subset

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent
COMPASS, RADIAL = RESEARCH / "hn-compass", RESEARCH / "hn-radial"


def read(folder, name):
    return json.loads((folder / (name+".json")).read_text(encoding="utf-8"))


def chebyshev(n, x):
    a, b = F(1), x
    for _ in range(n):
        a, b = b, 2*x*b-a
    return a


class TestCompass(unittest.TestCase):
    def test_specification_and_subsets(self):
        for name, ex, j, count, nodes in [("plane2", "spindle", 5, 31, 9),
                                           ("spatial4", "bipyramid", 6, 38, 21),
                                           ("sphere3", None, 6, None, None),
                                           ("sphere4", "fourteen", 5, 18, 109)]:
            with self.subTest(case=name):
                record = specification(read(RADIAL, name))
                g = record["graph"]
                self.assertEqual(g["bound"]["j"], j)
                self.assertEqual(g["vertex_bound"], f"E({j+2},X)")
                self.assertEqual(g["height_and_isolating_endpoint_bound"], f"E({j+3},X)")
                self.assertEqual(g["bound"]["X"], read(RADIAL, name+"-graph")["graph"]["bound"]["X"])
                if ex is not None:
                    program = read(COMPASS, ex)
                    graph = subset(record, program, 1000)
                    self.assertEqual(len(graph["operations"]), count)
                    self.assertEqual(graph["edges"], read(RADIAL, ex+"-subgraph")["edges"])
                    self.assertFalse(graph["subset_test"]["colorable"])
                    self.assertEqual(graph["subset_test"]["search_nodes"], nodes)
                    record["subset"] = graph
                self.assertEqual(record, read(COMPASS, name+"-graph"))

    def test_parallel_output(self):
        r = specification(read(RADIAL, "sphere3"), parallel=True)
        self.assertEqual(r, read(COMPASS, "sphere3-parallel"))
        self.assertEqual(r["graph"]["bound"]["Y"], 2**56 * 17**2)
        self.assertEqual(r["graph"]["vertex_bound"], "E(7,Y)")
        self.assertEqual(r["graph"]["height_and_isolating_endpoint_bound"], "E(8,Y)")
        r = specification(read(RADIAL, "plane2"), parallel=True)
        self.assertEqual(r["graph"]["vertex_bound"], "E(6,Y)")
        sub = subset(r, read(COMPASS, "spindle"), 1000)
        self.assertFalse(sub["subset_test"]["colorable"])

    def test_parallel_coefficients(self):
        # K17 with a smaller common factorial, variable scales, signs and zero bits.
        # Use rational real products summing to T_d(y), so the tree can be
        # tested on N-th powers without constructing high-degree radicals.
        count = 0
        for J in (1, 2, 3):
            K = J**2+1
            big = factorial(J+K-1)
            for d in range(1, J+1):
                for H in combinations(range(K), d+1):
                    D0 = 1+(sum(H)+d) % (J+K-1)
                    N = 512
                    x = F(1, 25**N*big**3)
                    values = []
                    for j in H:
                        D = 1+(2*j+d) % (J+K-1)
                        Dp = 1+(j+3*d) % (J+K-1)
                        c = F(-big*K**(d-1)*(sum(H)-j),
                              d*prod(j-i for i in H if i != j))
                        adj = c*big*big*D0*D0/(D*Dp)
                        self.assertEqual(adj.denominator, 1)
                        self.assertLess(abs(int(adj)).bit_length(), N//4)
                        y = x+F(j, 2*K)
                        # z=3/5+4i/5 rotated by T_d(y)+i sqrt(1-T_d(y)^2).
                        # The two signed products include opposite mixed terms,
                        # which cancel. Use a rational stand-in for the sine.
                        v = chebyshev(d, y)
                        for component in ((9*v-12)/25, (16*v+12)/25):
                            acc = 0
                            for b in range(abs(int(adj)).bit_length()):
                                if abs(int(adj)) & (1 << b):
                                    # Two determinant-scaled components, b doubled
                                    # leaves, the rest of the N leaves at scale D0.
                                    acc += D*Dp*(2*D0)**b * D0**(N-2-b)
                            values.append((1 if adj >= 0 else -1)*acc*component)
                    while len(values) > 1:
                        values = [sum(values[r:r+2]) for r in range(0, len(values), 2)]
                    self.assertEqual(values[0], F(D0, 25)**N)
                    count += 1
        self.assertEqual(count, 1+10+10+45+120+210)

    def test_dyadic_slices(self):
        r = specification(read(RADIAL, "sphere3"), slices=True)
        self.assertEqual(r, read(COMPASS, "sphere3-slices"))
        g = r["graph"]
        self.assertEqual(g["vertex_bound"], "E(6,Y)")
        self.assertEqual(g["height_and_isolating_endpoint_bound"], "E(7,Y)")
        self.assertEqual(g["bound"]["slices"]["p"], 2**41)
        r = specification(read(RADIAL, "spatial4"), slices=True)
        sub = subset(r, read(COMPASS, "three-levels"), 1000)
        self.assertEqual(len(sub["edges"]), 19)
        self.assertFalse(sub["subset_test"]["colorable"])
        self.assertEqual({t for t, in sub["level_indices"]}, {0, 2**26, 2**27})
        self.assertEqual(dict(r, subset=sub), read(COMPASS, "spatial4-slices"))
        with self.assertRaisesRegex(ValueError, "outside dyadic levels"):
            subset(r, read(COMPASS, "bipyramid"))
        with self.assertRaisesRegex(ValueError, "select one"):
            specification(read(RADIAL, "plane2"), parallel=True, slices=True)

    def test_dyadic_levels(self):
        from hn_compass import compass_graph, slice_level
        from hn_transfer import graph
        for n in (2, 3, 4, 7, 16, 19, 101, 2**80):
            for u in (1, 2, 3, 11, 40, 2**200+1):
                d = compass_graph(graph(n, 2, F(1, u)), slices=True)["bound"]["slices"]
                p, N, T = d["p"], d["N"], d["T"]
                self.assertGreaterEqual(p, 65536*n*u*u)
                self.assertLess(p, 131072*n*u*u)
                self.assertEqual(p & (p-1), 0)
                self.assertLess((T-1)**2, 4096*n*u*u)
                self.assertLessEqual(4096*n*u*u, T*T)
                self.assertEqual(N, p*T)
                self.assertLess(N*N, (1 << 48)*n**3*u**6)
        # A nontrivial formal representation of a dyadic coordinate.
        field = Tower(3)
        a = field.sub(field.sqrt(F(8)), field.mul(F(2), field.sqrt(F(2))))
        args = {"p": 128, "N": 384}
        for i in (0, 1, 75, 128, 383):
            self.assertEqual(slice_level(field, field.add(a, F(i, 128)), args), i)
        for v in (F(-1, 128), F(1, 3), F(3), F(1, 256), field.sqrt(F(2))):
            with self.assertRaisesRegex(ValueError, "outside dyadic levels"):
                slice_level(field, field.add(a, v), args)

    def test_rounded_step_error(self):
        # Y7-Y8 with a finite two-choice law and exact squared lengths.
        from itertools import product
        for row in [(3, 4, 0, 5), (0, 0, -1, 1), (1, -2, 2, 3),
                    (-1, 2, -4, -2, 5), (2, -7, 2, 4, 1, 1, -5, 10)]:
            y = [F(t, row[-1]) for t in row[:-1]]
            self.assertEqual(sum(t*t for t in y), 1)
            for p in (4, 8, 13, 2**18):
                def choices(t):
                    lo = (p*t)//1
                    a = p*t-lo
                    return [(lo, 1-a), (lo+1, a)]
                err = wrap = F(0)
                for alt in product(*(choices(t) for t in y)):
                    w = prod(v for _, v in alt)
                    err += w*abs(F(sum(i*i for i, _ in alt), p*p)-1)
                    wrap += w*F(sum(abs(i) for i, _ in alt), p)
                self.assertLessEqual(err, F(1, p)+F(len(y), 4*p*p))
                self.assertEqual(wrap, sum(map(abs, y)))

    def test_dependent_square_roots(self):
        t = Tower(20)
        a, b = t.sqrt(F(2)), t.sqrt(F(8))
        c = t.mul(b, F(1, 2))
        self.assertEqual(t.sign(t.sub(a, c)), 0)
        with self.assertRaisesRegex(ValueError, "division"):
            t.inverse(t.sub(a, c))
        # Nonzero value with zero formal norm, using dependent generators.
        y = t.add(a, c)
        self.assertEqual(t.sign(t.sub(t.inverse(y), t.mul(a, F(1, 4)))), 0)
        x = t.sub(a, F(1))
        self.assertEqual(t.sign(t.sub(t.inverse(x), t.add(a, F(1)))), 0)
        self.assertEqual(t.sign(t.sub(t.sqrt(t.mul(x, x)), x)), 0)
        self.assertEqual(t.sign(t.sub(t.sqrt(t.mul(x, x)), t.neg(x))), 1)
        self.assertEqual(t.sign(t.sqrt(t.sub(a, c))), 0)
        self.assertEqual(t.sqrt(F(49, 64)), F(7, 8))
        p, q = t.sqrt(t.add(F(2), a)), t.sqrt(t.sub(F(2), a))
        self.assertEqual(t.sign(t.sub(t.mul(p, q), a)), 0)
        for err in (F(1, 2**180), F(-1, 2**180)):
            self.assertEqual(t.sign(t.add(t.sub(a, c), err)), int(err > 0)-int(err < 0))

    def test_program_rejections(self):
        r = specification(read(RADIAL, "plane2"))
        for ops, reason in [
                ([["-", 0, 1], ["sqrt", 2]], "negative"),
                ([["/", 1, 0]], "division"),
                ([["+", 0, 2]], "register"),
                ([["+", True, 0]], "integer"),
                ([["sqrt", 0, 0]], "arity"),
                ([["cos", 0]], "instruction"),
                ([["+", 1, 1], ["sqrt", 2]], "radical")]:
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                subset(r, {"operations": ops, "vertices": [[0, 1]]}, max_roots=0)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            subset(r, {"operations": [["+", 1, 1], ["sqrt", 2], ["*", 3, 3]],
                       "vertices": [[0, 2], [0, 4]]})
        ex = read(COMPASS, "spindle")
        with self.assertRaisesRegex(ValueError, "instruction limit"):
            subset(r, ex, max_ops=3)
        with self.assertRaisesRegex(ValueError, "vertex limit"):
            subset(r, ex, max_vertices=3)
        with self.assertRaisesRegex(ValueError, "node limit"):
            subset(r, ex, 1)
        full = read(RADIAL, "spatial4")
        full["tests"][0]["label_pairs"][0][-1] = "-1"
        with self.assertRaisesRegex(ValueError, "labelled inequality"):
            specification(full)

    def test_interpolation(self):
        # K5 with the smaller divisible factorial (J+K-1)!.
        count = 0
        for J in range(1, 5):
            K = J**2+1
            big = factorial(J+K-1)
            x = F(1, 289*big)
            for d in range(1, J+1):
                values = [chebyshev(d, x+F(j, 2*K)) for j in range(K)]
                for A in combinations(range(K), d+1):
                    total = F(0)
                    for j in A:
                        c = F(-big*K**(d-1)*(sum(A)-j),
                              d*prod(j-i for i in A if i != j))
                        self.assertEqual(c.denominator, 1)
                        self.assertLessEqual(abs(c), big*K**J)
                        total += c*values[j]
                    self.assertEqual(total, big*x)
                    count += 1
        self.assertEqual(count, 9780)

    def test_encoded_addition(self):
        # Work with the squares after dividing every encoded length by lambda.
        def difference(a, b):
            return abs(a-b)

        for i in range(32):
            for j in range(32):
                a, b = F(i, 32), F(j, 32)
                v = difference(difference(1, a), b)
                value = difference(1, v) if a+b < 1 else v
                self.assertEqual(value, (a+b) % 1)

    def test_tag_projections(self):
        # Uniform projection on order 2^i inside a cyclic group of order 2^6.
        def projection(i, k):
            return int(k % (1 << i) == 0)

        for i in range(1, 6):
            for k in range(64):
                self.assertEqual(projection(i, 2*k), projection(i-1, k))
                self.assertEqual(projection(i, k)*projection(i-1, k), projection(i+1, 2*k))
                self.assertLessEqual(projection(i+1, k), projection(i, k))
                for l in range(64):
                    self.assertGreaterEqual(projection(i-1, k+l),
                                            projection(i-1, k)*projection(i-1, l))


if __name__ == "__main__":
    unittest.main()
