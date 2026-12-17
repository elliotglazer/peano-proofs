"""Arithmetic regression tests for the field and rotation papers."""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import unittest

from hn_compass import Tower
from hn_near import agreement_bound

ROOT = Path(__file__).resolve().parents[1]


def cell(field, x):
    """Nearest multiple of 2/1001. Halfway values go to the right."""
    a, b = -1024, 1024
    while b-a > 1:
        j = (a+b)//2
        if field.sign(field.sub(x, F(2*j-1, 1001))) >= 0:
            a = j
        else:
            b = j
    return F(2*a, 1001)


def completion(approximation):
    return approximation >= F(3, 2)


class FieldsTests(unittest.TestCase):
    def test_fourteen(self):
        raw = json.loads((ROOT / "research" / "hn-compass" / "fourteen.json")
                         .read_text(encoding="utf8"))
        field = Tower(3)
        values = field.evaluate(raw["operations"])
        exact = [tuple(values[i] for i in v) for v in raw["vertices"]]
        self.assertEqual([len(v) for v in exact], [4]*14)
        rounded = [tuple(cell(field, x) for x in v) for v in exact]
        self.assertEqual(len(set(rounded)), 14)
        for p, q in zip(exact, rounded):
            for x, y in zip(p, q):
                self.assertLessEqual(field.sign(field.sub(x, y+F(1, 1001))), 0)
                self.assertGreaterEqual(field.sign(field.sub(x, y-F(1, 1001))), 0)
                t = field.mul(x, x)
                if any(field.sign(field.sub(t, z)) == 0
                       for z in (0, F(1, 2), F(1, 8), F(5, 8))):
                    continue
                self.assertEqual(field.sign(field.add(
                    field.mul(t, field.sub(field.mul(64, t), 24)), 1)), 0)
        a = F(4, 1001)
        edges = {}
        for i, j in combinations(range(14), 2):
            t = field.squared_distance(exact[i], exact[j])
            self.assertGreater(field.sign(t), 0)
            d2 = sum((x-y)**2 for x, y in zip(rounded[i], rounded[j]))
            self.assertNotEqual(d2, 1)
            selected = (1-a)**2 <= d2 <= (1+a)**2
            self.assertEqual(selected, field.sign(field.sub(t, 1)) == 0)
            if selected:
                edges[i, j] = F(1)
        self.assertEqual(len(edges), 57)
        self.assertEqual(agreement_bound(14, edges, 6, 1, 1000), 109)
        with self.assertRaisesRegex(ValueError, "agreement bound fails"):
            agreement_bound(14, edges, 6, 2, 1000)
        self.assertLess(64*a**3, F(1, 480)**2)
        gap = 1 - F(5, 6)*57*F(1, 480)
        self.assertEqual(gap, F(173, 192))
        self.assertEqual(gap/57, F(173, 10944))
        self.assertLess(63*gap, 57)
        self.assertGreaterEqual(64*gap, 57)

    def test_rounding_threshold(self):
        self.assertTrue(completion(2-F(1, 4)))
        self.assertFalse(completion(1+F(1, 4)))
        self.assertTrue(completion(F(3, 2)))
        self.assertFalse(completion(F(3, 2) - F(1, 2**128)))
        f = Tower(1)
        self.assertEqual(cell(f, F(-1, 1001)), 0)
        self.assertEqual(cell(f, F(1, 1001)), F(2, 1001))

    def test_factorial_endpoint(self):
        b = 2**16
        # The coarse exponent bound alone would give the wrong inequality.
        self.assertGreater((512*b)**16, b**23)
        self.assertEqual(8*(512*b)**14*(16+9), F(25, 2**15)*b**23)
        self.assertLess(8*(512*b)**14*(16+9) + 4*b**16, b**23)

    def test_signed_chord_identity(self):
        # Laurent coefficients of FR's propagation step, including negative
        # powers and coincident terms.
        from collections import Counter
        for x in range(-12, 13):
            for h in range(-8, 9):
                p = -2
                right = Counter([p+h+abs(x+h), p+h-abs(x+h)])
                right.subtract([p+abs(x), p-abs(x)])
                left = Counter([p+x+2*h])
                left.subtract([p+x])
                self.assertEqual({i: v for i, v in left.items() if v},
                                 {i: v for i, v in right.items() if v})


if __name__ == "__main__":
    unittest.main()
