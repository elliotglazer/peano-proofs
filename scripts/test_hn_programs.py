"""Positive and adversarial checks for hn_programs, also suitable for python -O."""

import argparse
import contextlib
from copy import deepcopy
from dataclasses import replace
from fractions import Fraction as F
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

# Direct invocation under Python's isolated mode also needs the sibling module.
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import hn_programs as hp


INPUT_DIR = hp.INPUT_DIR
if not INPUT_DIR.exists() and all((HERE / case.name).is_file() for case in hp.CASES):
    INPUT_DIR = HERE


class InputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = [(INPUT_DIR / c.name).read_text(encoding="utf-8") for c in hp.CASES]
        cls.inputs = [hp.parse_input(t) for t in cls.texts]

    def test_actual_inputs_and_full_suite(self):
        messages = hp.verify_all(INPUT_DIR)
        self.assertEqual(len(messages), 5)
        for line, expected in zip(messages, (
                ("1024 assignments", "97 nodes", "at 74", "rho=31/400", "degree<=624"),
                ("1024 assignments", "97 nodes", "at 73", "rho=1/12", "degree<=576"),
                ("15552 assignments", "16385 nodes", "at 5632", "rho=1/1123",
                 "degree<=69672"))):
            for field in expected:
                self.assertIn(field, line)

    def test_default_input_directory(self):
        expected = Path(hp.__file__).resolve().parents[1] / "research" / "hn-radial"
        self.assertEqual(hp.INPUT_DIR, expected)
        with patch.object(hp, "verify_all", return_value=["ok"]) as run:
            with patch.object(sys, "argv", ["hn_programs.py"]):
                with contextlib.redirect_stdout(io.StringIO()) as stdout:
                    hp.main()
            run.assert_called_once_with(expected)
            self.assertEqual(stdout.getvalue(), "ok\n")

    def test_malformed_json(self):
        for text in ('{"a":1,"a":2}', '[1.0]', '[1e2]', '[NaN]', '[Infinity]'):
            with self.subTest(text=text), self.assertRaises(hp.VerificationError):
                hp.parse_input(text)
        for value in (True, False, 1.0, "3/0", "1e3", "1.25", None, {}, [1]):
            with self.subTest(value=value), self.assertRaises(hp.VerificationError):
                hp.rat(value)

    def test_malformed_collections(self):
        for key in ("tests", "radial", "field"):
            data = deepcopy(self.inputs[0])
            data[key] = {}
            with self.subTest(key=key), self.assertRaises(hp.VerificationError):
                hp.extract(hp.CASES[0], data)
        data = deepcopy(self.inputs[0])
        data["tests"][0]["label_pairs"] = {}
        with self.assertRaises(hp.VerificationError):
            hp.extract(hp.CASES[0], data)
        data = deepcopy(self.inputs[0])
        data["unrecognized"] = []
        with self.assertRaises(hp.VerificationError):
            hp.extract(hp.CASES[0], data)

    def test_wrong_embedding_or_drawing(self):
        for key, invalid in (("interval", [-2, -1]), ("polynomial", [-3, 0, 1])):
            data = deepcopy(self.inputs[-1])
            data["field"][key] = invalid
            with self.subTest(key=key), self.assertRaises(hp.VerificationError):
                hp.extract(hp.CASES[-1], data)
        data = deepcopy(self.inputs[-1])
        data["tests"][1]["points"][0][0][1] = "7/15"
        with self.assertRaisesRegex(hp.VerificationError, "wrong mark"):
            hp.extract(hp.CASES[-1], data)

    def test_original_labelled_inequality(self):
        for case, original in zip(hp.CASES, self.inputs):
            data = deepcopy(original)
            data["tests"][0]["constant"] = -1
            with self.subTest(case=case.name):
                with self.assertRaisesRegex(hp.VerificationError, "negative local"):
                    hp.extract(case, data)
        data = deepcopy(self.inputs[0])
        data["tests"][0]["label_pairs"][0][1] = True
        with self.assertRaisesRegex(hp.VerificationError, "noninteger"):
            hp.extract(hp.CASES[0], data)

    def test_positive_but_changed_labelled_data(self):
        data = deepcopy(self.inputs[0])
        data["tests"][0]["label_pairs"][0][-1] = "1"
        with self.assertRaisesRegex(hp.VerificationError, "changed labelled"):
            hp.extract(hp.CASES[0], data)
        data = deepcopy(self.inputs[1])
        data["tests"][0]["label_pairs"].reverse()
        self.assertEqual(hp.extract(hp.CASES[1], data),
                         hp.extract(hp.CASES[1], self.inputs[1]))

    def test_overstated_gap(self):
        for case, original in zip(hp.CASES, self.inputs):
            data = deepcopy(original)
            gap = F(case.k, (case.k-1)*(case.u-1))
            data["constant"] = str(F(data["constant"])+case.gap-gap)
            with self.subTest(case=case.name):
                with self.assertRaisesRegex(hp.VerificationError, "wrong objective"):
                    hp.verify_case(case, data)
                # Even changing the target at the same time must fail the
                # actual tail or chord check, independently of case identity.
                with self.assertRaisesRegex(hp.VerificationError, "tail|chord"):
                    hp.verify_case(replace(case, gap=gap), data)

    def test_wrong_mesh_and_floor(self):
        case, original = hp.CASES[0], self.inputs[0]
        for key in ("radius", "subdivisions", "terms"):
            data = deepcopy(original)
            data["radial"][key] += 1
            with self.subTest(key=key), self.assertRaises(hp.VerificationError):
                hp.verify_case(case, data)
        for change in (dict(minimum=72), dict(floor=0), dict(compact_floor=0)):
            with self.subTest(change=change), self.assertRaises(hp.VerificationError):
                hp.verify_case(replace(case, **change), original)

    def test_cli_failure_is_not_silent(self):
        with patch.object(hp, "verify_all", side_effect=hp.VerificationError("tampered")):
            with patch.object(sys, "argv", ["hn_programs.py", "--input-dir", str(INPUT_DIR)]):
                with contextlib.redirect_stderr(io.StringIO()) as stderr:
                    with self.assertRaises(SystemExit) as stopped:
                        hp.main()
        self.assertNotEqual(stopped.exception.code, 0)
        self.assertIn("tampered", stderr.getvalue())


