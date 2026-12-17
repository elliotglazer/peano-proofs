"""Diagnostics for the top length in cl:boundsplanar, not inputs to the proof.

Run python3 -B annular.py from the directory containing this script.
Enumeration uses consecutive integers beginning at 0 on the cut circle.
For the mod-two matrices the undotted structure constants and the two
coefficients of a dot sum are units set to 1. All faces including rotations
are kept. This is a test of the incidence pattern only.
"""
from functools import lru_cache
from itertools import combinations
from math import comb


@lru_cache(None)
def matchings(i, j):
    if i == j:
        return ((),)
    return tuple(((i, p),) + u + v
                 for p in range(i + 1, j, 2)
                 for u in matchings(i + 1, p)
                 for v in matchings(p + 1, j))


def area(a):
    return sum(j - i for i, j in a)


def circles(a, b):
    # Traverse the two-colored overlay by alternating the two involutions.
    mates = [{x: y for i, j in side for x, y in ((i, j), (j, i))}
             for side in (a, b)]
    remaining = set(mates[0])
    count = 0
    while remaining:
        x = start = min(remaining)
        side = 0
        while True:
            remaining.remove(x)
            x = mates[side][x]
            side = 1 - side
            if x == start:
                assert side == 0
                break
        count += 1
    return count


def graph(m):
    M = matchings(0, 2 * m)
    assert len(M) == comb(2 * m, m) // (m + 1)
    labels = {a: i for i, a in enumerate(M)}
    adjacent = [set() for _ in M]
    for h, a in enumerate(M):
        for x, y in combinations(a, 2):
            i, j, k, l = sorted(x + y)
            changes = [((i, j), (k, l)), ((i, l), (j, k))]
            changes.remove((x, y))
            flipped = tuple(sorted((set(a) - {x, y}) | set(changes[0])))
            if flipped in labels:
                adjacent[h].add(labels[flipped])
    for h, a in enumerate(M):
        for g in adjacent[h]:
            assert h in adjacent[g] and circles(a, M[g]) == m - 1
            assert area(a) != area(M[g])
    return M, adjacent


def forest(dotrows):
    """Return true iff support can be eliminated using a row with one entry."""
    edges = list(dotrows)
    while edges:
        degree = {}
        for pair in edges:
            assert len(pair) == 2
            for arc in pair:
                degree[arc] = degree.get(arc, 0) + 1
        leaf = next((x for x, n in degree.items() if n == 1), None)
        if leaf is None:
            return False
        edges = [p for p in edges if leaf not in p]
    return True


def rank_two(columns):
    """Sparse column elimination over F_2."""
    pivots = {}
    for column in columns:
        x = set()
        for i in column:
            x.symmetric_difference_update((i,))
        while x:
            p = min(x)
            if p not in pivots:
                pivots[p] = x
                break
            x.symmetric_difference_update(pivots[p])
    return len(pivots)


def test(m):
    M, adj = graph(m)
    areas = list(map(area, M))
    shared = disjoint = alternates = downhill = 0
    for b, a0 in enumerate(M):
        down = [a for a in adj[b] if areas[a] < areas[b]]
        uphill = [a for a in adj[b] if areas[a] > areas[b]]
        assert forest(set(a0).difference(M[a]) for a in down)
        downhill += len(down)
        for a, c in combinations(uphill, 2):
            assert circles(M[a], M[c]) == m - 2
            places = adj[a] & adj[c]
            assert b in places and all(areas[d] > areas[b] for d in places - {b})
            alternates += len(places) - 1
            k = len(set(M[a]) ^ set(M[c]))
            assert k in (6, 8)
            shared += k == 6
            disjoint += k == 8
    print(m, len(M), downhill, shared, disjoint, alternates)
    if m == 4:
        flat = tuple((i, i + 1) for i in range(0, 8, 2))
        cols = [set(flat).difference(M[a]) for a in adj[M.index(flat)]]
        assert len(cols) == 6 and not forest(cols) and rank_two(cols) == 3
        # Rational dependence as well. Use the signed four-cycle in K4.
        square = [set((flat[i], flat[(i + 1) % 4])) for i in range(4)]
        assert all(pair in cols for pair in square)
        assert all(sum((-1)**i for i, col in enumerate(square) if a in col) == 0
                   for a in flat)


def words(adj, r):
    def extend(w):
        if len(w) == r:
            if w[0] in adj[w[-1]]:
                yield w
        else:
            for nxt in sorted(adj[w[-1]]):
                yield from extend(w + (nxt,))
    for x in range(len(adj)):
        yield from extend((x,))


def faces(M, w, use_dots=True):
    # The two ends are indexed by the ordered coefficient then the tail.
    yield (0, w)
    yield (0, w[-1:] + w[:-1])
    for i in range(1, len(w)):
        v = w[:i] + w[i + 1:]
        a, b, c = w[i - 1], w[i], w[(i + 1) % len(w)]
        if a == c:
            if use_dots:
                for dot in set(M[a]).difference(M[b]):
                    yield (i, v, dot)
        else:
            assert circles(M[a], M[c]) == len(M[a]) - 2
            yield (i, v, ())


def cyclic(m, r):
    M, adj = graph(m)
    n = sum(1 for w in words(adj, r))
    rank = rank_two(faces(M, w) for w in words(adj, r))
    assert n > 0 and n == rank
    if r == 2:
        bad = rank_two(faces(M, w, False) for w in words(adj, r))
        assert bad == n // 2 < n
    print(m, r, n, rank, bad if r == 2 else '-')


def main():
    if not __debug__:
        raise SystemExit("assertions are required")
    print("arcs matchings flips valleys_shared valleys_disjoint other_middles")
    for m in range(1, 10):
        test(m)
    print("flat matching control: alternating four-cycle kills unfiltered dots")
    print("arcs length words rank_mod2 rank_mod2_no_dots_at_length_2")
    for m in range(2, 6):
        for r in range(2, (6 if m < 5 else 4) + 1, 2):
            cyclic(m, r)


if __name__ == '__main__':
    main()

