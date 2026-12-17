"""Check the radial transfer examples, both meshes, and failure cases."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from hn_transfer import local_test, verify

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent
EXAMPLES = RESEARCH / "hn-radial"


def load(name):
    return json.loads((EXAMPLES / (name+".json")).read_text(encoding="utf-8"))


class TestTransfer(unittest.TestCase):
    def test_outputs(self):
        for name, gap, rho, X, node, assignments in [
                ("plane2", "1/12", "1/18", 65586, 61, 0),
                ("spatial4", "4/75", "1/25", 65609, 74, 1024),
                ("sphere3", "1/1000", "1/3144", 68728, 73, 15552),
                ("sphere4", "1/30", "1/36", 65636, 41, 0)]:
            with self.subTest(name=name):
                d = load(name)
                record = verify(d)
                self.assertEqual(record, load(name+"-graph"))
                self.assertEqual(record["gap"], gap)
                self.assertEqual(record["local_assignments"], assignments)
                self.assertEqual(record["graph"]["normalised_gap"], rho)
                self.assertEqual(record["graph"]["bound"]["X"], X)
                self.assertEqual(record["graph"]["bound"]["formula"], "B=E(11,X)")
                self.assertIn("E(12,X+1)", record["graph"]["vertex_bound"])
                basic = verify(d, full_boxes=True)
                self.assertEqual(basic["graph"]["bound"]["formula"], "B=F(2,F(1,X))")
                del basic["graph"]
                self.assertEqual(basic, {k: v for k, v in record.items() if k != "graph"})
                self.assertEqual(record["minimum_lower_node"], node)
                self.assertGreater(record["compact_interval_lower_times_1e9_floor"], 0)
                del d["radial"]
                automatic = verify(d)
                self.assertEqual(F(automatic["gap"]), 3*F(gap)/4)
                self.assertGreater(automatic["compact_interval_lower_times_1e9_floor"], 0)

    def test_simplex_reduction(self):
        d = load("sphere3")
        for test, b in zip(d["tests"], (F(1, 10), F(17, 100))):
            A, entries = local_test(test, 6, 5, 7776)
            self.assertEqual(A, 8*b/5)
            self.assertEqual(len(entries), 10)
            for (i, j), w in entries.items():
                self.assertEqual(w, -b if i == 0 else b)
            test["constant"] = str(A)
            del test["label_pairs"]
            test["pairs"] = [[i, j, str(w)] for (i, j), w in entries.items()]
        actual, expected = verify(d), load("sphere3-graph")
        self.assertEqual(actual["graph"], expected["graph"])
        self.assertEqual(actual["compact_interval_lower_times_1e9_floor"],
                         expected["compact_interval_lower_times_1e9_floor"])

    def test_unsymmetrised_violation(self):
        # The mean over permutations is zero but colour 0 violates the inequality.
        d = load("plane2")
        d["tests"] = [{"points": [[0, 0]], "constant": 0,
                       "label_pairs": [[0, 0, 0, 0, -1], [0, 1, 0, 1, 1]]}]
        self.assertRaisesRegex(ValueError, "labelled inequality", verify, d)

    def test_positive_algebraic_distance(self):
        d = load("plane2")
        d["field"] = {"polynomial": [-2, 0, 1], "interval": [1, 2]}
        d["tests"] = [{"points": [[0, 0], [[1, 1], 0]],
                       "constant": "1/200", "pairs": [[0, 1, "1/200"]]}]
        d["radial"].update(radius=8, terms=48, bits=40)
        self.assertEqual(F(verify(d)["gap"]), F(1, 12)-F(1, 200))
        d["radial"]["bits"] = 1
        self.assertRaisesRegex(ValueError, "uncertified", verify, d)

    def test_zero_distance(self):
        d = load("plane2")
        d["tests"] = [{"points": [[0, 0], [0, 0]],
                       "constant": "1/100", "pairs": [[0, 1, "-1/100"]]}]
        self.assertEqual(F(verify(d)["gap"]), F(1, 12)-F(1, 100))

    def test_bad_containers(self):
        for patch in [
                {"tests": {}},
                {"tests": [{"points": ["00"], "constant": 0}]},
                {"tests": [{"points": [[0, 0]], "constant": 0, "pairs": ["000"]}]},
                {"tests": [{"points": [[0, 0]], "constant": 0, "label_pairs": {}}]},
                {"field": {"polynomial": "01", "interval": [-1, 1]}},
                {"radial": []}, {"radial": None}]:
            with self.subTest(patch=patch):
                self.assertRaisesRegex(ValueError, "expected", verify, load("plane2") | patch)

    def test_rejections(self):
        for key, value, reason in [
                ("constant", "1/2", "objective"),
                ("unit", 0, "unit coefficient"),
                ("constant", "39/100", "uncertified"),
                ("constant", 0.41, "rational"),
                ("radius", 3, "radius"),
                ("subdivisions", 3, "uncertified"),
                ("terms", 2, "more terms"),
                ("terms", 15, "even term"),
                ("increase", "1/12", "uses up")]:
            with self.subTest(reason=reason):
                d = load("plane2")
                if reason == "more terms":
                    d["radial"]["radius"] = 7
                (d if key in d else d["radial"])[key] = value
                self.assertRaisesRegex(ValueError, reason, verify, d)
        self.assertRaisesRegex(ValueError, "work limit", verify, load("plane2"), 10000, 10)
        self.assertRaisesRegex(ValueError, "assignment limit", verify, load("sphere3"), 100)


if __name__ == "__main__":
    unittest.main()
