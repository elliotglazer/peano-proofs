"""Cross-check the planar integer weights against rational antiderivatives."""
import json
import unittest
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

import hn_transport as h


def integral(x, y, den):
    # Integrate separately in the four orthants, clipping both affine factors.
    total = Q(0)
    for signs in product((-1, 1), repeat=2):
        low, high = Q(-2), Q(2)
        factors = []
        for z, v, w in zip(signs, x, y, strict=True):
            a, b = Q(z*v, den), Q(z*w, den)
            if b:
                u, t = sorted((-a/b, (1-a)/b))
                low, high = max(low, u), min(high, t)
            elif not (0 <= a < 1) or (a == 0 and z < 0):
                break
            factors.append((1-a, -b))
        else:
            if low < high:
                (a, b), (c, d) = factors
                total += a*c*(high-low)
                total += (a*d+b*c)*(high**2-low**2)/2
                total += b*d*(high**3-low**3)/3
    return total


def direct(u, x, y):
    p = 2**25*u**2
    if abs(x) > p or abs(y) > p or (x*x+y*y-2-p*p)**2 > 8*p*p:
        return 0
    q = p*p-x*x-y*y
    i = integral((q*x, q*y), (-2*p*y, 2*p*x), 2*p*p)
    n = max(0, int(Q(683565275, 1024)*u*i)-1)
    return int((bin(n)[:26] + "0"*max(0, len(bin(n))-26)), 2)


def nearest(t, a, b, q, dx, dy):
    p = 2**(25+2*t)
    return round(Q(a*p, q))+dx, round(Q(b*p, q))+dy


