#!/usr/bin/env python3
"""PR-J11. Independent controls for the four rays and the two bank matchings.

Python 3.9+ standard library. These are exact finite tests of the arithmetic
in page.md. The group injections and isotopy arguments there are proofs.
"""
from itertools import permutations
from math import gcd


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


# A, B_0, H, I in that order. Displacement coordinates are doubled.
ARMS = ((0, 1), (0, -1), (2, -1), (2, 1))
MERIDIANS = ((1,), (2,), (3,), (-3, -2, -1))


def reduced(order):
    out = []
    for index in order:
        for letter in MERIDIANS[index]:
            if out and out[-1] == -letter:
                out.pop()
            else:
                out.append(letter)
    return tuple(out)


def check_order():
    cyclic = set()
    for a in range(4):
        cyclic.add(tuple((a + j) % 4 for j in range(4)))
    null, hidden, moving = set(), set(), set()
    for order in permutations(range(4)):
        delta = tuple(sum((-1)**j * ARMS[index][k]
                          for j, index in enumerate(order)) for k in range(2))
        require(all(x % 2 == 0 for x in delta), "nonintegral lift")
        if not reduced(order):
            require(delta == (0, 0), "null word has displacement")
            null.add(order)
        elif delta == (0, 0):
            hidden.add(order)
        else:
            moving.add(order)
    require(null == cyclic, "cyclic meridian relation")
    require(hidden == {tuple(reversed(t)) for t in cyclic},
            "reversal missed by deck test")
    require(len(moving) == 16, "unexpected number of moving orders")
    return len(null), len(hidden), len(moving)


# Four peripheral bits in rotating pair, stationary pair order.
# Adding all four represents the same class.
def cl(x):
    return min(x, x ^ 15)


def turn(x, c):
    return x if c % 2 == 0 else (x & 12) | ((x & 1) << 1) | ((x & 2) >> 1)


def expected(m, b):
    return (5 if m % 2 else 0) ^ (3 if b % 2 else 0)


def test_corrections(m, b, c):
    hits = 0
    p = expected(m, b)
    for original in (p, p ^ 15):
        k = expected(1, 0) ^ original
        for common in (k, k ^ 15):
            require(cl(expected(1, 0) ^ original ^ common) == 0, "first class")
            require(cl(expected(m-1, b) ^ common) == 0, "second class")
            require(cl(expected(1, c) ^ turn(original, c) ^ turn(common, c)) == 0,
                    "cycled first class")
            require(cl(expected(m, b+c) ^ turn(original, c) ^ turn(common, c) ^ common) == 0,
                    "cycled through class")
            if c % 2 and cl(expected(m, b+c) ^ original ^ common ^ common):
                hits += 1
    require(hits == (4 if c % 2 else 0), "omitting the half-turn exchange")
    return hits


def displaced(angles, i, b, period):
    turns, j = divmod(i+b, len(angles))
    return angles[j] + turns * period - angles[i]


def thin(m, scale):
    # All m-1 extra endpoints lie on one side. Two clusters near 0, 1/2.
    e = [0] + [2**j for j in range(m-1)]
    return e + [scale//2-i for i in reversed(e)]


def components(angles, m, b, period):
    """Connected components of two returning banks after through matching."""
    n = 2*m
    g = gcd(m, b)
    left = [n-1-j for j in range(n)]
    right = [(n-1-((j+b) % n)-b) % n for j in range(n)]
    seen, count, total = set(), 0, 0
    for j in range(n):
        if j in seen:
            continue
        orbit = []
        todo = [j]
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                orbit.append(i)
                todo.extend((left[i], right[i]))
        count += 1
        require(len(orbit) == 2*m//g, "component count of through strands")
        winding = sum(displaced(angles, i, b, period) for i in orbit)
        require(winding == (b//g)*period, "component angular sum")
        mask = 0
        for i in orbit:
            if i < left[i]:
                mask ^= 4
            z = (i+b) % n
            if z < left[z]:
                mask ^= 1
            if ((i+b)//n) % 2:
                mask ^= 3
        require(cl(mask) == cl(expected(m//g, b//g)), "component peripheral class")
        total ^= mask
    require(count == g and cl(total) == cl(expected(m, b)), "full matching")
    return count


def test_tubes():
    scale = 2**1024
    rows = components_checked = invalid_corrections = gaps = 0
    for m in (2, 3, 4, 5, 8, 9, 16, 17, 37, 64, 127):
        angles = thin(m, scale)
        tiny = angles[1:-1]
        require(all(u < v for u, v in zip(angles, angles[1:])), "colliding ends")
        for b in (0, 1, -1, m, -2*m, 3*m-1, 10**400+37, -(10**400+37)):
            for c in (0, -1, 1, -2, 2):
                components_checked += components(angles, m, b+c, scale)
                invalid_corrections += test_corrections(m, b, c)
                rows += 1
                for sign in (-1, 1):
                    first = sign*2*(abs(b)+10**301+8)
                    u = (first+c)*(scale//2)
                    adv = [displaced(tiny, i, b-first, scale) for i in range(len(tiny))]
                    require(all(sign*(u-x) > 0 for x in adv), "mixed crossing signs")
                    require(all(abs((2*m-2)*x-(b-first)*scale) < (2*m-2)*scale
                                for x in adv), "displacement error")
                    gaps += len(adv)
    return rows, components_checked, invalid_corrections, gaps


if __name__ == "__main__":
    print("cyclic, hidden reversal, nonzero deck displacement", *check_order())
    print("thin rows, components, wrong exchanges excluded, slope gaps", *test_tubes())
