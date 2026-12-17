#!/usr/bin/env python3
"""Small finite tests for the four-dimensional PL construction.

Python 3.9+, standard library. These examples do not prove the uniform PL
comparison, provide the whole four-manifold or test the skein categories.
"""

from itertools import combinations, product


def require(ok, why):
    if not ok:
        raise ValueError(why)


def reject(reason, test):
    try:
        test()
    except ValueError as error:
        require(reason == str(error), ("unexpected rejection", str(error)))
    else:
        raise ValueError("invalid example accepted")


def vadd(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(c, vector):
    return tuple(c*t for t in vector)


slopes = [
    (1, 0, 0), (0, 1, 0), (-2, -1, 0), (4, 1, -2),
    (0, 0, 1), (-3, -1, 0), (2, 0, 2), (-2, 0, 0),
    (2, 1, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 0)
]
legs = [
    (3, 6, 5), (8, 4, 7), (9, 4, 5), (0, 8, 9),
    (1, 2, 6), (0, 2, 7), (0, 4, 10), (1, 5, 11)
]
euler = [3, 1, 1, 1, 2, 1, 1, 2]


def test_slopes(w):
    for i, row in enumerate(legs):
        require(vadd(*(w[r] for r in row)) == scale(euler[i], w[i]),
                "leg sum")
    for a, b, m in [(1, 3, 8), (2, 3, 9)]:
        require(vadd(w[a], w[b]) == scale(2, w[m]), "midpoint")
    for a, m in [(6, 10), (7, 11)]:
        require(w[a] == scale(2, w[m]), "cone")
    require(w[6] == vadd(scale(2, w[4]), scale(2, w[0])), "node B")
    require(w[7] == vadd(w[5], w[0], w[1]), "node C")
    require(w[7] == scale(-2, w[0]), "corner")


# Seam pair, first leg, second leg, sign, twist. No exceptional filling here.
matches = [
    ((0, 3), (0, 6), 1, 2), ((3, 8), (3, 9), 1, 1),
    ((0, 5), (3, 0), 1, 1),
    ((1, 4), (1, 7), 1, 1), ((2, 4), (2, 5), 1, 0),
    ((1, 8), (2, 9), -1, 1),
    ((4, 1), (4, 6), 1, 1), ((5, 0), (5, 7), 1, 2),
    ((4, 2), (5, 2), -1, 0),
    ((6, 0), (7, 5), -1, 1), ((6, 4), (7, 1), -1, 1)
]
middle = {(1, 8): (3, 8), (3, 8): (1, 8),
          (2, 9): (3, 9), (3, 9): (2, 9)}


def matmul(m, n):
    return tuple(tuple(sum(m[i][k]*n[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def twist(e, k):
    return ((e*k, e), (-e, 0))


def circuits(rows, midpoint=2):
    match = {}
    twist_sums = {3: 0, 12: 0, 45: 0, 67: 1}
    bar = {0: 3, 3: 3, 1: 12, 2: 12, 4: 45, 5: 45, 6: 67, 7: 67}
    for a, b, eps, k in rows:
        require(bar[a[0]] == bar[b[0]], "bar mismatch")
        require(a not in match and b not in match, "reused leg")
        match[a] = b, eps, k
        match[b] = a, eps, k
        twist_sums[bar[a[0]]] += k
    require(set(match) == {(i, j) for i, row in enumerate(legs)
                           for j in row if j < 10}, "leg coverage")
    require(twist_sums == {3: 4, 12: 2, 45: 3, 67: 3}, "twist sum")
    identity = ((1, 0), (0, 1))
    seen = set()
    words, slots = [], []
    for start in [(0, 3), (3, 8), (1, 4), (2, 4)]:
        word, slot = [], []
        here, matrix = start, identity
        for _ in range(12):
            require(here not in seen, "duplicate passage")
            (j, r), eps, k = match[here]
            i = here[0]
            prior = middle.get(here, here[::-1])
            slot.append("".join(map(str, sorted((here[0], prior[0])))))
            seen.update([here, (j, r)])
            if i != j:
                word.append((1 if i < j else -1)*bar[i])
            matrix = matmul(twist(eps, k), matrix)
            if (j, r) in middle:
                matrix = matmul(twist(1, midpoint), matrix)
            here = middle.get((j, r), (r, j))
            if here == start:
                break
        require(here == start, "open polygon")
        require(matrix == identity, "nonidentity return")
        words.append(tuple(word))
        slots.append(tuple(slot))
    require(seen == set(match), "coverage")
    require(words == [(67, 3), (-12,), (-67,), (-45,)], "graph words")
    require(slots == [("03", "06", "57", "05"), ("13", "23"),
                      ("14", "17", "46"), ("24", "25")], "slot order")
    return words, slots


def cell(*vs):
    return frozenset(vs)


def simplex(s):
    return {frozenset(t) for m in range(len(s)+1)
            for t in combinations(sorted(s), m)}


def boundary(s):
    return simplex(s) - {s}


def join(s, t):
    return {a | b for a in s for b in t}


def link(k, a):
    return {f-a for f in k if a <= f}


def expand(k, a, w):
    require(cell(w) not in k, "old center")
    old = {f for f in k if a <= f}
    require(old, "absent center")
    return (k-old) | join(simplex(cell(w)), join(boundary(a), link(k, a)))


def move(k, a, b):
    require(len(a)+len(b) == 5 and a and b, "move size")
    require(not (a & b) and b not in k, "target present or incident")
    require(link(k, a) == boundary(b), "wrong link")
    return (k-join(simplex(a), boundary(b))) | join(boundary(a), simplex(b))


def test_3d_moves():
    total = 0
    for m in range(3, 11):
        vs = list(range(m))
        cycle = set().union(*(simplex(cell(i, (i+1) % m)) for i in vs))
        a = cell(m, m+1)
        w = -1
        # Close the star by a second cone on its boundary.
        k = join(simplex(a), cycle) | join(simplex(cell(m+2)),
                                           join(boundary(a), cycle))
        new = move(k, a | cell(0, 1), cell(w))
        for i in range(1, m-1):
            new = move(new, a | cell(i), cell(w, i+1))
        new = move(new, a, cell(w, m-1, 0))
        require(new == expand(k, a, w), "edge split")
        total += m
        reject("target present or incident",
               lambda: move(k, a | cell(0, 1), cell(m+2)))
    k = boundary(cell(0, 1, 2, 3, 4))
    a = cell(0, 1, 2)
    new = move(move(k, a | cell(3), cell(5)), a, cell(4, 5))
    require(new == expand(k, a, 5), "triangle split")
    reject("wrong link", lambda: move(k, cell(0, 1, 2), cell(3, 5)))
    return total + 2


def collapse(k, a, b):
    require(a < b and len(b) == len(a)+1, "nonfacet")
    require({f for f in k if a < f} == {b}, "nonfree face")
    return k - {a, b}


def test_collapse_transport():
    count = 0
    for size in range(2, 6):
        t = cell(*range(size))
        f = t-cell(0)
        k = simplex(t)
        for uv in combinations(sorted(t), 2):
            e = cell(*uv)
            fresh = cell(-1)
            new = expand(k, e, -1)
            if e <= f:
                for a in e:
                    new = collapse(new, (f-cell(a)) | fresh, (t-cell(a)) | fresh)
                new = collapse(new, (f-e) | fresh, (t-e) | fresh)
            else:
                new = collapse(new, f, f | fresh)
                new = collapse(new, (t-e) | fresh, (t-(e-cell(0))) | fresh)
            expected = collapse(k, f, t)
            if e in expected:
                expected = expand(expected, e, -1)
            require(new == expected, "collapse transport")
            count += 1
    reject("nonfree face",
           lambda: collapse(simplex(cell(0, 1, 2)), cell(0), cell(0, 1)))
    return count


def test_fricke():
    count = 0
    for a, b, c in product(range(-4, 5), repeat=3):
        u, v, w = a*a, b*b, c*c
        d = u+v+w-a*b*c-2
        z = a*b*c
        require(2*z == u*v + w - (a*b-c)**2, "paired product")
        require(z*z - u*v*z + u*v*(u+v-2-d) == 0, "chart")
        require((2*c-a*b)**2 == (u-4)*(v-4)+4*(d-2), "discriminant")
        require(a*a+b*b+(a*b-c)**2-a*b*(a*b-c)-2 == d, "Vieta")
        count += 1
    return count


def main():
    test_slopes(slopes)
    words, slots = circuits(matches)
    reject("leg sum", lambda: test_slopes([(2, 0, 0)] + slopes[1:]))
    reject("leg coverage", lambda: circuits(matches[:-1]))
    reject("twist sum", lambda: circuits([(matches[0][0], matches[0][1],
                                         1, 3)] + matches[1:]))
    reject("nonidentity return", lambda: circuits([(matches[0][0], matches[0][1],
                                                   -1, 2)] + matches[1:]))
    reject("nonidentity return", lambda: circuits(matches, 1))
    print("seams and circuits OK, slots", slots, "words", words)
    print("stellar comparison OK,", test_3d_moves(), "moves")
    print("free pair projection OK,", test_collapse_transport(), "cases")
    print("Fricke identities OK,", test_fricke(), "integer triples")
    print("malformed data rejected")


if __name__ == "__main__":
    main()
