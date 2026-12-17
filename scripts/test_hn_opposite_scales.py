"""Independent arithmetic checks and failure tests for hn_opposite_scales.py."""

import unittest
from fractions import Fraction as F
from itertools import product
from unittest.mock import patch

import hn_opposite_scales as h


class SparseTests(unittest.TestCase):
    def test_small_integers(self):
        for a, b in product(range(1, 41), repeat=2):
            x, y = h.number(a), h.number(b)
            self.assertEqual(h.add(x, y), h.number(a+b))
            self.assertEqual(h.times(x, y), h.number(a*b))
            self.assertEqual(h.shift(x, b), h.number(a << b))
            self.assertEqual(x < y, a < b)
            self.assertEqual(h.ceil_log(x), (a-1).bit_length())

    def test_distant_carries(self):
        k = 10**26
        self.assertEqual(h.sparse((0, k+1, k, k, 0, 1)), (k+2, 2))
        self.assertFalse(h.below([k+1, k+1], k))
        self.assertTrue(h.below([k+1, k+2], k))
        self.assertEqual(h.class_count(k), (2*k+44, k+29, 12))

    def test_malformed_sparse_input(self):
        with self.assertRaisesRegex(ArithmeticError, "bit position"):
            h.sparse([4, -1])
        with self.assertRaisesRegex(ArithmeticError, "empty"):
            h.sparse([])
        with self.assertRaisesRegex(ArithmeticError, "bit position"):
            h.sparse([F(1, 2)])
        with self.assertRaisesRegex(ArithmeticError, "ordinary power"):
            h.p(10**26)
        with self.assertRaisesRegex(ArithmeticError, "noncanonical"):
            h.family(300, (125, 125))

    def test_class_counts(self):
        for b in (1, 20, 256, 1024):
            integer = 4096*(1+2**(16+b))**2
            self.assertEqual(h.class_count(b), h.number(integer))

    def test_direct_rational_rounding(self):
        # Expand the exact denominators at tractable sizes.  n and n+1
        # sit on different sides of a dyadic rounding boundary.
        for n in (2**120, 2**120+1, 2**120+2**17):
            d = 300
            ell = (2*n-1).bit_length()
            inv_rho = n << (d+1024*ell)
            t = (64*inv_rho-1).bit_length()
            inv_b = (inv_rho**4*(n+1)**2) << 1700
            after = (256*max(2**t, inv_b)-1).bit_length()
            f = h.family(d, h.number(n))
            self.assertEqual((f.ell, f.t, f.after), (ell, t, after))
            self.assertEqual(f.ceil_B, (inv_b-1).bit_length())

    def test_excess_count_remainder(self):
        with self.assertRaisesRegex(ArithmeticError, "count remainder"):
            h.family(300, (201, 101))

    def test_wrong_auxiliary_dependency(self):
        self.assertEqual(h.mask(60, 16), 3335)
        with self.assertRaisesRegex(ArithmeticError, "old auxiliary"):
            h.mask(60, 16, 41176902)
        with self.assertRaisesRegex(ArithmeticError, "new auxiliary"):
            h.mask(4096, 16)


