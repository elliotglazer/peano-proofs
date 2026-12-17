"""Exact checks on the finite power-sum reduction and (A1)-(A2).

These are regression tests for a few finite components of the paper proof.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from pathlib import Path
import unittest

from hn_compass import program_fits, specification, subset
from hn_near import compile_near

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent


def read(p):
    return json.loads((RESEARCH / p).read_text(encoding="utf-8"))


def unit_real(n, x):
    """Real part of (x + i*sqrt(1-x*x))**n by complex multiplication."""
    a, b = F(1), F(0)
    for _ in range(n):
        a, b = a*x-b*(1-x*x), a+b*x
    return a


def powers(row, r):
    return tuple(sum(x**i for x in row) for i in range(1, r+1))


class TestMoments(unittest.TestCase):
    def test_power_graph(self):
        for name in ("spatial4", "sphere3"):
            raw = read(f"hn-radial/{name}.json")
            result = specification(raw, powers=True)
            g = result["graph"]
            self.assertEqual(g["bound"]["j"], 4)
            self.assertEqual(g["vertex_bound"], "E(5,Z)")
            self.assertEqual(g["height_and_isolating_endpoint_bound"], "E(6,Z)")
            old = specification(raw, slices=True)["graph"]
            self.assertEqual(g["bound"]["slices"], old["bound"]["slices"])
            self.assertEqual(g["bound"]["Z_exponent"], 2**22)
            self.assertTrue(program_fits(g["bound"], 2**10000))
            if name == "spatial4":
                sg = subset(result, read("hn-compass/three-levels.json"), 1000)
                self.assertFalse(sg["subset_test"]["colorable"])
                self.assertEqual(len(sg["edges"]), 19)
                result["subset"] = sg
            self.assertEqual(result, read(f"hn-compass/{name}-powers.json"))
        self.assertEqual(g["bound"]["X"], 68728)
        with self.assertRaisesRegex(ValueError, "select one"):
            specification(raw, powers=True, slices=True)

    def test_near(self):
        original = read("hn-near/bipyramid.json")
        result = compile_near(original, powers=True)
        self.assertEqual(result["graph"]["vertex_bound"], "E(5,Z)")
        self.assertEqual(result["graph"]["bound"]["slices"],
                         compile_near(original, slices=True)["graph"]["bound"]["slices"])
        with self.assertRaisesRegex(ValueError, "select one"):
            compile_near(original, powers=True, parallel=True)

    def test_equal_moments(self):
        # Small equal-power examples from the parity of the binary digit sum.
        # These test the signed identity, not the large-set count.
        for r in range(10):
            d = r+1
            for scale in (1, 3):
                K = 2**(r+3)
                row = [1+scale*i for i in range(1 << r)]
                plus = [x for i, x in enumerate(row) if bin(i).count("1") % 2 == 0]
                minus = [x for i, x in enumerate(row) if bin(i).count("1") % 2 == 1]
                m = sum(x**r for x in plus)-sum(x**r for x in minus)
                self.assertNotEqual(m, 0)
                if m < 0:
                    plus, minus, m = minus, plus, -m
                for j in range(r):
                    self.assertEqual(sum(a**j for a in plus), sum(a**j for a in minus))
                for C1, C2 in [(1, 1), (2, 3), (5, 4)]:
                    lam, t = F(1, 128), F(1, 12345)
                    x = (t/lam)**2
                    args = []
                    for group, sign in [(plus, 1), (minus, -1)]:
                        for i in group:
                            a = unit_real(d, x+F(i, 2*K))
                            b = unit_real(d, x-F(i, 2*K))
                            args.extend([sign*C1*lam**2*a]*C2)
                            args.extend([sign*(-1)**(d+1)*C2*lam**2*b]*C1)
                    while len(args) > 1:
                        args = [sum(args[j:j+2]) for j in range(0, len(args), 2)]
                    self.assertEqual(args[0], F(2*d*C1*C2*m, K**r)*t**2)

    def test_congruences(self):
        # The mixed-modulus bound r!*p^(r(r-1)/2), with distinct residues.
        for p, r in [(3, 2), (5, 2), (7, 2), (5, 3)]:
            mod = [p**j for j in range(1, r+1)]
            count = Counter()
            for initial in permutations(range(p), r):
                choices = [range(x, p**r, p) for x in initial]
                for t in product(*choices):
                    key = tuple(sum(x**j for x in t) % m for j, m in enumerate(mod, 1))
                    count[key] += 1
            self.assertEqual(set(count.values()), {(2 if r == 2 else 6)*p**(r*(r-1)//2)})

    def test_exponents(self):
        # Exponents in the induction, the prime-count losses, and the budget for G.
        for r in range(2, 80):
            D = r*(r+1)//2
            for t in (0, 1, r, 4*r*r-1):
                s = r*(t+1)
                alpha = D*F(r-1, r)**t
                a = 2*(s-r)-D+alpha
                b = 2*(s-r)+r*(r-1)//2-a
                self.assertEqual(b, r*r-alpha)
                self.assertEqual(r+a+b/r, 2*s-D+alpha*F(r-1, r))
                self.assertGreaterEqual(r+a+b/r, s)
            self.assertLess(alpha, F(1, 2))
        self.assertLess(5*1024*341*F(17, 16), 2**21)
        self.assertLess(300+32*6+F(36+32*3, 16), 1024)
        # Spare space in 2^(V) for the entry logarithms in section 6.1.
        self.assertLess(1000*65536**3, 65536**100//100)


if __name__ == "__main__":
    unittest.main()
