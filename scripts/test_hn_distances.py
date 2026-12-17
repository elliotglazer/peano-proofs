"""Arithmetic cross-checks and rejection tests for hn_distances.py."""

import unittest
from fractions import Fraction as F
from itertools import product
from unittest.mock import patch

import hn_distances as hd


class SeriesTests(unittest.TestCase):
    def test_direct_moment_recurrence(self):
        for n, k, x in product((1, 2, 3), (0, 1, 29, 64, 121),
                               (F(0), F(7, 11), F(4))):
            term = total = F(1)
            for i in range(1, k+1):
                term *= -x*x / (2*i*(n+2*i-2))
                total += term
            self.assertEqual(hd.partial(n, k, x), total)
            coeff = hd.series(n, k, x.denominator)
            floor = hd.rounded(coeff, x.numerator)
            self.assertLessEqual(floor, hd.ROUND*total)
            self.assertLess(hd.ROUND*total, floor+1)
        # A strictly negative nonintegral case distinguishes floor from truncation.
        v = hd.partial(2, 121, 4)*hd.ROUND
        self.assertLess(v, 0)
        self.assertEqual(hd.rounded(hd.series(2, 121, 1), 4), int(v)-1)

    def test_wrong_series_side(self):
        with self.assertRaisesRegex(ArithmeticError, "endpoint parity"):
            hd.series_tail(3, 64, 32, True)

    def test_nonmonotone_tail(self):
        with self.assertRaisesRegex(ArithmeticError, "tail not decreasing"):
            hd.series_tail(2, 1, 100, True)

    def test_overoptimistic_circle_bound(self):
        with patch.object(hd, "ENERGY", F(3, 4)):
            with self.assertRaisesRegex(ArithmeticError, "Bessel energy"):
                hd.circle()


