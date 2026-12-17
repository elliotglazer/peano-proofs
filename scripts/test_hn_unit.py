"""Exact small examples and negative controls for the graph certificates."""

import copy
from fractions import Fraction as Q
from itertools import combinations, islice, product
import json
import unittest

import hn_coordinates as coords
import hn_domain as domain
import hn_extract as ex
import hn_find as search
import hn_matrix as mx
import hn_read as reader
import hn_unit as graph
from hn_programs import parse_input


def source(name):
    return parse_input((ex.EXAMPLES / (name+".json")).read_text(encoding="utf8"))


class UnitGraphTests(unittest.TestCase):

    def setUp(self):
        self.p = source("d2-k2")

    def test_small_dual(self):
        self.assertEqual(graph.check(self.p)["simple_optimum"], "1/3")
        self.assertEqual(graph.check(source("d2-k3"))["optimum"], "1/11")

    def test_bad_geometry(self):
        self.p["points"][2][3] += 1
        with self.assertRaises(ValueError):
            graph.check(self.p)
        with self.assertRaises(ValueError):
            graph.geometry(3, 1, [[0]*6]*2)
        with self.assertRaises(ValueError):
            graph.geometry(5, 2, [[0]*9+[1]])

    def test_missing_or_extra_branch(self):
        for tree in ([1, 2], [0, 1, 2, 1], [0, 1, 1], [0, -1], [True, 1, 2]):
            with self.subTest(tree=tree), self.assertRaises(ValueError):
                graph.check(dict(self.p, tree=tree))

    def test_impossible_threshold(self):
        with self.assertRaisesRegex(ValueError, "complete colouring"):
            graph.check(dict(self.p, threshold=2))
        with self.assertRaises(ValueError):
            graph.check(dict(self.p, penalties=[-1, 1, 2]))

    def test_improper_or_out_of_range(self):
        for values in ([0, 0, 1], [0, 1, 3], [0, 1, 2.0]):
            with self.assertRaises(ValueError):
                graph.check(dict(self.p, proper=values))

    def test_wrong_dual(self):
        self.p["dual"][0][0] += 1
        with self.assertRaisesRegex(ValueError, "mass"):
            graph.check(self.p)
        self.p["dual"][0] = self.p["dual"][1]
        with self.assertRaisesRegex(ValueError, "bound violated"):
            graph.check(self.p)

    def test_zero_weight_edge_is_checked(self):
        with self.assertRaisesRegex(ValueError, "bound violated"):
            graph.upper(3, 2, [(0, 1), (0, 2)], 2, 1, [[2, [0, 1, 0]]])

    def test_blockers(self):
        case = source("d6-k6")
        result = graph.check(case)
        self.assertEqual((result["optimum"], result["simple_optimum"]), ("1/42", "1/45"))
        case["simple"]["blockers"] = []
        with self.assertRaisesRegex(ValueError, "insufficient"):
            graph.check(case)

    def test_non_simple_subset(self):
        case = source("d6-k6")
        case["simple"]["indices"].append(case["simple"]["indices"][0])
        with self.assertRaisesRegex(ValueError, "subset"):
            graph.check(case)

    def test_duplicate_keys(self):
        with self.assertRaises(ValueError):
            graph.parse(b'{"k":2,"k":3}')
        with self.assertRaises(ValueError):
            ex.compile_certificate(b'{"unit":1.0}')


