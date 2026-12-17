"""Finite controls for ER-ST07. Python 3.9+, standard library only.

The field computation uses check_zero.py in this directory. Its helper
functions implement the same exact rational conventions as the paper.
No finite output here establishes a statement about all records.
"""

from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace


ZERO_SHA256 = "efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1"


def lattice_count(n, c):
    """Index-n ideals of Z[t]/(t^2+c) in rows (u,v), (0,w)."""
    return sum(1 for u in range(1, n + 1) if n % u == 0
               for w in (n // u,) for v in range(w)
               if c*w % u == c*v % u == (u*u + c*v*v) % n == 0)


def field_test(z):
    # Here L^4 = 16, T = 0, J = k = U = V = 1 and e_n = 1.
    rec = z.RATIONAL._replace(f=(36, 0, 1), L=2)
    z.check(z.decode(z.encode(rec)) == rec, "record decoding")
    t = z.calculation(rec)
    ring, counts = t.ring, t.ideals
    z.check((ring.modulus, ring.D) == (144, 4), "discriminants")
    z.check(ring.accepted == tuple((0, 24*j) for j in range(6)), "index six")
    z.check(counts == (1, 1, 0, 1, 2, 0, 0, 1, 1, 2, 0, 0, 2, 0, 0, 1),
            "Gaussian norms")
    order = tuple(z.multiplication_matrix(e, rec.f) for e in z.unit_rows(2))
    old = tuple(len(z.ideals(n, order)) for n in range(1, 17))
    z.check(old[2] == 1 and counts[2] == 0, "wrong order at three")
    for observed, c in ((old, 36), (counts, 1)):
        z.check(observed == tuple(lattice_count(n, c) for n in range(1, 17)),
                "quadratic lattice conditions")
    w0 = sum(Q(count, n*n) for n, count in enumerate(counts, 1))
    z.check(t.w[0] == (w0, Q(0)), "correct constant term")
    change = sum(Q(count, n*n) for n, count in enumerate(old, 1)) - w0
    z.check(change == Q(31943, 86400), "wrong order in the truncated sum")
    z.check(t.B == 4 * 3**2 * 7**3 and 144 * 3**2 * 7**3 == 36*t.B,
            "wrong discriminant multiplier")
    print("Index-six presentation", ring.modulus, ring.D, len(ring.accepted), counts)
    return old[2], counts[2], change


def polynomial_test(z):
    tests = [((0, 1), True), ((-2, 0, 0, 0, 0, 1), True),
             ((0, -6, 11, -6, 1), False), ((4, 0, 4, 0, 1), False)]
    for g, expected in tests:
        z.check(z.irreducible(g) == expected, "interpolation")
    print("Polynomial controls", len(tests))


def disk_test(z):
    h = Q(1, 2**25)
    centers = (h, 1-h, Q(1, 2)+h, Q(1, 2)-h)
    rejected = 0
    for a in centers:
        rec = z.RATIONAL._replace(a=a, T=Q(-2**25), r=h/2)
        z.check(z.decode(z.encode(rec)) == rec, "near edge")
        try:
            z.decode(z.encode(rec._replace(r=h)))
        except z.Malformed:
            rejected += 1
        else:
            raise AssertionError("touching edge")
    print("Strict disks and tangent rejections", len(centers), rejected)


def synthetic_test(z):
    r = Q(1, 32)

    def dominates(p, k, error=0):
        return z.strict(*z.sides(p, r, k, error))

    p = (z.ZERO,)*4 + ((Q(3), Q(-4)), z.ONE)
    shifted = z.translate(p, r/64)
    z.check(dominates(shifted, 4, r**4) and not dominates(shifted, 3, r**4),
            "shifted fourth-order zero")
    for c, expected in [(r**2/4, True), (r**2, False), (4*r**2, False)]:
        z.check(dominates(((-c, 0), z.ZERO, z.ONE), 2) == expected,
                "two simple roots")
    print("Synthetic comparisons passed")


def main():
    path = Path(__file__).resolve().with_name("check_zero.py")
    if sha256(path.read_bytes()).hexdigest() != ZERO_SHA256:
        raise ValueError("unexpected check_zero.py version")
    z = SimpleNamespace(**run_path(str(path)))
    old, correct, change = field_test(z)
    polynomial_test(z)
    disk_test(z)
    synthetic_test(z)
    print("Index-three ideals in order and ring", old, correct)
    print("Using the order raises w_0 by", change, "and multiplies B by 36")
    print("Finite examples only. No universal rejection is checked.")


if __name__ == "__main__":
    main()
