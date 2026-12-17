#!/usr/bin/env python3
"""Finite arithmetic diagnostics for the four-holed page.

Python 3.9+, standard library. The argument for arbitrary input sizes and
the PL framing and category comparisons are mathematical, not software tests.
"""

from fractions import Fraction
from itertools import combinations, product
from math import ceil


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(reason, test):
    try:
        test()
    except ValueError as err:
        require(str(err) == reason, ("unexpected rejection", str(err)))
    else:
        raise ValueError("incorrect data accepted")


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


# Twice the displacement of each path, in cited cyclic order.
paths = [(0, 1), (0, -1), (2, -1), (2, 1)]


def test_paths(arms):
    require(len(arms) == 4 and len(set(arms)) == 4, "arm count")
    for x, y in arms:
        require(x % 2 == 0 and y % 2 == 1, "marked ends")
        require(abs(x) <= 2 and abs(y) <= 1, "range")
    midpoints = {(x % 4, y % 4) for x, y in arms}  # units of 1/4
    require(midpoints == set(product([0, 2], [1, 3])), "branch values")
    # Angular order with a cut at the upward vertical. The downward
    # arm follows, then the strictly positive first coordinates.
    require(arms[:2] == [(0, 1), (0, -1)] and
            all(x > 0 for x, y in arms[2:]) and det(*arms[2:]) > 0,
            "cyclic order")
    for a, b in combinations(arms, 2):
        # t*a-u*b = z, where z is an even period vector in these units.
        d = det(a, b)
        if d == 0:
            require(a == (0, 1) and b == (0, -1), "parallel")
            # 0 < t+u < 2 means the displacement is not a period.
            continue
        for z in product(range(-4, 5, 2), repeat=2):
            t = Fraction(det(z, b), d)
            u = Fraction(det(z, a), d)
            require(not (0 < t < 1 and 0 < u < 1), "intersection")

    def comparison(j):
        a, b = j
        # N_J dotted with X_f and both regular directions.
        return -b, a-b, a-2*b
    require(comparison(arms[2]) == (1, 3, 4), "H normals")
    require(comparison(arms[3]) == (-1, 1, 0), "I normals")


def test_winding(reconnect):
    a, b = (Fraction(x, 2) for x in paths[2])
    turn = a / (a-b)
    extra = turn + reconnect
    rest = a - turn - reconnect
    n = extra - rest
    # Single component, first part minus second part and n+d = -q = u.
    require(extra.denominator == rest.denominator == 1, "closure")
    require((2*n+1, n) == (3, 1), "slope")
    return int(extra), int(rest)


def translate(starts, k, scale):
    targets = []
    for j in range(len(starts)):
        n, i = divmod(j+k, len(starts))
        targets.append(starts[i] + n*scale)
    return targets


def test_row(m, b, first, change, follow=False):
    """After cycling, first shift is first+change. Second is b-first."""
    scale = 8*m + 4
    a = [0, scale//2]
    z = list(range(1, m)) + list(range(scale//2-m+1, scale//2))
    begin = a+z
    end = translate(a, first+change, scale) + translate(z, b-first, scale)
    slope = [v-u for u, v in zip(begin, end)]
    require(all(2*x == (first+change)*scale for x in slope[:2]),
            "first displacement")
    require(all(abs((2*m-2)*x - (b-first)*scale) < (2*m-2)*scale
                for x in slope[2:]), "second displacement")
    require(all((slope[0]-x)*first > 0 for x in slope[2:]), "sorting")

    signed_count = 0
    events = []
    for i, j in product(range(2), range(2, 2*m)):
        start, finish = begin[i]-begin[j], end[i]-end[j]
        require(start % scale and finish % scale, "boundary collision")
        lo, hi = sorted([start // scale, finish // scale])
        signed_count += (hi-lo) if start < finish else -(hi-lo)
        if follow:
            for k in range(lo+1, hi+1):
                t = Fraction(k*scale-start, finish-start)
                require(0 < t < 1, "wrong event")
                events.append((t, i, j, k))
    require(signed_count == 2*(m*first-b+(m-1)*change), "count")
    if follow:
        # Follow the ordered through smoothing at every crossing,
        # keeping a lifted incoming endpoint number and period correction.
        labels = [(i, 0) for i in range(2*m)]
        last = [None]*(2*m)
        for t, i, j, k in sorted(events):
            require(last[i] != t and last[j] != t, "triple")
            last[i] = last[j] = t
            (u, s), (v, r) = labels[i], labels[j]
            labels[i] = (v, r-k)
            labels[j] = (u, s+k)
        actual = sorted((begin[u], end[i]+s*scale)
                        for i, (u, s) in enumerate(labels))
        require([y for x, y in actual] ==
                translate(sorted(begin), b+change, scale), "through shift")
        require(len(events) == abs(signed_count), "signed crossing")
    return abs(signed_count)//2


def test_induction():
    rows, followed, events = 0, 0, 0
    for m, b, h, top, sign in product(range(2, 11), range(-7, 8),
                                      [-22, Fraction(-9, 2), 0, 7],
                                      [0, 6], [-1, 1]):
        b1 = sign * 2 * (abs(b)+ceil(abs(h))+top+8)
        follow = m <= 4 and abs(b) <= 3 and h == top == 0
        d = test_row(m, b, b1, 0, follow)
        rows += 1
        if follow:
            followed += 1
            events += 2*d
        for c in (-2, -1, 1, 2):
            post = test_row(m, b, b1, c, follow)
            require(post >= d-2*(m-1), "post lower bound")
            require(h+d+post > top, "terminal degree")
            rows += 1
            if follow:
                followed += 1
                events += 2*post
    return rows, followed, events


def main():
    test_paths(paths)
    print("four rays and dot signs OK")
    print("long chord split windings", test_winding(Fraction(1, 3)),
          "single slope (3, 1)")
    rows, followed, events = test_induction()
    print("signed counts and terminal bounds OK,", rows, "rows")
    print("lifted through permutations OK,", followed, "rows,", events, "events")
    reject("cyclic order", lambda: test_paths(paths[:2] + paths[2:][::-1]))
    reject("branch values", lambda: test_paths(paths[:3] + [(-2, -1)]))
    reject("slope", lambda: test_winding(Fraction(-2, 3)))
    reject("closure", lambda: test_winding(Fraction(1, 2)))
    reject("sorting", lambda: test_row(2, 0, 0, 0))
    print("malformed data rejected")


if __name__ == "__main__":
    main()