class StripTests(unittest.TestCase):
    def test_radially_equivalent_unit_split(self):
        # A total of -489 is enough for the radial transform alone.
        with self.assertRaisesRegex(ArithmeticError, "strip half-turn"):
            hd.strip_data(unit=(-978, 0))

    def test_nonzero_raw_unit(self):
        first = (0, 1) + hd.HALF[0][2:]
        with self.assertRaisesRegex(ArithmeticError, "unit entries before insertion"):
            hd.strip_data((first,) + hd.HALF[1:])

    def test_wrong_strip_shape(self):
        with self.assertRaisesRegex(ArithmeticError, "strip row count"):
            hd.strip_data(hd.HALF[:-1])
        with self.assertRaisesRegex(ArithmeticError, "strip row length"):
            hd.strip_data(hd.HALF[:-1]+((44,),))

    def test_changed_diagonal(self):
        with self.assertRaisesRegex(ArithmeticError, "absolute budget"):
            hd.strip_data(hd.HALF[:-1]+((45, -180),))

    def test_changed_radial_coefficient(self):
        weights = dict(hd.RADIAL)
        weights[3] -= 1
        with self.assertRaisesRegex(ArithmeticError, "radial variation"):
            hd.strip_sign(weights)

    def test_pair_expansion(self):
        t, u, z = F(2, 17), F(-1, 11), F(3, 100)

        def e(v):
            x, y = v
            return 1-2*(x*t+y*u)-z*(x*x+3*y*y)

        for i, j in ((0, 0), (0, 17), (3, 9), (7, 8), (9, 16)):
            p, q = hd.VECTORS[i], hd.VECTORS[j]
            pq = tuple(x+y for x, y in zip(p, q))
            value = sum(b*t**l*u**h*z**k
                        for (l, h, k), b in hd.pair_poly(p, q).items())
            self.assertEqual(value, 1+e(pq)**4-2*e(p)**2*e(q)**2)

    def test_angular_upper_bound(self):
        # Rational c and u = sqrt(3)*s on the ellipse 3*c^2 + u^2 = 3.
        for r in (F(-3), F(-1, 3), F(0), F(1, 7), F(1, 2), F(1), F(3)):
            c, u = (1-3*r*r)/(1+3*r*r), 6*r/(1+3*r*r)
            self.assertEqual(3*c*c+u*u, 3)
            for i in range(5):
                for d in product((-3, 0, 2), repeat=i+1):
                    left, right = hd.endpoints(d)
                    val = sum(b*c**(i-h)*u**h for h, b in enumerate(d))
                    self.assertLessEqual(16*val, (1-c*c)*left+c*c*right)
        with self.assertRaisesRegex(ArithmeticError, "angular degree"):
            hd.endpoints((0,)*6)

    def test_scaled_radial_bounds(self):
        m = hd.MESH
        for a, b in ((0, 191), (m-72, m), (m, m+72), (m+72, m+144)):
            lows, highs = hd.radial_factors(a, b)
            for num in (2*a, a+b, 2*b):
                y = F(num, 2*m)
                x = abs(1-y*y)
                raw = [x**4]+[y**i*x**(4-i-j)/399**(i+2*j) for i, j in hd.TERMS]
                self.assertEqual(len(raw), 14)
                self.assertEqual(len(raw), len(lows))
                self.assertEqual(len(raw), len(highs))
                for v, lo, hi in zip(raw, lows, highs):
                    scaled = v*399**8*m**8
                    self.assertLessEqual(lo, scaled)
                    self.assertLessEqual(scaled, hi)

    def test_joint_disk_bounds(self):
        # Enumerate independently, by the choice of row (or neither) per
        # column. In adjacent columns only row 0 followed by row 1 is legal
        # if both columns are occupied.
        subsets = []
        for rows in product((-1, 0, 1), repeat=9):
            if any(i >= j >= 0 for i, j in zip(rows, rows[1:])):
                continue
            sites = sorted(9*i+j for j, i in enumerate(rows) if i >= 0)
            subsets.append((sum(1 << p for p in sites), sites))
        subsets.sort()
        self.assertEqual(len(subsets), 1278)
        table, _ = hd.strip_data()
        data = hd.strip_profiles()
        self.assertEqual(len(subsets), len(data))
        m = hd.MESH
        for start, width, r in ((0, 191, F(-1, 3)), (191*255, 191, F(1)),
                                (m-72, 72, F(-2)), (m, 72, F(1, 2)),
                                (m+31*72, 72, F(-1, 7))):
            a = F(2*start+width, 2*m)
            c, u = (1-3*r*r)/(1+3*r*r), 6*r/(1+3*r*r)

            def h(v):
                # h(y+v/399) in the strip frame, with u = sqrt(3)*s.
                x, y = v
                return (1-a*a-2*a*(x*c+y*u)/399-F(x*x+3*y*y, 399**2))**2

            direct = {}
            for (p, q), coeff in table.items():
                v, w = hd.VECTORS[p], hd.VECTORS[q]
                vw = tuple(i+j for i, j in zip(v, w))
                direct[p, q] = F(coeff, 4)*(h((0, 0))**2-h(vw)**2+2*h(v)*h(w))
            low, high = hd.radial_factors(start, start+width)

            def bound(row):
                return sum(k*(lo if k >= 0 else hi) for k, lo, hi in zip(row, low, high))

            for (_, sites), (ok, _, profiles) in zip(subsets, data):
                self.assertEqual(ok, all(any(i <= p < i+7 for p in sites)
                                         for i in (0, 1, 2, 9, 10, 11)))
                val = sum(direct[p, q] for p in sites for q in sites if p <= q)
                left, right = map(bound, profiles[int(a > 1)])
                self.assertGreaterEqual(val*64*399**8*m**8, (1-c*c)*left+c*c*right)

    def test_sign_change_in_interior(self):
        with self.assertRaisesRegex(ArithmeticError, "crossed sign change"):
            hd.radial_factors(hd.MESH-1, hd.MESH+1)

    def test_missing_radial_family(self):
        with self.assertRaisesRegex(ArithmeticError, "wrong radial family"):
            hd.disk_integrals([])

    def test_missing_endpoint(self):
        # A truncated row must not disappear silently under zip().
        data = [(True, 2, (((0,)*14,), ()))]*751
        with self.assertRaisesRegex(ArithmeticError, "disk profile dimensions"):
            hd.disk_integrals(data)

    def test_disk_rounding_and_margin(self):
        values = tuple(F(2*v+1, 2*10**6) for v in hd.DISK_FLOORS)
        self.assertEqual(hd.check_disk(values), hd.DISK_FLOORS)
        truncations = tuple(int(v*10**6) for v in values)
        with self.assertRaisesRegex(ArithmeticError, "disk lower-bound floors"):
            hd.check_disk(values, truncations)
        with self.assertRaisesRegex(ArithmeticError, "disk integral"):
            hd.check_disk((F(1, 1000), F(0), F(0)), (1000, 0, 0))


