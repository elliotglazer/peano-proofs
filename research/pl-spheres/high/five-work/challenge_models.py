"""Adversarial check of the small planar event list.

This second generator uses permutations and contraction of each spanning
tree ribbon instead of the first generator's pairing recursion and Euler
planarity filter. It computes the homology types of the two-sided capped
cell structures independently of elementary cutting and compares them
with both possible orders of ordinary cuts. It also challenges the test
with a wrong orientation on one edge and with all cyclic renumberings.
No numerical conclusion is used as an assumption in the proof.
"""

from collections import Counter
from itertools import permutations, product

from audit_models import tree_test


def contractions(pair):
    """Return cyclic lists of free ports after each possible spanning band."""
    if len(pair) == 4:
        return [tuple(range(4))]
    out = []
    for a, b in enumerate(pair[:4]):
        if b >= 4:
            out.append(tuple((a + i) % 4 for i in (1, 2, 3))
                       + tuple(4 + (b + i) % 4 for i in (1, 2, 3)))
    return out


def noncrossing(ports, pair):
    for i, a in enumerate(ports):
        j = ports.index(pair[a])
        if i < j:
            for b in ports[i + 1:j]:
                if not i < ports.index(pair[b]) < j:
                    return False
    return True


def faces(pair, bits):
    """Traverse each regular circle once, recording edge orientations."""
    left = set(range(len(pair)))
    circles = []
    while left:
        start = x = min(left)
        word = {}
        while True:
            y = pair[x]
            left.remove(x)
            left.remove(y)
            word[min(x, y)] = 1 if x < y else -1
            v, r = divmod(y, 4)
            step = 1 if (r - bits[v]) % 2 == 0 else -1
            x = 4 * v + (r + step) % 4
            if x == start:
                break
        circles.append(word)
    return circles


def orientable(cells, reverse_edge=None):
    dual = [[] for _ in cells]
    for key in set().union(*cells):
        (i, a), (j, b) = [(j, w[key]) for j, w in enumerate(cells) if key in w]
        sign = -a * b * (-1 if key == reverse_edge else 1)
        dual[i].append((j, sign))
        dual[j].append((i, sign))
    seen = {0: 1}
    todo = [0]
    while todo:
        i = todo.pop()
        for j, sign in dual[i]:
            value = seen[i] * sign
            if j in seen and seen[j] != value:
                return False
            if j not in seen:
                seen[j] = value
                todo.append(j)
    assert len(seen) == len(cells)
    return True


def cell_rank(pair, bits):
    cells = faces(pair, bits) + faces(pair, tuple(1 - b for b in bits))
    # On each oriented loop, incoming and outgoing vertex counts cancel.
    for word in cells:
        chain = [0] * len(bits)
        for e, orientation in word.items():
            chain[e // 4] -= orientation
            chain[pair[e] // 4] += orientation
        assert not any(chain)
    assert orientable(cells)
    # A coherent dual incidence matrix has a unit spanning-tree minor,
    # so H1 is free here, rank E - (V-1) - (F-1).
    return len(pair) // 2 - len(bits) - len(cells) + 2


def changes(pair, bits):
    n = len(bits)
    for perm in permutations(range(n)):
        for shifts in product(range(4), repeat=n):
            def rename(x):
                v, r = divmod(x, 4)
                return 4 * perm[v] + (r + shifts[v]) % 4
            p = [None] * (4 * n)
            s = [None] * n
            for i, j in enumerate(pair):
                p[rename(i)] = rename(j)
            for v in range(n):
                s[perm[v]] = (bits[v] + shifts[v]) % 2
            yield tuple(p), tuple(s)


def enumerate_cases(n):
    counts = Counter()
    for p in permutations(range(4 * n)):
        if any(x == y or p[y] != x for x, y in enumerate(p)):
            continue
        counts["matchings"] += 1
        words = contractions(p)
        if not words:
            continue
        planar = {noncrossing(word, p) for word in words}
        assert len(planar) == 1
        if not planar.pop():
            continue
        counts["planar"] += 1
        edges = tuple((x, y) for x, y in enumerate(p) if x < y)
        for bits in product((0, 1), repeat=n):
            rank = cell_rank(p, bits)
            assert rank in (0, 2)
            counts["b1=" + str(rank)] += 1
            for order in permutations(range(n)):
                assert (rank == 0) == tree_test(edges, bits, order)
                counts["cut comparisons"] += 1
            for q, marks in changes(p, bits):
                assert cell_rank(q, marks) == rank
                counts["label comparisons"] += 1
            # Cycling through every possible wrong seam tests whether a
            # contradiction can be hidden by reversing whole faces.
            cells = faces(p, bits) + faces(p, tuple(1 - b for b in bits))
            for edge, _ in edges:
                if not orientable(cells, reverse_edge=edge):
                    counts["wrong signs rejected"] += 1
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for n in (1, 2):
        print("vertices", n, enumerate_cases(n))
    four = (7, 6, 5, 4, 3, 2, 1, 0)
    assert cell_rank(four, (0, 0)) == 0
    assert cell_rank(four, (0, 1)) == 2
    torus = faces(four, (0, 1)) + faces(four, (1, 0))
    assert not orientable(torus, reverse_edge=0)
    print("Parallel-ribbon torus and inconsistent orientation detected.")
