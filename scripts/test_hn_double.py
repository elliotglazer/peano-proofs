"""Small independent checks of the Cartesian square in hn_double."""
from fractions import Fraction
from itertools import product
from math import gcd
import unittest

from hn_domain import step
from hn_double import (parameters, prefix, scalars, square_key,
                       squarefree_factors, tower, valid_rank)
from hn_read import check_scalar


class Cartesian(unittest.TestCase):
    def test_parameters(self):
        cfg = parameters(259025)
        self.assertEqual(cfg["m"], 778259)
        self.assertEqual(cfg["J"], 3675224216591647214365835264)
        top = cfg["strict_order_bound"]["top"]
        self.assertEqual(cfg["strict_order_bound"]["twos"], 2)
        self.assertEqual(top, cfg["J"] + 1400*cfg["m"] + 4)
        self.assertLess(2**91, top)
        self.assertLess(top, 4*10**27)
        self.assertLess(4*10**27, 2**92)
        self.assertLess(2*top+2, 10**28)
        self.assertLess(2*top+2, 2**93)
        self.assertEqual(parameters(0)["m"], 1184)

    def test_square_classes(self):
        self.assertEqual(squarefree_factors(1), set())
        self.assertEqual(squarefree_factors(330), {2, 3, 5, 11})
        self.assertIsNone(squarefree_factors(12))
        self.assertIsNone(squarefree_factors(49))
        # Rank is two although all three radicands differ.
        terms = ((6, 3), (10, -2), (15, 7))
        self.assertTrue(valid_rank(terms, 2))
        self.assertFalse(valid_rank(terms, 1))
        self.assertFalse(valid_rank(terms+((2, 1),), 2))
        self.assertFalse(valid_rank(((8, 1),), 10))

    def test_exhaustive_tiny_domains(self):
        # Here H=4 and the possible squarefree radicands are 1,2,3.
        # Independent enumeration uses a box of coefficients and reduces
        # every row, including nonprimitive representations.
        for rank in (0, 1, 2):
            expected = set()
            for q in range(1, 5):
                for x, y, z in product(range(-4, 5), repeat=3):
                    if int(y != 0)+int(z != 0) > rank:
                        continue
                    g = gcd(q, x, y, z)
                    row = tuple((a, t//g) for a, t in enumerate((x, y, z), 1) if t)
                    expected.add((q//g, row))
            result = list(scalars(tower(2, 1), rank))
            self.assertEqual(len(set(result)), len(result))
            self.assertEqual(set(result), expected)
            cost = [q+sum(a+abs(c) for a, c in row) for q, row in result]
            self.assertEqual(cost, sorted(cost))

    def test_exact_distance(self):
        x = {2: Fraction(2, 3), 6: Fraction(-1, 2)}
        y = {2: Fraction(-1, 3)}
        self.assertEqual(square_key(x, y), ((1, Fraction(7, 2)), (3, -2)))
        self.assertEqual(square_key(x, x), ())

    def test_edges_and_polynomials(self):
        # Recompute directly by squaring both differences at once, without
        # an index of scalar distances. Stop partway through a square.
        coords, points = [], []
        for row in prefix(0, 127):
            if "scalar" in row:
                q = row["denominator"]
                x = {a: Fraction(c, q) for a, c in row["terms"]}
                check_scalar(x, {k: row[k] for k in ("dyadic", "polynomial")})
                self.assertEqual(row["scalar"], len(coords))
                coords.append(x)
            else:
                self.assertEqual(row["vertex"], len(points))
                pt = tuple(coords[i] for i in row["coordinates"])
                ns = [i for i, prev in enumerate(points) if step(prev, pt)]
                self.assertEqual(ns, row["earlier_neighbours"])
                points.append(pt)
        self.assertEqual((len(coords), len(points)), (12, 127))

    def test_first_square(self):
        coords = []
        earlier = []
        indices = set()
        for row in prefix(259025, 961):
            if "scalar" in row:
                coords.append((row["denominator"], tuple(row["terms"])))
            else:
                indices.add(tuple(row["coordinates"]))
                ns = row["earlier_neighbours"]
                self.assertEqual(ns, sorted(set(ns)))
                self.assertTrue(all(0 <= j < len(earlier) for j in ns))
                earlier.append(set(ns))
        self.assertEqual(len(set(coords)), 31)
        self.assertEqual(indices, set(product(range(31), repeat=2)))
        self.assertEqual(len(earlier), 961)
        self.assertEqual(sum(map(len, earlier)), 902)
        self.assertEqual(sum(len(u & earlier[v]) for u in earlier for v in u), 48)

    def test_limits(self):
        self.assertEqual(list(prefix(1, 0)), [])
        for e in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                parameters(e)
        with self.assertRaises(ValueError):
            list(prefix(0, -1))
        with self.assertRaises(ValueError):
            list(prefix(0, 16, degree=1))


if __name__ == "__main__":
    unittest.main()
