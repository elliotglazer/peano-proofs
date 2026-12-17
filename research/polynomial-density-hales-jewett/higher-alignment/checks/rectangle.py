"""HA-01. Exact rectangle and failed uniform-gap controls.

A finite cyclic phase monoid, with a further absorbing entry #u.
Rows test identity by the indicator of a nonempty discrepancy.
A vector-valued discrepancy has at least one nontrivial coordinate,
so the finite scalar tests include the smallest witness required.
The universal estimate is proved in geometry.tex.
"""
from itertools import product
from math import prod


def evaluate(shape, u):
    cells = list(product(*(range(d) for d in shape)))
    rectangles = []
    for bits in product(*(range(2 ** d) for d in shape)):
        rectangles.append([i for i, x in enumerate(cells)
                           if all(b & (1 << z) for b, z in zip(bits, x))])
    N = len(rectangles)
    bound = N // (2 ** len(shape))
    least, hits, tests = N, 0, 0
    for a in product(range(u + 1), repeat=prod(shape)):
        if not any(a):
            continue
        mismatch = sum((any(a[i] == u for i in q)
                        or sum(a[i] for i in q) % u != 0)
                       for q in rectangles)
        tests += 1
        least = min(least, mismatch)
        if mismatch == bound:
            hits += 1
    assert least == bound and hits
    if len(shape) > 1:
        assert 2 * least < N
    print(shape, u, tests, least, N, hits)


if __name__ == '__main__':
    for r in range(9):
        evaluate((1,) * r, 3)
    for shape, u in [((2, 2), 6), ((2, 2, 2), 2), ((1, 3, 2), 4),
                     ((2, 1, 1, 2, 1), 2)]:
        evaluate(shape, u)

