"""End-to-end exact tests for subsets of the symbolic polynomial grid."""
from itertools import combinations, product
import json
from pathlib import Path
import unittest

from hn_root_grid import Real, induced, points, search, subgrid, unit, within
from hn_transfer import verify

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent
EXAMPLES = RESEARCH / "hn-radial"


def load(name):
    return json.loads((EXAMPLES / (name+".json")).read_text(encoding="utf-8"))


def root(p, lo=0, hi=1):
    return Real({"polynomial": p, "interval": [lo, hi]}, 65536)


class TestGrid(unittest.TestCase):
    def test_bounded_logs(self):
        for x in (1, 2, 3):
            y = x
            for steps in range(4):
                self.assertTrue(within(x, y, steps))
                self.assertFalse(within(x, y+1, steps))
                if steps < 3:
                    y = 1 << y

    def test_exact_comparisons(self):
        x = root([-1, 0, 2])
        y = root([1, 0, -4, 0, 4, 0])
        z = root([0, 1, 0, -2], "-4/5", "-1/2")
        self.assertTrue(x.same(y))
        self.assertTrue(y.same(z, True))
        self.assertFalse(y.same(z))
        self.assertFalse(root([-1, 0, 2], -1, "1/2").same(root([-1, 0, 2], "-1/2", 1)))
        with self.assertRaisesRegex(ValueError, "endpoint"):
            root([0, -1, 2])
        with self.assertRaisesRegex(ValueError, "isolate"):
            root([-1, 0, 2], -1, 1)
        with self.assertRaisesRegex(ValueError, "nonconstant"):
            root([1, 0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            points(2, 65536, {"vertices": [[0, x.desc], [0, y.desc]]}, 100)
        with self.assertRaisesRegex(ValueError, "dimension"):
            points(3, 65536, {"vertices": [[0, 0]]}, 100)
        with self.assertRaisesRegex(ValueError, "integer"):
            root([True, -2])
        with self.assertRaisesRegex(ValueError, "rational"):
            Real(0.5, 65536)

    def test_unit_and_near_unit(self):
        zero = Real(0, 65536)
        origin = [zero, zero]
        self.assertTrue(unit(origin, [root([-1, 0, 3]), root([-2, 0, 3])]))
        for sign in (-1, 1):
            close = [root([-(2**185+sign), 0, 2**186]), root([-1, 0, 2])]
            with self.assertRaisesRegex(ValueError, "refinement"):
                unit(origin, close, 32)
            self.assertFalse(unit(origin, close, 256))

    def test_tiny_grids(self):
        record = verify(load("plane2"))
        n, X = 2, record["graph"]["bound"]["X"]
        small = subgrid(n, X, 1, 9, 3)
        self.assertEqual(len(small), 9)
        data = induced(record, small, 128, max_nodes=50)
        self.assertEqual(len(data["edges"]), 12)
        assignment = data["subset_test"]["coloring"]
        self.assertTrue(all(assignment[i] != assignment[j] for i, j in data["edges"]))
        self.assertEqual(len(subgrid(1, X, 2, 100, 100)), 31)
        with self.assertRaisesRegex(ValueError, "polynomial limit"):
            subgrid(n, X, 2, 10000, 9)
        with self.assertRaisesRegex(ValueError, "vertex limit"):
            subgrid(n, X, 1, 8, 3)
        with self.assertRaisesRegex(ValueError, "node limit"):
            induced(record, small, 128, max_nodes=1)
        with self.assertRaisesRegex(ValueError, "assignment limit"):
            induced(record, small, 128, max_assignments=1)

    def test_search(self):
        pairs = list(combinations(range(5), 2))
        for mask in range(1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
            for k in range(1, 5):
                possible = any(all(c[i] != c[j] for i, j in edges)
                               for c in product(range(k), repeat=5))
                c, calls = search(5, edges, k, 1000)
                self.assertEqual(possible, c is not None)
                if c is not None:
                    self.assertTrue(all(0 <= x < k for x in c))
                    self.assertTrue(all(c[i] != c[j] for i, j in edges))

    def test_saved_examples(self):
        for name, subset, n, k, count, nedges, brute, nodes in [
                ("plane2", "spindle", 2, 3, 7, 11, 2187, 0),
                ("spatial4", "bipyramid", 3, 4, 9, 19, 0, 21),
                ("sphere4", "fourteen", 4, 6, 14, 57, 0, 109)]:
            with self.subTest(example=name):
                check = verify(load(name))
                self.assertEqual(check, load(name+"-graph"))
                X = check["graph"]["bound"]["X"]
                verts = points(n, X, load(subset+"-points"), count)
                self.assertEqual(len(verts), count)
                result = induced(check, verts, 65536, brute, nodes)
                self.assertEqual(result, load(subset+"-subgraph"))
                self.assertFalse(result["subset_test"]["colorable"])
                edges = result["edges"]
                self.assertEqual(len(edges), nedges)
                c, calls = search(count, edges, k+1, 1000)
                self.assertTrue(all(c[i] != c[j] for i, j in edges))
                if name == "plane2":
                    other = RESEARCH / "hn-certificates/graphs/plane.json"
                    self.assertEqual(edges, json.loads(other.read_text(encoding="utf-8"))["edges"])
                if name == "spatial4":
                    self.assertEqual(check["gap"], "4/75")
                    self.assertEqual(check["graph"]["normalised_gap"], "1/25")
                    self.assertEqual(check["local_assignments"], 1024)
                    self.assertTrue(induced(verify(load("sphere3")), verts, 65536,
                                            max_nodes=100)["subset_test"]["colorable"])


if __name__ == "__main__":
    unittest.main()
