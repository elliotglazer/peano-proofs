"""Exact diagnostics for the Schanuel numerical review, SI-69--73.

Usage: python3 -B test_numerical.py /path/to/schanuel_trace.py
Requires Python 3.10+ and assertions. No random choices and no network.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from runpy import run_path
from sys import argv

if not __debug__ or len(argv) != 2:
    raise SystemExit(__doc__)

count = run_path(argv[1])["count_embeddings"]


def conjugate(z):
    return z[0], -z[1]


def times(z, w):
    return z[0]*w[0]-z[1]*w[1], z[1]*w[0]+z[0]*w[1]


def evaluate(coeffs, z):
    a = b = 0
    for c, d in reversed(coeffs):
        a, b = times((a, b), z)
        a, b = a+c, b+d
    return a, b


def root_controls():
    # This only tests trace and tie identities. Reducible monic squarefree
    # f with an explicit complete Gaussian root set is valid for this check.
    examples = [
        ((2, 0), (0, 1), (0, -1)),
        ((0, 0), (-1, 0), (2, 1), (2, -1)),
        ((1, 0), (1, 2), (1, -2), (-2, 1), (-2, -1)),
        ((3, 0), (-1, 0), (1, 3), (1, -3), (-1, 1), (-1, -1)),
    ]
    tested = wrong_tie = wrong_star = 0
    for rs in examples:
        f = [(1, 0)]
        for z in rs:
            g = [(0, 0)] + f
            for i, x in enumerate(f):
                a, b = times(x, z)
                g[i] = g[i][0]-a, g[i][1]-b
            f = g
        assert all(not x[1] for x in f)
        f = [x[0] for x in f]
        h = len(rs)
        for n in range(7):
            w = [((i+n) % 3-1, (2*i+n) % 5-2) for i in range(h)]
            values = {r: evaluate(w, r) for r in rs}
            squares = {r: a*a+b*b for r, (a, b) in values.items()}
            for d in (1, 3):
                for c in sorted({1} | {max(1, x+i) for x in squares.values() for i in (-1, 0, 1)}):
                    # A denominator d and squared threshold c/d^2.
                    got = count(f, w, d, c, d*d)
                    expected = tuple(sum((x > c)-(x < c) == s for x in squares.values())
                                     for s in (-1, 0, 1))
                    assert got == expected
                    tested += 1
                    # Replacing the strict count by (h - sig Q1)/2 adds
                    # half the ties. Multiplying by two avoids rounding.
                    wrong_tie += 2*got[0] != h-(got[2]-got[0])
                    # The diagonal pair (r,r) need not give a modulus.
                    wrong_star += any(times(values[r], conjugate(values[conjugate(r)]))
                                      != (squares[r], 0) for r in rs)
    assert wrong_tie and wrong_star
    print("mixed Gaussian root counts", tested,
          "tie problems", wrong_tie, "diagonal substitution problems", wrong_star)


def projection_controls():
    # Rational calculations with the projection error normalized to one.
    # The matrix Z has rows (m,1) and (m+1,1) and determinant -1.
    # z = 2*(1/m,-1) lies on the first kernel. A common approximation
    # would have to vanish as Z has full rank.
    for m in range(2, 51):
        z = (Q(2, m), -2)
        assert abs(z[0]*m+z[1]) == 0
        assert (z[0]*(m+1)+z[1])**2 < (m+1)**2 + 1
        # The sup norm displacement to either line is at most the
        # Euclidean distance, hence strictly below the tolerance.
        assert max(map(abs, z)) == 2
    # Projection to span(2,1) displaces (1,1) by (6/5,3/5).
    assert 1 < Q(6, 5) and Q(6, 5)**2 <= 2
    # Without the dilation, increasing an equality point by any positive
    # error breaks a non-strict bound. The extra slack is uniform.
    for n in range(1, 501):
        g = Q(1, 2**n)
        assert 1/(1+g) <= 1-g/2
        assert 1+g/4 > 1 > 1-g/2+g/4
    print("separate-row counterexamples", 49,
          "sup norm projection control", 1, "dilation checks", 500)


def elimination_controls():
    # F=1-sum_i (X_i-1)^2 on F>0 in (-2,2)^r. At the symmetric
    # rational point x_i=t, let (R+1)u=2(t-1)/t^R. This enforces
    # the exact perturbed critical equations. Check the eigenvector
    # equation for selected rows v(x), with all intermediates integral.
    good = bad = 0
    for r, R in product((1, 2), (16, 17, 32)):
        L = (r+1)*R
        t = 1+Q(1, 2**(R+25))
        delta = 2*(t-1)/t**R
        e, d = delta.numerator, delta.denominator
        assert delta * t**R == 2*(t-1)
        assert delta * R * 2**(R-1) < 2
        for idx in product((0, 1, R-2, R-1), repeat=r):
            for correct in (True, False):
                terms = defaultdict(int)
                terms[idx] += 1-r
                for i in range(r):
                    for j, c in ((1, 2), (2, -1)):
                        m = list(idx)
                        m[i] += j
                        terms[tuple(m)] += c
                for _ in range(L):
                    out = defaultdict(int)
                    for m, v in terms.items():
                        i = next((i for i in range(r) if m[i] >= R), None)
                        if i is None:
                            out[m] += (e if correct else d)*v
                        else:
                            k = list(m)
                            k[i] -= R
                            out[tuple(k)] -= 2*d*v
                            k[i] += 1
                            out[tuple(k)] += 2*d*v
                    terms = out
                assert all(max(m) < R for m in terms)
                lhs = sum(v*t**sum(m) for m, v in terms.items())
                rhs = e**L*(1-r*(t-1)**2)*t**sum(idx)
                if correct:
                    assert lhs == rhs
                    good += 1
                else:
                    bad += lhs != rhs
    assert bad == good
    print("critical equations", good, "failures without common scaling", bad)


if __name__ == "__main__":
    projection_controls()
    elimination_controls()
    root_controls()
