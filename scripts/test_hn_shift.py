"""Arithmetic cross-checks and deliberate failures for hn_shift.py."""

import unittest
from fractions import Fraction as F
from itertools import product
from unittest.mock import patch

import hn_shift as h


class Comparisons(unittest.TestCase):
    def test_against_dense_rational_arithmetic(self):
        # Mix signs, repeated exponents and non-dyadic denominators.
        for a, b, c in product(range(-5, 6), repeat=3):
            lhs = F(7, 15)*F(2)**(-a)+F(5, 14)*F(2)**(-b)
            rhs = F(2, 3)*F(2)**(-c)
            self.assertEqual(h.less([(F(7, 15), a), (F(5, 14), b)], (F(2, 3), c)),
                             lhs < rhs)

    def test_exact_ties_with_large_carries(self):
        n = 10**100
        self.assertFalse(h.less([(1, n)]*32, (1, n-5)))
        self.assertTrue(h.less([(1, n)]*31, (1, n-5)))
        self.assertFalse(h.less([(F(1, 3), -n), (F(2, 3), -n)], (1, -n)))
        self.assertTrue(h.less([(1, n), (1, 0)], (F(3, 2), 0)))
        self.assertFalse(h.less([(1, n), (1, 0)], (1, 0)))

    def test_invalid_terms(self):
        with self.assertRaisesRegex(ArithmeticError, "empty"):
            h.less([], (1, 0))
        for term in ((1.0, 3), (1, F(2)), (0, 0), (-1, 1), (True, 3)):
            with self.subTest(term=term), self.assertRaisesRegex(ArithmeticError, "inexact"):
                h.less([term], (1, 0))


class Inputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = h.op.two_families()
        cls.d = h.depths(cls.s)
        cls.requests = h.geometry(cls.s)
        cls.xi = h.sampling(cls.d, cls.s)

    def reject(self, reason, fn, *args, **kwargs):
        with self.assertRaisesRegex(ArithmeticError, reason):
            fn(*args, **kwargs)


class GeometricScales(Inputs):
    def test_exact_pole_count(self):
        n = self.s["r"]+20
        # Expand 10(1+2^n)^2 by hand, independently of sparse products.
        self.assertEqual(self.requests, (2*n+3, 2*n+1, n+4, n+2, 3, 1))
        self.assertLess(2*self.requests[0], h.A)

    def test_schedule_and_rounding_mutations(self):
        self.reject("extra radius", h.geometry, self.s, exponent=2**45)
        self.reject("schedule table", h.geometry, dict(self.s, r=self.s["r"]-1))
        f1, f2 = self.s["families"]
        changed = dict(self.s, families=(f1, f2._replace(ell=f2.ell+1)))
        self.reject("family reconstruction", h.geometry, changed)
        self.reject("comparison exponents", h.geometry, self.s, exponent=h.A+1)

    def test_iterated_depths_by_direct_mesh_tests(self):
        # Compute the two endpoint conditions and the list lengths with
        # no reference to the affine recurrence in h.depths.
        v = 2**100
        for i in range(63):
            j = 2220+v+13524462713885
            hmin = j+(2**118-1)
            l = 13+2*(600+2*128+hmin)
            self.assertGreater(l, v)
            v = l+1
        eps = 10000*2**46+8*hmin
        last = max(l, 13+2*(eps+26))
        self.assertEqual((self.d.last_radius, self.d.epsilon, self.d.terminal),
                         (hmin, eps, last))
        self.assertEqual((hmin.bit_length(), eps.bit_length(), last.bit_length()),
                         (182, 185, 186))
        self.assertEqual(eps, 24519975421906616319969476889959659381005071857035092944)

    def test_depth_failures(self):
        self.reject("initial cell", h.depths, self.s, start=2**59)
        self.reject("depth increment", h.depths, self.s, block=2**42)
        self.reject("double logarithm", h.depths, self.s, count=64)
        self.reject("dyadic", h.depths, self.s, block=2**118+1)
        self.reject("dyadic", h.depths, self.s, power=1199)
        self.reject("interval count", h.depths, self.s, count=True)
        self.reject("radii per interval", h.depths, self.s, block=0)
        self.reject("interval count", h.depths, self.s, count=2**60)