class LabelTests(unittest.TestCase):

    def setUp(self):
        self.p = source("angular")

    def test_planar_scalar(self):
        values = [mx.multiplier(2, Q(i, 16)**2, 15) for i in range(97)]
        self.assertEqual(values.index(min(values)), 61)
        self.assertGreater(min(values), -Q(403, 1000))
        self.assertLess(Q(403, 1000)+Q(1, 4096), Q(5, 12))
        term, value, derivative = Q(1), Q(1), Q(0)
        a, b = Q(15065, 100000), Q(27669, 100000)
        for j in range(1, 13):
            term *= Q(-9, j*j)
            value += term
            derivative += term*Q(j, 3)
            if j >= 11:
                self.assertTrue(0 < value < a and 0 < derivative < b)
        self.assertLess(6*((b+a/12)**2+Q(145, 144)*a*a), Q(16, 25))

    def test_exact_minimum(self):
        _, _, _, _, row = mx.verify(self.p)
        self.assertEqual(Q(row["face_minimum_less_local_bounds"]), Q(824866267, 14179124400))
        self.assertEqual(row["assignments"], 16)
        self.assertEqual(row["tail_cost"], "439/2625")

    def test_singular_faces(self):
        d = mx.square_matrix(3)
        m = [[Q(x) for x in row] for row in ((1, 1, 0), (1, 1, 0), (0, 0, 1))]
        value, v = mx.minimum(m, d)
        self.assertEqual(value, Q(1, 2))
        self.assertEqual(v[2], Q(1, 2))
        self.assertEqual(v.count(0), 1)

    def test_simplex_boundary(self):
        d = mx.square_matrix(2)
        d[0][0] = Q(3)
        self.assertEqual(mx.minimum(mx.square_matrix(2, Q(1)), d), (Q(-2), [1, 0]))

    def test_orientation_matters(self):
        cfg = self.p["tests"][0]
        cfg["terms"][0][2][0][1] = "1/100"
        cfg["terms"][0][2][1][0] = "-1/100"
        with self.assertRaisesRegex(ValueError, "local"):
            mx.verify(self.p)

    def test_radius_coincidence_in_embedding(self):
        self.p["field"] = {"polynomial": [6, -2, -3, 1], "interval": [1, 2]}
        self.p["tests"][0]["points"][1][0] = [-2, 0, 1]
        with self.assertRaisesRegex(ValueError, "coincident"):
            mx.verify(self.p)

    def test_bad_isolator(self):
        self.p["field"]["interval"] = [-2, 2]
        with self.assertRaisesRegex(ValueError, "isolate"):
            mx.verify(self.p)

    def test_overstated_gap(self):
        with self.assertRaisesRegex(ValueError, "simplex gap"):
            mx.verify(dict(self.p, gap="3/50"))

    def test_tail_and_grid(self):
        for key, error in [("end", "tail"), ("steps", "grid"), ("terms", "grid")]:
            obj = copy.deepcopy(self.p)
            obj["grid"][key] = 1
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, error):
                mx.verify(obj)

    def test_no_assignment_budget(self):
        self.p["tests"] *= 2
        with self.assertRaisesRegex(ValueError, "assignment"):
            mx.verify(self.p, 31)

    def test_scalar_and_single_colour(self):
        p = dict(self.p, labels=1, D=[[-3]], tests=[], gap=1)
        self.assertEqual(mx.verify(p)[3], 1)
        self.assertTrue(mx.radial_psd([[Q(-7)]]))
        self.assertFalse(mx.radial_psd(mx.square_matrix(2, Q(1)), Q(2)))
        self.assertEqual(mx.minimum(mx.square_matrix(64, Q(2)),
                                    mx.square_matrix(64, Q(1)))[0], Q(-31, 32))

    def test_zero_multiplier(self):
        # One edge, one label. Its two half blocks sum to the full unit term.
        cfg = {"A": -1, "points": [[0]*3, [1, 0, 0]], "terms": [[0, 1, [[1]]]]}
        p = dict(self.p, labels=1, D=[[0]], tests=[cfg], gap=1)
        row = mx.verify(p)[4]
        self.assertEqual((row["nodes"], row["radii"]), (0, 0))

    def test_transpose(self):
        self.p["D"][1][0] = "1/1000"
        with self.assertRaisesRegex(ValueError, "symmetric"):
            mx.verify(self.p)


