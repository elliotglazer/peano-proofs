"""Finite Euclidean Ramsey sets and lacunary distance graphs, Section 6.1.

Check all congruences, all constraints and the defect coefficient of the
Ducz--Varga G29 certificate. Only exact integer arithmetic is used.
"""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "research" / "hn-distance" / "g29.csv"
A, B = 4_000_716_307, 1_000_000_018
NROWS = 16_859
SITES = (
    (56, 0, 24, 4), (54, 0, 24, 6), (47, -1, 23, 1),
    (57, -1, 23, 3), (55, -1, 23, 5), (67, -1, 23, 5),
    (61, -1, 29, 5), (59, -1, 17, 7), (65, -1, 23, 7),
    (59, -1, 29, 7), (64, -2, 28, 2), (68, -2, 22, 4),
    (50, -2, 28, 4), (62, -2, 28, 4), (66, -2, 22, 6),
    (60, -2, 28, 6), (52, -2, 22, 8), (58, -2, 28, 8),
    (62, -2, 22, 10), (61, -3, 15, 5), (55, -3, 21, 5),
    (67, -3, 21, 5), (53, -3, 21, 7), (65, -3, 21, 7),
    (59, -3, 27, 7), (71, -3, 27, 7), (62, -4, 26, 4),
)


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def vertices():
    # Coordinates multiplied by 384. A mask selects a product of the
    # radicals in the order sqrt(3), sqrt(11), sqrt(5), tau.
    return [
        ({0: 1600, 4: -72, 3: -64, 7: -8}, {5: 64, 2: 8, 1: 728}),
        ({0: 1648, 3: -64, 9: 1, 10: -3}, {8: 9, 11: -1, 2: 56, 1: 632}),
    ] + [({0: 32*a, 3: 32*b}, {1: 32*c, 2: 32*d}) for a, b, c, d in SITES]


def add_product(out, i, j, value):
    # The tau^2 term produces a second monomial that may itself need
    # to be reduced in the first two radicals.
    if i & j & 8:
        add_product(out, i - 8, j - 8, 830*value)
        add_product(out, (i ^ j), 3, 158*value * square_factors(i & j & 7))
    else:
        out[i ^ j] += value * square_factors(i & j)


def square_factors(both):
    return ((3 if both & 1 else 1) * (11 if both & 2 else 1)
            * (5 if both & 4 else 1))


def distance2(p, q):
    out = [0]*16
    for a, b in zip(p, q):
        delta = Counter(a)
        delta.subtract(b)
        for i, x in delta.items():
            for j, y in delta.items():
                add_product(out, i, j, x*y)
    return tuple(out)


def geometry():
    v = vertices()
    require(len(v) == 29, "site count")
    dist = [[distance2(p, q) for q in v] for p in v]
    unit = (384**2,) + (0,)*15
    adj = [0]*29
    edges = 0
    for i, j in combinations(range(29), 2):
        if dist[i][j] == unit:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
            edges += 1
    require(edges == 51, "number of certified unit pairs")
    return adj, dist


def alignment(word, mask):
    require(len(word) == 12 and all(c in "0123456789ABCDEFGHIJKLMNOPQRS"
                                    for c in word), "bad alignment")
    values = [int(c, 32) for c in word]
    require(sum(1 << i for i in set(values)) == mask, "wrong support")
    return values


def congruence(row, dist):
    left, right, weight = map(int, row[:3])
    src, dst = alignment(row[3], left), alignment(row[4], right)
    for i, j in combinations(range(12), 2):
        require((src[i] == src[j]) == (dst[i] == dst[j]), "equality pattern")
        require(dist[src[i]][src[j]] == dist[dst[i]][dst[j]], "distance mismatch")
    return left, right, weight


def load_constraints(path, dist):
    w = Counter()
    norm = rows = 0
    with path.open("r", encoding="ascii", newline="") as data:
        lines = csv.reader(data, strict=True)
        require(next(lines) == ["left", "right", "weight", "source", "image"],
                "wrong G29 columns")
        for rows, row in enumerate(lines, 1):
            require(len(row) == 5, ("malformed row", rows))
            left, right, y = congruence(row, dist)
            w[left] += y
            w[right] -= y
            norm += abs(y)
    require(rows == NROWS and norm == 5_995_650_896_865, "dual size or norm")
    require(sum(v != 0 for v in w.values()) == 28_501, "support size")
    require(51*(A+norm) < 77_000*A, "defect bound")
    return w, norm


def independent(adj, vertices, mask=0):
    yield mask
    while vertices:
        b = vertices & -vertices
        vertices -= b
        yield from independent(adj, vertices & ~adj[b.bit_length()-1], mask | b)


def slack(adj, w):
    values = {s: w.get(s, 0) for s in independent(adj, (1 << len(adj))-1)}
    # Subset zeta transform. Each independent set contains only
    # independent submasks, so no dictionary key needs to be added.
    for j in range(len(adj)):
        b = 1 << j
        for s in values:
            if s & b:
                values[s] += values[s ^ b]
    for s in values:
        values[s] += B - A*(s & 1)
        require(values[s] >= 0, ("negative slack", s, values[s]))
    return len(values), min(values.values()), max(values.values()), sum(
        x == 0 for x in values.values())


def main():
    adj, dist = geometry()
    weights, norm = load_constraints(DATA, dist)
    stats = slack(adj, weights)
    require(stats == (498_168, 0, 6_697_216_541, 1), "slack summary")
    print("G29: 51 unit pairs,", NROWS, "congruences, sum |y| =", norm)
    print("independent sets, minimum, maximum, zeros:", stats)
    print("planar defect constant 77000 verified")


if __name__ == "__main__":
    main()
