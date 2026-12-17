"""Exact finite diagnostics for the activation argument. Python 3.9+."""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def check(actual, expected, context):
    if actual != expected:
        raise AssertionError((context, actual, expected))


def vp(value, prime):
    """Valuation of a nonzero rational at a rational prime."""
    if not value:
        raise ValueError("valuation at zero")
    n, d, out = value.numerator, value.denominator, 0
    while n % prime == 0:
        n //= prime
        out += 1
    while d % prime == 0:
        d //= prime
        out -= 1
    return out


def splitting():
    # Factor pi^n from the coefficient of Z^n in exp(pi*(Z-Z^p)).
    # Each use of the second term then contributes -pi^(1-p) = 1/p.
    counts = []
    for p in (2, 3, 5, 7):
        slope = Fraction(p - 1, p*p)
        violations = 0
        for n in range(201):
            terms = [Fraction(1, p**r * factorial(r) * factorial(n-p*r))
                     for r in range(n//p + 1)]
            factor = Fraction(n, p - 1)
            raw = factor + min(vp(t, p) for t in terms)
            combined = factor + vp(sum(terms), p)
            check(combined >= n*slope, True, ("split", p, n, combined))
            violations += int(raw < n*slope)
            if (p, n) == (3, 3):
                check((raw, combined), (Fraction(1, 2), Fraction(3, 2)),
                      "cancellation at degree 3")
        counts.append(violations)
    check(counts, [191, 195, 196, 194], "unsummed violations")
    print("Splitting series passed 804 coefficients. Unsummed failures", *counts)
    # Deliberately weaken "mod p" to "mod pi" at p=3, pi^2=-3.
    # The ninth term of exp(-pi^2 S^3) then fails the marker charge.
    weak = 9 - vp(factorial(9), 3)
    strong = Fraction(9, 2) + 9 - vp(factorial(9), 3)
    target = 27 * Fraction(2, 9)
    check((weak, target, strong), (5, 6, Fraction(19, 2)), "ramification")


@lru_cache(None)
def polynomial_coeff(d, powers, sign):
    """Coefficient of Y^powers in (sign*(1-sum_i Y_i))^d."""
    if d == 0:
        return int(not any(powers))
    value = polynomial_coeff(d-1, powers, sign)
    for i, power in enumerate(powers):
        if power:
            prev = powers[:i] + (power-1,) + powers[i+1:]
            value -= polynomial_coeff(d-1, prev, sign)
    return sign * value


def exchanges():
    # The first identity compares coefficients of pi^(d-r) x^(d-r)
    # and the second compares coefficients of u^(d-r) with pi canceled.
    tests = 0
    for length in range(4):
        for powers in product(range(5), repeat=length):
            r = sum(powers)
            for d in range(10):
                key = (d, powers)
                exp_coeff = Fraction(1, factorial(d-r)) if r <= d else 0
                diag = Fraction(prod(factorial(ri) for ri in powers), factorial(d))
                check((-1)**r * exp_coeff, diag * polynomial_coeff(d, powers, 1),
                      ("first exchange", key))
                check(polynomial_coeff(d, powers, -1),
                      (-1)**(d+r) * exp_coeff / diag, ("pair exchange", key))
                tests += 2
    check(tests, 3120, "exchange count")
    print(f"Diagonal exchanges passed {tests} coefficients.")


# Marker S and a formal parameter pi have exponents k,h in these sparse
# series. No relation between them is used in the translation test.
CAP = 9


def add_shift(out, series, shift, scalar):
    for (k, h), value in series.items():
        if k + shift <= CAP:
            out[k+shift, h] += scalar * value


def nonzero(series):
    return {key: value for key, value in series.items() if value}


def multiply(left, right):
    out = defaultdict(Fraction)
    for (k, h), a in left.items():
        for (l, j), b in right.items():
            if k + l <= CAP:
                out[k+l, h+j] += a * b
    return nonzero(out)


def translations_for(x, z):
    """Extract u^d v^e with taps u^r v^s, x and z=y*eta fixed."""
    @lru_cache(None)
    def initial(d, e, r, s):
        # exp(pi*(-uv+S^3*x*z))
        i = d-r
        if i < 0 or i != e-s:
            return {}
        return {(3*j, i+j): Fraction((-1)**i * (x*z)**j, factorial(i)*factorial(j))
                for j in range(CAP//3 + 1)}

    @lru_cache(None)
    def final(d, e, r, s):
        # exp(pi*(-uv+S*x*v+S^2*z*u))
        out = {}
        for i in range(min(d-r, e-s)+1):
            j, l = e-s-i, d-r-i
            if j + 2*l <= CAP:
                out[j+2*l, i+j+l] = Fraction((-1)**i * x**j * z**l,
                                            factorial(i)*factorial(j)*factorial(l))
        return out

    tests = 0
    for source, target, sign in ((initial, final, 1), (final, initial, -1)):
        @lru_cache(None)
        def whole(d, e, r, s):
            # Translate the entire expression, including its taps.
            out = defaultdict(Fraction)
            for j in range(CAP + 1):
                for l in range((CAP-j)//2 + 1):
                    scalar = (comb(d+j, j) * comb(e+l, l)
                              * (-sign*x)**j * (-sign*z)**l)
                    add_shift(out, source(d+j, e+l, r, s), j+2*l, scalar)
            return nonzero(out)

        for d, e, r, s in product(range(4), repeat=4):
            # Restore each translated tap at its original site.
            out = defaultdict(Fraction)
            for j in range(r+1):
                for l in range(s+1):
                    scalar = comb(r, j) * comb(s, l) * (sign*x)**j * (sign*z)**l
                    add_shift(out, whole(d, e, r-j, s-l), j+2*l, scalar)
            check(nonzero(out), nonzero(target(d, e, r, s)),
                  ("translation", x, z, sign, d, e, r, s))
            tests += 1
    return tests, initial(2, 2, 1, 1), final(2, 2, 1, 1)


def translations():
    results = [translations_for(x, z) for x, z in ((1, 1), (1, -1), (-2, 3), (0, 2))]
    count = sum(result[0] for result in results)
    check(count, 2048, "translation count")
    # These copies use the SAME marker. Their S^6 coefficients differ.
    check(multiply(results[0][1], results[1][1]), {(0, 2): 1}, "initial product")
    check(multiply(results[0][2], results[1][2]), {(0, 2): 1, (6, 4): -1},
          "translated product")
    print(f"Pair translations passed {count} cases. Shared S^6 changed from 0 to -pi^4.")


def sensors():
    # The inactive facet can change the entire unnormalized tail.
    step = Fraction(1, 4)
    for n in range(-8, 33):
        s = Fraction(n, 8)
        old = max(2*s-1, 4*s-5)
        new = max(2*s-1, 4*s-5+step)
        g = 2-s
        check(min(old, g), min(new, g), ("inactive", s))
        if s >= 2:
            check(max(new, g)-max(old, g), step, ("dummy", s))
    # At s=1 the f clause is minimal before lowering. The g clause
    # is minimal afterwards, with different maximizing facets.
    for denom in (8, 100, 10000):
        eps = Fraction(1, denom)
        f = 1
        before, after = (1+eps, 1-eps), (1-2*eps, 1-eps)
        plus, minus = min(f, max(before)), min(f, max(after))
        check((plus, minus), (1, 1-eps), "facet switch")
        check(plus <= before[0] <= minus + 3*eps, True, "correct facet")
        check(plus <= minus + before[1] - after[1], False, "wrong facet")
    print("Inactive dummy and switching-clause controls passed.")


def grid(side, scale):
    """Test correlated displacements for B(u)=1+max_i u_i."""
    # Work in units of h and, for the unrounded shifts, h/8.
    # The three vectors (5,3,3)/8 and its permutations have common entries.
    weights = (Fraction(1), Fraction(1, 2), Fraction(1, 2))
    numerators = ((5, 3, 3), (3, 5, 3), (3, 3, 5))
    n = side**3
    sites = list(product(range(side), repeat=3))

    def difference(x, vector):
        return max(x) - max(x[0]-vector[0], x[1]-vector[1], x[2]-vector[2])

    def mean(vector):
        return Fraction(sum(difference(x, vector) for x in sites), n)

    b = [mean(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    check(b, [Fraction((side-1)*(2*side-1), 6*side*side)]*3, "strict maxima")
    check(-mean((-1, -1, -1)), 1, "common direction")
    check(0 < 1-sum(b) <= Fraction(18, side), True, ("common discrepancy", side))
    if side == 17:
        check(1-sum(b), Fraction(25, 289), "first-difference deficit")

    lhs = mean_round = mean_exact = boundary = 0
    for w, vector in zip(weights, numerators):
        key = (side, scale, vector)
        raw = tuple(scale*a for a in vector)
        rounded = tuple(a//8 for a in raw)
        d = sum(rounded)
        approx = sum(c*a for c, a in zip(b, rounded))
        backward = mean(rounded)
        forward = -mean(tuple(-a for a in rounded))
        exact = Fraction(sum(difference((8*i, 8*j, 8*k), raw)
                             for i, j, k in sites), 8*n)
        check(backward <= exact, True, ("rounding", key))
        bound = Fraction(2*d*d, side)
        check(max(abs(backward-approx), abs(forward-approx)) <= bound,
              True, ("path", key))
        if side == 17 and scale == 4:
            check(backward-approx, Fraction(25, 289), "correlation discrepancy")
        lhs += w * sum(c*a for c, a in zip(b, vector)) / 8
        mean_exact += w * exact / scale
        mean_round += w * backward / scale
        boundary += w * bound / scale
    check(mean_round <= mean_exact, True, "weighted rounding")
    check(lhs <= mean_round + boundary + 3*sum(weights)/scale, True, "gain")


def main():
    splitting()
    exchanges()
    translations()
    sensors()
    tests = 0
    for side in (1, 2, 5, 11, 17, 33):
        for scale in (1, 4, 8, 11, 16):
            grid(side, scale)
            tests += 1
    print(f"Correlated displacements passed {tests} grids. Deficit at L=17 is 25/289.")


if __name__ == "__main__":
    main()
