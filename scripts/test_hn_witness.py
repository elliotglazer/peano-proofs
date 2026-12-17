"""Regression tests for the exact Hadwiger--Nelson witness checker."""
import json
from fractions import Fraction as F
from pathlib import Path
import unittest

from hn_witness import Root, Transfer

RESEARCH = Path(__file__).resolve().parents[1] / "research"
if not RESEARCH.is_dir():
    RESEARCH = RESEARCH.parent  # standalone copy next to the notes
EXAMPLES = RESEARCH / "hn-certificates"


def read(name):
    return json.loads((EXAMPLES / (name + ".json")).read_text(encoding="utf-8"))


def colorable(vertices, edges, k):
    """Independent graph check, fixing the order of first use of the colours."""
    neighbors = [set() for _ in vertices]
    for i, j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    colors = {}

    def forbidden(i):
        return {colors[j] for j in neighbors[i] if j in colors}

    def search(used):
        if len(colors) == len(vertices):
            return True
        x = max((i for i in range(len(vertices)) if i not in colors),
                key=lambda i: (len(forbidden(i)), len(neighbors[i])))
        for c in set(range(min(k, used+1))) - forbidden(x):
            colors[x] = c
            if search(max(used, c+1)):
                return True
            del colors[x]
        return False

    return search(0)


class TestWitness(unittest.TestCase):
    def test_examples(self):
        for name, n, e, assignments, gap, side in [
                ("triangle", 4, 5, 0, F(1, 4), 4),
                ("tetrahedron", 4, 6, 81, F(7, 6), 8),
                ("plane", 7, 11, 0, F(3, 98), 10),
                ("kneser", 15, 45, 59049, F(3), 34)]:
            with self.subTest(name=name):
                t = Transfer(read(name))
                self.assertEqual((t.assignments, t.gap), (assignments, gap))
                if name == "triangle":
                    self.assertEqual(t.gram_test(2, 4), 4)
                else:
                    t.check_squares()
                sites, upper = t.endpoints()
                self.assertEqual(upper, -gap)
                self.assertEqual(t.box(64)[0], side)
                graph = t.expand_support(sites, 100, 1000, 300)
                self.assertEqual(json.loads(json.dumps(graph)), read("graphs/" + name))
                vertices, edges = graph["vertices"], graph["edges"]
                self.assertEqual((len(vertices), len(edges)), (n, e))
                self.assertFalse(colorable(vertices, edges, t.k))
                self.assertTrue(colorable(vertices, edges, t.k+1))

    def test_gram_and_box(self):
        t = Transfer(read("triangle"))
        self.assertRaisesRegex(ValueError, "verify", t.box, 64)
        self.assertRaisesRegex(ValueError, "misses", t.gram_test, 1, 10)
        self.assertRaisesRegex(ValueError, "size limit", t.gram_test, 8, 50)
        self.assertEqual(t.gram_test(8, 64), 64)
        side, _ = t.box(64)
        g = t.expand(side, 16, 49, 33)
        self.assertEqual((len(g["vertices"]), len(g["edges"])), (16, 33))
        self.assertFalse(colorable(g["vertices"], g["edges"], 2))
        self.assertRaisesRegex(ValueError, "edge limit", t.expand, side, 16, 49, 32)
        self.assertRaisesRegex(ValueError, "vertex limit", t.expand, side, 15, 49, 33)
        self.assertRaisesRegex(ValueError, "difference limit", t.expand, side, 16, 48, 33)

    def test_psd_failures(self):
        t = Transfer(read("tetrahedron"))
        self.assertRaisesRegex(ValueError, "zero pivot", t.gram_test, 2, 8)
        self.assertRaisesRegex(ValueError, "verify", t.endpoints)
        d = read("triangle")
        d["constant"] = "1/16"
        self.assertRaisesRegex(ValueError, "negative Gram", Transfer(d).gram_test, 2, 4)

    def test_duplicate_points(self):
        d = read("triangle")
        d["basis"].append(d["basis"][0])
        for atom in d["sample"]:
            atom["step"].append(0)
        t = Transfer(d)
        t.gram_test(2, 8)
        g = t.expand(2, 8, 27, 20)
        self.assertEqual((len(g["vertices"]), len(g["edges"])), (6, 9))
        self.assertFalse(colorable(g["vertices"], g["edges"], 2))

    def test_embedding(self):
        # (x^2 - 2)(x^2 - 3) is squarefree and reducible.
        r = Root({"polynomial": [6, 0, -5, 0, 1], "interval": [1, "3/2"]})
        self.assertTrue(r.zero(r.element([-2, 0, 1])))
        self.assertFalse(r.zero(r.element([-3, 0, 1])))
        d = read("plane")["field"]
        d["interval"] = [0, 6]
        self.assertRaisesRegex(ValueError, "isolate", Root, d)
        self.assertRaisesRegex(ValueError, "squarefree", Root,
                               {"polynomial": [1, -2, 1], "interval": [0, 2]})
        self.assertRaisesRegex(ValueError, "endpoint", Root,
                               {"polynomial": [-1, 1], "interval": [1, 2]})

    def test_tampering(self):
        for keys, value, reason in [
                (["constant"], 10, "objective"),
                (["tests", 0, "constant"], 0, "local inequality"),
                (["sample", 0, "step"], [2, 0, 0], "nonunit"),
                (["sample", 1, "weight"], "1/5", "sum to one"),
                (["sample", 1, "weight"], 0, "nonpositive sample weight"),
                (["sample", 0, "images", 0, 2], [0, 2, 0], "distorts"),
                (["sample", 0, "step", 0], True, "integer"),
                (["constant"], 0.3333333, "exact rational"),
                (["squares", 0, "weight"], "-1/12", "negative square"),
                (["squares", 0, "terms", 0, 1, 0], 101, "identity")]:
            with self.subTest(reason=reason):
                d = read("tetrahedron")
                item = d
                for k in keys[:-1]:
                    item = item[k]
                item[keys[-1]] = value
                with self.assertRaisesRegex(ValueError, reason):
                    Transfer(d).check_squares()

    def test_box_fallback(self):
        # The extra pair cannot be translated into the four-site Gram support.
        d = read("tetrahedron")
        d["tests"].append({"sites": 2, "constant": 0, "pairs": []})
        for atom in d["sample"]:
            atom["images"].append([[0, 0, 0], [3*x for x in atom["step"]]])
        t = Transfer(d)
        t.check_squares()
        self.assertIsNone(t.endpoints())
        b, method = t.box(64)
        self.assertEqual((b, method), (8, "taper"))
        g = t.expand(b, 512, 3375, 5000)
        self.assertFalse(colorable(g["vertices"], g["edges"], t.k))

    def test_periodic_fallback(self):
        d = read("tetrahedron")
        d["tests"].append({"sites": 2, "constant": 0, "pairs": [[0, 1, 1], [1, 0, -1]]})
        for atom in d["sample"]:
            atom["images"].append([[0, 0, 0], [50*x for x in atom["step"]]])
        t = Transfer(d)
        t.check_squares()
        self.assertIsNone(t.endpoints())
        self.assertEqual(t.box(64), (10, "periodic"))


if __name__ == "__main__":
    unittest.main()
