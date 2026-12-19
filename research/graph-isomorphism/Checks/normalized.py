"""Exhaustive small checks of the orientation of the normalized primitives in G5."""
from itertools import permutations, product
from recognize import close, inv, mul


def subgroups(n, group):
    identity = tuple(range(n))
    todo = [frozenset((identity,))]
    seen = set(todo)
    for current in todo:
        for x in group - current:
            enlarged = frozenset(close(n, tuple(current) + (x,)))
            if enlarged not in seen:
                todo.append(enlarged)
                seen.add(enlarged)
    return todo


def verify(n):
    sym = set(permutations(range(n)))
    e = tuple(range(n))
    subs = subgroups(n, sym)
    count = positive = 0
    for G, H in product(subs, repeat=2):
        if any(mul(mul(h, g), inv(h)) not in G for g in G for h in H):
            continue
        pairgens = [h + tuple(n + p for p in h) for h in H]
        pairgens += [e + tuple(n + p for p in g) for g in G]
        pairs = {(p[:n], tuple(x - n for x in p[n:])) for p in close(2 * n, pairgens)}
        assert pairs == {(h, mul(h, g)) for h in H for g in G}
        K = {h for h, x in pairs if x == e}
        assert K == H & G
        for x in sym:
            count += 1
            answer = {mul(g, x) for g in G} & H
            positive += bool(answer)
            representatives = [h for h, z in pairs if z == inv(x)]
            assert bool(answer) == bool(representatives)
            for u in representatives:
                assert {mul(y, inv(u)) for y in K} == answer
    print(n, "points", len(subs), "subgroups", count, "normalized cases", positive, "nonempty")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    for degree in range(5):
        verify(degree)
