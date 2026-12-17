#!/usr/bin/env python3
"""Small checks of the top cyclic length argument for planar matchings.

Python 3.9+, standard library. Dots are bare. Nonzero flux scalars do not
enter the supports or the leaf test. This is a diagnostic, not a proof.
"""

from itertools import combinations


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(why, test):
    try:
        test()
    except ValueError as err:
        require(str(err) == why, ("unexpected rejection", str(err)))
    else:
        raise ValueError("bad example accepted")


def matchings(i, j):
    """Noncrossing perfect matchings on [i,j) by partner of leftmost end."""
    if i == j:
        yield frozenset()
        return
    for k in range(i+1, j, 2):
        for inside in matchings(i+1, k):
            for outside in matchings(k+1, j):
                yield inside | outside | {(i, k)}


def area(a):
    return sum(j-i for i, j in a)


def lift(a, n):
    return {(i+n, j+n) for i, j in a}


def components(n, edges):
    """Repeated pair edges are irrelevant to the partition."""
    ids = list(range(n))
    for i, j in edges:
        old, new = ids[j], ids[i]
        if old != new:
            ids = [new if u == old else u for u in ids]
    return {frozenset(i for i, t in enumerate(ids) if t == s)
            for s in set(ids)}


def surgery(a, b, c, reverse):
    """Compose undotted A to B and B to C by surgery of each B arc."""
    n = 2*len(a)
    order = sorted(b, key=lambda edge: (edge[1]-edge[0], edge), reverse=reverse)
    sewn = set()
    partition = components(2*n, a | b | lift(b, n) | lift(c, n))
    split = []
    for r, (i, j) in enumerate(order):
        sewn.update([(i, i+n), (j, j+n)])
        left = set(order[r+1:])
        pieces = components(2*n, a | left | lift(c, n) | lift(left, n) | sewn)
        change = len(pieces)-len(partition)
        require(change in [-1, 1], "surgery event")
        if change == 1:
            require(not split, "second split")
            split = list(pieces-partition)
            require(len(split) == 2, "split multiplicity")
        partition = pieces
    if a != c:
        require(not split, "undotted product")
        return
    require(len(split) == 2, "missing split")
    # In the sole split take a dot on either output and propagate through
    # every subsequent merge. Test the two resulting bottom arcs.
    sites = []
    for side in split:
        final = next(cell for cell in partition if min(side) in cell)
        arc = tuple(sorted(i for i in final if i < n))
        require(arc in a, "dot site")
        sites.append(arc)
    require(set(sites) == a-b, "dot support")


def peel(edges):
    """Certify independence for any choice of the two nonzero coefficients."""
    edges = list(edges)
    while edges:
        endpoints = [x for edge in edges for x in edge]
        leaves = {x for x in endpoints if endpoints.count(x) == 1}
        require(leaves, "no leaf")
        edges = [edge for edge in edges if not (edge & leaves)]


def alternatives(a, b, c, neighbors):
    others = (neighbors[a] & neighbors[c]) - {b}
    for other in others:
        require(area(other) > area(b), "nonminimal middle")
    return len(others)


def check(size):
    n = 2*size
    words = list(matchings(0, n))
    neighbors = {word: set() for word in words}
    for a, b in combinations(words, 2):
        circles = len(components(n, a | b))
        require((circles == size-1) == (len(a-b) == 2), "flip criterion")
        if circles == size-1:
            neighbors[a].add(b)
            neighbors[b].add(a)
            require(area(a) != area(b), "flat flip")
    same, distinct, others = 0, 0, 0
    for a in words:
        lower = [b for b in neighbors[a] if area(b) < area(a)]
        peel([a-b for b in lower])
        for b in lower:
            for rev in [True, False]:
                surgery(a, b, a, rev)
            same += 1
    for b in words:
        upper = [a for a in neighbors[b] if area(a) > area(b)]
        for a, c in combinations(upper, 2):
            others += alternatives(a, b, c, neighbors)
            for rev in [True, False]:
                surgery(a, b, c, rev)
            require(len(components(n, a | c)) == size-2, "two changes")
            distinct += 1
    if size == 3:
        a, c = [w for w in words if area(w) == 5]
        wrong = next(w for w in words if area(w) == 7)
        require(wrong in neighbors[a] & neighbors[c], "control endpoints")
        reject("nonminimal middle", lambda: alternatives(a, wrong, c, neighbors))
    if size == 4:
        first = min(words, key=area)
        arcs = sorted(first)
        four = [{arcs[i-1], arcs[i]} for i in range(4)]
        require(all(edge in [first-b for b in neighbors[first]]
                    for edge in four), "control backtracks")
        reject("no leaf", lambda: peel(four))
    return size, len(words), same, distinct, others


def main():
    print("arcs matchings backtracks valleys alternative-middles")
    for m in range(7):
        print(*check(m))
    print("nonminimal middle and four-edge cycle rejected")


if __name__ == "__main__":
    main()

