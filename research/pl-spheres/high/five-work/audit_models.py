"""Supplementary checks for nodal models in cerf.tex.

The darts at the one or two vertices have fixed cyclic orders. Test every
perfect matching, and at each saddle both possible adjacent-pair smoothings
below, taking the other above. The exterior face count gives labelled
counts before any further markings or identifications. The proof uses
none of the numerical output and this does not test smooth comparisons.
"""

from collections import Counter
from itertools import permutations, product


class Components:
    def __init__(self, points):
        self.parent = {x: x for x in points}

    def root(self, x):
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def add(self, x, y):
        a, b = self.root(x), self.root(y)
        self.parent[max(a, b)] = min(a, b)

    def groups(self):
        return {self.root(x) for x in self.parent}


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1, len(items)):
        for rest in matchings(items[1:j] + items[j + 1:]):
            yield ((items[0], items[j]),) + rest


def connected(edges):
    vertices = Components(range(len(edges) // 2))
    for a, b in edges:
        vertices.add(a // 4, b // 4)
    return len(vertices.groups()) == 1


def face_count(edges):
    # At the reverse dart take the cyclic successor.
    faces = Components(range(2 * len(edges)))
    for a, b in edges:
        for x, y in ((a, b), (b, a)):
            faces.add(x, 4 * (y // 4) + ((y + 1) % 4))
    return len(faces.groups())


def level(edges, bits):
    circles = Components(range(2 * len(edges)))
    for a, b in edges:
        circles.add(a, b)
    for j, bit in enumerate(bits):
        for side in (0, 2):
            i = bit + side
            circles.add(4 * j + i, 4 * j + (i + 1) % 4)
    return circles


def tree_test(edges, bits, order):
    """Build the graph with annuli, pants and cap disks as vertices."""
    n = len(bits)
    darts = range(4 * n)
    chambers = [level(edges, bits)]
    for v in order:
        bits = tuple(z ^ (j == v) for j, z in enumerate(bits))
        chambers.append(level(edges, bits))
    pieces = [chambers[0]]
    for i, v in enumerate(order):
        lower, upper = chambers[i:i + 2]
        joint = Components(darts)
        for x in darts:
            joint.add(x, lower.root(x))
            joint.add(x, upper.root(x))
        # Exactly one pair of pants. Other pieces are annuli.
        for root in joint.groups():
            profile = tuple(
                len({c.root(x) for x in darts if joint.root(x) == root})
                for c in (lower, upper)
            )
            if root == joint.root(4 * v):
                assert profile in ((2, 1), (1, 2))
            else:
                assert profile == (1, 1)
        pieces.append(joint)
    pieces.append(chambers[-1])
    graph = Components((i, x) for i, p in enumerate(pieces) for x in p.groups())
    edge_count = 0
    for i, chamber in enumerate(chambers):
        for x in chamber.groups():
            edge_count += 1
            graph.add((i, pieces[i].root(x)), (i + 1, pieces[i + 1].root(x)))
    assert len(graph.groups()) == 1
    tree = len(graph.parent) == edge_count + 1
    chi = len(chambers[0].groups()) + len(chambers[-1].groups()) - n
    assert tree == (chi == 2)
    return tree


def enumerate_diagrams(n):
    counts = Counter()
    for edges in matchings(tuple(range(4 * n))):
        counts["matchings"] += 1
        if not connected(edges):
            counts["disconnected"] += 1
            continue
        faces = face_count(edges)
        if n - 2 * n + faces != 2:
            counts["nonplanar rotation"] += 1
            continue
        counts["connected planar"] += 1
        for bits in product((0, 1), repeat=n):
            outcomes = {tree_test(edges, bits, order)
                        for order in permutations(range(n))}
            assert len(outcomes) == 1
            key = "sphere" if outcomes.pop() else "excluded positive genus"
            counts[key] += 1
            counts["exterior-marked " + key] += faces
    return dict(sorted(counts.items()))


def run():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    for n in (1, 2):
        print("nodes", n, enumerate_diagrams(n))
    # A crossing rotation, a disconnected diagram, and a torus resolution.
    assert face_count(((0, 2), (1, 3))) != 3
    assert not connected(((0, 1), (2, 3), (4, 5), (6, 7)))
    parallel = ((0, 7), (1, 6), (2, 5), (3, 4))
    assert connected(parallel) and face_count(parallel) == 4
    for order in permutations((0, 1)):
        assert tree_test(parallel, (0, 0), order)
        assert not tree_test(parallel, (0, 1), order)
    print("Negative controls passed. No claim about smooth comparisons.")


if __name__ == "__main__":
    run()
