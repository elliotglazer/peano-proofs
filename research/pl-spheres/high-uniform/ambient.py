"""Supplementary finite checks of the stellar interchange with occupied diagonals.

HU-07 in moves.md gives the mathematical argument. This experiment works
over polygons with one particular family of stellar paths. The generator
tracks maximal facets. The separate replay calculates whole links from
all faces, including the empty face. No package or random choices.
"""
from itertools import combinations, count, product


def singleton(a):
    return frozenset((a,))


def join(*factors):
    return {frozenset().union(*pieces) for pieces in product(*factors)}


def boundary(a):
    return {a - singleton(v) for v in a}


def polygon(ring):
    return {frozenset(pair) for pair in zip(ring, ring[1:] + ring[:1])}


def cut_ear(ring, vertex):
    index = ring.index(vertex)
    endpoints = (ring[index - 1], ring[(index + 1) % len(ring)])
    return frozenset(endpoints), ring[:index] + ring[index + 1:]


def triangulated_disk(ring, ears):
    triangles = set()
    for v in ears:
        pair, ring = cut_ear(ring, v)
        triangles.add(pair | singleton(v))
    if len(ring) != 3:
        raise ValueError("missing final triangle")
    return triangles | {frozenset(ring)}


def update_facets(facets, fragment):
    for a, b in fragment:
        facets = {f for f in facets if not a <= f} | {b | r for r in boundary(a)}
    return facets


def inverse(fragment):
    return [(b, a) for a, b in reversed(fragment)]


def sweep(center, cone, factors):
    fragment = []
    vertices = center.union(*factors)
    for omitted in product(*(sorted(f) for f in factors)):
        r = frozenset(x for f, v in zip(factors, omitted) for x in f if x < v)
        fragment.append((vertices.difference(omitted, r), cone | r))
    return fragment


def direct(a, b, factors, fresh):
    v = singleton(next(fresh))
    return sweep(a, v, factors + [b]) + inverse(sweep(b, v, factors + [a]))


def plan(facets, a, b, factors, ring, ears, fresh, guard, events):
    if not ears:
        return direct(a, b, factors + [frozenset(ring)], fresh)
    c = singleton(ears[0])
    d, shortened = cut_ear(ring, ears[0])
    if guard and any(d <= f for f in facets):
        u = min(d)
        w = next(fresh)
        link, _ = cut_ear(ring, u)
        before = sweep(a | singleton(u), singleton(w), factors + [b, link])
        after = sweep(b | singleton(u), singleton(w), factors + [a, link])
        events.append("renamed")
        ring = [w if x == u else x for x in ring]
        ears = [w if x == u else x for x in ears]
    else:
        before = direct(a | c, d, factors + [b], fresh)
        after = direct(b | c, d, factors + [a], fresh)
        events.append("shortened")
        ring, ears = shortened, ears[1:]
    middle = plan(update_facets(facets, before), a, b, factors, ring, ears,
                  fresh, guard, events)
    return before + middle + inverse(after)


def subsets(a):
    return {frozenset(u) for i in range(len(a)+1) for u in combinations(a, i)}


def expand(facets):
    faces = set()
    for f in facets:
        faces.update(subsets(f))
    return faces


def replay(source, trace, target):
    """Independent full-face implementation of lo:tests."""
    family = expand(source)
    d = max(map(len, family)) - 1
    for j, (a, b) in enumerate(trace, 1):
        if not a or not b or a & b or len(a)+len(b) != d+2 or a not in family:
            raise ValueError(f"bad exchange {j}")
        if b in family:
            raise ValueError(f"occupied target at move {j}")
        link = {f - a for f in family if a <= f}
        if link != subsets(b) - {b}:
            raise ValueError(f"bad link at move {j}")
        family = {f for f in family if not a <= f}
        family.update(x | y for x in subsets(a) if x != a for y in subsets(b))
    if family != expand(target):
        raise ValueError("wrong endpoint")
    return d


def run(order, p, q, sizes, guard):
    ring = list(range(order))
    # Peel nonadjacent ears first. The exterior disk contains their chords.
    ears = (ring[1::2] + ring[::2])[:order-3]
    fresh = count(order)
    def block(size):
        return frozenset(next(fresh) for _ in range(size))
    a, b = block(p), block(q)
    factors = [block(s) for s in sizes]
    s = join(*(boundary(f) for f in factors))
    outside = join(boundary(a), boundary(b), s, triangulated_disk(ring, ears))
    source = outside | join({a}, boundary(b), s, polygon(ring))
    target = outside | join(boundary(a), {b}, s, polygon(ring))
    events = []
    trace = plan(source, a, b, factors, ring, ears, fresh, guard, events)
    d = replay(source, trace, target)
    replay(target, inverse(trace), source)
    if events.count("shortened") != len(ears) or "renamed" not in events:
        raise ValueError("test has not exercised the intended path")
    return d, events.count("renamed"), len(trace)


def main():
    print("d  polygon  |A|  |B|  |D_i|  substitutions  moves in one direction")
    for args in [(4,2,2,()), (4,1,1,()), (5,1,2,(2,)), (7,2,1,(3,)),
                 (8,1,3,(2,)), (10,3,2,(2,)), (7,2,3,(2,2)),
                 (5,3,3,(3,))]:
        d, replacements, steps = run(*args, guard=True)
        print(d, *args, replacements, steps)
    try:
        run(4, 2, 2, (), guard=False)
    except ValueError as err:
        if not str(err).startswith("occupied target"):
            raise
        print("unguarded square rejected:", err)
    else:
        raise ValueError("unguarded square accepted")


if __name__ == "__main__":
    main()
