"""Exhaustive alternating mask, anchor and edge sampling controls. Python 3.9+."""
from itertools import combinations
from math import comb


def require(test):
    if not test:
        raise ArithmeticError("failed finite comparison")


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            pos = row.bit_length()
            if pos not in pivots:
                pivots[pos] = row
                break
            row ^= pivots[pos]
    return len(pivots)


def minor(rows, ijkl):
    i, j, k, l = ijkl
    return (((rows[i] >> j) & (rows[k] >> l)) ^
            ((rows[i] >> k) & (rows[j] >> l)) ^
            ((rows[i] >> l) & (rows[j] >> k))) & 1


def test_ranks():
    n = 6
    sites = tuple(range(n))
    edges = tuple(combinations(sites, 2))
    four = tuple(combinations(sites, 4))
    quartets = tuple(sum(1 << r for r, (i, j) in enumerate(edges)
                         if i in subset and j in subset) for subset in four)
    halves = [(s, tuple(combinations(s, 2)),
               tuple(combinations((i for i in sites if i not in s), 2)))
              for s in combinations(sites, 3)]
    weight = [bin(i).count("1") for i in range(1 << len(edges))]
    hist = [0] * 4
    captures = tested = misses = wrong = 0
    for mask in range(1 << len(edges)):
        rows = [0] * n
        for r, (i, j) in enumerate(edges):
            if mask >> r & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        r = rank(rows)
        require(r % 2 == 0)
        hist[r // 2] += 1
        require((r <= 2) == (not any(minor(rows, s) for s in four)))
        # Hypergeometric variance and exact pair-sampling probability.
        sizes = [weight[mask & q] for q in quartets]
        samples, numerator = len(sizes), sum(sizes)
        require(numerator == comb(n - 2, 2) * weight[mask])
        require(samples * sum(z*z for z in sizes) - numerator*numerator <=
                (1 + 2 * (4 - 2)) * numerator * samples)
        if r <= 2:
            good = 0
            for _, first_edges, test_edges in halves:
                pivot = next(((x, y) for x, y in first_edges if rows[x] >> y & 1), None)
                if not pivot and r != 0:
                    misses += 1
                    continue
                good += 1
                for i, j in test_edges:
                    bit = (rows[i] >> j) & 1
                    predicted = 0
                    if pivot:
                        x, y = pivot
                        a, b = (rows[i] >> x) & 1, (rows[i] >> y) & 1
                        c, d = (rows[j] >> x) & 1, (rows[j] >> y) & 1
                        predicted = (a*d) ^ (b*c)
                        wrong += (bit != ((a*c) ^ (b*d)))
                    require(predicted == bit)
                    tested += 1
            require(16 * good >= len(halves))
            captures += good
    require(hist[1] == (2**n - 1)*(2**n - 2)//6)
    require(misses > 0 and wrong > 0)
    print("n=6 masks", sum(hist), "rank 0,2,4,6", *hist)
    print("uniform four-site counts/variances", sum(hist) * len(four))
    print("captured splits", captures, "predicted pairs", tested)
    print("controls uncaptured rank-two splits", misses, "wrong inverse", wrong)


def test_stars():
    # A set of ceil(n/(4v)) hubs costs order n^2/v edges to store.
    # Yet most v-subsets completely miss the hubs.
    count = 0
    for v in (8, 16, 32, 64, 128, 256):
        n = v*v
        hubs = n // (4*v)
        require(4 * comb(n-hubs, v) >= 3 * comb(n, v))
        edge_count = hubs * (n-hubs)
        require(edge_count * v >= n*n//5)
        count += 1
    print("dense error stars with miss probability at least 3/4", count)


test_ranks()
test_stars()
