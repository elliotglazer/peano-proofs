"""Tests of the three-space bounds, capped comparisons and colouring search."""
import copy
from fractions import Fraction as F
from itertools import combinations, product
import unittest

from hn_radicals import exact_subset, replay, small_example
from hn_space import (
    NodeLimit, ROWS, capped, counterexample, critical_core, first_witness,
    normalize, sampling_checks, specification, verify, verify_at,
)
from hn_sparse import decode, encode


def toy():
    coords = small_example(3, 4, 8)
    spec = {"dimension": 3, "excluded_colors": 4, "bound": {"X": 65585},
            "grid": {"p": 8, "N": 32}}
    pairs = exact_subset(spec, coords, max_nodes=0)["edges"]
    return {"coordinates": coords, "edges": pairs, "vertical_denominator": 8}


def small_cap(b):
    return min(64, b)


class SpaceTests(unittest.TestCase):
    def test_hierarchy(self):
        for level, x, exact in [(0, 2, 4), (0, 32, 2**32), (1, 2, 16),
                                (1, 3, 2**256)]:
            for b in (2, 3, 5, 8, 16, exact-1, exact, exact+1):
                self.assertEqual(capped(level, x, b), min(b, exact))
        self.assertEqual(capped(2, 2, 10**200), 10**200)
        self.assertEqual(capped(9, 2**384, 10**140), 10**140)
        for args in [(-1, 5, 4), (2, 1, 3), (1, 2, 1), (10, 2, 2), (True, 2, 2)]:
            with self.assertRaises(ValueError):
                capped(*args)

    def test_recurrence(self):
        for K, a, first in product([1, 2, 5, 30], [0, 21, 2**90], [1, 15, 2**70]):
            d = first
            for _ in range(K):
                d = 5*d+a+1
            self.assertEqual(5**K*first+(a+1)*(5**K-1)//4-1, d-1)
        for q in range(1, 70):
            u = 2**q
            self.assertEqual((3*2**16*u*u-1).bit_length(), 18+2*q)

    def test_scalar_rejections(self):
        self.assertEqual(len(sampling_checks()), 3)
        for i, replacement in [(0, F(1)), (0, F(75, 64)), (1, F(2)),
                               (2, F(1)), (3, 1), (4, F(1, 32))]:
            row = list(ROWS[0])
            row[i] = replacement
            with self.assertRaises(ValueError):
                sampling_checks([row])

    def test_specifications(self):
        for k, level, exponent in [(7, 4, 160), (8, 9, 384)]:
            data = specification(k)
            self.assertEqual(data["U"], f"F({level},2^{exponent})")
            self.assertLess(data["outer_iteration_bound"], 2**exponent)
            self.assertEqual(data["critical_chromatic_number"], k+1)
            changed = copy.deepcopy(data)
            changed["graph"]["simple_graph_choices"][0]["degree_bound_over_U"] = "2"
            with self.assertRaises(ValueError):
                replay(data, changed)
        for bad in [6, 9, 7.0, True]:
            with self.assertRaises(ValueError):
                specification(bad)

    def test_coloring_all_five_vertex_graphs(self):
        all_edges = list(combinations(range(5), 2))
        for mask in range(1 << len(all_edges)):
            edges = [e for j, e in enumerate(all_edges) if mask & (1 << j)]
            for k in (2, 3):
                def cost(c):
                    return sum(c[i] == c[j] for i, j in edges)
                best = min(map(cost, product(range(k), repeat=5)))
                if best:
                    self.assertIsNone(counterexample(5, edges, k, best))
                found = counterexample(5, edges, k, best+1)
                self.assertEqual(cost(found), best)

    def test_node_limit_is_inconclusive(self):
        with self.assertRaises(NodeLimit):
            counterexample(5, [], 2, 1, 2)
        with self.assertRaises(NodeLimit):
            verify_at(4, 2, toy(), small_cap, 1)

    def test_critical_induced_graph(self):
        edges = [(0, 1), (0, 2), (1, 2), (3, 4), (4, 5), (3, 5), (5, 6)]
        core = critical_core(7, edges, 2)
        self.assertEqual(core["indices"], [3, 4, 5])
        self.assertEqual(set(core["coloring"]), {0, 1, 2})
        with self.assertRaises(ValueError):
            critical_core(7, edges, 3)

    def test_accepted_small_obstruction(self):
        for row in (1, 2, 3):
            result = verify_at(4, row, toy(), small_cap)
            self.assertEqual(result["vertical_denominator"], 2)
            self.assertEqual(len(result["edges"]), 19)
            self.assertEqual(result["monochromatic_edges_at_least"], 1)
            core = result["critical_graph"]
            self.assertEqual(core["chromatic_number"], 5)
            assignment = dict(zip(core["indices"], core["coloring"]))
            for i, j in result["edges"]:
                if i in assignment and j in assignment:
                    self.assertNotEqual(assignment[i], assignment[j])
        with self.assertRaisesRegex(ValueError, "conflict bound"):
            verify_at(4, 3, toy(), lambda b: min(b, 16))

    def test_wrong_palette_or_deleted_constraints(self):
        for k in (7, 8):
            with self.assertRaisesRegex(ValueError, "conflict bound"):
                verify(k, 1, toy())
        candidate = toy()
        candidate["edges"] = candidate["edges"][:1]
        with self.assertRaisesRegex(ValueError, "conflict bound"):
            verify_at(4, 1, candidate, small_cap)

    def test_coordinates(self):
        candidate = toy()
        original = copy.deepcopy(candidate)
        coords, r, _, b = normalize(candidate)
        self.assertEqual((r, b), (2, 38))
        self.assertEqual(candidate, original)
        self.assertEqual(coords["points"][0]["levels"], [1])
        for bad in [0, 3, -2, False]:
            with self.assertRaises(ValueError):
                normalize(dict(candidate, vertical_denominator=bad))
        candidate["coordinates"]["points"][0]["levels"] = [1]
        candidate["vertical_denominator"] = 2**40
        with self.assertRaisesRegex(ValueError, "denominator too large"):
            verify_at(4, 1, candidate, small_cap)
        candidate = toy()
        candidate["coordinates"]["points"][0]["levels"] = [8*7104]
        with self.assertRaisesRegex(ValueError, "vertical grid"):
            verify_at(4, 1, candidate, small_cap)

    def test_repeated_and_false_edges(self):
        for pair in [[0, 0], [0, 2], [1, 0], [8, 9], [True, 2]]:
            candidate = toy()
            candidate["edges"].insert(0, pair)
            with self.assertRaises(ValueError):
                verify_at(4, 1, candidate, small_cap)
        candidate = toy()
        candidate["edges"] = [[0, 1]]
        with self.assertRaisesRegex(ValueError, "nonunit"):
            verify_at(4, 1, candidate, small_cap)

    def test_code_interval(self):
        candidate = toy()
        r = candidate.pop("vertical_denominator")
        payload = encode(candidate)
        code = (2*payload+1)*r
        self.assertEqual(code & -code, r)
        self.assertEqual(decode((code//r)//2, 3), candidate)
        self.assertIsNone(first_witness(7, start=code, stop=code+1))
        self.assertIsNone(first_witness(8, stop=128))
        with self.assertRaises(ValueError):
            first_witness(7, row=0, stop=2)


if __name__ == "__main__":
    unittest.main()