class InverseAndProjection(Inputs):
    def test_cell_kernel_by_piecewise_integration(self):
        # Integrate over the source coordinate, explicitly summing the
        # lengths of intersections with translated target cells.  All
        # breakpoints lie on a half-unit mesh for these choices of radii.
        for n in (2, 3, 4, 5):
            for r in (F(1, 2), F(3, 2), F(3), F(6)):
                direct = []
                for j in range(n):
                    def at(x):
                        return sum(max(F(0), min(x+r, y+1)-max(x-r, y))
                                   for y in range(-8, 9) if y % n == j)/(2*r)
                    direct.append((at(0)+2*at(F(1, 2))+at(1))/4)
                self.assertEqual(h.cell_kernel(n, r), tuple(direct))

    def test_stripes_and_offset(self):
        for k in (1, 2, 9, 120, 2**118):
            self.assertEqual(h.inverse(k), F(5, 12))
            avg = F(1, 2)-F(1, 12*k)
            correction = F(1, 12*k)-F(1, 144*k)
            self.assertGreater(F(1, 2)/(avg+correction), 1)
        self.reject("smallest", h.inverse, 3, smallest=F(5, 2))
        self.reject("block size", h.inverse, 0)
        self.reject("kernel radius", h.cell_kernel, 4, 1.5)
        self.reject("kernel period", h.cell_kernel, 0, 3)

    def test_compressed_inverse(self):
        kernel = h.compressed_kernel()
        result = h.compressed_inverse(kernel)
        self.assertEqual(result, (65535, F(3, 4), F(108, 97), 20524))
        # A striped support attains 18/17 without the correction.
        mask = [j for j in range(16) if j % 2 == 0]
        m = sum(kernel[j] for j in mask)
        self.assertEqual(F(len(mask)*1728, 16*m), F(18, 17))

    def test_compressed_input_mutations(self):
        kernel = h.compressed_kernel()
        self.reject("inverse correction", h.compressed_inverse, kernel, correction=0)
        self.reject("inverse-proportion", h.compressed_inverse, kernel, correction=1)
        self.reject("compressed kernel", h.compressed_inverse, kernel[:-1])
        self.reject("compressed kernel", h.compressed_inverse, (kernel[0]+1,)+kernel[1:])
        bad = list(kernel)
        bad[1] += 1
        bad[3] -= 1
        self.reject("asymmetric", h.compressed_inverse, tuple(bad))

    def test_target_bounds(self):
        zeta, slack = h.conditional(self.d)
        self.assertEqual(zeta, F(12993, 65536))
        self.assertEqual(slack, F(55, 65536))
        exact = (20*63*F(1, 2**2233) + 25*F(1, 2**128)
                 + 5*F(411*8+1, 4096)**63)
        self.assertTrue(F(4958, 10**9) < exact < F(4959, 10**9))

    def test_smaller_or_larger_conditional_thresholds(self):
        self.reject("conditional probability", h.conditional, self.d, beta=0.8)
        self.reject("normalizer", h.conditional, self.d, alpha=F(1, 5))
        self.reject("periodic cell", h.conditional, self.d, cushion=F(1, 2**16))
        self.reject("local exception", h.conditional, self.d, beta=F(413, 512))
        self.reject("supported exclusion", h.conditional, self.d, beta=F(410, 512))
        self.reject("marginal", h.conditional, self.d, arc=F(1, 2048))

    def test_junction_failures(self):
        self.reject("projection error", h.conditional, h.depths(self.s, power=1188))
        self.reject("projection error", h.conditional, h.depths(self.s, eps_power=2))
        self.reject("local exception", h.conditional, h.depths(self.s, count=62))
        self.reject("local exception", h.conditional, h.depths(self.s, delta=20))


