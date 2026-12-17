#!/usr/bin/env python3
"""Small exact tests for blocked words, row recovery and the projection join."""
from collections import Counter, defaultdict
from itertools import combinations, product
from gram import faces, signs, span, config


def canonical_lists(n, d):
    def rec(v, rank):
        if len(v) == n:
            yield v, rank
            return
        for t in range(1 << rank):
            yield from rec(v+(t,), rank)
        if rank < d:
            yield from rec(v+(1 << rank,), rank+1)
    return rec((), 0)


def one_bit():
    for n, d in ((6, 2), (6, 3), (6, 4)):
        keys = faces(n, d)
        patterns = {}
        full = Counter()
        robust = Counter()
        for v, rank in canonical_lists(n, d):
            assert config(v) == v
            z = sum(1 << i for i, x in enumerate(signs(v, d)) if x)
            assert z not in patterns
            patterns[z] = (v, rank)
        ties = Counter()
        for z, (v, rank) in patterns.items():
            if rank < d:
                continue
            for j, I in enumerate(keys):
                robust_flag = len(span([x for i, x in enumerate(v) if not ((1 << i) & I)])) == 1 << d
                degree = bin(I).count("1")
                full[degree] += 1
                robust[degree] += robust_flag
                if (z ^ (1 << j)) in patterns:
                    ties[degree] += 1
                    assert not robust_flag
        assert sum(robust.values()) > 0 and ties
        print("M4 d=%d n=%d patterns %d full-tests %d robust-tests %d nonrobust-ties %s" %
              (d, n, len(patterns), sum(full.values()), sum(robust.values()),
               sorted(ties.items())))


def count_collisions():
    for n, d in ((5, 2), (6, 3), (6, 4)):
        k = (1 << n)-1
        subspaces = {}
        for v, rank in canonical_lists(n, d):
            if rank < d:
                continue
            basis = [sum((1 << i) for i, x in enumerate(v) if x & (1 << j)) for j in range(d)]
            U = frozenset(span(basis))
            q = sum(1 << i for i in range(k+1)
                    if any(bin(i & x).count("1") % 2 for x in U))
            assert q not in subspaces
            subspaces[q] = U
        collisions = {}
        multiplicities = Counter()
        for x, y in combinations(subspaces, 2):
            D = x ^ y
            assert D not in subspaces
            C = subspaces[x] & subspaces[y]
            s = d-(len(C).bit_length()-1)
            assert bin(D).count("1") == ((1 << (n-d)) - (1 << (n-d-s)))*2
            if D in collisions:
                assert s == 1 and collisions[D] == C
            else:
                collisions[D] = C
            multiplicities[D] += 1
            if s == 1:
                # q_U + q_{U'} is a nonzero linear form restricted to C-perp.
                Cperp = frozenset(i for i in range(k+1)
                                  if all(bin(i & x).count("1") % 2 == 0 for x in C))
                assert Cperp == span(i for i in range(k+1) if (1 << i) & D)
        assert max(multiplicities.values()) > 1
        print("M5 d=%d n=%d masks %d pair-outputs %d multiplicities %s" %
              (d, n, len(subspaces), len(collisions), sorted(Counter(multiplicities.values()).items())))


def reserve():
    d = 3
    active = set(range(5))
    reserve = set(range(5, 14))
    cells = [frozenset(S) for i in range(1, d+1) for S in combinations(active, i)]
    moved = 0
    for j, I in enumerate(cells):
        # A finite cylinder for every earlier conditional factor may use active sites outside I.
        earlier = [J | {5} for J in cells[:j] if len(J) < d]
        fresh = {u: x for u, x in zip(sorted(active-I), range(6, 14))}
        others = earlier+cells[j+1:]
        for J in others:
            K = frozenset(fresh.get(x, x) for x in J)
            assert (K & reserve) and (K & active) <= I
            moved += 1
    # Negative controls. A yet-unreplaced proper face cannot be moved.
    bad_order_I, bad_order_J = {0, 1}, {1}
    assert bad_order_J <= bad_order_I
    # Swapping onto an occupied reserve site moves a retained approximation.
    bad_target = {0, 5}
    after_swap = {0, 1}
    assert not (after_swap & reserve) and (bad_target & reserve)
    print("M6 reserve tests %d negative-order %s negative-occupied %s" %
          (moved, sorted(bad_order_J), sorted(after_swap)))


if __name__ == "__main__":
    one_bit()
    count_collisions()
    reserve()
