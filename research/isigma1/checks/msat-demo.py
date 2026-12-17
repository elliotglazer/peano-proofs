"""End-to-end tests for erh_lc.py. From the manuscript directory run

    python -B checks/msat-demo.py

The only local dependency is ../erh_lc.py. The synthetic window tests
exercise both failure paths without asserting a counterexample to LC.
"""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import erh_lc as lc


def cli(*args, stdin=""):
    buf = StringIO()
    with patch.object(sys, "stdin", StringIO(stdin)), redirect_stdout(buf):
        code = lc.main(args)
    return code, buf.getvalue().strip()


def elementary_irreducible(f):
    """Independent check for monic polynomials of degrees one to four."""
    d = len(f)-1
    if d == 1:
        return True
    for x in range(-abs(f[0]), abs(f[0])+1):
        if sum(a*x**i for i, a in enumerate(f)) == 0:
            return False
    if d == 4:
        # Remaining possibility (x^2+u*x+v)(x^2+w*x+z).
        bound = 2*(1+max(map(abs, f)))
        for v in range(-abs(f[0]), abs(f[0])+1):
            if v and not f[0] % v:
                z = f[0]//v
                for u in range(-bound, bound+1):
                    w = f[3]-u
                    if v+u*w+z == f[2] and u*z+v*w == f[1]:
                        return False
    return True


