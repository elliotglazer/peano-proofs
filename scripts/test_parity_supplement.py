"""Invalid-data controls for check_parity_supplement.py (Python 3.11+)."""
import json
import unittest

import check_parity_supplement as replay


class SupplementTest(unittest.TestCase):
    def setUp(self):
        self.source = replay.DATA.read_text(encoding="utf8")
        self.obj = json.loads(self.source)
        self.rows = self.obj["multipliers"]

    def invalid(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            replay.decode(json.dumps(self.obj))

    def test_duplicate_key(self):
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            replay.decode('{"multipliers":{},' + self.source.lstrip()[1:])

    def test_unexpected_field(self):
        self.obj["bias"] = 10
        self.invalid("fields")

    def test_coordinate_order(self):
        self.obj["variables"] = ["x", "u", "y", "v"]
        self.invalid("order")

    def test_missing_time(self):
        del self.rows["4"]
        self.invalid("times")

    def test_wrong_time(self):
        self.rows["07"] = self.rows.pop("7")
        self.invalid("times")

    def test_wrong_length(self):
        self.rows["3"].pop()
        self.invalid("block length")

    def test_wrong_dimension(self):
        self.rows["1"][0].append(0)
        self.invalid("exponent")

    def test_boolean_is_not_integer(self):
        self.rows["3"][0][0] = True
        self.invalid("exponent")

    def test_floating_exponent(self):
        self.rows["4"][0][0] = -2.0
        self.invalid("exponent")

    def test_repeated_term(self):
        self.rows["7"][0] = self.rows["7"][1]
        self.invalid("repeated")

    def test_wrong_parity_with_right_lengths(self):
        self.rows["1"][0][0] += 100
        blocks = replay.decode(json.dumps(self.obj))
        with self.assertRaisesRegex(ValueError, "wrong parity"):
            replay.verify(blocks, replay.SUPPORT_113)

    def test_single_odd_term_off_origin(self):
        # All multiplicities and support sizes survive this translation.
        old = replay.decode(self.source)
        blocks = {t: replay.shift((0, 0, -1, 0), vals) for t, vals in old.items()}
        with self.assertRaisesRegex(ValueError, "wrong parity"):
            replay.verify(blocks, replay.SUPPORT_113)

    def test_multiplier_swap(self):
        blocks = replay.ten_times()
        blocks[14], blocks[17] = blocks[17], blocks[14]
        with self.assertRaisesRegex(ValueError, "wrong parity"):
            replay.verify(blocks, replay.SUPPORT_27)

    def test_wrong_histogram(self):
        blocks = replay.decode(self.source)
        with self.assertRaisesRegex(ValueError, "multiplicities"):
            replay.verify(blocks, replay.SUPPORT_113, histogram={1: 1, 2: 169})

    def test_mistaking_period_for_identity(self):
        _, blocks = replay.side(1)
        with self.assertRaisesRegex(ValueError, "wrong parity"):
            replay.verify(blocks, {1: 3, 3: 3, 4: 2})

    def test_duplicated_polynomial(self):
        p = {(2, 0, ()): 1}
        with self.assertRaisesRegex(ValueError, "collision"):
            replay.weight([p, p])

    def test_unmarked_maximum(self):
        p, q = {(1, 0, ()): 1}, {(2, 0, ()): 1}
        with self.assertRaisesRegex(ValueError, "mark below maximum"):
            replay.weight([p, q])


if __name__ == "__main__":
    unittest.main(verbosity=2)