class Arithmetic(unittest.TestCase):
    def test_machin(self):
        def bounds(q):
            a = sum(Q((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(8))
            return a, a+Q(1, 17*q**17)

        a, b = bounds(5)
        c, d = bounds(239)
        low, high = 16*a-4*d, 16*b-4*c
        f = Q(h.PI_FACTOR, 2**32)
        self.assertLess(1-Q(1, 2**29), 2*f*low)
        self.assertLess(2*f*high, 1)
        self.assertGreater(2*(f+Q(1, 2**32))*low, 1)
        self.assertLess(Q(1+3*31, 2**22), Q(29, 2**20))

    def test_sign(self):
        rng = Random(25)
        for deg in range(6):
            for e in range(12):
                for _ in range(20):
                    co = [rng.randrange(-128, 129) for _ in range(deg)]
                    val = sum(c << (e*i) for i, c in enumerate(co))
                    self.assertEqual(h.sign_at_power(e, *co), (val > 0)-(val < 0))
        self.assertEqual(h.sign_at_power(10**12, -42, 1, 0), 1)
        self.assertEqual(h.sign_at_power(2, 16, 0, -1), 0)

    def test_predecessor(self):
        for i, j in product(range(1, 40), repeat=2):
            k, l, start = h.predecessor(i, j)
            low = k*Q(2)**l
            self.assertEqual(k.bit_length(), 24)
            self.assertLess(low, Q(i, j))
            self.assertLessEqual(Q(i, j), low+Q(2)**l)
            self.assertGreaterEqual(2**start*(Q(i, j)-low), 2)
            self.assertGreaterEqual(start+l, 0)
        for t in range(-100, 100):
            q = Q(2)**t
            self.assertEqual(h.predecessor(q.numerator, q.denominator)[:2],
                             (2**24-1, t-24))

    def test_clip(self):
        for d in (1, 3, 7):
            for a, b, c, e in product((-d, -1, 0, 1, d+1), repeat=4):
                x, y = (a, b), (c, e)
                self.assertEqual(Q(*h.clip(x, y, d)), integral(x, y, d))

    def test_arbitrary_grid(self):
        for u in (1, 3, 8, 15, 101, 123457, 10**35+7):
            p = 2**25*u*u
            self.assertEqual(h.direct(u, 0, 0), (0, 0))
            self.assertEqual(h.direct(u, p+1, 0), (0, 0))
            for a, b, q, _, _ in h.SAMPLE:
                x0, y0 = round(Q(p*a, q)), round(Q(p*b, q))
                for i, j in product(range(-1, 2), repeat=2):
                    x, y = x0+i, y0+j
                    k, l = h.direct(u, x, y)
                    self.assertEqual(k << l, direct(u, x, y))
                    self.assertLessEqual(k.bit_length(), 24)
                    self.assertLessEqual(k << l, 2**23*u)
                    self.assertEqual(h.direct(u, -x, -y), (k, l))
                    self.assertEqual(h.direct(u, -y, x), (k, l))

    def test_rays(self):
        methods = set()
        for args in h.SAMPLE + [(1, 0, 1, 1, 0)]:
            for t in [*range(41), 100, 500]:
                x, y = nearest(t, *args)
                out = h.ray(t, *args, expand=True)
                methods.add(out["method"])
                r = out["mantissa"] << out["shift_bits"]
                self.assertEqual(direct(1 << t, x, y), r)
                self.assertEqual(out["expanded"]["x"], h.fingerprint(x))
                self.assertEqual(out["expanded"]["y"], h.fingerprint(y))
                self.assertEqual(out["expanded"]["m"], h.fingerprint(r))
        self.assertEqual(methods, {"direct", "stabilization", "outside"})

    def test_angular_weights(self):
        import hn_packing as old
        for u in (1, 2, 3, 5, 13, 1023):
            p = 2**25*u*u
            d = 2**22*p*u
            for a, b, q, i, j in h.SAMPLE:
                x = round(Q(p*a, q))+i
                y = round(Q(p*b, q))+j
                k, l = h.direct(u, x, y)
                lower = Q(k << l, d)
                approx = old.approximate(p, x, y, d, 12)
                err = Q(1, 4*d)
                if lower:
                    self.assertLessEqual(lower, approx-err)
                self.assertGreaterEqual(lower+Q(3, d), (1-Q(1, 2**22))*(approx+err))

    def test_example(self):
        self.assertEqual(integral((3, 4), (-20, 15), 25), Q(365, 432))
        for t in (*range(6, 64), h.POWER, 10**18):
            out = h.ray(t, 3, 4, 5)
            self.assertEqual(out["B"], [249501325375, 442368])
            self.assertEqual(out["valid_from_power"], 6)
            self.assertEqual(out["mantissa"], 9024208)
            self.assertEqual(out["shift_bits"], t-4)
            self.assertEqual(out["method"], "stabilization")

    def test_two_planar_bounds(self):
        for t, energy, z, level in ((259025, 258999, 4144745, 22),
                                    (386391, 386365, 6182603, 23)):
            sample = h.summarize(t)
            self.assertEqual(sample["energy_exponent"], energy)
            self.assertEqual(sample["log2"]["cells"], 2*(2*energy+90))
            self.assertEqual(sample["log2_Z_upper"], z)
            self.assertEqual(sample["E4_index_upper"], level)
            self.assertLess(z, 2**level)
        self.assertNotIn("energy_exponent", h.summarize(259024))

    def test_bands_directions(self):
        t = 259025
        u = 1 << t
        for args in h.SAMPLE:
            x, y = nearest(t, *args)
            ray = h.ray(t, *args, expand=True)
            j, shift = h.direct(u, x, y)
            self.assertEqual((j, shift), (ray["mantissa"], ray["shift_bits"]))
            self.assertEqual(ray["expanded"], dict(x=h.fingerprint(x),
                             y=h.fingerprint(y), m=h.fingerprint(j << shift)))

    def test_column(self):
        from math import isqrt
        for t in (0, 4, 13, 101):
            u = 1 << t
            p = 2**25*u*u
            for a, q in ((1, 2), (3, 5), (-1, 3), (0, 1), (3, 4), (-3, 4)):
                x = (2*a*p+q)//(2*q)
                y = isqrt(p*p-x*x)
                y += (2*y+1)**2 < 4*(p*p-x*x)
                for step, sign, swap in product(range(-2, 3), (-1, 1), (0, 1)):
                    w = (x, sign*(y+step))[::(-1 if swap else 1)]
                    out = h.entry(t, a, q, step, sign, swap)
                    exact = h.entry(t, a, q, step, sign, swap, exact=True)
                    self.assertEqual(out["expanded"], exact["expanded"])
                    self.assertEqual(out["expanded"]["x"], h.fingerprint(w[0]))
                    self.assertEqual(out["expanded"]["y"], h.fingerprint(w[1]))
                    self.assertEqual(out["mantissa"] << out["shift_bits"], direct(u, *w))
                    canonical = abs(x) < y+step or (abs(x) == y+step and swap == 0)
                    self.assertEqual(out["kept_slot"], canonical and
                                     max(map(abs, w)) <= p and
                                     (sum(j*j for j in w)-p*p-2)**2 <= 8*p*p)

    def test_column_errors(self):
        for args in ((-1, 1, 2, 0), (0, 1, 0, 0), (1, 1, 1, 1), (5, 0, 1, 3),
                     (3, 0, 1, 0, 0), (3, 0, 1, 0, -1, -1)):
            self.assertRaises(ValueError, h.entry, *args)
        self.assertEqual(h.cli_integer("-0xFf"), -255)
        self.assertEqual(h.cli_integer("0b100"), 4)
        self.assertEqual(h.cli_integer("286"), 286)

    def test_interval_rejection(self):
        for t in (0, 2, 3, 7, 11, 125):
            u = 1 << t
            x, y = nearest(t, 3, 4, 5, 0, 0)
            a, b, method = h.displacement(u, x, y, stages=(1,))
            self.assertEqual(method, "exact")
            self.assertEqual(a << b, direct(u, x, y))
            self.assertEqual(h.displacement(u, x, y, stages=(1, 112))[:2], (a, b))
        self.assertEqual(h.direct(192, (1 << 25)*192**2, 0), (16021061, 3))

    def test_invalid(self):
        for args in ((-1, 1, 0, 1), (2, 2, 1, 3), (2, 0, 2, 2),
                     (3, 0, 1, 1, 1, 2), (3, 0, 1, 1, True, 0)):
            self.assertRaises(ValueError, h.ray, *args)
        self.assertRaises(ValueError, h.direct, 0, 0, 0)
        self.assertRaises(ValueError, h.direct, 3, 1.0, 1)
        self.assertRaises(ValueError, h.clip, (1, 2), (1, 1), 0)
        self.assertRaises(ValueError, h.sign_at_power, -1, 1)

    def test_record(self):
        example = {"r": [1, -1], "z": False}
        with TemporaryDirectory() as d:
            f = Path(d)/"rec.json"
            f.write_text(json.dumps(example), "utf8")
            h.replay(f, example)
            for bad in ('{"r":[1,-1],"z":false,"r":[1,-1]}',
                        '{"r":[true,-1],"z":false}', '{"r":[1,-1],"z":0}',
                        '{"r":[1,-1],"z":NaN}', '{"r":[1,1],"z":false}'):
                f.write_text(bad, "utf8")
                self.assertRaises(ValueError, h.replay, f, example)


if __name__ == "__main__":
    unittest.main()
