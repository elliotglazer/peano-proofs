"""Exact tests of the displacement lookup and the sparse box interface."""
import copy
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import unittest

import hn_packing as pk
from hn_programs import parse_input


BASE = Path(__file__).resolve().parents[1] / "research" / "hn-packing"


class PackingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = parse_input((BASE/"plane3.json").read_text("utf8"))

    def test_shell_endpoints(self):
        # d=4, so p +/- sqrt(d) can occur exactly.
        self.assertTrue(pk.in_shell(3, (1, 0, 0, 0)))
        self.assertTrue(pk.in_shell(3, (3, 0, 0, 0)))
        self.assertTrue(pk.in_shell(3, (3, 2, 2, 2)))
        self.assertTrue(pk.in_shell(4, (4, 4, 2, 0)))
        self.assertFalse(pk.in_shell(4, (4, 4, 2, 1)))
        self.assertFalse(pk.in_shell(4, (1, 1, 1, 0)))
        self.assertFalse(pk.in_shell(3, (4, 0, 0, 0)))
        self.assertFalse(pk.in_shell(4, (0, 0)))
        with self.assertRaises(ValueError):
            pk.in_shell(1, (0, 0))

    def test_integer_square_root(self):
        for d in range(1, 19):
            for n in range(d+1):
                v = Q(n, d)
                b = pk.root(v, 22)
                self.assertLessEqual(b*b, v)
                self.assertGreater((b+Q(1, 2**22))**2, v)
        with self.assertRaises(ValueError):
            pk.small_angle(Q(3, 5), 4)

    def test_axis(self):
        p = 2**25
        for x, y in ((p, 0), (0, p), (-p, 0), (0, -p)):
            row = pk.coefficient(1, x, y)
            self.assertEqual(row["m"], 667543)
            self.assertEqual(row["bits"], 118)
        self.assertEqual(pk.coefficient(1, p+1, 0)["m"], 0)
        self.assertEqual(pk.coefficient(1, 0, 0)["m"], 0)

    def test_diagonal(self):
        r = 23726566
        for sign, eps in product((-1, 1), repeat=2):
            self.assertEqual(pk.coefficient(1, sign*r, eps*r)["m"], 259552)

    def test_point_contacts(self):
        # In each case the closed rectangle meets the circle only at (3,4).
        for x, y in ((4, 5), (2, 3), (5, 4), (3, 2)):
            self.assertTrue(pk.in_shell(5, (x, y)))
            self.assertFalse(list(pk.intervals(5, x, y)))
            self.assertEqual(pk.approximate(5, x, y, 10**6), 0)

    def test_angular_mass_and_first_moments(self):
        for p in (3, 5, 8):
            denom = 10**5*p
            total = xsum = ysum = mixed = Q(0)
            count = 0
            for x in range(-p, p+1):
                for y in range(-p, p+1):
                    if not pk.in_shell(p, (x, y)):
                        continue
                    count += 1
                    b = pk.approximate(p, x, y, denom)
                    total += b
                    xsum += x*b
                    ysum += y*b
                    mixed += x*y*b
                    self.assertGreater(b, -Q(1, 4*denom))
            self.assertLess(count, 38*p)
            self.assertLess(abs(total-1), Q(count, 4*denom))
            self.assertEqual((xsum, ysum, mixed), (0, 0, 0))

    def test_more_digits(self):
        for u in (1, 3, 8, 123):
            p, den = (2**25)*u**2, 2**47*u**3
            for x, y in ((p, 0), (3*p//5, 4*p//5), (p-1, 1)):
                m = pk.coefficient(u, x, y)["m"]
                val = pk.approximate(p, x, y, den, 24)*den
                self.assertLess(abs(pk.approximate(p, x, y, den)*den-val), Q(1, 4))
                self.assertGreaterEqual(val, m)
                self.assertLess(val-m, 3)

    def test_symbolic_planar(self):
        bounds = pk.planar()["log2"]
        self.assertEqual(bounds["sites"], 76+4*bounds["u"])
        self.assertEqual(bounds["matrix_denominator_upper"], 123+7*bounds["u"])
        self.assertEqual(bounds["precision_denominator"], 21+bounds["D"]+2*bounds["p"])
        for u in (0, True, 1.0):
            with self.assertRaises(ValueError):
                pk.coefficient(u, 0, 0)

    def test_sparse_certificates(self):
        for name, mass, count in (("plane3", 11, 729), ("spatial4", 19, 65536)):
            raw = (BASE/(name+".json")).read_bytes()
            result = pk.verify(raw)
            self.assertEqual(result["box"]["minimum"], "1/"+str(mass))
            self.assertEqual(result["box"]["assignments_with_first_label_fixed"], count)
            self.assertEqual(result["u"], mass)
        with self.assertRaisesRegex(ValueError, "assignment limit"):
            pk.verify((BASE/"plane3.json").read_bytes(), limit=728)

    def test_invalid_sparse_data(self):
        def bad(change, expected):
            data = copy.deepcopy(self.data)
            change(data)
            with self.assertRaisesRegex(ValueError, expected):
                pk.verify(json.dumps(data).encode())
        bad(lambda d: d.update(colours=4), "labelling")
        bad(lambda d: d["edges"].pop(), "labelling")
        bad(lambda d: d["edges"].append(d["edges"][0]), "distinct pairs")
        bad(lambda d: d["edges"][0].__setitem__(2, 0), "positive mass")
        bad(lambda d: d["edges"][0].__setitem__(2, True), "integer")
        bad(lambda d: d["points"][0].__setitem__(0, 0), "outside the shell")
        bad(lambda d: d["points"][0].__setitem__(0, -1), "site outside")
        bad(lambda d: d["points"].append(d["points"][0]), "repeated")
        bad(lambda d: d.update(u=0), "colours or u")
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            pk.verify(b'{"u": 1, "u": 2}')


if __name__ == "__main__":
    unittest.main()