class Schedules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.two = h.two_families()
        cls.four = h.comparison(4)
        cls.five = h.comparison(5)

    def test_schedule_values(self):
        h.check_table(self.two)
        for s in (self.four, self.five):
            h.check_comparison(s, h.COMPARISON[len(s["families"])])
        self.assertEqual(self.two["n"], 973761315405336)
        for s in (self.two, self.four, self.five):
            h.growth(s)
            h.mask_errors(s)
            self.assertEqual(s["logJh"],
                             42+s["variance"]+s["Rv"]+(s["n"]-1).bit_length())
        h.binary(self.two)
        h.disks(self.two)
        h.disks(self.four)
        self.assertEqual(h.depths(self.two), 987287425194366)
        self.assertEqual(h.depths(self.four).bit_length(), 5578)
        self.assertEqual(h.depths(self.five).bit_length(), 5590)

    def test_omitted_or_changed_table_row(self):
        with self.assertRaisesRegex(ArithmeticError, "table length"):
            h.check_table(self.two, h.TABLE[:-1])
        with self.assertRaisesRegex(ArithmeticError, "table row 2"):
            h.check_table(self.two, (h.TABLE[0], (13725054, 54928677))+h.TABLE[2:])
        with self.assertRaisesRegex(ArithmeticError, "ceiling log"):
            h.check_table(self.two, ceil_Jh=h.CEIL_JH-1)

    def test_dense_first_families(self):
        # Form the actual first counts directly. Extract the powers of
        # two in the denominators before multiplying the dense integers.
        for b, accuracies, s in ((256, (60, 3335), self.two),
                                 (1024, (4096,), self.five)):
            n = 4096*(1+2**(16+b))**2+sum(2**(48+4*j) for j in accuracies)
            f = s["families"][0]
            self.assertEqual(n, sum(2**e for e in f.count))
            ell = (2*n-1).bit_length()
            t = 6+300+1024*ell+(n-1).bit_length()
            b0 = 1700+4*(300+1024*ell)+(n**4*(n+1)**2-1).bit_length()
            self.assertEqual((f.t, f.ceil_B, f.after), (t, b0, 8+max(b0, t)))

    def test_wrong_old_count_or_minimum(self):
        with self.assertRaisesRegex(ArithmeticError, "family count"):
            h.comparison(3)
        with self.assertRaisesRegex(ArithmeticError, "comparison counts"):
            h.check_comparison(self.four, h.COMPARISON[5])
        counts, fill, eta = h.COMPARISON[5]
        with self.assertRaisesRegex(ArithmeticError, "B or eta"):
            h.check_comparison(self.five, (counts, fill-1, eta))
        with self.assertRaisesRegex(ArithmeticError, "comparison W"):
            h.check_comparison(dict(self.five, W=eta), h.COMPARISON[5])

    def test_interval_ratio(self):
        ratio = h.interval_ratio(self.five, self.four)
        self.assertEqual(ratio, F(294645896151946072747538045, 71522027347608792063918))
        self.assertNotEqual(ratio, F(self.five["W"], self.four["W"]))
        with self.assertRaisesRegex(ArithmeticError, "interval ratio"):
            h.interval_ratio(self.four, self.five)
        with self.assertRaisesRegex(ArithmeticError, "interval multiplier"):
            h.interval_ratio(dict(self.five, n=self.five["n"]+1), self.four)

    def test_integer_rounding_on_pure_row(self):
        a, b, c, d = self.four["families"]
        self.assertEqual(b.ell, b.count[0]+1)
        self.assertEqual(c.ell, c.count[0]+2)
        wrong = (a, b._replace(t=b.t+1), c, d)
        with self.assertRaisesRegex(ArithmeticError, "family reconstruction"):
            h.growth(dict(self.four, families=wrong))

    def test_growth_clearance(self):
        with self.assertRaisesRegex(ArithmeticError, "variance radius"):
            h.growth(dict(self.two, Rv=self.two["r"]+5))
        with self.assertRaisesRegex(ArithmeticError, "separation ranges"):
            h.growth(dict(self.two, a=self.two["b"]))

    def test_radius_count_and_local_increment(self):
        with self.assertRaisesRegex(ArithmeticError, "radius count"):
            h.depths(dict(self.two, Jh=h.add(self.two["Jh"], (0,))))
        with self.assertRaisesRegex(ArithmeticError, "interval inputs"):
            h.depths(dict(self.two, delta=self.two["delta"]+1))
        with self.assertRaisesRegex(ArithmeticError, "new interval count"):
            h.depths(dict(self.two, W=10**14, delta=10**14+42))
        # Force a short radius list relative to the projection loss.
        short = h.shift(h.number(self.two["n"]), 42+18+10)
        with self.assertRaisesRegex(ArithmeticError, "recurrence increment"):
            h.depths(dict(self.two, W=10**40, delta=10**40+42, Rv=10, variance=18,
                          Jh=short, logJh=h.ceil_log(short)))

    def test_binary_transport(self):
        with self.assertRaisesRegex(ArithmeticError, "rotation steps"):
            h.binary(self.two, steps=2)
        with self.assertRaisesRegex(ArithmeticError, "rotation distortion"):
            h.binary(self.two, distortion=8)
        with self.assertRaisesRegex(ArithmeticError, "one-turn"):
            h.binary(self.two, distortion=10)

    def test_angular_budget(self):
        with self.assertRaisesRegex(ArithmeticError, "mask accuracy"):
            h.mask_errors(dict(self.two, eps1=15))
        with self.assertRaisesRegex(ArithmeticError, "fine purity"):
            h.mask_errors(dict(self.two, chi=self.two["chi"]-1))
        with self.assertRaisesRegex(ArithmeticError, "propagation across gaps"):
            h.disks(dict(self.two, E=self.two["zeta"]+10))
        with self.assertRaisesRegex(ArithmeticError, "opposite projection margin"):
            h.disks(dict(self.two, b=self.two["b"]-1))

    def test_opposite_disk(self):
        with self.assertRaisesRegex(ArithmeticError, "minimum disk"):
            h.disks(dict(self.two, bmin=self.two["bmin"]-1))
        with self.assertRaisesRegex(ArithmeticError, "disk exception"):
            h.disks(dict(self.two, eta=self.two["eta"]-1))
        with self.assertRaisesRegex(ArithmeticError, "two-family disk purity"):
            h.disks(dict(self.two, omega=self.two["omega"]-1))
        with self.assertRaisesRegex(ArithmeticError, "ordinary disk purity"):
            h.disks(dict(self.four, omega=self.four["omega"]-1))
        with self.assertRaisesRegex(ArithmeticError, "single-pair schedule"):
            h.disks(self.five)

    def test_marking(self):
        h.moment(self.two)
        with self.assertRaisesRegex(ArithmeticError, "small-value tangent"):
            h.moment(self.two, saving=F(97, 100))
        with self.assertRaisesRegex(ArithmeticError, "large-value tangent"):
            h.moment(self.two, cost=F(16, 100))
        with self.assertRaisesRegex(ArithmeticError, "marked fraction"):
            h.moment(self.two, mark=F(22, 128))

    def test_endpoints(self):
        h.local_projection()
        with self.assertRaisesRegex(ArithmeticError, "joint projection"):
            h.local_projection(power=1180)
        with self.assertRaisesRegex(ArithmeticError, "supported label"):
            h.local_projection(mark=F(24, 128))
        with self.assertRaisesRegex(ArithmeticError, "simplex normalisation"):
            h.local_projection(alpha=F(1, 5))

    def test_component_and_long_scale(self):
        h.components(self.two)
        h.median_and_long(self.two)
        with self.assertRaisesRegex(ArithmeticError, "component allowances"):
            h.components(dict(self.two, Rv=self.two["r"]+9))
        with self.assertRaisesRegex(ArithmeticError, "short-scale count"):
            h.median_and_long(dict(self.two, n=2**49))


