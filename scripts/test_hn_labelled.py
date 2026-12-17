"""Positive and negative controls for the labelled Fourier examples."""

from fractions import Fraction as Q
import unittest

from hn_labelled import degree_passes, matching, multiplier, positive_on_E, tail_bound, verify
from hn_programs import parse_input
from hn_scores import fixed_cost, four_vertices, placement
from hn_spindle import check, coord, load, squared
from hn_tetra import check as check_tetra, mesh, transfer


class Labelled(unittest.TestCase):
    def test_positive(self):
        for name, objective in [("twins", "-1343/18432"), ("joint", "-1/4"),
                                ("skew", "-1"), ("majority", "-27/512"),
                                ("six", "-411/12800")]:
            with self.subTest(name=name):
                result = verify(load(name))
                self.assertEqual(result["objective_upper_bound"], objective)
                self.assertEqual(result["gap"], load(name + "-output")["gap"])

    def test_sparse(self):
        pair = verify(load("six"))["pair_bound"]
        self.assertEqual((pair["w"], pair["degree"], pair["minimum_violation"]),
                         (39, 7488, "49/2496"))
        self.assertEqual(pair["X"], 1376307)
        self.assertEqual(pair["matching"], {
            "a": 18, "alpha": "1/39", "epsilon": "1/262144",
            "degree": 124, "minimum_violation": "1/9437184", "t": 2**45+1,
            "X": pair["X"]+5120*((2**45+1)**2-256),
        })
        self.assertNotIn("pair_bound", verify(load("joint")))
        self.assertNotIn("pair_bound", verify(load("majority")))

    def test_duplicate_length_and_radical(self):
        data = load("skew")
        data["patterns"].append(data["patterns"][0])
        pair = verify(data)["pair_bound"]
        self.assertEqual(pair["squared_lengths"], ["1"])
        self.assertEqual(pair["weights_in_pattern_order"], ["1/2", "1/2"])
        data["patterns"][0]["sites"][1] = ["1/2", "1/2"]
        pair = verify(data)["pair_bound"]
        self.assertEqual((pair["b"], pair["L"], pair["M"]), (1, 2, 1))
        data["patterns"][0]["sites"][1] = ["3/2", 0]
        pair = verify(data)["pair_bound"]
        self.assertEqual((pair["b"], pair["L"], pair["M"]), (0, 1, 2))

    def test_unrestricted_product(self):
        data = load("joint")
        data["means"] = "2"
        with self.assertRaisesRegex(ValueError, "nonempty list"):
            verify(data)
        data["means"] = [[1, 0], [0, 1]]
        with self.assertRaisesRegex(ValueError, "objective gap"):
            verify(data)

    def test_joint_laws(self):
        data = load("joint")
        data["means"]["joint"][1]["laws"][0][2] = "1/7"
        with self.assertRaisesRegex(ValueError, "probability vector"):
            verify(data)
        data["means"]["joint"][1]["laws"].pop()
        with self.assertRaisesRegex(ValueError, "list size"):
            verify(data)

    def test_mean_constraint(self):
        data = load("majority")
        data["means"] = "*"
        with self.assertRaisesRegex(ValueError, "objective gap"):
            verify(data)

    def test_skew_is_essential(self):
        data = load("skew")
        data["matrices"][0] = data["D"]
        with self.assertRaisesRegex(ValueError, "objective gap"):
            verify(data)

    def test_constants_allowed(self):
        data = load("twins")
        data["patterns"][0]["allowed"].append([0, 0])
        with self.assertRaisesRegex(ValueError, "objective gap"):
            verify(data)

    def test_singleton(self):
        data = dict(dimension=2, colours=1, D=[[-1]], matrices=[[[2]]], means="*",
                    tangent=[1], gap=1, grid=dict(end=1, steps=1, terms=0),
                    patterns=[dict(sites=[[0, 0]], allowed="*", terms=[[0, 0, 0, 1]])])
        with self.assertRaisesRegex(ValueError, "objective gap"):
            verify(data)

    def test_empty_list(self):
        data = load("skew")
        data["patterns"][0]["allowed"] = []
        with self.assertRaisesRegex(ValueError, "nonempty list"):
            verify(data)

    def test_wrong_type(self):
        for x in ["1.0", "False", "true", -1, True, 1.0]:
            data = load("skew")
            data["patterns"][0]["terms"][0][0] = x
            with self.subTest(x=x), self.assertRaisesRegex(ValueError, "natural"):
                verify(data)

    def test_exact_parser(self):
        for trial in ['{"n":1,"n":2}', "[0.25]", "NaN", "Infinity"]:
            with self.subTest(trial=trial), self.assertRaises(ValueError):
                parse_input(trial)

    def test_bad_shapes(self):
        for key, value, reason in [
                ("unknown", 1, "fields"), ("dimension", 1, "at least two"),
                ("D", [[0]], "list size"), ("gap", 0, "strict gap"),
                ("tangent", [0, 1, 1], "probability"), ("gap", "2/0", "rational"),
                ("gap", True, "rational"), ("gap", "1001/1000", "objective gap")]:
            data = load("skew")
            data[key] = value
            with self.subTest(key=key, value=value), self.assertRaisesRegex(ValueError, reason):
                verify(data)

    def test_bad_patterns(self):
        for key, value, reason in [
                ("sites", [[1, 0], [1, 0]], "repeated site"),
                ("terms", [[1, 2, 0, 1]], "site out of range"),
                ("terms", [[1, 0, 1, 1]], "matrix out of range"),
                ("allowed", [[0, 1], [0, 1]], "duplicate labelling"),
                ("allowed", [[0, 3]], "label out of range")]:
            data = load("skew")
            data["patterns"][0][key] = value
            with self.subTest(key=key, value=value), self.assertRaisesRegex(ValueError, reason):
                verify(data)

    def test_restriction(self):
        # -J is not PSD in the ambient space but vanishes on the zero-sum space.
        self.assertTrue(positive_on_E([[-1, -1], [-1, -1]]))
        self.assertFalse(positive_on_E([[-1, -1], [-1, -1]], Q(1, 1000)))
        self.assertTrue(positive_on_E([[1, 0], [0, 1]], Q(1)))
        self.assertFalse(positive_on_E([[1, 0], [0, 1]], Q(11, 10)))

    def test_symbol(self):
        data = load("twins")
        data["D"][0][1] = 0
        with self.assertRaisesRegex(ValueError, "must be symmetric"):
            verify(data)
        data = load("twins")
        data["grid"]["end"] = 3
        with self.assertRaisesRegex(ValueError, "tail matrix"):
            verify(data)
        data["grid"].update(end=4, steps=2)
        with self.assertRaisesRegex(ValueError, "grid matrix"):
            verify(data)

    def test_limits(self):
        for name, limit, reason in [("twins", 69, "local enumeration"),
                                    ("majority", 104, "grid limit"),
                                    ("joint", 3, "local enumeration")]:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, reason):
                verify(load(name), limit)

    def test_exact_coefficients(self):
        self.assertEqual(multiplier(3, Q(1), 2), Q(101, 120))
        self.assertEqual(multiplier(2, Q(4), 2), Q(1, 4))
        self.assertEqual(tail_bound(2, Q(2), 26), Q(2, 3))
        self.assertEqual(tail_bound(3, Q(1, 100), 1), 1)
        self.assertEqual(tail_bound(5, Q(81, 16), 8), Q(1, 6))

    def test_fixed_cost(self):
        for c, failure in [(23, "all colourings"), (25, "degree cap")]:
            with self.subTest(c=c), self.assertRaisesRegex(ValueError, failure):
                fixed_cost(c)

    def test_matching(self):
        for k, w, d in [(2, 2, 3), (5, 39, 124), (10, 20, 90), (3, 2, 4)]:
            self.assertEqual(matching(k, Q(1, w))[0], d)
            self.assertFalse(degree_passes(k, d-1, 1-Q(1, w)))
            self.assertTrue(degree_passes(k, d, 1-Q(1, w)))
        self.assertEqual(matching(5, Q(1))[0], 1)
        self.assertEqual(matching(1, Q(1, 2))[0], 1)
        w = 10**12
        self.assertEqual(matching(11, Q(1, w)),
                         (8*w, 3, Q(1, 256*w), Q(1, 12*w)))
        for x in (0.5, Q(0), Q(3, 2)):
            with self.assertRaisesRegex(ValueError, "matching arguments"):
                matching(2, x)

    def test_matching_laws(self):
        four_vertices([1, 2, 0, 1, 2, 0], 1)
        for weights in ([1]*5, [1]*5+[3], [2]*5+[-1]):
            with self.assertRaisesRegex(ValueError, "edge weights"):
                four_vertices(weights, 1)
        with self.assertRaisesRegex(ValueError, "parameters"):
            four_vertices([1]*6, 0)

    def test_selection(self):
        for s, failure in [(447, "internal edges"), (449, "degree exponent")]:
            with self.subTest(s=s), self.assertRaisesRegex(ValueError, failure):
                placement(s)


