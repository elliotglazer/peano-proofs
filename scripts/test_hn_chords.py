"""Exact small checks for the two chord construction (CC1)-(CC24). No large box is expanded."""

from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json
import unittest

from hn_compass import program_fits, specification, subset
from hn_near import compile_near

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent


def read(path):
    return json.loads((RESEARCH / path).read_text(encoding="utf-8"))


def chebyshev(x, d):
    u, v = 1, x
    for _ in range(d):
        u, v = v, 2 * x * v - u
    return u


def circle(q):
    return (1 - q * q) / (1 + q * q), 2 * q / (1 + q * q)


def times(z, w):
    x, y = z
    r, s = w
    return x * r - y * s, x * s + y * r


def power(z, n):
    v = (1, 0)
    for _ in range(n):
        v = times(v, z)
    return v


class Checks(unittest.TestCase):
    def test_specification(self):
        for name in ("sphere3", "spatial4"):
            result = specification(read(f"hn-radial/{name}.json"), chords=True)
            g = result["graph"]
            b = g["bound"]
            self.assertEqual((b["j"], b["Z_exponent"]), (2, 1024))
            self.assertEqual(b["h"], "E(1,floor(Z/8))")
            self.assertEqual(g["vertex_bound"], "E(3,Z)")
            self.assertEqual(g["coordinate_degree_bound"], "E(2,Z)")
            self.assertEqual(g["height_and_isolating_endpoint_bound"], "E(3,Z)")
            self.assertTrue(program_fits(b, 2**100000))
            if name == "spatial4":
                result["subset"] = subset(result, read("hn-compass/three-levels.json"), 1000)
                self.assertEqual(len(result["subset"]["edges"]), 19)
                self.assertFalse(result["subset"]["subset_test"]["colorable"])
            else:
                self.assertEqual(b["X"], 68728)
                self.assertEqual(b["slices"], dict(p=2**41, u=3144, T=348517,
                                                   N=766396987955216384))
                self.assertEqual(result["gap"], "1/1000")
            self.assertEqual(result, read(f"hn-compass/{name}-chords.json"))

    def test_near(self):
        raw = read("hn-near/bipyramid.json")
        result = compile_near(raw, chords=True)
        self.assertEqual(result["graph"]["vertex_bound"], "E(3,Z)")
        self.assertEqual(compile_near(raw, shared=True)["gap"], result["gap"])
        for opt in ("parallel", "slices", "powers", "branches", "shared"):
            with self.assertRaisesRegex(ValueError, "select one"):
                compile_near(raw, chords=True, **{opt: True})

    def test_chords(self):
        for J in range(1, 10):
            D = 2 * J
            A = 64 * D * D
            b = circle(F(1, 10 * D))
            self.assertTrue(1 <= A * (1 - b[0]) < 2)
            for i in range(1, J + 1):
                for j in range(i):
                    d = i - j
                    x = 2 * power(b, d)[1]
                    self.assertGreater(x, 0)
                    chord = tuple(a - c for a, c in zip(power(b, 2 * i), power(b, 2 * j)))
                    self.assertEqual(chord, times((0, x), power(b, i + j)))
                    for r in range(1, J + 1):
                        y = 2 * power(b, r)[1]
                        p = 2 * (chebyshev(b[0], d + r) - chebyshev(b[0], abs(d - r)))
                        self.assertEqual(x * y, -p)

    def test_wrapped_top_coefficients(self):
        for D in range(2, 9):
            A = 64 * D * D
            H, L = A - 2, 13
            for d in range(2, D + 1):
                gamma, c = F(7, 9), 2 ** d
                for z in (F(-123456789, 17), F(5, 8), F(987654321, 91)):
                    j = ceil(-A * L * z)
                    t = [z + F(H * L + j + k, A * L) for k in range(d + 1)]
                    p = [2 * gamma * (chebyshev(x, d) - chebyshev(x, d - 2)) for x in t]
                    top = gamma * c / (A * L) ** d
                    nxt = gamma * c * d * z / (A * L) ** (d - 1) + d * (H * L + j) * top
                    remainder = [v - top * k**d - nxt * k ** (d - 1) for k, v in enumerate(p)]
                    for _ in range(d - 1):
                        remainder = [y - x for x, y in zip(remainder, remainder[1:])]
                    self.assertEqual(remainder, [0, 0])
                    self.assertTrue(0 <= H * L + j + A * L * z < A * L)

    def test_residue_reduction(self):
        from math import floor
        from itertools import product
        z = [F(-10**600, 17), F(3, 11), F(10**560, 71)]
        A, L = 512, 13
        reduced = [x - F(floor(A*L*x), A*L) for x in z]
        for n in product(range(5), repeat=3):
            orig, new = (sum(a*b for a, b in zip(n, v)) for v in (z, reduced))
            for k in (0, L-1):
                t = [w + F((A-2)*L+ceil(-A*L*w)+k, A*L) for w in (orig, new)]
                self.assertEqual(t[0], t[1])
                self.assertTrue(A-2 <= A*t[0] < A-1)

    def test_two_gram_margins(self):
        for n in (4, 8, 13, 23, 100, 1024, 2345678):
            a = F(1, n)
            xi, J = a**8 / 2**20, ceil(2**14 / a**8)
            first = a**2
            second = a**4 / 16
            third = a**8 / 4096
            for v, lower in ((first, second), (second, third)):
                self.assertGreater((v - 5 * xi)**2 - F(1, J+1) - 5 * xi, lower)

    def test_denominator_slack(self):
        for B in (2**16, 2**16 + 1, 2**200):
            d = B
            log_upper = B**9 + (d - 1) * (B**9 + (200 * B * d).bit_length())
            self.assertLess(log_upper, 2 * B**10)


if __name__ == "__main__":
    unittest.main()
