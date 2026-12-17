"""Cross-check finite certificates and exercise deliberately invalid data."""
from base64 import b64decode, b64encode
from copy import deepcopy
from fractions import Fraction
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path
import unittest
from unittest.mock import patch

import check_curtis_detector as bar
import check_height_zero as height
import verify_quadratic_parity as parity
import hn_transfer
import check_hn_five as five
import check_hn_annulus as annulus

ROOT = Path(__file__).resolve().parents[1] / "research"


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf8"))


def replay_height(winding, candidate):
    # JSON equality must distinguish a Boolean from the integer one.
    actual = json.loads(json.dumps(height.fixture(winding)))
    if json.dumps(candidate, sort_keys=True) != json.dumps(actual, sort_keys=True):
        raise ValueError("fixture disagrees with cellular calculation")


def check_pair(a, b, proposed):
    # Direct binomial coefficients, independent of the bit-subset test.
    n = a + b
    expected = sum(1 << r for r in range(n // 3 + 1)
                   if b >= r and comb(n - 3*r, b - r) % 2)
    if proposed != expected:
        raise ValueError("incorrect binomial pairing")


class Evidence(unittest.TestCase):
    def test_parity_reexpanded(self):
        d = read("quadratic-parity-7235.json")
        self.assertEqual(parity.verify(d), (10300, 3))
        raw = b64decode(d["data"], validate=True)
        by_row = zip(*[iter(raw)] * 4, strict=True)
        odd = set()
        for t, count in zip((1, 2, 3, 4, 7), (3876, 2619, 213, 524, 3)):
            for _ in range(count):
                row = tuple(x - d["exponent_bias"] for x in next(by_row))
                for shift in ((0, 0, 0, 0), (t, 0, t*t, 0), (0, t, 0, t*t)):
                    odd ^= {tuple(a+b for a, b in zip(row, shift))}
        self.assertIsNone(next(by_row, None))
        self.assertEqual(odd, {(0, 0, 0, 0)})
        self.assertEqual(Fraction(1, 2) - Fraction(1, 6*sum(d["counts"])),
                         Fraction(10852, 21705))

    def test_parity_tampering(self):
        d = read("quadratic-parity-7235.json")
        b = b64decode(d["data"])
        for bad in (b[:-1], b[:4] + b[:4] + b[8:], bytes([b[0] ^ 128]) + b[1:]):
            with self.assertRaises(ValueError):
                parity.verify(d | {"data": b64encode(bad).decode("ascii")})
        with self.assertRaises(ValueError):
            parity.verify(d | {"times": [1, 2, 3, 4, 6]})

    def test_bockstein_and_negative_controls(self):
        for k, answer in [(3, 2), (9, 0)]:
            data = read(f"smith-toda-fixtures/winding-{k}-mod-3.json")
            replay_height(k, data)
            self.assertEqual(data["bockstein_pairing"], answer)
            for key, bad in (("accepts", int(data["accepts"])),
                             ("bockstein_pairing", 2-answer), ("facets", data["facets"][1:])):
                with self.assertRaises(ValueError):
                    replay_height(k, data | {key: bad})

    def test_detector_coefficients_and_negative_control(self):
        for n in range(2, 129):
            for a in range(1, n):
                check_pair(a, n-a, bar.coordinates(a, n-a))
        with self.assertRaises(ValueError):
            check_pair(32, 32, bar.coordinates(32, 32) ^ 1)

    def test_marked_tetrahedra(self):
        data = read("hn-radial/sphere3.json")
        self.assertEqual(hn_transfer.verify(data)["gap"], "1/1000")
        for test, off, b in zip(data["tests"], (0, 7), (100, 170), strict=True):
            def point(p):
                self.assertTrue(all(a == 0 for a, _ in p))
                return tuple(16*Fraction(x) for _, x in p)
            v = list(map(point, test["points"]))
            self.assertEqual(v[0], (off,)*3)
            self.assertTrue(all(sum((x-y)**2 for x, y in zip(a, c)) == 128
                                for a, c in combinations(v[1:], 2)))
            constant, terms = hn_transfer.local_test(test, 6, 5, 7776)
            self.assertEqual(constant, Fraction(8*b, 5000))
            self.assertEqual(terms, {(i, j): Fraction((-1 if i == 0 else 1)*b, 1000)
                                     for i, j in combinations(range(5), 2)})
        for wrong in ({"unit": 0}, {"constant": "1/10"},
                      {"radial": data["radial"] | {"terms": 2}}):
            with self.assertRaises(ValueError):
                hn_transfer.verify(data | wrong)
        altered = deepcopy(data)
        altered["tests"][0]["label_pairs"][0][-1] = "-10"
        with self.assertRaisesRegex(ValueError, "labelled inequality"):
            hn_transfer.verify(altered)

    def test_three_dimensional_mesh(self):
        # T3, in thousandths. Group the polynomial by powers of j^2 first.
        # This cross-check uses the four moments, without the Horner routine.
        den = 128 * 16**2
        f = factorial(159)
        scale = f * den**79
        factors = []
        for i in range(80):
            moment = 1000*128**i + 400*48**i + 170*27**i + 510*251**i
            factors.append((-1)**i * (f // factorial(2*i+1)) * den**(79-i) * moment)
        low, j = min((91*scale + sum(c * j**(2*i) for i, c in enumerate(factors)), j)
                     for j in range(513))
        self.assertEqual(j, 73)
        self.assertGreaterEqual(5*low, 8*scale)
        self.assertEqual(low * 10**6 // scale, 1702184)
        self.assertLess(low, 2*scale)  # A claim of 0.002 at every node fails.
        self.assertGreater(Fraction(8, 5000) - Fraction(1, 2048), Fraction(1, 1000))

    def test_five_colour_geometry_rejects_invalid_data(self):
        # PL-K4. Restore the original geometry between failures.
        steps = five.U.copy()
        steps.remove((12, 0, 0, 0))
        steps.add((13, 0, 0, 0))
        with patch.object(five, "U", steps), self.assertRaises(AssertionError):
            five.triple()
        bad = five.H.copy()
        bad[0] = five.O
        with patch.object(five, "H", bad), self.assertRaises(AssertionError):
            five.linkage()
        one = annulus.F(1)
        with patch.object(annulus, "radical", lambda n: (one, one)), self.assertRaises(ArithmeticError):
            annulus.spindle()


if __name__ == "__main__":
    unittest.main(verbosity=2)
