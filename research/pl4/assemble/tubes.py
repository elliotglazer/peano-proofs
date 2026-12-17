"""Finite tests for the signed comparison cells of P4-GR02.

Each bit stands for one internal edge, adjacent when edges share a vertex.
The top generator for a connected set has degree 1 minus its size. In a
product we use the order of containing tubes first, then disjoint tubes
by increasing bit mask at each node. We compute the boundary signs from
this order, rather than orienting by simplicial incidence.
"""
from itertools import combinations, permutations, product
from functools import lru_cache


def size(bits):
    return bin(bits).count("1")


def pieces(bits):
    while bits:
        yield bits & -bits
        bits &= bits - 1


def parts(bits):
    a = (bits - 1) & bits
    while a:
        yield a
        a = (a - 1) & bits


def subset(a, b):
    return (a & b) == a


def edges(parents):
    return tuple(frozenset((p, i)) for i, p in enumerate(parents, start=1))


def shapes(n):
    # Every finite tree has a parent-before-child numbering. The carrier
    # only uses adjacency of its edges. Retain one ordering per shape.
    seen = set()
    for parents in product(*(range(i) for i in range(1, n + 1))):
        ee = edges(parents)
        sig = min(tuple(int(bool(u & v)) for u, v in combinations(pp, 2))
                  for pp in permutations(ee))
        if sig not in seen:
            seen.add(sig)
            yield ee


def rank2(vectors):
    pivots = {}
    for x in vectors:
        while x:
            k = x.bit_length()
            if k in pivots:
                x ^= pivots[k]
            else:
                pivots[k] = x
                break
    return len(pivots)


def carrier(ee, omit_sign=False):
    n = len(ee)
    full = (1 << n) - 1
    adj = {1 << i: sum(1 << j for j, f in enumerate(ee) if e & f)
           for i, e in enumerate(ee)}

    @lru_cache(None)
    def near(bits):
        ans = 0
        for p in pieces(bits):
            ans |= adj[p]
        return ans

    @lru_cache(None)
    def connected(bits):
        component = bits & -bits
        while True:
            enlarged = near(component) & bits
            if enlarged == component:
                return enlarged == bits
            component = enlarged

    @lru_cache(None)
    def compatible(a, b):
        return subset(a, b) or subset(b, a) or not (near(a) & b)

    tubes = tuple(a for a in parts(full) if connected(a))
    # Independent computation as a sequence of stellar subdivisions.
    maximal = {frozenset(pieces(full ^ e)) for e in pieces(full)}
    for a in sorted(tubes, key=lambda t: (-size(t), t)):
        if size(a) == 1:
            continue
        face = frozenset(pieces(a))
        touched = {F for F in maximal if face <= F}
        assert touched
        maximal.difference_update(touched)
        maximal.update((F - {j}) | {a} for F in touched for j in face)
    stellar = {frozenset(t) for F in maximal for r in range(n)
               for t in combinations(sorted(F), r)}

    @lru_cache(None)
    def nodes(S):
        result = []

        def visit(v):
            contained = [a for a in S if a != v and subset(a, v)]
            kids = tuple(sorted(a for a in contained if not any(
                a != b and subset(a, b) for b in contained)))
            own = v - sum(kids)
            assert own
            result.append((v, own, kids))
            for child in kids:
                visit(child)
        visit(full)
        assert sum(own for v, own, kids in result) == full
        return tuple(result)

    @lru_cache(None)
    def boundary(S):
        original = nodes(S)
        images = {}
        before = 0
        for i, (v, own, kids) in enumerate(original):
            for a in parts(own):
                b = own ^ a
                # Include every incident earlier component. Connectedness
                # of the lift is connectedness after contracting the kids.
                t = a | sum(c for c in kids if near(a) & c)
                if not connected(t):
                    continue
                R = S | {t}
                assert R not in images and R in stellar
                new = nodes(R)
                tentative = [w for w, z, k in original]
                tentative.insert(i + 1, t)
                pos = {w: j for j, (w, z, k) in enumerate(new)}
                parity = {w: (1 - size(z)) % 2 for w, z, k in new}
                assert new[pos[v]][1] == b and new[pos[t]][1] == a
                reorder = sum(parity[c] * parity[d] for c, d in
                              combinations(tentative, 2) if pos[c] > pos[d])
                inv = sum(i1 > i2 for i1 in pieces(a) for i2 in pieces(b))
                exp = before + size(b) - 1 + reorder
                if not omit_sign:
                    exp += inv
                images[R] = (-1) ** (exp % 2)
            before += 1 - size(own)
        assert set(images) == {S | {t} for t in tubes if t not in S and
                                all(compatible(t, x) for x in S)}
        return images

    layers = [{frozenset()}]
    incidences = 0
    for j in range(n):
        new = set()
        for S in layers[j]:
            delta = boundary(S)
            new.update(delta)
            incidences += len(delta)
            if j == n - 2 and sum(delta.values()) != 0:
                if omit_sign:
                    return False
                raise AssertionError("augmentation is not a chain map")
            twice = {}
            for R, s in delta.items():
                for T, t in boundary(R).items():
                    twice[T] = twice.get(T, 0) + s * t
            if any(twice.values()):
                if omit_sign:
                    return False
                raise AssertionError("nonzero square")
        layers.append(new)
    assert not layers[-1] and set.union(*layers) == stellar
    incoming = 0
    for j in range(n):
        idx = {R: l for l, R in enumerate(layers[j + 1])}
        outgoing = rank2(sum(1 << idx[R] for R in boundary(S)) for S in layers[j])
        assert len(layers[j]) - incoming - outgoing == int(j == n - 1)
        incoming = outgoing
    return len(stellar), incidences


def main():
    if not __debug__:
        raise SystemExit("assertions required")
    print("edges family orderings basis incidences")
    for n in range(1, 6):
        small = list(shapes(n))
        rows = [carrier(ee) for ee in small]
        print(n, "tree_shapes", len(rows), sum(s for s, i in rows), sum(i for s, i in rows))
    for name, p in [("path", list(range(6))), ("star", [0] * 6),
                    ("branched", [0, 1, 1, 0, 4, 4])]:
        row = carrier(edges(p))
        print(6, name, 1, *row)
    assert carrier(edges([0, 1, 1]), omit_sign=True) is False
    print("signed square and augmentation OK, omitted inversion sign rejected")


if __name__ == "__main__":
    main()

