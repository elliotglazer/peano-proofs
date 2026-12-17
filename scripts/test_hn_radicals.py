"""Round trips, independent finite graph tests and negative controls for RG1-RG9."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from hn_witness import rational
from hn_radicals import (exact_subset, fits_h, fits_literal, radical_graph, read,
                          replay, small_example, specification)

DATA = Path(__file__).resolve().parents[1] / "research" / "hn-radial"


def file(name):
    return read(DATA / (name + ".json"))


def spec(n=3):
    return radical_graph(n, n+1, F(1, 3))


def two_points(triples, terms, denominator=1, height=0):
    return {"triples": triples, "denominator": denominator, "points": [
        {"terms": [], "levels": [0]}, {"terms": terms, "levels": [height]}]}


class RadicalTest(unittest.TestCase):
    def test_four_certificates(self):
        cases = (("plane2", "1/12", 18, 61), ("spatial4", "4/75", 25, 74),
                 ("sphere3", "1/1000", 3144, 73), ("sphere4", "1/30", 36, 41))
        for name, gap, u, node in cases:
            with self.subTest(name=name):
                data = file(name)
                record = specification(data)
                g = record["graph"]
                n, k = data["dimension"], data["colors"]
                self.assertEqual(record["gap"], gap)
                self.assertEqual(record["minimum_lower_node"], node)
                self.assertEqual(g["bound"]["u"], u)
                self.assertEqual(g["bound"]["X"], 65536+16*n+u)
                self.assertEqual(g["radical_depth"], 1 if n == 2 else 2)
                p, t, total = (g["grid"][i] for i in ("p", "T", "N"))
                self.assertEqual(p*t, total)
                self.assertEqual(p & (p-1), 0)
                self.assertLess(p//2, 65536*n*u*u)
                self.assertLessEqual(65536*n*u*u, p)
                self.assertLess((t-1)**2, 4096*n*u*u)
                self.assertLessEqual(4096*n*u*u, t*t)
                if k == n+1:
                    record["subset"] = exact_subset(g, small_example(n, k, p))
                replay(record, file(name+"-radicals"))

    def test_independent_exhaustive_coloring(self):
        for n, name in ((2, "plane2"), (3, "spatial4")):
            subset = file(name+"-radicals")["subset"]
            count = 2*n+3
            self.assertEqual(subset["vertices"], count)
            expected = {(1, n+2)}
            for tip in (1, n+2):
                base = list(range(tip+1, tip+n+1))
                expected.update(combinations(base, 2))
                for vertex in base:
                    expected.update(((0, vertex), (tip, vertex)))
            edges = list(map(tuple, subset["edges"]))
            self.assertEqual(sorted(expected), edges)
            # No permutation quotient or pruning. Use the actual edge list.
            self.assertTrue(all(any(row[i] == row[j] for i, j in edges)
                                for row in product(range(n+1), repeat=count)))
            upper = [0, 0] + list(range(1, n+1)) + [n+1] + list(range(1, n+1))
            self.assertTrue(all(upper[i] != upper[j] for i, j in edges))
            self.assertIs(subset["search"]["colorable"], False)

    def test_exact_bounded_power(self):
        self.assertTrue(fits_h(2, 1 << (2**23)))
        self.assertFalse(fits_h(2, (1 << (2**23))+1))
        self.assertTrue(fits_literal(65536, -2**20000))
        self.assertEqual(rational(2**20000).numerator, 2**20000)
        with self.assertRaises(ValueError):
            fits_literal(4, True)

    def test_gap_rounding_and_domain(self):
        self.assertEqual(radical_graph(3, 8, F(3, 10))["bound"]["u"], 4)
        for bad in (0, F(-1, 8), F(9, 8), 0.1):
            with self.assertRaises(ValueError):
                radical_graph(3, 6, bad)
        with self.assertRaises(ValueError):
            radical_graph(1, 3, F(1))

    def test_changed_input_and_record(self):
        bad = file("spatial4")
        bad["tests"][0]["label_pairs"][0][-1] = "-4/25"
        with self.assertRaisesRegex(ValueError, "labelled inequality"):
            specification(bad)
        bad = file("sphere3")
        bad["radial"]["subdivisions"] = 1
        with self.assertRaisesRegex(ValueError, "uncertified"):
            specification(bad)
        saved = file("spatial4-radicals")
        edited = deepcopy(saved)
        edited["subset"]["edges"].pop()
        with self.assertRaisesRegex(ValueError, "replay differs"):
            replay(saved, edited)
        edited = deepcopy(saved)
        edited["graph"]["bound"]["u"] += 1
        with self.assertRaisesRegex(ValueError, "replay differs"):
            replay(saved, edited)
        edited = deepcopy(saved)
        edited["subset"]["search"]["colorable"] = 0
        with self.assertRaisesRegex(ValueError, "replay differs"):
            replay(saved, edited)

    def test_nested_and_dependent_roots(self):
        # sqrt(3+2 sqrt(2))-sqrt(2) = 1 in the physical embedding.
        point = two_points([[2, 3, 2]], [[2, 1, 0], [1, -1, 0]])
        g = exact_subset(spec(), point)
        self.assertEqual(g["edges"], [[0, 1]])
        self.assertIs(g["search"]["colorable"], True)
        # Changing the sign gives sqrt(3-2 sqrt(2))-sqrt(2) = -1.
        point["triples"][0][-1] = -2
        self.assertEqual(exact_subset(spec(), point)["edges"], [[0, 1]])
        point["points"][1]["terms"].append([0, 1, 0])
        with self.assertRaisesRegex(ValueError, "coincident"):
            exact_subset(spec(), point)

    def test_all_four_monomials_and_cancellation(self):
        # Index 13 is s_0 s_1 r_1. sqrt(2)*sqrt(3)*sqrt(6) = 6.
        point = two_points([[2, 7, 0], [3, 6, 0]], [[13, 1, 0]], 6)
        self.assertEqual(exact_subset(spec(), point)["edges"], [[0, 1]])
        point["denominator"] = 7
        self.assertEqual(exact_subset(spec(), point)["edges"], [])
        point["points"][1]["terms"].append([0, -6, 0])
        with self.assertRaisesRegex(ValueError, "coincident"):
            exact_subset(spec(), point)

    def test_reject_negative_dependent_and_nested_planar(self):
        point = two_points([[2, 1, -1]], [[2, 1, 0]])
        with self.assertRaisesRegex(ValueError, "negative radicand"):
            exact_subset(spec(), point)
        example = small_example(2, 3, spec(2)["grid"]["p"])
        example["triples"][0][2] = 1
        with self.assertRaisesRegex(ValueError, "nested planar"):
            exact_subset(spec(2), example)

    def test_grid_and_index_boundaries(self):
        g = spec()
        p, total = g["grid"]["p"], g["grid"]["N"]
        point = two_points([], [], height=p)
        self.assertEqual(exact_subset(g, point)["edges"], [[0, 1]])
        point["points"][1]["levels"][0] = p-1
        self.assertEqual(exact_subset(g, point)["edges"], [])
        for j in (-1, total, True):
            with self.assertRaises(ValueError):
                exact_subset(g, two_points([], [], height=j))
        for i in (-1, 4, True):
            with self.assertRaises(ValueError):
                exact_subset(g, two_points([[1, 1, 0]], [[i, 1, 0]]))
        with self.assertRaisesRegex(ValueError, "repeated coefficient"):
            exact_subset(g, two_points([], [[0, 3, 0], [0, -2, 0]]))
        with self.assertRaisesRegex(ValueError, "denominator"):
            exact_subset(g, two_points([], [], 0))

    def test_work_limits_never_pass_as_obstruction(self):
        g = spec()
        point = small_example(3, 4, g["grid"]["p"])
        with self.assertRaisesRegex(ValueError, "node limit"):
            exact_subset(g, point, max_nodes=1)
        self.assertNotIn("search", exact_subset(g, point, max_nodes=0))
        with self.assertRaisesRegex(ValueError, "radical limit"):
            exact_subset(g, point, max_roots=1)
        with self.assertRaisesRegex(ValueError, "assignment limit"):
            specification(file("sphere3"), max_assignments=1)
        with self.assertRaisesRegex(ValueError, "work limit"):
            specification(file("sphere3"), max_work=1)

    def test_json_checks(self):
        with TemporaryDirectory() as name:
            path = Path(name) / "input.json"
            for text in ('{"x":1,"x":2}', '{"v":0.1}', '{"v":NaN}'):
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read(path)


if __name__ == "__main__":
    unittest.main()
