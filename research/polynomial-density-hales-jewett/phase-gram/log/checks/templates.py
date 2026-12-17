"""Head row, ordering and suffix controls using integer tables."""
from fractions import Fraction as Fr
from itertools import product
from collections import defaultdict


def head_rows():
    # Polar tables on direct products of cyclic groups. The two binary
    # coordinates of the first factor are cross-paired when alternating.
    cases = [
        ("trivial", (), (), False),
        ("C2", (2,), (1,), False),
        ("F2^2", (2, 2), (1, 1), True),
        ("C3", (3,), (2,), False),
        ("C4", (4,), (3,), False),
        ("F5", (5,), (4,), False),
        ("mixed20", (2, 2, 5), (1, 1, 4), True),
    ]
    for name, mods, coeff, cross in cases:
        group = list(product(*(range(q) for q in mods)))
        zero = group[0]

        def b(u, v):
            if cross:
                v = (v[1], v[0]) + v[2:]
            return sum(Fr(a*x*y, q) for a, x, y, q in zip(coeff,u,v,mods)) % 1

        assert all(any(b(a, x) for x in group) for a in group if a != zero)
        # For the nontrivial cases every subgroup is missed at least twice by y
        # unless it contains all the coordinate generators.
        y = [u for u in group if sum(u) == 1] * 2
        if not y:
            y = [zero, zero]
        rows = {a: tuple(b(a, x) for x in y) for a in group}
        minimum = len(y)
        for i, a in enumerate(group):
            for b1 in group[:i]:
                nonzero = [((s-t) % 1) for s, t in zip(rows[a], rows[b1]) if s != t]
                assert all(x.denominator <= 10 for x in nonzero)
                minimum = min(minimum, len(nonzero))
        assert minimum >= 2
        print(name, "group order", len(group), "minimum discrepancies",
              minimum if len(group) > 1 else "vacuous")
    # |cos(pi/10)|^2 = (5+sqrt(5))/8 < 29/32 < (31/32)^2.
    assert Fr(9,4)**2 > 5 and Fr(29,32) < Fr(31,32)**2


def binary_pair(u, v):
    return int(u != 0 and v != 0 and u != v)


def walsh_mask(z):
    # Rows have their loop first, followed by all pairs to later sites.
    return tuple((int(a != 0),) + tuple(binary_pair(a, b) for b in z[i+1:])
                 for i, a in enumerate(z))


def good(z, b):
    return min(sum(a != 0 and a != j for a in z) for j in (1,2,3)) >= b


def eliminate(rewards):
    # In the Walsh basis first-loop dephasing is a fair loop independent
    # of row pairs and suffix. Incident pairs may depend on the full suffix.
    branches = defaultdict(int)
    for mask, reward in rewards.items():
        branches[mask[1:], mask[0][1:]] += reward
    result = defaultdict(int)
    for (y, row), r in branches.items():
        result[y] = max(result[y], Fr(r, 2))
    return dict(result)


def policy_tests():
    for n, threshold in [(4, 2), (6, 3), (7, 4), (8, 5)]:
        masks = {}
        for z in product(range(4), repeat=n):
            if good(z, threshold):
                masks[walsh_mask(z)] = 1
        assert masks
        recursion = eliminate(masks)
        one_loop = max(recursion.values())
        assert one_loop == Fr(1,2)
        for _ in range(1, n):
            recursion = eliminate(recursion)
        best = recursion[()]
        assert best <= Fr(1, 2**(threshold-1))
        print("ordered suffixes", n, "threshold", threshold, "waves",
              len(masks), "best full", best, "first-loop-only", one_loop)

    # Two different heads give identical incident bits and opposite loops
    # for a nongenerating suffix. Dephasing preserves the whole two-point span.
    y = (1,) * 4
    z, w = walsh_mask((0,) + y), walsh_mask((1,) + y)
    assert z != w and z[0][1:] == w[0][1:] and z[1:] == w[1:]
    assert max(eliminate({z: 1, w: 1}).values()) == 1
    # The rank predictor in the coherent-chart argument must use sums.
    z = (3,1,2)
    actual = walsh_mask(z)[0][1:]
    rows = [tuple(binary_pair(u,v) for v in z[1:]) for u in z[1:]]
    assert actual not in rows and tuple(a ^ b for a,b in zip(*rows)) == actual
    print("deficient suffix score 1, linear-combination predictor required")


if __name__ == "__main__":
    head_rows()
    policy_tests()

