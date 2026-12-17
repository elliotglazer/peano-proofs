"""Exact checks for the branching construction and its two graph descriptions."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import unittest

from hn_compass import program_fits, specification, subset
from hn_near import compile_near

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent


def read(path):
    return json.loads((RESEARCH / path).read_text(encoding="utf-8"))


class Branches(unittest.TestCase):
    def test_saved_branches(self):
        for name in ("sphere3", "spatial4"):
            raw = read(f"hn-radial/{name}.json")
            result = specification(raw, branches=True)
            g = result["graph"]
            self.assertEqual(g["vertex_bound"], "E(4,Z)")
            self.assertEqual(g["coordinate_degree_bound"], "E(4,Z)")
            self.assertEqual(g["height_and_isolating_endpoint_bound"], "E(5,Z)")
            self.assertEqual(g["bound"]["j"], 3)
            self.assertEqual(g["bound"]["slices"], specification(raw, powers=True)
                             ["graph"]["bound"]["slices"])
            if name == "spatial4":
                result["subset"] = subset(result, read("hn-compass/three-levels.json"), 1000)
                self.assertEqual(len(result["subset"]["edges"]), 19)
                self.assertFalse(result["subset"]["subset_test"]["colorable"])
            self.assertEqual(result, read(f"hn-compass/{name}-branches.json"))

    def test_shared(self):
        raw = read("hn-radial/sphere3.json")
        result = specification(raw, shared=True)
        self.assertEqual(result, read("hn-compass/sphere3-shared.json"))
        g = result["graph"]
        self.assertEqual(g["bound"]["X"], 68728)
        self.assertEqual(g["bound"]["h"], "E(2,Z-2)")
        self.assertEqual(g["bound"]["slices"]["p"], 2**41)
        self.assertEqual(g["bound"]["slices"]["T"], 348517)
        self.assertEqual(g["bound"]["slices"]["N"], 766396987955216384)
        self.assertEqual(g["vertex_bound"], "E(4,Z)")
        self.assertEqual(g["coordinate_degree_bound"], "E(3,Z)")
        self.assertEqual(g["height_and_isolating_endpoint_bound"], "E(4,Z)")
        self.assertTrue(program_fits(g["bound"], 2**10000))
        other = specification(read("hn-radial/spatial4.json"), shared=True)
        sub = subset(other, read("hn-compass/three-levels.json"), 1000)
        self.assertEqual(len(sub["edges"]), 19)
        self.assertFalse(sub["subset_test"]["colorable"])

    def test_modes(self):
        d = read("hn-near/bipyramid.json")
        a = compile_near(d, branches=True)
        b = compile_near(d, shared=True)
        self.assertEqual(a["graph"]["bound"] | {"h": "E(2,Z-2)"}, b["graph"]["bound"])
        self.assertEqual(a["graph"]["vertex_bound"], "E(4,Z)")
        self.assertEqual(a["gap"], b["gap"])
        for x in ("branches", "shared"):
            for y in ("slices", "powers", "parallel", "branches", "shared"):
                if x != y:
                    with self.assertRaisesRegex(ValueError, "select one"):
                        compile_near(d, **{x: True, y: True})

    def test_reference_drops(self):
        # A cyclic action and band events defined by shifted Boolean tests.
        # At each child the current tests and their translates must both pass.
        n, depth = 13, 7
        laws = [(0, i, i, j) for i, j in product([1, 3], [2, 5])]
        worst = F(0)

        @lru_cache(maxsize=None)
        def check(A, remaining):
            nonlocal worst
            if not remaining:
                return F(0), F(1)
            drops = []
            future, best = F(0), F(1)
            for law in laws:
                drop = F(0)
                mean = [F(0)]*n
                for w in law:
                    shifted = frozenset((x-w) % n for x in A)
                    child = A & shifted
                    d = F(len(A)-len(child), n)
                    drop += d/len(law)
                    self.assertEqual(F(len(A ^ shifted), n), 2*d)
                    for x in shifted:
                        mean[x] += F(1, len(law))
                    total, minimum = check(child, remaining-1)
                    future += total/(len(laws)*len(law))
                    best = min(best, minimum)
                norm = sum((a-int(x in A))**2 for x, a in enumerate(mean))/n
                self.assertLessEqual(norm, 2*drop)
                worst = max(worst, norm)
                drops.append(drop)
            average = sum(drops)/len(laws)
            self.assertLessEqual(max(drops), len(laws)*average)
            self.assertLessEqual(average+future, F(len(A), n))
            return average+future, min(best, average)

        total, best = check(frozenset(range(n))-{0, 2, 7}, depth)
        self.assertGreater(worst, 0)
        self.assertLessEqual(depth*best, total)
        self.assertLessEqual(total, 1)

    def test_sample_counts(self):
        for d, B, i in product((1, 3, 1000), (0, 2, 120, 2**5000), (1, 5, 80)):
            # beta = 2^-i. Check (BB4) even rounding the log of B+2 down.
            D = 64*(B+1)*2**i
            m = (D-1).bit_length()
            C = 1024*(1+d*m)*2**(2*i)
            self.assertLessEqual(C, 2**(16+2*i)*d*((B+2).bit_length()+i))
            # D^d <= 2^(md), e^j >= 2^j in the union bound.
            self.assertGreater(C//(128*2**(2*i)), 2+d*m)


if __name__ == "__main__":
    unittest.main()
