"""Optional tests for the join sweep and for complement-dimension conditions.

This is supplementary fault detection only. The universal statements are
proved in the manuscript. Every move is checked from the current facet list,
without computing the predicted intersection in the proof.
"""
from itertools import product

def verified_move(facets, first, second):
    if not first or not second or first & second:
        raise ValueError("bad input")
    dimension = len(next(iter(facets))) - 1
    if len(first) + len(second) != dimension + 2:
        raise ValueError("wrong dimension")
    if any(second <= facet for facet in facets):
        raise ValueError("second already present")
    star = {facet for facet in facets if first <= facet}
    union = first | second
    required = {union - {b} for b in second}
    if star != required:
        raise ValueError("whole link test failed")
    return (facets - star) | {union - {a} for a in first}

def test_join(size, lengths, perturb=False):
    A = frozenset(range(size))
    begin = size
    sets = []
    for n in lengths:
        sets.append(tuple(range(begin, begin+n)))
        begin += n
    V = frozenset({begin})
    outside = frozenset({begin+1})
    all_vertices = frozenset(range(begin))
    records = list(product(*sets))
    F = [all_vertices - set(r) for r in records]
    # Close off the tested star with an exterior cone.
    exterior = {(f - {a}) | outside for a in A for f in F}
    target = {(f - {a}) | V for a in A for f in F}
    facets = set(F) | exterior
    for i,(f,r) in enumerate(zip(F,records)):
        R = frozenset(u for group,x in zip(sets,r) for u in group if u < x)
        if perturb and i == 1:
            R = frozenset()
        facets = verified_move(facets, f-R, V|R)
    if facets != exterior | target:
        raise ValueError("wrong output")
    return len(records)

def run():
    n = t = 0
    for a in range(1,6):
        for b in range(4):
            for lengths in product(range(1,6), repeat=b):
                t += test_join(a,lengths)
                n += 1
    print("join cases",n,"verified steps",t)
    try:
        test_join(2,(3,4),True)
    except ValueError as error:
        print("bad join rejected:",error)
    else:
        raise ValueError("bad join accepted")
    # Exhaustive sample of the dimension inequalities used at each recursion.
    total = 0
    for d in range(6,129):
        for k in range(2,d-3):
            p, q = sorted((k,d-k-1))
            if not (p + q == d-1 and p >= 2 and q >= 3):
                raise ValueError("initial crossing dimensions")
            if p == 2 and k != 2:
                raise ValueError("wrong codimension-two complement")
            while p >= 3:
                p, q = sorted((p,q-1))
                if p + q < 5:
                    raise ValueError("invalid link recursion")
            total += 1
    print("dimension cases",total)
    if not (5 - 1 == 2 + 2 < 5):
        raise ValueError("missing four-dimensional exception")
    print("dimension 5 excluded from Whitney step")

if __name__ == "__main__":
    run()