class LacunaryTests(unittest.TestCase):
    def test_root_floor(self):
        for u, v in ((1, 1), (2, 1), (11, 64), (4096, 64), (10**8*4095, 64)):
            r = hd.tau(2, u, v)
            self.assertLessEqual(r*r, F(u, v))
            self.assertLess(F(u, v), (r+F(1, 10**8))**2)
            self.assertEqual(hd.tau(3, u, v), F(u, v))

    def test_incomplete_table(self):
        with self.assertRaisesRegex(ArithmeticError, "Table 1 coverage"):
            hd.rates(hd.RATES[:-1])

    def test_nonpositive_tail_denominator(self):
        with self.assertRaisesRegex(ArithmeticError, "unbounded tail"):
            hd.envelope_gap(2, 2, F(3, 2))

    def test_damaged_table_floor(self):
        with self.assertRaisesRegex(ArithmeticError, "Table 1 floor n=2, q=2"):
            hd.rate_row((2, 1255, 1641, 178939, 266467))

    def test_too_large_planar_weight(self):
        with self.assertRaisesRegex(ArithmeticError, "insufficient Table 1 gap"):
            hd.rate_row((256, 3011, 5500, 667, 837))

    def test_last_switch_to_analytic_tail(self):
        self.assertEqual(hd.rate_row((4096, 3350, 5595, 2135, 775)), (2135, 775))

    def test_phase_partition(self):
        with self.assertRaisesRegex(ArithmeticError, "phase dimension"):
            hd.phase_nodes(4)
        with self.assertRaisesRegex(ArithmeticError, "phase partition"):
            hd.phase_bound((0,)*(hd.PHASE_SIZE-1), F(1, 2), F(1), 0)

    def test_phase_and_prefix_margins(self):
        w, t, length, cap, target, prefixes, last = hd.DOUBLING[2]
        with self.assertRaisesRegex(ArithmeticError, "phase cap"):
            hd.phase_bound(hd.phase_nodes(2), t, F(9, 2), target)
        with self.assertRaisesRegex(ArithmeticError, "prefix floors"):
            hd.doubling(2, (w, t, length, cap, target, prefixes, last+1))
        with self.assertRaisesRegex(ArithmeticError, "prefix range"):
            hd.prefix_bounds(2, w, t, 7, cap)

    def test_small_doubling_multiplier(self):
        w, _, *rest = hd.DOUBLING[3]
        with self.assertRaisesRegex(ArithmeticError, "geometric multiplier"):
            hd.doubling(3, (w, F(85, 100), *rest))


class SpatialTests(unittest.TestCase):
    def test_chords_and_density(self):
        self.assertEqual(hd.icosahedron(), (1, 12, 36, 20))
        self.assertEqual(hd.spatial_bounds(hd.MIN_PROFILE, 2381), (F(701, 4428), 290))

    def test_displaced_radius(self):
        with self.assertRaisesRegex(ArithmeticError, "radius bracket"):
            hd.spatial_bounds(hd.MIN_PROFILE, 2381, hd.RHO_LO+F(1, 10**6))

    def test_falsified_sinc_data(self):
        with self.assertRaisesRegex(ArithmeticError, "sinc minimum"):
            hd.spatial_bounds(hd.MIN_PROFILE, 2382)
        with self.assertRaisesRegex(ArithmeticError, "sinc minimum"):
            hd.spatial_bounds(hd.MIN_PROFILE+hd.BETA/hd.ROUND, 2381)

    def test_insufficient_interpolation_margin(self):
        with patch.object(hd, "EPS", F(1959, 10**6)):
            with self.assertRaisesRegex(ArithmeticError, "sinc interpolation"):
                hd.spatial_bounds(hd.MIN_PROFILE, 2381)

    def test_separation_margins(self):
        for n, constants, floor in ((2, hd.PLANAR, 4086), (3, (F(701, 4428), 290), 127859)):
            slack = hd.separation(n, constants, hd.SEPARATIONS[n])
            self.assertIsInstance(slack, F)
            self.assertEqual(10**9*slack // 1, floor)

    def test_small_separation_ratios(self):
        for n, constants, q in ((2, hd.PLANAR, 10**24), (3, (F(701, 4428), 290), 10**10)):
            with self.assertRaisesRegex(ArithmeticError, "product slack"):
                hd.separation(n, constants, hd.SEPARATIONS[n][:-1]+(q,))

    def test_planar_non_square(self):
        with self.assertRaisesRegex(ArithmeticError, "product radicals"):
            hd.separation(2, hd.PLANAR, hd.SEPARATIONS[2][:-1]+(10**26-1,))

    def test_inexact_product_parameter(self):
        with self.assertRaisesRegex(ArithmeticError, "exact product input"):
            hd.separation(2, hd.PLANAR, (float(4),)+hd.SEPARATIONS[2][1:])


if __name__ == "__main__":
    unittest.main()
