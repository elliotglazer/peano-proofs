"""Small inputs and rejected inputs for the examples in hn_branches."""
from fractions import Fraction as F
import unittest

import hn_branches as br


class Examples(unittest.TestCase):
    def test_gapped_class(self):
        self.assertEqual(br.test_block(15, [1, 7, 11]), 7)

    def test_signed_unit_row(self):
        br.check_row((F(-3, 5), F(4, 5), F(0)))

    def test_row_norm(self):
        with self.assertRaisesRegex(ValueError, "row norm"):
            br.check_row((F(1), F(1, 100)))

    def test_incomplete_orbit(self):
        with self.assertRaisesRegex(ValueError, "quarter turns"):
            br.check_rotations(5)

    def test_block_range(self):
        with self.assertRaisesRegex(ValueError, "block"):
            br.test_block(3, [1, 3])


if __name__ == "__main__":
    unittest.main()