class Combinatorics(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(h.cycles(), (10, 15, 12))
        self.assertEqual(h.states(), (9, 7, 5))
        self.assertEqual(h.opposite_words(), (66, 100, 396))

    def test_missing_outside_state(self):
        with self.assertRaisesRegex(ArithmeticError, "missing mask"):
            h.states(four=h.FOUR[:2]+(frozenset((0,)),))

    def test_wrong_rare_pair(self):
        with self.assertRaisesRegex(ArithmeticError, "binary choice"):
            h.states(five=tuple(reversed(h.FIVE)))

    def test_one_diagonal_not_enough(self):
        with self.assertRaisesRegex(ArithmeticError, "word propagation"):
            h.opposite_words((0,))
        with self.assertRaisesRegex(ArithmeticError, "word propagation"):
            h.opposite_words((1,))

    def test_signed_steps(self):
        # Independent construction from a starting state and signed steps.
        words = set()
        for j in range(5):
            for steps in product((-1, 1), repeat=6):
                if sum(steps) % 5 == 0:
                    words.add(tuple((j+sum(steps[:i])) % 5 for i in range(6)))
        self.assertEqual(words, set(h.walks(h.FIVE)))


class FinalBounds(unittest.TestCase):
    def test_pi_bracket(self):
        h.pi_bounds()
        with patch.object(h, "PI_HI", F(314, 100)):
            with self.assertRaisesRegex(ArithmeticError, "pi bounds"):
                h.pi_bounds()

    def test_certificate(self):
        self.assertEqual(h.certificate(), (F(3, 4), F(17, 80)))
        with self.assertRaisesRegex(ArithmeticError, "weighted agreement"):
            h.certificate(2049)
        with self.assertRaisesRegex(ArithmeticError, "pair mass"):
            h.certificate(2047)
        with self.assertRaisesRegex(ArithmeticError, "Fourier constants"):
            h.certificate(z=F(1, 5))

    def test_tower_losses(self):
        bound = 987287425194366
        self.assertEqual(h.towers(bound), (5, 4, 50))
        with self.assertRaisesRegex(ArithmeticError, "double logarithm"):
            h.towers(bound, budget=bound)
        with self.assertRaisesRegex(ArithmeticError, "transfer exponent"):
            h.towers(bound, exponent=24)
        with self.assertRaisesRegex(ArithmeticError, "tower top"):
            h.towers(bound, top=49)
        with self.assertRaisesRegex(ArithmeticError, "integer tower"):
            h.towers(bound, top=F(50))


if __name__ == "__main__":
    unittest.main()