class DiscoveryTests(unittest.TestCase):

    def test_tower_comparison(self):
        for n in range(4):
            for i in range(4):
                if n == 3 and i > 2:
                    continue
                v = i
                for _ in range(n):
                    v = 1 << v
                self.assertTrue(ex.within(-v, ex.tower(n, i)))
                self.assertFalse(ex.within(v+1, ex.tower(n, i)))

    def test_dimension_bounds(self):
        for d in (2, 3, 4, 5, 1024):
            spec = ex.bounds(d, 5, 17)
            self.assertEqual(spec["selected_degree"], 102)
            self.assertEqual(spec["selected_conflict_strictly_above"], "1/272")
        for row in ((1, 3, 5), (2, 0, 1), (2, 2, False)):
            with self.assertRaises(ValueError):
                ex.bounds(*row)

    def test_different_denominators(self):
        points = [[2, 1, 0, 0, 0, 0, 0], [2, 3, 0, 0, 0, 0, 0],
                  [6, 5, 4, 4, 0, 0, 0]]
        self.assertEqual(ex.sample(ex.bounds(3, 2, 1), points)["edges"], [[0, 1], [0, 2]])
        with self.assertRaisesRegex(ValueError, "content"):
            ex.sample(ex.bounds(3, 2, 1), [[2]+[0]*6])
        with self.assertRaisesRegex(ValueError, "vertex limit"):
            ex.sample(ex.bounds(3, 2, 1), points, vertices=2)

    def test_agreement_of_walk_and_pair_tests(self):
        for d, q, r in ((2, 2, [3]), (3, 2, []), (4, 2, []), (6, 2, [])):
            pts, data = search.walk(d, q, 1, r)
            sample = ex.sample(ex.bounds(d, 3, 12), pts)
            self.assertEqual(sorted(data["edges"]), sorted(map(tuple, sample["edges"])))

    def test_hamming_section(self):
        pts, data = search.walk(8, 2, 1, hamming=3)
        self.assertEqual((len(pts), len(data["edges"])), (104, 1840))
        for d, c in ((3, 1), (7, 2), (8, 9)):
            with self.assertRaisesRegex(ValueError, "Hamming"):
                search.walk(d, 1, 1, hamming=c)

    def test_resource_limits(self):
        for func, args in ((search.walk, (3, 2, 1, (), 2)), (search.ball, (3, 4, 2, (), 2)),
                           (search.walk, (3, 4, 1, (), 50, 1)),
                           (search.extract, (3, [(0, 1), (1, 2)], 2, 1))):
            with self.assertRaisesRegex(ValueError, "limit"):
                func(*args)

    def test_search_all_five_vertex_graphs(self):
        pairs = list(combinations(range(5), 2))
        for mask in range(1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
            proper = any(all(w[i] != w[j] for i, j in edges)
                         for w in product(range(3), repeat=5))
            out = search.extract(5, edges, 3, 5000)
            self.assertEqual("sample_k_colouring" in out, proper)

    def test_no_obstruction(self):
        points = search.ball(2, 0, 2, [3])
        found = ex.discover(ex.bounds(2, 2, 1), points)
        self.assertEqual(found["sample_k_colouring"], [0])
        self.assertNotIn("chromatic_number", found)


class DomainTests(unittest.TestCase):

    def test_planar_union_to_exhaustion(self):
        # The second basis contains the first, and q=1 is subsumed in D=2.
        spec = dict(ex.domain(2, 1), grid=2, radicands=1, radicand_limit=ex.tower(1, 1),
                    coefficient_limit=ex.tower(1, 1), denominator_limit=ex.tower(1, 1))
        actual = list(domain.vertices(spec))
        self.assertEqual(len(set(actual)), 5**4)
        self.assertEqual(len(actual), 5**4)
        self.assertEqual(sum(q == 1 for q, _ in actual), 3**4)

    def test_spatial_to_exhaustion(self):
        for d, length in ((3, 6), (4, 8), (5, 5)):
            spec = dict(ex.domain(d, 1), denominator_limit=ex.tower(1, 0),
                        coefficient_limit=ex.tower(1, 0))
            actual = list(domain.vertices(spec))
            self.assertEqual(len(set(actual)), 3**length)
            self.assertEqual(len(actual), 3**length)

    def test_large_input_small_prefix(self):
        spec, summary = domain.plane_five()
        self.assertEqual(summary["order_strictly_below"], ex.tower(3, 4144745))
        a = list(islice(domain.stream(spec), 108))
        self.assertEqual(sum(len(row["earlier_neighbours"]) for row in a), 116)
        self.assertEqual(a[101]["earlier_neighbours"], [14, 15])
        self.assertIn(14, a[15]["earlier_neighbours"])

    def test_spatial_stream(self):
        a = list(islice(domain.stream(ex.domain(3, 20)), 22))
        self.assertEqual(sum(len(row["earlier_neighbours"]) for row in a), 17)
        self.assertEqual([v["index"] for v in a], list(range(22)))


class CoordinateTests(unittest.TestCase):

    def setUp(self):
        self.report = source("spindle-output")
        self.part = self.report["discovery"]

    def test_product_classes(self):
        a = coords.describe(1, {2: 1, 3: 1, 6: 1})
        self.assertEqual(len(a["polynomial"]), 5)
        reader.check_scalar({2: 1, 3: 1, 6: 1}, a)
        with self.assertRaisesRegex(ValueError, "degree"):
            coords.describe(1, {2: 1, 3: 1, 6: 1}, 3)

    def test_wrong_conjugate(self):
        a = coords.describe(1, {2: 1})
        a["dyadic"] = [-2, -1, 1]
        with self.assertRaisesRegex(ValueError, "misses"):
            reader.check_scalar({2: 1}, a)

    def test_forged_polynomial(self):
        a = coords.describe(1, {2: 1})
        a["polynomial"] = [-3, 0, 1]
        a["dyadic"] = [1, 2, 1]
        with self.assertRaisesRegex(ValueError, "vanish"):
            reader.check_scalar({2: 1}, a)

    def test_multiple_roots(self):
        a = coords.describe(1, {2: 1})
        a["dyadic"] = [-2, 2, 1]
        with self.assertRaisesRegex(ValueError, "isolate"):
            reader.check_scalar({2: 1}, a)

    def test_duplicate_or_nonsquarefree_radical(self):
        row = self.part["coordinates"]["points"][1]["terms"]
        row.append(row[0])
        with self.assertRaisesRegex(ValueError, "repeated"):
            reader.verify(self.report)
        row[-1] = [12, 1, 0]
        with self.assertRaisesRegex(ValueError, "nonsquarefree"):
            reader.verify(self.report)

    def test_duplicate_and_missing_edge(self):
        edges = self.part["edges"]
        edges[1] = edges[0]
        with self.assertRaisesRegex(ValueError, "edge list"):
            reader.verify(self.report)
        edges.pop()
        with self.assertRaises(ValueError):
            reader.verify(self.report)

    def test_coincident_points(self):
        self.part["coordinates"]["points"][1] = self.part["coordinates"]["points"][0]
        self.part["algebraic_coordinates"][1] = self.part["algebraic_coordinates"][0]
        with self.assertRaisesRegex(ValueError, "coincident points"):
            reader.verify(self.report)

    def test_generator_is_not_a_sample(self):
        with self.assertRaisesRegex(ValueError, "explicit graph"):
            reader.verify(source("five-output"))

    def test_spherical_sections(self):
        for key, order, size in (("sphere", 29, 59), ("space8", 25, 201)):
            part = source(key+"-output")["discovery"]
            pts = part["coordinates"]
            self.assertEqual(len(pts), order+1)
            self.assertEqual(pts[0], [1]+[0]*(len(pts[0])-1))
            self.assertEqual({j for i, j in part["edges"] if i == 0}, set(range(1, order+1)))
            self.assertEqual(len(part["edges"])-order, size)

    def test_weighted_and_unweighted(self):
        self.assertEqual(reader.verify(source("weighted-output"))["chromatic_number"], 7)
        self.assertEqual(reader.verify(self.report)["chromatic_number"], 4)


if __name__ == "__main__":
    unittest.main()
