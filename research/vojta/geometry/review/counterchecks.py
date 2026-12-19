"""Exact small checks around the rational-vector argument. Python standard library only."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent
PRIMES = (5, 7, 11, 13, 17, 19, 23)
if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def check_sources():
    for line in (ROOT / "SOURCES.sha256").read_text().splitlines():
        old, name = line.split("  ", 1)
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        assert old == actual, (name, old, actual)
        print("source", name, actual)


def divisible(x, p, k=1):
    """Test ord_p(x) >= k for the nonnegative k used below, including x = 0."""
    x = Q(x)
    return x.denominator % p != 0 and x.numerator % (p ** k) == 0


def vp(x, p):
    x = Q(x)
    assert x
    n, d = abs(x.numerator), x.denominator
    order = 0
    while n % p == 0:
        n //= p
        order += 1
    while d % p == 0:
        d //= p
        order -= 1
    return order


def check_projection():
    count = 0
    for p, u, sign, k, lam, h in product(PRIMES, (1, 2), (-1, 1), range(1, 5),
                                        range(4), (-2, 0, 3)):
        # f = (U, U^2-A), with A specialized to u^2 + sign*p^k.
        a = u*u + sign*p**k
        val = u*u - a
        da = p*h*a
        # A root congruent to u to order k, known mod p^(k+1).
        root = u + p**k * ((sign*pow(2*u, -1, p)) % p)
        assert divisible(root*root-a, p, k+1)
        assert vp(u-root, p) == k
        # Nearest-root prescription versus the largest-minor prescription.
        old = Q(da, 2*root) + lam*k*(u-root)
        new = Q(da + lam*k*val, 2*u)
        assert divisible(old-new, p, k+1)
        for y in (old, new):
            assert divisible(Q(y, u), p)
            assert divisible(Q(2*u*y-da, val)-lam*k, p)
        count += 1
    # Choosing the first row instead of the largest minor fails for U=1, A=6.
    assert divisible(-Q(5, 2), 5)
    assert -Q(2, 5)*(-Q(5, 2))-1 == 0
    assert not divisible(-Q(2, 5)*0-1, 5)
    print("projection cases", count, "and a failed nonmaximal pivot")


def check_volume_and_dual():
    for p in PRIMES:
        # With A the log matrix of (X,Y,XY), B = diag(X,Y), we have
        # AB = ((1,0),(0,1),(1,1)). Count classes of B(a,b)/p in the ball.
        for orders, expected in [((1, 2, 3), p), ((p, 2*p, 3*p), 1), ((1, 0, 0), 1)]:
            target = {tuple(lam*v % p for v in orders) for lam in range(p)}
            classes = {(a, b) for a, b in product(range(p), repeat=2)
                       if (a, b, (a+b) % p) in target}
            assert len(classes) == expected
        # In the logarithmic coordinates x_1,x_2, G = [[2,1],[1,2]].
        # The dual condition is q_1 + 2q_2 = 0 mod p.
        dual_squared = min(Q(2*(a*a-a*b+b*b), 3)
                           for a, b in product(range(-2*p, 2*p+1), repeat=2)
                           if (a or b) and (a+2*b) % p == 0)
        # Basis (0,1), (1/p,2/p) of the primal, lengths after AB is applied.
        primal_max_squared = max(Q(2), Q(14, p*p))
        assert primal_max_squared * dual_squared <= (2 * 2**2)**2
    # A square has maximal determinant two, while section and projection have radius one.
    square = list(product((-1, 1), repeat=2))
    assert max(abs(a*d-b*c) for (a,b), (c,d) in product(square, repeat=2)) == 2
    print("volume and dual cases", len(PRIMES), "and a strict archimedean flag error")


def check_monic_correction():
    for p in PRIMES:
        assert vp(1-Q(1,p), p) == -1
        f = p*(p-Q(1,p))
        assert vp(f,p) == 0 and vp(p*f,p) == 1
    print("monic support correction pairs", len(PRIMES))


def check_extra_direction():
    for p in PRIMES:
        # y = 1 + v*((x-1)^2+u-1), t=(x,y), u'=(u), w=(x,y,u).
        x, u, v = 1+p, 1+p, 2
        poly = (x-1)**2 + u-1
        y = 1 + v*poly
        gamma = -Q(poly, u)
        assert all(vp(entry, p) == 0 for entry in (x, y, u))
        assert vp(gamma, p) == 1 and vp(2*(x-1), p) == 1
        # Replacing u by poly gives a factor u / poly.
        old = gamma / (x*y)
        new = old * Q(u, poly)
        assert vp(old, p)-vp(new, p) == 1
        assert new == -Q(1, x*y)
    print("extra direction cases", len(PRIMES))


def check_alternating():
    count = 0
    for p in PRIMES:
        h = 1+p
        # f=(X,Y), ord_p(X,Y)=(-1,1), omega=dlog X+h*dlog Y.
        # On W, dlog X = -h*dlog Y. The extra test is h-1.
        for lam, a, b in product(range(p), (-1, 0, 1), (-1, 0, 1)):
            y = a + Q(lam, p)
            x = -h*y
            dh = lam + p*b
            assert divisible(x + Q(lam, p), p, 0)
            assert divisible(y - Q(lam, p), p, 0)
            assert divisible(Q(dh, h), p, 0)
            assert divisible(Q(dh, h-1) - Q(lam, p), p, 0)
            for mu, c, d in product(range(p), (-1, 0, 1), (-1, 0, 1)):
                y2, dh2 = c + Q(mu, p), mu + p*d
                assert divisible(dh*y2 - dh2*y, p, 0)
                count += 1
        # Drop h-1. Vectors with (lambda, dlog Y, dh) = (1,1/p,0), (0,0,1)
        # satisfy all the individual tests, yet Omega has order -1.
        assert divisible(Q(1, h), p, 0)
        assert vp(-Q(1, p), p) == -1
        assert not divisible(Q(1, h-1), p, 0)
    print("alternating pairs", count, "and", len(PRIMES), "failures without a summed test")


def echelon(rows):
    b = [[Q(x) for x in row] for row in rows]
    k = 0
    for col in range(len(b[0])):
        pivot = next((i for i in range(k, len(b)) if b[i][col]), None)
        if pivot is None:
            continue
        b[k], b[pivot] = b[pivot], b[k]
        scalar = b[k][col]
        b[k] = [x/scalar for x in b[k]]
        for i in range(len(b)):
            if i != k:
                scalar = b[i][col]
                b[i] = [x-scalar*y for x, y in zip(b[i], b[k])]
        k += 1
        if k == len(b):
            break
    return b[:k]


def check_contact_ranks():
    # W is spanned by horizontal fields i=2,...,r with g_i fixed and
    # by the first kappa partial derivatives in the g_i. The remaining
    # g_i are constant. The pairing couples the first kappa horizontals.
    count = 0
    for r in range(1, 11):
        for kappa in range(r):
            size = r-1+kappa
            pairing = [[0]*size for _ in range(size)]
            for i in range(kappa):
                pairing[r-1+i][i] = 1
                pairing[i][r-1+i] = -1
            c = len(echelon(pairing)) if size else 0
            assert c == 2*kappa
            assert size-c < r
            count += 1
    print("normalized characteristic ranks", count)


def check_frame_denominators():
    for p in PRIMES:
        # D = u d/du + h*t d/dt with h = (u-1)/(t-1).
        # The dlog values of u,t are 1,2. The derivative of an entry
        # in a maximal-pivot basis for U_2 has negative p-order.
        u, t = 1 + 2*p, 1 + p
        h = Q(u-1, t-1)
        dh = Q(u-h*h*t, t-1)
        g = Q(h*t, u)
        dg = Q(t, u)*(dh+h*(h-1))
        assert h == 2 and vp(g, p) == 0
        assert dg == -Q(3*t, p*u) and vp(dg, p) == -1
        assert vp(dg/g, p) == -1
    print("failures without normalized frame tests", len(PRIMES))


def check_flags():
    count = 0
    for m in (2, 3, 4):
        for c in (1, m+1):
            cols = list(product(range(m+1), repeat=2))
            n = len(cols)
            weights = [b+c*e for b, e in cols]
            row = [2**b * 3**e for b, e in cols]
            rows = [[x*w**j for w, x in zip(weights, row)] for j in range(n)]
            r = len(set(weights))
            assert r == (2*m+1 if c == 1 else n)
            for j in sorted({1, r-1, r, min(r+1, n), n}):
                reduced = echelon(rows[:j])
                assert len(reduced) == min(j, r)
                if j >= r:
                    for normalized in reduced:
                        pivot = next(i for i, x in enumerate(normalized) if x)
                        for i, w in enumerate(weights):
                            expected = Q(row[i], row[pivot]) if w == weights[pivot] else 0
                            assert normalized[i] == expected
                            if c == 1 and w == weights[pivot]:
                                assert expected == Q(3, 2)**(cols[i][1]-cols[pivot][1])
                count += 1
            # (uD)^2 = u^2 D^2 + u^2 D when Du = u. The difference is in U_2.
            twice = [4*(x+y) for x, y in zip(rows[2], rows[1])]
            naive = [4*x for x in rows[2]]
            assert twice != naive
            assert len(echelon(rows[:2]+[[x-y for x,y in zip(twice, naive)]])) == 2
    print("derivative flag ranks", count, "including stable and full flags")


if __name__ == "__main__":
    if "--sources" in sys.argv:
        check_sources()
    check_projection()
    check_volume_and_dual()
    check_monic_correction()
    check_extra_direction()
    check_alternating()
    check_contact_ranks()
    check_frame_denominators()
    check_flags()
