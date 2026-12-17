"""Exact checks for the finite map and radical box constructions."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import unittest

import hn_reflection as rf

ROOT = Path(__file__).resolve().parents[1] / "research"


def raw(area, case):
    return (ROOT / ("hn-" + area) / (case + ".json")).read_bytes()


def compile_dict(data):
    return rf.compile_certificate(json.dumps(data).encode())


class InputTests(unittest.TestCase):
    def test_two_radial_inputs_and_induced_examples(self):
        for name, d, k, u, v, e, degree in [
            ("plane2", 2, 3, 18, 7, 11, 4),
            ("spatial4-u12", 3, 4, 12, 9, 19, 6)
        ]:
            spec = rf.compile_certificate(raw("radial", name))
            self.assertEqual((d, k, u), (spec["dimension"], spec["excluded_colours"], spec["u"]))
            out = rf.exact_subset(spec, rf.example(spec))
            self.assertEqual((v, e, degree), (out["vertices"], len(out["edges"]), out["maximum_degree"]))
            self.assertEqual(out["chromatic_number"], k+1)
            self.assertEqual(out["field_degree"], 4)
            self.assertFalse(out["search"]["k_colourable"])
            self.assertLess(e, 16*u)
            # Independently forbid each assignment with colour 0 fixed at the first point.
            for tail in product(range(k), repeat=v-1):
                labels = (0,) + tail
                if not any(labels[x] == labels[y] for x, y in out["edges"]):
                    self.fail("found a proper assignment")

    def test_pattern_conversion(self):
        spec = rf.compile_certificate(raw("labelled", "six"))
        self.assertEqual((spec["a"], spec["g"], spec["u"]), ("5/4", "5/156", 39))
        self.assertEqual(spec["checked"]["patterns"][0]["allowed_maximum"], "-1/4")
        self.assertEqual(spec["graph"]["one_box"]["selected_edges_maximum_degree"], 234)
        self.assertEqual(spec["euclidean_test"]["table_threshold"], str(Q(63, 64*39)))

    def test_invalid_charge_and_restricted_means(self):
        bad = json.loads(raw("labelled", "six"))
        bad["patterns"][0]["sites"][-1] = [2, 0, 0]
        bad["grid"]["end"] = 5
        bad["grid"]["terms"] = 32
        bad["grid"]["steps"] = 256
        with self.assertRaisesRegex(ValueError, "proper assignment"):
            compile_dict(bad)
        restricted = json.loads(raw("labelled", "six"))
        restricted["means"] = [["1/5"]*5]
        with self.assertRaisesRegex(ValueError, "unrestricted means"):
            compile_dict(restricted)

    def test_malformed_input(self):
        for invalid in (b'{"colors":3,"colors":4}', b'{"colors":3,"colours":4}',
                        b'{"dimension":2.0}', b'[]', b'{"colors": NaN}'):
            with self.assertRaises(ValueError):
                rf.compile_certificate(invalid)
        bad = json.loads(raw("radial", "plane2"))
        bad["constant"] = "1/2"
        with self.assertRaisesRegex(ValueError, "nonpositive"):
            compile_dict(bad)

    def test_tight_powers_and_schedule(self):
        self.assertTrue(rf.within_power(-32, 5))
        self.assertFalse(rf.within_power(33, 5))
        self.assertTrue(rf.within_power(8, 10**120))
        with self.assertRaises(ValueError):
            rf.within_power(True, 5)
        for d, u in product((2, 3, 4, 9, 35), (1, 2, 3, 18, 39, 1123, 2**64+1)):
            result = rf.parameters(d, 1, Q(1), Q(1, u), Q(5, 3))
            p, T, N = (result[v] for v in ("p", "T", "N"))
            self.assertLess(p//2, 2**24*d*u*u)
            self.assertGreaterEqual(p, 2**24*d*u*u)
            self.assertLess((T-1)**2, 128**2*d*u*u)
            self.assertGreaterEqual(T*T, 128**2*d*u*u)
            graph = result["graph"]
            self.assertEqual(graph["Z"], 2*graph["J"])
            self.assertEqual(graph["radicand_count"], graph["J"] + p*p)
            test = result["euclidean_test"]
            self.assertEqual(test["frequency_count_upper"], 1+d*test["H0_upper"]**2)
            self.assertGreaterEqual(test["map_count_upper"],
                                    2**21*Q(8, 3)**2*u*u*(2*N**d-1).bit_length())


class SubsetTests(unittest.TestCase):
    def setUp(self):
        self.spec = rf.compile_certificate(raw("radial", "plane2"))
        self.example = rf.example(self.spec)

    def test_rejections(self):
        for edit in ("duplicate", "class", "repeat", "levels", "radicand", "denominator", "bool"):
            bad = deepcopy(self.example)
            point = bad["points"][0]
            if edit == "duplicate":
                bad["points"].extend([point])
            elif edit == "class":
                point["terms"] = [[5, 1, 1]]
            elif edit == "repeat":
                point["terms"] = [[1, 1, 1], [1, -1, -1]]
            elif edit == "levels":
                point["levels"] = [1]
            elif edit == "radicand":
                bad["radicands"] = [3, 11, 0]
            elif edit == "denominator":
                bad["denominator"] = 0
            elif edit == "bool":
                point["terms"] = [[True, 1, 1]]
            with self.assertRaises(ValueError, msg=edit):
                rf.exact_subset(self.spec, bad)

    def test_work_limits_cannot_prove_noncolourability(self):
        for limits in ({"nodes": 1}, {"vertices": 6}, {"roots": 1}, {"trials": 1}):
            with self.assertRaises(ValueError):
                rf.exact_subset(self.spec, self.example, **limits)
        self.assertNotIn("search", rf.exact_subset(self.spec, self.example, nodes=0))
        self.example["points"].pop()
        result = rf.exact_subset(self.spec, self.example)
        self.assertTrue(result["search"]["k_colourable"])
        self.assertNotIn("chromatic_number", result)

    def test_basis_and_squared_distance(self):
        self.assertEqual(rf.classes([12, 27, 5, 15, 1]), {1, 3, 5, 15})
        lhs = ({2: (1, 1), 3: (1, -1)}, [7])
        rhs = ({}, [4])
        self.assertEqual(rf.distance_coefficients(lhs, rhs, 3), {1: 91})
        other = ({2: (1, 0), 3: (1, 0)}, [4])
        self.assertEqual(rf.distance_coefficients(other, rhs, 3), {1: 5, 6: 2})
        self.assertEqual(rf.distance_coefficients(lhs, lhs, 3), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
