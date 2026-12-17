"""Rational and finite checks for the planar filling lemma (I1)--(I17).

Run with Python 3.9+ and the standard library. No input files.
The angular geometry, area estimates and topology are paper arguments.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def p(n):
    return F(2) ** n


def radical(n):
    # Directed enclosure by consecutive multiples of 10^-12.
    scale = 10**12
    a = isqrt(n * scale**2)
    return F(a, scale), F(a+1, scale)


def value(x):
    return x if isinstance(x, tuple) else (F(x), F(x))


def add(*args):
    return tuple(map(sum, zip(*map(value, args))))


def mul(*args):
    lo = hi = F(1)
    for arg in args:
        terms = [t*u for t in (lo, hi) for u in value(arg)]
        lo, hi = min(terms), max(terms)
    return lo, hi


def inv(x):
    lo, hi = x
    check(lo > 0, "positive denominator")
    return 1/hi, 1/lo


def spindle():
    points = [(0, 0)]
    for sign in (-1, 1):
        u, v = mul(radical(11), F(1, 2)), F(sign, 2)
        points.append((u, v))
        for side in (-1, 1):
            h = mul(F(side, 2), inv(radical(3)))
            points.append((add(mul(u, F(1, 2)), mul(-1, v, h)),
                           add(v/2, mul(u, h))))
    for u, v in points:
        # z = (-5/4 + i/6) + (4+3i)(u+iv)/5.
        x = add(F(-5, 4), mul(F(4, 5), u), mul(F(-3, 5), v))
        y = add(F(1, 6), mul(F(3, 5), u), mul(F(4, 5), v))
        d = add(mul(x, x), mul(y, y))
        check(F(1, 16) < d[0] <= d[1] < 3, "spindle radius")
        im = mul(y, add(mul(3, x, x), mul(-1, y, y)))
        gap = add(mul(add(1, mul(F(-1, 4), d)), add(d, -1), add(d, -1)),
                  mul(-1, im, im, inv(mul(d, d, d))))
        check(gap[0] > F(8, 1000) > F(1, 256), "sector product")
    check(len(points) == 7, "spindle order")
    print("I11: all seven rational intervals give sector slack > 8/1000")


def rotation():
    a, b = 1, 0
    for _ in range(1459):
        a, b = 5*a-11*b, a+5*b
    check(a*a+11*b*b == 6**2918, "unit modulus")
    check(2**18*a > (2**18-1)*6**1459, "odd index")
    check(1-p(-16)/2+p(-32)/24 < 1-p(-18), "cosine endpoint")
    print("I12: integer recurrence certifies odd return within 1/256")


def lists(signs):
    n = len(signs)
    return [set(range(n, 5)) | {i for i in range(n)
                                if signs[i-1] != side and signs[i] != side}
            for side in (0, 1)]


def strips():
    for s in product((0, 1), repeat=3):
        check({3, 4} in lists(s), "triangle majority")
    types = {"U": [], "V": []}
    for s in product((0, 1), repeat=4):
        a, b = lists(s)
        if {4} in (a, b):
            continue
        check(len(a) == len(b) == 2, "split lists")
        diagonal = (a | b) - {4}
        check(diagonal in ({0, 2}, {1, 3}), "split diagonal")
        types["U" if 0 in diagonal else "V"].append(s)
    check(len(types["U"]) == len(types["V"]) == 2, "split count")
    for u, v in product(types["U"], types["V"]):
        check(sum(x != y for x, y in zip(u, v)) == 2, "two sign changes")
    for s in product((0, 1), repeat=5):
        a, b = sorted(lists(s), key=len)
        if not a:
            continue
        check([len(a), len(b)] == [1, 2], "pentagon list sizes")
        i, = a
        check(b == {(i-2) % 5, (i+2) % 5}, "pentagon locations")
    for s in product(range(5), repeat=3):
        bands = [[{i}, {(i-2) % 5, (i+2) % 5}] for i in s+s]
        for _ in range(2):
            forced = [set().union(*(a for a in row if len(a) == 1))
                      for row in bands]
            bands = [[a - forced[i-1] - forced[(i+1) % 6] for a in row]
                     for i, row in enumerate(bands)]
        check(any(not a for row in bands for a in row), "two propagations")
    print("strips: all sign lists and all 125 pentagon triples pass")


def words():
    out = set()
    for base in product("XUV", repeat=3):
        t = base+base
        matches = [i for i in range(6) if t[i] != "X" and t[i] == t[i-1]]
        for choices in product((0, 1), repeat=len(matches)):
            # Each equal adjacent pair chooses X at exactly one end.
            x = {i for i in range(6) if t[i] == "X"}
            x.update((i-v) % 6 for i, v in zip(matches, choices))
            if any((i-1) % 6 in x for i in x):
                continue
            diag = {(i+h) % 6 for i in x for h in (-1, 1)}
            if any((i-1) % 6 in diag and t[i-1] == t[i] for i in diag):
                continue
            word = "".join("X" if i in x else t[i] if i in diag else "."
                           for i in range(6))
            if len(x) == 2 and all((i+3) % 6 in x for i in x):
                check(word[:3] == word[3:] and set(word) == set("XUV"),
                      "permutation")
                out.add(("P", word))
            else:
                check("X" not in t, "all split")
                parity = {i % 2 for i in diag}
                check(len(parity) == 1 and len(diag) == 3, "parity")
                if len(set(t)) == 1:
                    check(len(x) == 3, "alternation")
                out.add((str(next(iter(parity))), word))
    check(len(out) == 22, "six permutations and sixteen parity selections")
    for (k, a), (l, b) in product(out, repeat=2):
        if any(a[i] in "UV" and a[i] == b[(i+h) % 6]
               for i in range(6) for h in (-1, 1)):
            continue
        if "P" in (k, l):
            check((k, a) == (l, b), "permutation fixed")
        elif k != l:
            first, second = set(a) & set("UV"), set(b) & set("UV")
            check(len(first) == len(second) == 1 and not first & second,
                  "six flips")
    print("four-cycle: all 22 descriptions and 484 comparisons pass")


def constants():
    gamma, eta = p(-160), p(-161)
    lo, hi = 2*eta**2/16, eta**2/128  # delta/rho lower, delta upper
    check(lo == p(-325) and hi == p(-329), "band sizes")
    check(p(-336) < lo/2, "inner contact")
    check(1000*p(-1400) < 3*(p(-18)*lo**2)**2, "translation budget")
    check(4+12*hi < 6*(1-2*hi)**2, "cosine margin")
    check(3*hi < F(1, 4) and 100*hi < gamma/4, "trim")
    check(32*p(-18) == p(-13) and 8*p(-13) < F(1, 100), "walk")
    check(2*25*4 < 1000, "choice on overlaps")
    w, h, zeta, q, c = p(-18), p(-25), p(-64), p(-60), p(127)
    check(10*hi/q < q/4 and 10/q**2 < c and 2*c*hi < gamma/4,
          "radius change")
    check(14*26*gamma < p(-11) and p(-12) < F(1, 768), "spindle shift")
    check((1-F(60, 256*6))/1459 > p(-11) > 2*(4*w+36*gamma),
          "binary agreement")
    check(12*h < w/2 and h/128+gamma < w/4, "reference interval")
    check(3*zeta < h*h/256 and h*h/32 > q and 36*gamma < zeta/8,
          "neighbour correction")
    check(21*p(-1410) < p(-1400) and 4*F(22, 7)*F(3, 2) < 20,
          "shadow budget")
    print("annulus: disc, displacement, angle, sign and area budgets pass")


if __name__ == "__main__":
    spindle()
    rotation()
    strips()
    words()
    constants()
