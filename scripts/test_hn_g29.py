"""Failure cases for the G29 verification used in the planar bound."""
import unittest

import hn_g29 as g


class G29Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.adj, cls.dist = g.geometry()

    def test_mask(self):
        with self.assertRaisesRegex(ArithmeticError, "support"):
            g.congruence(["2", "4", "-1", "0"*12, "2"*12], self.dist)

    def test_position_multiplicity(self):
        with self.assertRaisesRegex(ArithmeticError, "pattern"):
            g.congruence(["3", "3", "9", "01"*6, "0"*6+"1"*6], self.dist)

    def test_noncongruent(self):
        with self.assertRaisesRegex(ArithmeticError, "distance"):
            g.congruence(["12", "20", "3", "23"*6, "24"*6], self.dist)

    def test_invalid_index(self):
        with self.assertRaisesRegex(ArithmeticError, "alignment"):
            g.alignment("T"*12, 1 << 29)

    def test_double_radical_reduction(self):
        row = [0]*16
        g.add_product(row, 9, 11, 1)
        # (sqrt(3) tau)(sqrt(33) tau) = 3 sqrt(11) (830+158 sqrt(33)).
        self.assertEqual({i: z for i, z in enumerate(row) if z},
                         {2: 3*830, 1: 3*11*158})

    def test_transform(self):
        # First two vertices adjacent, third isolated. The weight on
        # the forbidden pair must be irrelevant for all six subsets.
        weights = {1: g.A, 2: 8, 4: 4, 3: -10**25, 5: 111, 6: 5}
        self.assertEqual(g.slack([2, 1, 0], weights), (6, g.B, g.B+115, 0))

    def test_bad_dual(self):
        with self.assertRaisesRegex(ArithmeticError, "negative slack"):
            g.slack([0], {1: g.A-g.B-1})


if __name__ == "__main__":
    unittest.main()