class ArithmeticTests(unittest.TestCase):
    def test_horner_against_direct_series(self):
        base = F(-3, 7)
        terms = ((128, F(2, 5)), (48, F(3, 7)))
        m, N, L = 7, 42, 16
        direct = []
        for j in range(N+1):
            bounds = [base, base]
            for q, coefficient in terms:
                lo, hi = hp.sinc_bounds(q, F(j, m), L)
                bounds[0] += coefficient*lo
                bounds[1] += coefficient*hi
            direct.append((bounds[0], j, bounds[1]))
        lo, j, hi = min(direct)
        self.assertEqual(hp.mesh_bounds(m, N, L, base, terms), (j, lo, hi))

    def test_taylor_rejections(self):
        for L in (0, 3, 4):
            with self.subTest(order=L), self.assertRaises(hp.VerificationError):
                hp.mesh_bounds(1, 32, L, F(0), ((251, F(1)),))
        with self.assertRaises(hp.VerificationError):
            hp.sinc_bounds(392, F(18), 2)
        with self.assertRaises(hp.VerificationError):
            hp.mesh_bounds(1, 1, 4, F(0), ((128, F(-1)),))

    def test_dual_normalization_and_frequencies(self):
        frequencies = list(hp.FREQUENCIES)
        for pair in ((45540, 885246), (45539, 885245), (-1, 885245)):
            with self.subTest(pair=pair), self.assertRaises(hp.VerificationError):
                hp.dual_bounds([pair]+frequencies[1:])

    def test_changed_masks_and_negative_masses(self):
        for row in ("123412244", "123412237", "12341223"):
            rows = list(hp.SIX_ROWS)
            rows[4] = row
            with self.subTest(row=row), self.assertRaises(hp.VerificationError):
                hp.verify_six(rows)
        masks = hp.agreement_masks(hp.FOUR_ROWS, 4)
        with self.assertRaisesRegex(hp.VerificationError, "signed"):
            hp.verify_masks(masks, (F(1), F(-1), F(1)), {128: F(0), 48: F(0)})
        with self.assertRaisesRegex(hp.VerificationError, "missing pair"):
            hp.verify_masks(masks[:-1], (F(1), F(0), F(0)), {128: F(0), 48: F(0)})

    def test_gram_elimination(self):
        self.assertTrue(hp.is_psd([[1, 1], [1, 1]]))
        self.assertFalse(hp.is_psd([[1, 1], [1, 1]], strict=True))
        self.assertFalse(hp.is_psd([[0, 1], [1, 1]]))
        self.assertFalse(hp.is_psd([[1, 2], [2, 1]]))
        with self.assertRaises(hp.VerificationError):
            hp.is_psd([[1, 2], [0, 1]])
        with self.assertRaises(hp.VerificationError):
            hp.triangle_matrix(1, F(1, 4))

    def test_colour_search(self):
        triangle = [(0, 1), (0, 2), (1, 2)]
        self.assertTrue(hp.no_cheaper_colouring(3, triangle, 2, 1))
        self.assertFalse(hp.no_cheaper_colouring(3, triangle, 2, 2))
        self.assertFalse(hp.no_cheaper_colouring(3, triangle, 3, 1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--input-dir", type=Path, default=INPUT_DIR)
    options, rest = parser.parse_known_args()
    INPUT_DIR = options.input_dir
    unittest.main(argv=[sys.argv[0]]+rest)
