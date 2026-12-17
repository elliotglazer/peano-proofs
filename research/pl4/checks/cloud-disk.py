#!/usr/bin/env python3
"""Exact small checks of the disk normalization and weighted crossing.

An exponent pair (a,b) represents sqrt(2)^a * i^b. For the bend the
base is 2^(1/4) and xi^4=-1. All powers of X use X^2=T.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product


def require(x, msg):
    if not x:
        raise ValueError(msg)


def sign(power):
    return 1-2*(power % 2)


def feet(word, orientation):
    out = []
    level = 0
    for step in word:
        if abs(step) == 1:
            out.append((orientation*step, min(level, level+step)))
        level += step
    return level, out


@lru_cache(maxsize=None)
def pairings(n):
    if n == 0:
        return ((),)
    return tuple(((0, j),) + tuple((a+1, b+1) for a, b in left)
                 + tuple((a+j+1, b+j+1) for a, b in right)
                 for j in range(1, n, 2)
                 for left in pairings(j-1) for right in pairings(n-j-1))


def signs_test():
    words = closures = oriented = dot_error = twist_error = 0
    for m in range(9):
        for steps in product((-2, -1, 1, 2), repeat=m):
            for split in range(m+1):
                p, a = feet(steps[:split], -1)
                q, b = feet(steps[split:], 1)
                if p != q:
                    continue
                words += 1
                cyclic = b + a[::-1]
                n = len(cyclic)
                require(n % 2 == 0, "foot parity")
                plain = all(abs(x) == 1 for x in steps)
                # v(Q)/v(P) has xi exponent sum(level P) - sum(level Q).
                d = (len(a)-len(b))//2
                for offset in range(-3, 4):
                    old = sum(j for _, j in a) - sum(j for _, j in b)
                    new = (sum(j+offset for _, j in a)
                           - sum(j+offset for _, j in b))
                    require((new-old-2*offset*d) % 8 == 0, "bend")
                    twist_error += int((new-old) % 8 != 0)
                for pairs in pairings(n):
                    closures += 1
                    actual = plain
                    for s, t in pairs:
                        x, u = cyclic[s]
                        y, v = cyclic[t]
                        require(x*sign(u)+y*sign(v) == 0, "signed dot")
                        dot_error += int(x+y != 0)
                        actual &= (x+y == 0)
                    if actual:
                        oriented += 1
                        for s, t in pairs:
                            require(cyclic[s][1] == cyclic[t][1], "integer level")
    require(dot_error > 0 and twist_error > 0, "missing negative controls")
    print(f"ends through 8 positions | {words} equal-flux word pairs | "
          f"{closures} matchings | {oriented} oriented all-blue")
    print(f"omitted dot sign fails on {dot_error} arcs | "
          f"omitted juxtaposition fails in {twist_error} bend tests")


def delta(a, T):
    """Terms of Delta(X^a), each (coefficient, two exponents)."""
    if a == 0:
        return ((1, (0, 1)), (1, (1, 0)))
    return ((1, (1, 1)), (T, (0, 0)))


def lee_factor(level, genus, dots, circles):
    # A connected component with at least one positive projection.
    s = sign(level)
    if circles == 0:
        # epsilon((2X)^g X^j (1+sX)/2)
        return Fraction(2**genus, 2)*(1 if (genus+dots) % 2 else s)
    entries = {((genus+dots) % 2,): 2**genus}
    for r in range(circles-1):
        split = defaultdict(int)
        for word, n in entries.items():
            for c, pair in delta(word[0], 1):
                split[pair + word[1:]] += c*n
        entries = split
    # Projection in each disk sends X to the sign of the level.
    return sum(n*sign(level*sum(word)) for word, n in entries.items())


def lee_test():
    total = 0
    for level, g, j, b in product(range(-6, 7), range(4), range(5), range(6)):
        f = lee_factor(level, g, j, b)
        k = g+b-1
        require(f == Fraction(2)**k * sign(level*(k+j)), "projected surgery")
        for m in range(4) if b else (0,):
            exponent = m + 2*g+b-2
            d = exponent + 2*j
            for offset in range(-4, 5):
                # Compare i exponents before/after translation plus i^(offset*d).
                lhs = -(level+offset)*exponent + 2*(level+offset)*j + offset*d
                rhs = -level*exponent + 2*level*j
                require((lhs-rhs) % 4 == 0, "flux correction")
                total += 1
    print(f"Lee measurement | {total} shifted components | projected closed cases included")


def apply(A, v):
    result = defaultdict(int)
    for x, a in v.items():
        for y, b in A(x).items():
            result[y] += a*b
    return {x: a for x, a in result.items() if a}


def saddle(x, test, T):
    # Test by Hom(W, -) for W=A or I. At W the module is D tensor D,
    # at the other smoothing D. Encode A by 0, I by 1.
    i, word = x
    if i == test:
        power = sum(word)
        return {(1-i, (power % 2,)): T**(power//2)}
    return {(1-i, ab): c for c, ab in delta(word[0], T) if c}


def two_dots(x, T):
    i, word = x
    if len(word) == 1:
        return {(i, (1-word[0],)): 2*T**word[0]} if T or not word[0] else {}
    return {(i, (1-a, b) if j == 0 else (a, 1-b)): T**word[j]
            for j in range(2) for a, b in (word,) if T or not word[j]}


def crossing_test():
    cases = bad = 0
    for W in (0, 1):
        for i in (0, 1):
            for word in product(range(2), repeat=(2 if W == i else 1)):
                x = (i, word)
                v = {x: 1}
                for T in (0, 1):
                    s = lambda y: saddle(y, W, T)
                    require(apply(s, apply(s, v)) == two_dots(x, T), "neck")
                # A crossed saddle has common flux factor i^offset. In
                # the squares it contributes (-1)^offset. The passage
                # commutation tests contain one common factor, canceled.
                for z, offset in product(range(-3, 4), range(-2, 3)):
                    def d(y, positive):
                        n = 1 if y[0] != positive else -z
                        return {w: n*a for w, a in saddle(y, W, 0).items() if n}

                    def passage(y, cleared=False, wrong=False):
                        if cleared:
                            n = (-1, z)[y[0]]
                        else:
                            n = ((z if wrong else -z), 1)[y[0]]
                        return {y: n} if n else {}

                    dp = lambda y: d(y, True)
                    dm = lambda y: d(y, False)
                    rev = lambda y: passage(y, True)
                    wrong = lambda y: passage(y, wrong=True)
                    expected = {w: -sign(offset)*z*a
                                for w, a in two_dots(x, 0).items() if z}
                    for op in (dp, dm):
                        both = apply(op, apply(op, v))
                        require({w: sign(offset)*a for w, a in both.items()}
                                == expected, "curvature")
                    require(apply(dp, passage(x)) == apply(passage, dm(x)), "increasing")
                    require(apply(dm, rev(x)) == apply(rev, dp(x)), "cleared reverse")
                    scalar = {x: z} if z else {}
                    require(apply(rev, passage(x)) == scalar ==
                            apply(passage, rev(x)), "clearing")
                    if z == 0:
                        require(passage(x) == ({x: 1} if i else {}), "earlier I")
                        require(rev(x) == ({} if i else {x: -1}), "earlier A")
                    bad += int(apply(dp, wrong(x)) != apply(wrong, dm(x)))
                    cases += 1
    require(bad > 0, "wrong passage normalization accepted")
    print(f"crossing | {cases} smoothing tests | {bad} failures from wrong passage sign")


if __name__ == "__main__":
    signs_test()
    lee_test()
    crossing_test()

