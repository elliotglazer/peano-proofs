"""Exponent checks from ../cross/margins.py for the earlier cutoff. No external inputs.

Run python3 -I -B margins32.py. See ../cross/review.md and threshold-review.md.
A sparse dictionary encodes a polynomial in n with rational coefficients.
The positive-coefficient test substitutes n = 2^32 + x, x >= 0.
"""
from fractions import Fraction as F
from math import comb


def checked(name, condition):
    if not condition:
        raise ValueError(name)
    print("ok", name)


N = 2**32
# LAMBDA*n majorizes log_2 n. At N the binary logarithm is 32
# and the derivative 1/(n log 2) is less than 2/N on [N,infinity).
LAMBDA = F(1, 1000)
checked("binary log bound", min(N * LAMBDA - 32, N * LAMBDA - 2) > 0)


def positive(poly):
    terms = [sum(c * comb(i, j) * N**(i-j)
                 for i, c in poly.items() if i >= j)
             for j in range(max(poly)+1)]
    return terms[0] > 0 and min(terms[1:], default=0) >= 0


def certify(name, p):
    checked(name, positive(p))


# Test of the checker itself. (n-N-1)^2 - 1 is negative at N+1.
checked("reject false positivity beyond first point",
        not positive({2: 1, 1: -2*(N+1), 0: (N+1)**2-1}))

# Log2 comparisons, replacing d and ell by n and log_2 n by LAMBDA*n.
certify("code path bit exponent", {1: 2-25*LAMBDA, 0: -65})
certify("principal growth", {10: 1, 4: -1, 9: -32})
certify("other growth", {7: 1, 6: -32})
certify("extra Euler factors", {2: 1, 1: -48, 0: -1})
certify("rectangle exponent", {4: 1, 1: -1-10*LAMBDA,
                              2: -7*LAMBDA, 3: -2*LAMBDA})
certify("nominal constant exponent", {4: 1, 2: -4*LAMBDA,
                                      1: -3-2*LAMBDA, 0: -1})
# sqrt n <= n/16, hence the largest height 3*n^(3/2)+9 fits in n^2.
certify("height room", {2: F(13, 16), 0: -9})
certify("double height", {3: 1, 2: -2, 0: -2})
certify("edge exponential truncation", {8: 1, 7: -4, 0: 1})
certify("integer-ideal contribution", {6: F(1, 2), 0: -7,
                                        1: -LAMBDA, 4: -1})
certify("small ordinate near one", {9: 1, 8: -1, 4: -1, 0: -4})
certify("other ordinates near one", {10: 1, 9: -5, 4: -8, 0: -12})
checked("geometric ratio for Mobius disk", F(3, 4)**3 < F(1, 2))
certify("Mobius tail exponent", {6: F(1, 3), 1: -1, 0: -3, 4: -1})
certify("large coefficient", {7: 1, 6: -2, 1: -1-6*LAMBDA, 0: -2})
certify("ratio separation", {1: 1-12*LAMBDA, 0: -12})
certify("trial radius depth", {14: 1, 11: -1, 13: -1})
certify("dominant term exponent", {21: 1, 7: -1, 20: -1})
certify("tail relative to dominant", {11: 1, 7: -1, 6: -2,
                                       4: -1, 0: -9})
certify("center inside right edge", {11: 1, 10: -1, 0: -4})
certify("center inside height and left margins",
        {11: 1, 1: -2*LAMBDA, 0: -9})
certify("perturbation against dominant term", {22: 1, 21: -1, 4: -1, 0: -11})
checked("both recentering geometric tails", F(6, 7) < F(8, 9)
        and F(8, 9)**6 < F(1, 2))
certify("both Taylor tails", {23: F(1, 6), 22: -1, 4: -1, 0: -7})
certify("log truncation", {25: 1, 24: -94})
certify("phase truncation from log", {24: 50, 1: -2*LAMBDA, 0: -1})
certify("phase factorial", {25: 1, 1: -52*LAMBDA, 0: -7})
certify("phase geometric", {25: 1, 24: -40, 0: -1})
certify("log powers", {1: 1-25*LAMBDA})
certify("ideal tail part of d_i", {24: F(1, 2), 23: -2, 1: -2, 0: -2})
certify("log part of d_i", {24: F(177, 2), 1: -1-23*LAMBDA, 0: -2})
certify("phase part of d_i", {24: F(77, 2), 1: -1, 0: -2})
certify("weighted finite errors", {24: F(1, 2), 23: -1,
                                     22: -1, 1: -2*LAMBDA, 0: -6})
certify("dyadic parameters", {25: 1, 22: -1, 1: -2*LAMBDA, 0: -1})
checked("coefficient margin and numerical acceptance",
        F(1, 2)-F(2, 32)-F(1, 64) > F(1, 4) and
        (1-F(1, 5))**2 > 2*F(2, 5)**2)