class ProjectedHoles(Inputs):
    def test_kernel_and_packing(self):
        h.missing_pair(self.d, self.s)
        h.projection_bounds(self.d, self.s)
        h.packing(self.d)
        h.cover_cost(self.d, self.requests, self.s)
        h.projected_cells()

    def test_missing_witness(self):
        self.reject("leakage", h.missing_pair, self.d, self.s, edge_power=2)
        self.reject("leakage", h.missing_pair, h.depths(self.s, eps_power=1), self.s)
        self.reject("density", h.missing_pair, self.d, self.s, active=F(1, 32))
        self.reject("active scale", h.missing_pair, self.d, self.s, active=F(1, 8))
        d = self.d._replace(first_radius=self.s["r"]+2)
        self.reject("pole clearance", h.missing_pair, d, self.s)

    def test_kernel_and_support_bounds(self):
        self.reject("averaged kernel", h.projection_bounds, self.d, self.s,
                    kernel_constant=16)
        self.reject("separated disks", h.projection_bounds, self.d, self.s, overlap=32)
        self.reject("fine density", h.projection_bounds, self.d, self.s, overlap=65)
        self.reject("kernel support", h.projection_bounds, self.d, dict(self.s, r=1))

    def test_uniformity_in_radius_ratio(self):
        # Stress both extremes of the projection loss.
        self.reject("packing loss", h.packing, self.d, packing_power=1)
        self.reject("coarse witness", h.packing, h.depths(self.s, eps_power=3))
        self.reject("shifted cancellation", h.packing, self.d, cancellation_side=8)
        self.reject("shifted cancellation", h.packing, self.d, groups=3)
        self.reject("adjoint", h.packing, self.d, groups=32)
        self.reject("tree norm", h.cover_cost, self.d, self.requests,
                    self.s, theta_power=3)
        self.reject("total half-side", h.cover_cost, self.d, (2*h.A,), self.s)

    def test_both_shifted_grids_over_all_residues(self):
        # The fixed 1/3 offsets advance by doubling. For each dyadic
        # side check all endpoints where a 10R interval touches a boundary.
        for k in range(36):
            r = F(1, 2**(k+5))
            side = 32*r
            gap = F(1, 3) % side
            self.assertEqual(min(gap, side-gap), side/3)
            for endpoint in (0, gap):
                for x in (endpoint+5*r, endpoint-5*r):
                    self.assertTrue(any(5*r < (x-offset) % side < side-5*r
                                        for offset in (0, gap)))

    def test_parent_counterexamples(self):
        self.reject("parent containment", h.projected_cells, parent_log=4)
        self.reject("parent hole", h.projected_cells, fraction_log=18)
        self.reject("restricted fields", h.projected_cells, cap=2)

    def test_residue_count_by_double_rounding(self):
        b, n0 = h.survivors(self.d)
        self.assertEqual(b, 633318697598981)
        self.assertEqual(n0, 1033017668127726734904)
        self.assertEqual(n0, (self.d.radii//8)//(4*b))
        self.assertTrue(13*h.A < F(n0, 2**20) < 14*h.A)

    def test_large_discard_or_few_levels(self):
        self.reject("discarded area", h.survivors, self.d, fine_power=8)
        self.reject("discarded area", h.survivors, self.d._replace(epsilon=123))
        self.reject("survival exponent", h.survivors, self.d, margin=14)
        self.reject("survival exponent", h.survivors, self.d, fraction_log=21)
        self.reject("survival exponent", h.survivors, h.depths(self.s, block=2**117))
        self.reject("nested residue", h.survivors, self.d, residue_depth=9*h.A+4)
        self.reject("radius counts", h.survivors, self.d, grids=3)

    def test_capacity_recursion_on_two_generations(self):
        # Every root-to-leaf cut of a four-by-four subdivision is
        # represented by choosing the root or a subset of four parents.
        # Compare these covers to the size of a feasible leaf packing.
        for counts in product(range(5), repeat=4):
            minimum = min([4]+[sum(2 if keep[i] else counts[i] for i in range(4))
                               for keep in product((0, 1), repeat=4)])
            packed = min(4, sum(min(n, 2) for n in counts))
            self.assertEqual(minimum, packed)
            balance = minimum
            for n in counts:
                assigned = min(balance, 2, n)
                self.assertLessEqual(assigned, 2)
                balance -= assigned
            self.assertEqual(balance, 0)


class AngularChecks(Inputs):
    def test_full_angular_costs(self):
        h.transport(self.d, self.s, self.xi)
        h.mask_costs(self.s, self.xi)
        h.disk_costs(self.d, self.s, self.xi)
        self.assertEqual(h.op.cycles(), (10, 15, 12))
        self.assertEqual(h.op.states(), (9, 7, 5))
        self.assertEqual(h.op.opposite_words(), (66, 100, 396))

    def test_pair_sampling_is_quadratic(self):
        # A collision between independent samples costs h_*^-8.
        self.reject("simultaneous sampling", h.sampling, self.d, self.s, edge_power=5)
        self.reject("simultaneous sampling", h.sampling, h.depths(self.s, eps_power=7),
                    self.s)
        self.reject("simultaneous sampling", h.sampling, self.d, self.s, xi_power=5000)
        self.reject("pole coverage", h.sampling, self.d, self.s, perturb_log=5)
        self.reject("pole density", h.sampling, self.d, self.s, perturb_log=11)

    def test_deleting_actual_collision_starts(self):
        self.reject("travel error", h.transport, self.d, self.s, self.xi, error_log=170)
        self.reject("overlap scale", h.transport, self.d, self.s, self.xi, error_log=225)
        self.reject("cycle sample", h.transport, self.d, self.s, self.xi, samples=4)
        self.reject("binary collision", h.transport, self.d, self.s, h.A-1)
        self.reject("orientation", h.transport, self.d._replace(epsilon=10),
                    self.s, self.xi)

    def test_auxiliary_masks_and_branches(self):
        self.reject("collision or branch", h.mask_costs, self.s, self.xi, branches=24)
        self.reject("arc and binary", h.mask_costs, self.s, self.xi,
                    cells_per_arc_log=258)
        self.reject("auxiliary comparison", h.mask_costs, self.s, self.xi,
                    cells_per_arc_log=261)
        self.reject("raw errors", h.mask_costs, self.s, 2*self.s["eps3"])
        # Isolate the square-root loss from close pairs of angles.
        self.reject("raw error sum", h.auxiliary_length, 16, 2*(16+262),
                    20+16+262, 262)

    def test_disks_and_random_turn(self):
        self.reject("collision terms", h.disk_costs, self.d, self.s,
                    2*self.s["bmin"]+20+self.s["gamma"])
        self.reject("translated disk joint", h.disk_costs, self.d, self.s, self.xi,
                    turn=F(1, 8))
        self.reject("translated disk marginals", h.disk_costs, self.d, self.s, self.xi,
                    turn=F(1, 2))
        self.reject("monochromatic", h.disk_costs,
                    self.d._replace(epsilon=3*self.s["df"]+8), self.s, self.xi)

    def test_opposite_projection_is_not_optional(self):
        weaker = dict(self.s, omega=self.s["omega"]-1)
        self.reject("disk purity", h.disk_costs, self.d, weaker, self.xi)
        self.reject("periodic word propagation", h.op.opposite_words, (0,))


class AnnulusAndTransfer(Inputs):
    def test_local_translations(self):
        self.assertEqual(h.growth(self.d, self.s), (427, 273, 242))
        self.reject("local loss", h.growth, self.d, self.s, tolerance=F(1, 2**18))
        self.reject("four-colour", h.growth, self.d, self.s, tolerance=F(1, 2**16))
        self.reject("four-colour", h.growth, self.d, self.s, vertices=2**17)
        self.reject("cycle tests", h.growth, self.d, self.s, tolerance=F(1, 1000))
        self.reject("annuli in a disk", h.growth, self.d, self.s, disk_exponent=512)
        self.reject("initial cells", h.growth, self.d._replace(start=h.A+30), self.s)

    def test_transfer(self):
        self.assertEqual(h.graph(self.d), (F(3, 4), F(17, 80), 212))
        self.reject("grid conflict", h.graph, self.d, grid_log=187)
        self.reject("transfer size", h.graph, self.d, top=211)
        self.reject("transfer size", h.graph, self.d, exponent=24)
        self.reject("transfer size", h.graph, self.d, exponent=22)
        self.reject("comparison with", h.graph, self.d, top=256)
        self.reject("weighted agreement", h.graph, self.d, denominator=2049)
        self.reject("pair mass", h.graph, self.d, denominator=2047)

    def test_altered_normalisation(self):
        with patch.object(h.op, "certificate", return_value=(F(3, 4), F(1, 5))):
            self.reject("Fourier margins", h.graph, self.d)


if __name__ == "__main__":
    unittest.main()
