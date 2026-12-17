"""Positive and deliberately invalid inputs for the sparse graph construction."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import unittest

from hn_radicals import radical_graph, read, replay
from hn_sparse import (candidates, decode, edge_statistics, encode, first_witness,
                       log_ceiling, on_shell, realization, rounded_mass,
                       sparse_specification)

DATA = Path(__file__).resolve().parents[1] / "research" / "hn-radial"


def example(name):
    return read(DATA / (name + ".json"))


def triangle(n=2):
    spec = radical_graph(n, 2, F(1, 3))
    spec["bound"].update(maximum_degree=72, minimum_fraction="1/6")
    coords = next(candidates(n, 2, spec["grid"]["p"]))
    return spec, {"coordinates": coords, "edges": [[0, 1], [0, 2], [1, 2]]}


class SphericalLaw(unittest.TestCase):
    def test_first_moments(self):
        for n in (2, 3, 4):
            for signs in product((-1, 1), repeat=n):
                self.assertEqual(F(*rounded_mass(1, 1, signs)), F(1, 2**n))
        # At J=2 and J=3 the central entry at p=1 integrates
        # product_i (1-y_i^2)/2. Use the separate spherical second moments.
        for J in (2, 3):
            self.assertEqual(F(*rounded_mass(1, J, (0, 0))), F(1, 32))
            self.assertEqual(F(*rounded_mass(1, J, (0, 0, 0))), F(1, 42))

    def test_common_denominator_and_exact_normalization(self):
        for n, p, J in ((2, 3, 6), (3, 2, 5), (4, 1, 3)):
            C = (J*2**J)**n * prod(n+2*i for i in range(n*J//2))
            total = 0
            for d in product(range(-p, p+1), repeat=n):
                a, b = rounded_mass(p, J, d)
                total += a
                self.assertGreaterEqual(a, 0)
                self.assertEqual(b, C)
                self.assertEqual((a, b), rounded_mass(p, J, tuple(-x for x in reversed(d))))
            self.assertEqual(total, C)

    def test_shell(self):
        self.assertFalse(on_shell(1, (0, 0)))
        self.assertTrue(on_shell(5, (3, 4)))
        self.assertTrue(on_shell(5, (3, 0, 0, 0)))
        self.assertTrue(on_shell(5, (5, 4, 2, 2)))
        self.assertFalse(on_shell(5, (5, 4, 3, 2)))
        self.assertFalse(on_shell(5, (2, 0, 0, 0)))
        self.assertFalse(on_shell(5, (6, 0)))
        for p, J, d in [(1, 0, (1, 1)), (1, 1, (2, 1)), (2, 3, (0,))]:
            with self.assertRaises(ValueError):
                rounded_mass(p, J, d)


class ExactBounds(unittest.TestCase):
    def test_logarithm(self):
        for k, u in product(range(2, 23), (1, 2, 3, 11, 500, 1572)):
            self.assertEqual(log_ceiling(k, u), (k**u-1).bit_length())
        self.assertEqual(log_ceiling(6, 1572), 4064)
        self.assertEqual(log_ceiling(16, 10**200), 4*10**200)
        j = log_ceiling(5, 10**70)
        self.assertTrue(2*10**70 < j < 3*10**70)
        for k, u in [(1, 1), (3, False), (2, 0), (2.0, 5)]:
            with self.assertRaises(ValueError):
                log_ceiling(k, u)

    def test_absolute_and_relative_margins(self):
        self.assertLess(F(12, 5)*(F(256, 255)**2)*(1+F(1, 2**18)), F(64, 25))
        self.assertLess(F(64, 25)*2*16**2, 37**2)
        self.assertEqual(64+2+37+1, 104)
        self.assertLess(F(104+21+2, 4096), F(1, 32))
        self.assertGreater(4-F(3, 2)*F(64, 31), F(3, 4))
        self.assertGreater(F(7, 15)*F(21**2, 256), F(16, 15)*F(7, 10))
        self.assertGreater(1-1/(1+F(5, 8)+F(25, 128)+F(125, 3072))-F(5, 8)*F(17, 32),
                           F(13, 100))
        self.assertGreater(F(13, 100)*F(31, 32)*6, F(16, 15)*F(7, 10))
        self.assertEqual((F(17, 32)*F(31, 32)-F(1, 256))/F(65, 64), F(523, 1040))
        self.assertGreater(F(523, 1040), F(1, 2))
        self.assertEqual(512*4*128, 2**18)

    def test_tetrahedra(self):
        data = example("sphere3")
        data["constant"] = "9/100"
        self.assertEqual(data, example("sphere3-sharp"))
        result = sparse_specification(data)
        self.assertEqual(result["gap"], "1/500")
        self.assertEqual(result["local_assignments"], 15552)
        g = result["graph"]
        self.assertEqual(g["normalised_gap"], "1/1572")
        self.assertEqual(g["bound"]["maximum_degree"], 97536)
        self.assertEqual(g["bound"]["minimum_fraction"], "1/3144")
        self.assertEqual(g["representation"], "symbolic")
        self.assertNotIn("realization", g)
        data["constant"] = "1/20"
        with self.assertRaises(ValueError):
            sparse_specification(data)

    def test_inputs_and_replay(self):
        for name, result in (("plane2", (7, 11)), ("spatial4", (9, 19))):
            saved = example(name+"-sparse")
            record = sparse_specification(example(name))
            replay(record, saved)
            g = record["graph"]
            r = g["realization"]
            self.assertEqual((r["vertices"], r["selected_edges"]), result)
            self.assertEqual(r["minimum_agreeing_edges"], 1)
            self.assertEqual(r["minimum_fraction"], "1/"+str(result[1]))
            self.assertEqual(encode(decode(int(r["binary_code"], 2), g["dimension"])),
                             int(r["binary_code"], 2))
            saved["graph"]["bound"]["maximum_degree"] += 1
            with self.assertRaises(ValueError):
                replay(record, saved)

    def test_binary_search(self):
        for n in (2, 3, 5):
            spec, candidate = triangle(n)
            code = encode(candidate)
            self.assertEqual(candidate, decode(code, n))
            expected = realization(spec, candidate)
            self.assertEqual(expected["minimum_fraction"], "1/3")
            self.assertEqual(first_witness(spec, code, code+1), expected)
            self.assertIsNone(first_witness(spec, 1, 20))
            for broken in [0, 1, code//2, code*2, code*2+1]:
                with self.assertRaises(ValueError):
                    decode(broken, n)
        spec, witness = triangle()
        witness["coordinates"]["triples"].append([2, 1, 0])
        witness["coordinates"]["points"][0]["terms"] = [[0, -2, 1], [8, 2, -1]]
        self.assertEqual(decode(encode(witness), 2), witness)
        self.assertEqual(realization(spec, witness)["minimum_fraction"], "1/3")

    def test_omitted_unit_pairs_and_bad_candidates(self):
        spec, candidate = triangle()
        candidate["coordinates"]["points"].append(
            {"terms": [[0, -2, 0]], "levels": []})
        record = realization(spec, candidate)
        self.assertEqual((record["unit_pairs"], record["selected_edges"]), (4, 3))
        invalid = deepcopy(candidate)
        invalid["edges"].append([1, 3])
        with self.assertRaisesRegex(ValueError, "nonunit"):
            realization(spec, invalid)
        for edges in ([], [[0, 1]]*2, [[0, 1], [1, 0]], [[0, True]], [[1, 1]],
                      [[0, 1], [0, 2]], [[1, 2], [0, 1], [0, 2]]):
            with self.assertRaises(ValueError):
                realization(spec, {**candidate, "edges": edges})
        bad = deepcopy(candidate)
        bad["coordinates"]["points"][-1]["terms"] = []
        with self.assertRaisesRegex(ValueError, "coincident"):
            realization(spec, bad)
        with self.assertRaisesRegex(ValueError, "work limit"):
            realization(spec, candidate, 15)
        spec["bound"]["maximum_degree"] = 1
        with self.assertRaisesRegex(ValueError, "degree"):
            realization(spec, candidate)

    def test_every_small_simple_graph(self):
        pairs = [[i, j] for i in range(4) for j in range(i+1, 4)]
        for mask in range(1, 1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
            for k in (2, 3):
                minimum, winner = min((sum(c[i] == c[j] for i, j in edges), list(c))
                                      for c in product(range(k), repeat=4))
                answer = edge_statistics(4, edges, k, 100)
                self.assertEqual((answer["minimum_agreeing_edges"], answer["minimizer"]),
                                 (minimum, winner))


if __name__ == "__main__":
    unittest.main()