class Criterion(unittest.TestCase):
    def test_cli(self):
        code, data = cli("--coeffs", "-8", "-2", "-1", "1", "--n", "2", "--details")
        self.assertEqual(code, 0)
        result = json.loads(data)
        self.assertEqual(result["window"], 38654705664)
        self.assertEqual(result["norm"], 8)
        self.assertEqual(result["comparison"], "binomial")
        self.assertEqual(result["local"], [dict(p=2, degrees=[1, 1, 1],
                          order_index_powers=[1], norm_exponent=3)])
        code, word = cli("--encode", "--coeffs", "0", "1", "--n", "1")
        self.assertEqual((code, word), (0, "10010001011"))
        self.assertEqual(cli("--bits", word), cli("--bits", "-", stdin=word+"\n"))
        self.assertEqual(json.loads(cli("--bits", word)[1])["norm"], 1)
        self.assertEqual(json.loads(cli("--coeffs", "-1", "0", "1", "--n", "2")[1])["lc"],
                         None)

    def test_invalid_is_vacuous(self):
        malformed = ["", "000", "1", "10", "101x", "1001000101",
                     "100100010110", "10"+"1100"+"0101"+"1",
                     "10"+"011000"+"0101"+"1"]
        for word in malformed:
            with self.assertRaises(ValueError, msg=word):
                lc.decode(word)
        for word in malformed + [lc.encode([3, 0, 2], 7), lc.encode([1, 2, 1], 5)]:
            result = lc.evaluate_bits(word)
            self.assertFalse(result["valid_input"])
            self.assertIsNone(result["lc"])
            self.assertTrue(result["predicate"])
            self.assertTrue(lc.predicate(word))
        self.assertFalse(lc.evaluate([0, 1], 0)["valid_input"])
        self.assertFalse(lc.evaluate([1], 1)["valid_input"])

    def test_degree_four_and_below(self):
        cases = {a+(1,) for d in range(1, 5)
                 for a in product(range(-1, 2), repeat=d)}
        cases.update({(-8, -2, -1, 1), (25, 0, 2, 0, 1), (-5, 0, 1),
                      (-4, 0, 0, 0, 1), (6, 0, 5, 0, 1), (1, 0, 0, 0, 1),
                      (1, -150, 325, -20, 1), (12, -4, -5, 1)})
        for f in sorted(cases):
            word = lc.encode(f, 1)
            self.assertEqual(lc.decode(word), (f, 1))
            result = lc.evaluate_bits(word)
            self.assertEqual(result["valid_input"], elementary_irreducible(f), f)
            self.assertTrue(result["predicate"], f)

    def test_rational_and_large_integers(self):
        for n in [1, 2, 10, 31, 2000]:
            expected = lcm(*range(1, n+1))
            self.assertEqual(lc.evaluate([41, 1], n)["norm"], expected)
        code, out = cli("--coeffs", "0", "1", "--n", "2000")
        self.assertEqual(code, 0)
        self.assertEqual(int(json.loads(out)["norm"], 16), lcm(*range(1, 2001)))
        word = lc.encode([-(1 << 16000), 1], 10)
        self.assertEqual(lc.evaluate_bits(word)["norm"], 2520)

    def test_index_and_ramification(self):
        # f=x^2-5 has a repeated factor mod 2, but 2 is inert.
        self.assertEqual(lc.evaluate([-5, 0, 1], 2)["norm"], 1)
        a = lc.evaluate([-5*360**2, 0, 1], 11, details=True)
        self.assertEqual(a["norm"], 4*9*5*11**2)
        self.assertEqual([v["order_index_powers"] for v in a["local"][:3]],
                         [[1]*4, [1]*2, [1]])
        self.assertEqual([v["degrees"] for v in a["local"][:3]],
                         [[2], [2], [1]])
        # Q(sqrt(2),sqrt(-3)) has e=2,f=2 at both 2 and 3.
        b = lc.evaluate([25, 0, 2, 0, 1], 5, details=True)
        self.assertEqual(b["disc_abs"], 3686400)
        self.assertEqual(b["norm"], 4)
        self.assertEqual([v["degrees"] for v in b["local"]], [[2], [2], [2, 2]])

    def test_nonmonogenic(self):
        # Integral basis 1,t,(t^2-t)/2 gives F_2^3 mod 2. The raw polynomial
        # has only two different linear factors mod 2. Scaling worsens the index.
        for k in [1, 12]:
            f = (-8*k**3, -2*k*k, -k, 1)
            r = lc.evaluate_bits(lc.encode(f, 3), details=True)
            # f has no root modulo 3, so the first contribution at 3 is 27.
            self.assertEqual(r["norm"], 8)
            self.assertEqual(r["local"][0]["degrees"], [1, 1, 1])
            self.assertEqual(r["local"][1]["degrees"], [3])
            self.assertNotEqual(r["local"][0]["norm_exponent"], 2)
            self.assertEqual(sum(r["local"][0]["order_index_powers"]), 1 if k == 1 else 7)

    def test_cyclotomic(self):
        # No irreducible reduction at an odd prime is possible for Phi_16.
        r = lc.evaluate([1]+[0]*7+[1], 5, details=True)
        self.assertEqual(r["disc_abs"], 8**8)
        self.assertEqual(r["norm"], 4)
        self.assertEqual([v["degrees"] for v in r["local"]], [[1], [4, 4], [4, 4]])

    def test_comparisons(self):
        # Tiny artificial windows give both kinds of failures.
        self.assertEqual(lc.lc_sides(2, 1, 0)[:2], (False, True))
        self.assertEqual(lc.lc_sides(2, 10, 0)[:2], (True, False))
        self.assertEqual(lc.lc_sides(1, 1, 1)[:2], (True, True))
        for n, norm, w in product(range(1, 9), range(1, 101), range(13)):
            a, b = (n+1)**(n*n), n**(n*n)*norm
            self.assertEqual(lc.lc_sides(n, norm, w)[:2], (a <= b << w, b <= a << w))
        for w in [0, 1, 3, 500]:
            for delta in [-1, 0, 1]:
                self.assertEqual(lc._le_shift((5 << w)+delta, 5, w), delta <= 0)
        self.assertEqual(lc.lc_sides(10**30, 1, 10**50), (True, True, "binomial"))
        self.assertEqual(lc.lc_sides(10**30, 1, 0), (False, True, "binomial"))
        self.assertEqual(lc.lc_sides(3, 1 << 5000, 1), (True, False, "binomial"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
