"""Regression tests for the weighted near-unit verifier and optional small witnesses."""
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path
import unittest

from hn_compass import subset
from hn_near import agreement_bound, compile_near, recover, sqrt_ceiling
from hn_transfer import verify

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent
TOL = F(1, 10**9)


def read(name, folder="hn-near"):
    return json.loads((RESEARCH / folder / (name+".json")).read_text(encoding="utf-8"))


class TestNear(unittest.TestCase):
    def test_weighted_minimum(self):
        # Compare branch pruning and symmetry with every binary edge pattern.
        pairs = list(combinations(range(4), 2))
        for mask in range(1, 2**len(pairs)):
            w = {e: F(2*i+1, 17) for i, e in enumerate(pairs) if (mask >> i) & 1}
            for k in (2, 3):
                b = min(sum(v for (i, j), v in w.items() if c[i] == c[j])
                        for c in product(range(k), repeat=4))
                agreement_bound(4, w, k, b, 200)
                with self.assertRaisesRegex(ValueError, "agreement bound"):
                    agreement_bound(4, w, k, b+F(1, 1000), 200)

    def test_direct_radial_crosscheck(self):
        d = {"dimension": 4, "colors": 2, "agreement": 1,
             "points": [[0]*4, [1, 0, 0, 0], ["1/2"]*4],
             "pairs": [[0, 1, 1], [0, 2, "3/2"], [1, 2, 2]]}
        rec = compile_near(d)
        self.assertEqual(rec["radial_error_bound"], "0")
        self.assertEqual(rec["gap"], "1/2")
        raw = rec["radial_certificate"]
        raw["radial"] = {"radius": 1, "terms": 2, "subdivisions": 1}
        check = verify(raw)
        self.assertEqual(rec["gap"], check["gap"])
        self.assertEqual(check["graph"]["normalised_gap"], "1/9")
        self.assertEqual(rec["graph"]["normalised_gap"], "1/9")
        self.assertEqual(rec["graph"]["bound"]["X"], check["graph"]["bound"]["X"])

    def test_saved_examples(self):
        for name, k, m, ops in [("spindle", 3, 11, 52), ("bipyramid", 4, 19, 76),
                                ("fourteen", 6, 57, 40)]:
            with self.subTest(layout=name):
                d = read(name)
                r = compile_near(d)
                self.assertEqual(r["exact_selected_pairs"], 0)
                self.assertEqual(r["pair_count"], m)
                self.assertEqual(r["graph"]["excluded_colors"], k)
                self.assertGreater(F(r["gap"]), F(499, 1000))
                g = recover(r, 128, TOL)
                self.assertEqual(g["status"], "exact witness")
                self.assertTrue(g["subset"]["covers_comparisons"])
                self.assertEqual(len(g["subset"]["operations"]), ops)
                self.assertEqual(g["subset"]["edges"], read(name+"-subgraph", "hn-radial")["edges"])
                rebuilt = subset(r, g["subset"], 1000)
                self.assertEqual(rebuilt["edges"], g["subset"]["edges"])
                self.assertFalse(rebuilt["subset_test"]["colorable"])
                self.assertEqual(dict(r, recovery=g), read(name+"-output"))

    def test_parallel_recovery(self):
        d = read("bipyramid")
        r = compile_near(d, parallel=True)
        self.assertEqual(r["graph"]["vertex_bound"], "E(7,Y)")
        self.assertEqual(r["graph"]["bound"]["Y"], (1 << 56)*17**2)
        self.assertEqual(recover(r, 128, TOL), read("bipyramid-output")["recovery"])
        self.assertEqual(r["gap"], compile_near(d)["gap"])

    def test_slice_recovery(self):
        r = compile_near(read("spindle"), slices=True)
        sub = recover(r, 128, TOL)
        self.assertEqual(sub["status"], "exact witness")
        self.assertEqual(sub["subset"]["level_indices"], [[]]*7)
        r = compile_near(read("bipyramid"), slices=True)
        self.assertEqual(r["graph"]["bound"]["j"], 5)
        # This recognition chooses the old orientation, with irrational heights.
        sub = recover(r, 128, TOL)
        self.assertEqual(sub["status"], "subset check stopped")
        self.assertIn("outside dyadic levels", sub["reason"])

    def test_recovery_is_optional(self):
        d = read("spindle")
        r = compile_near(d)
        self.assertEqual(recover(r, 1, TOL)["status"], "no short code found")
        self.assertEqual(recover(r, 128, F(10))["status"], "subset check stopped")
        # Global translation leaves all lengths and both margins exactly fixed.
        for p in d["points"]:
            p[0] = str(F(p[0])+F(17, 54321))
        shifted = compile_near(d)
        self.assertEqual(shifted["gap"], r["gap"])
        self.assertEqual(shifted["graph"], r["graph"])
        self.assertEqual(recover(shifted, 128, TOL)["status"], "no short code found")

    def test_modulus_and_rejections(self):
        for h in range(1, 10):
            for t in range(12):
                q = F(t, 7)
                y = sqrt_ceiling(q, h)
                self.assertGreaterEqual(y*y, q)
                if y:
                    self.assertLess((y-F(1, 2**h))**2, q)
        d = read("bipyramid")
        for obj, why in [
                (d | {"pairs": []}, "just one"),
                (d | {"width": "-1"}, "width"),
                (d | {"width": 0}, "empty"),
                (d | {"agreement": -1}, "positive"),
                (d | {"agreement": 2}, "agreement bound"),
                (d | {"agreement": "1/1000000"}, "error uses"),
                (d | {"dimension": 2}, "dimension"),
                (d | {"points": d["points"]*2}, "repeated")]:
            self.assertRaisesRegex(ValueError, why, compile_near, obj)
        self.assertRaisesRegex(ValueError, "node limit", compile_near, d, 100, 1)
        del d["width"]
        d["pairs"] = [[0, 1, 1], [0, 1, 1]]
        self.assertRaisesRegex(ValueError, "unordered pair", compile_near, d)
        d["pairs"] = [[0, 1, "-1/2"]]
        self.assertRaisesRegex(ValueError, "positive weights", compile_near, d)


if __name__ == "__main__":
    unittest.main()
