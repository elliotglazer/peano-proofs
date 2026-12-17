"""Exact scalar and finite combinatorial tests for the nine-colour draft.

Every graph of a given order is represented by a bit position in one large
integer. The tests do not enumerate colourings of the large witness.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def check(cond, label):
    if not cond:
        raise ArithmeticError(label)


def link_test(n):
    count = 1 << comb(n, 2)
    full = (1 << count) - 1
    vertices = set(range(n))
    flags = {}
    for i, (x, y) in enumerate(combinations(sorted(vertices), 2)):
        # Repeating blocks of 2^i zeros followed by 2^i ones.
        width = 1 << i
        run = 1 << width
        # Repeated doubling avoids long division of two large integers.
        bits = (run - 1) << width
        while 2*width < count:
            bits |= bits << (2*width)
            width *= 2
        flags[x, y] = flags[y, x] = bits

    minimum = full
    for x in vertices:
        twice = 0
        for y, z in combinations(vertices - {x}, 2):
            twice |= flags[x, y] & flags[x, z]
        minimum &= twice
    has_pieces = 0
    for x in vertices:
        for y, z in combinations(vertices - {x}, 2):
            path = flags[x, y] & flags[x, z]
            for a, b in combinations(vertices - {x, y, z}, 2):
                has_pieces |= path & flags[a, b]
    check(minimum & ~has_pieces == 0, "P3 and disjoint edge")
    print(f"Links on {n} vertices: {minimum.bit_count()} of {count} have minimum degree at least two")


def templates():
    tetra = list(combinations(range(4), 3))
    bi = [(a, b, t) for a, b in combinations(range(3), 2) for t in (3, 4)]
    octa = list(product((0, 1), (2, 3), (4, 5)))
    small = [(0, 1, 4), (0, 1, 5), (0, 2, 3)]
    palette = set(range(8))
    candidates = [frozenset(x) for j in (1, 2, 3) for x in combinations(range(8), j)]
    make = lambda s: frozenset(map(int, s))
    for name, family, encoded in [
        ("tetrahedron", tetra, "4 5 6 7"),
        ("bipyramid", bi, "5 6 7 34 012"),
        ("octahedron", octa, "6 7 01 23 45"),
        ("path and edge", small, "6 7 12 34 25 13 45 35 24"),
    ]:
        states = [x for x in candidates if not any(x.issubset(f) for f in family)]
        mins = {x for x in states if not any(y < x for y in states)}
        groups = list(map(make, encoded.split()))
        check(mins == set(groups), f"{name} minimal states")
        if family in (bi, octa):
            check(set.union(set(), *groups) == palette, f"{name} coverage")
            check(sum(map(len, groups)) == 8, f"{name} disjointness")
        def image(x):
            i = next(t for t, g in enumerate(groups) if g <= x)
            return {7: 3, 8: 4}.get(i, i)

        edges = 0
        for x, y in combinations(states, 2):
            if x & y:
                continue
            i, j = sorted((image(x), image(y)))
            check(i != j, "edge collapsed")
            if family == small:
                check(i < 2 or j-i in (1, 4), "nonedge in join")
            edges += 1
        print(f"{name}: {len(states)} states, {edges} disjoint pairs")


def angular_tests():
    # The alternating cosine expansion at the endpoints of the theta enclosure.
    def cosine(x, last):
        return sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(last + 1))

    check(cosine(F(123, 100), 5) > F(1, 3) > cosine(F(124, 100), 6), "theta")
    # q(theta)=3/2, q(2 theta)=2/3, 1-cos(3 theta-pi)=4/27.
    cos1 = F(1, 3)
    cos2, cos3 = 2*cos1**2-1, 4*cos1**3-3*cos1
    q = lambda c: (5+3*c)/4
    check(q(cos1)*q(cos2) == F(3, 2)*(1-cos1), "J5 origin")
    check(F(3, 2)*(1+cos3) == F(2, 9) < q(-cos1)*q(cos2), "J6 last")
    # Coefficients of the J6 first endpoint identity in 1, c*y, y^2.
    c2 = F(2, 3)
    check((25-9*(1-c2)-16, 30, 9) == (9*c2, 9*(F(1, 3)+3), 9), "J6 first")
    check(F(9, 16)*F(3, 4)*F(1, 2) > F(1, 8), "J6 slack")
    check(F(6, 128) < F(1, 8), "trim")
    check(F(1, 2*64)*F(63, 64)-F(1, 512) > F(1, 1024), "J5 trim")
    check(6*F(1, 2**36) < F(1, 16*2**20), "J8 contact")
    check(7*64 < 2**16 and 2**17 < 2**(4*40-50), "purity errors")
    for a, b in combinations(range(3), 2):
        for d, c in combinations(range(3), 2):
            check((a == d != 1) or (b == c != 1) or {a, c} == {0, 2}
                  or {b, d} == {0, 2}, "J9 order")
    print("Sector constants and order check passed")


if __name__ == "__main__":
    for n in (5, 6, 7):
        link_test(n)
    templates()
    angular_tests()