class Tetrahedra(unittest.TestCase):
    def test_degrees(self):
        for k, d, numerator in [(5, 72, 5500), (6, 258, 1659),
                                (5, 60, 6534), (6, 210, 2033)]:
            gap = Q(numerator, 100000)
            self.assertLess(transfer(k, d, gap), 10**10)
            with self.assertRaisesRegex(ArithmeticError, "insufficient degree"):
                transfer(k, d-1, gap)

    def test_radial_errors(self):
        for end, gap, error in [(64, 1700, "interpolation"), (32, 1659, "tail")]:
            with self.assertRaisesRegex(ArithmeticError, error):
                check_tetra("marks", 6, 899, 42963, (578, 1045, 1162, 44353),
                            (end, 128, 144), Q(gap, 100000), 258, ())
        with self.assertRaisesRegex(ArithmeticError, "alternating tail"):
            mesh(Q(1), [(Q(1), Q(1))], 128, 128, 4)


class Spindle(unittest.TestCase):
    def test_field(self):
        self.assertEqual(squared([coord({"2": 1, "46": 1})], [coord({})]),
                         (48, 0, 4, 0))
        with self.assertRaisesRegex(ValueError, "radicand"):
            coord({"3": 1})

    def test_mutations(self):
        for key, index, value, reason in [
                ("vertices", 1, [{}, {}, {}], "coincident"),
                ("vertices", 3, [{"1": 1}, {"2": "1/2"}, {}], "induced"),
                ("edges", 3, [0, 5], "induced"),
                ("five_colouring", 2, 4, "five colours"),
                ("classes", 2, 2, "relation")]:
            data = load("spindle")
            data[key][index] = value
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, reason):
                check(data, load("twins"))


if __name__ == "__main__":
    unittest.main()
