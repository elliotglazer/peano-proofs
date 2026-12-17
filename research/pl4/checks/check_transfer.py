#!/usr/bin/env python3
"""P4-T07. Integral tests on chains in a product of simplices, Python 3.9+."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product


def require(test, msg):
    if not test:
        raise ValueError(msg)


def negative(msg, check):
    try:
        check()
    except ValueError as err:
        require(str(err) == msg, "unexpected result in control")
    else:
        raise ValueError("accepted incorrect control")


def collect(terms):
    out = {}
    for key, value in terms:
        out[key] = out.get(key, 0) + value
    return {k: v for k, v in out.items() if v}


def apply(matrix, chain):
    return collect((y, a*b) for x, a in chain.items()
                   for y, b in matrix(x).items())


def add(*terms):
    return collect((x, k*v) for k, chain in terms for x, v in chain.items())


def nondegenerate(x):
    return all(i != j for i, j in zip(x, x[1:]))


def project(chain):
    return {x: v for x, v in chain.items() if nondegenerate(x)}


def face(x, i):
    return x[:i] + x[i+1:]


def degenerate(x, i):
    return x[:i] + (x[i],) + x[i:]


def sign(i):
    return 1 if i % 2 == 0 else -1


def boundary(x):
    if len(x) < 2:
        return {}
    return collect((face(x, i), sign(i)) for i in range(len(x)))


def face_boundary(pair):
    x, y = pair
    return add((1, {(a, y): k for a, k in boundary(x).items()}),
               (sign(len(x)-1), {(x, b): k for b, k in boundary(y).items()}))


def projection(x, normalized=True):
    terms = []
    for i in range(len(x)):
        a = tuple(u for u, _ in x[:i+1])
        b = tuple(v for _, v in x[i:])
        if not normalized or (nondegenerate(a) and nondegenerate(b)):
            terms.append(((a, b), 1))
    return collect(terms)


def interleave(pair, oriented=True):
    a, b = pair
    m, n = len(a)-1, len(b)-1
    paths = []
    for first in combinations(range(m+n), m):
        r = s = 0
        word = [(a[0], b[0])]
        inversions = 0
        for i in range(m+n):
            if i in first:
                r += 1
                inversions += s
            else:
                s += 1
            word.append((a[r], b[s]))
        paths.append((tuple(word), sign(inversions) if oriented else 1))
    return collect(paths)


def complementary(x, normalized=True):
    return add((1, {x: 1}), (-1, apply(interleave, projection(x, normalized))))


def section(x, reverse=False):
    result = {x: 1}
    steps = range(len(x)-1)
    for i in reversed(steps) if reverse else steps:
        correction = collect((degenerate(face(y, i), i), v)
                             for y, v in result.items())
        result = add((1, result), (-1, correction))
    return result


@lru_cache(None)
def cone(x):
    # Compute the homotopy before quotienting out degeneracies.
    z = add((1, complementary(x, False)), (-1, apply(cone, boundary(x))))
    require(not apply(boundary, z), "cone input not a cycle")
    if len(x) == 1:
        require(sum(z.values()) == 0, "cone input augmented")
    return {(x[0],) + y: v for y, v in z.items()}


@lru_cache(None)
def homotopy(x):
    z = apply(section, complementary(x))
    return apply(complementary, project(apply(cone, z)))


def check_interleave(pair, oriented=True):
    lhs = apply(boundary, interleave(pair, oriented))
    rhs = apply(lambda y: interleave(y, oriented), face_boundary(pair))
    require(lhs == rhs, "shuffle boundary")
    require(apply(projection, interleave(pair, oriented)) == {pair: 1},
            "p j is not identity")
    require(not apply(homotopy, interleave(pair, oriented)), "H j")


def check_section(x, reverse=False):
    z = section(x, reverse)
    require(project(z) == project({x: 1}), "section modulo degeneracies")
    for i in range(len(x)-1):
        require(not collect((face(y, i), v) for y, v in z.items()),
                "section has an early face")
    require(nondegenerate(x) or not z, "section preserves a degeneracy")
    require(apply(boundary, z) == apply(section, project(boundary(x))),
            "section differential")


def check_contraction(x):
    require(nondegenerate(x), "not a basis simplex")
    require(apply(face_boundary, projection(x)) == apply(projection, boundary(x)),
            "AW differential")
    h = homotopy(x)
    require(not apply(projection, h), "p H")
    z = add((1, apply(boundary, h)), (1, apply(homotopy, boundary(x))))
    require(z == complementary(x), "contraction equation")


def check_hom_kernel(basis):
    # Hom(D,Z). Chain dimension r corresponds to cochain degree r here.
    def dual(f, op, multiplier):
        return collect((x, multiplier*sum(f.get(y, 0)*a for y, a in op(x).items()))
                       for x in basis)

    def coboundary(f, r):
        return dual(f, boundary, -sign(r))

    def contracting(f, r, signed):
        return dual(f, homotopy, sign(r) if signed else 1)

    def check(f, r, signed):
        lhs = add((1, coboundary(contracting(f, r, signed), r-1)),
                  (1, contracting(coboundary(f, r), r+1, signed)))
        require(lhs == f, "Hom primitive sign")

    tested = 0
    for x in basis:
        f = dual({x: 1}, complementary, 1)
        if f:
            check(f, len(x)-1, True)
            tested += 1
    return tested, check


def simplex_pairs(a, b):
    first = (s for n in range(a+1) for s in combinations(range(a+1), n+1))
    last = (s for n in range(b+1) for s in combinations(range(b+1), n+1))
    return product(first, last)


def all_words(a, b):
    for r in range(a+b+1):
        for x in combinations_with_replacement(range(a+1), r+1):
            for y in combinations_with_replacement(range(b+1), r+1):
                yield tuple(zip(x, y))


def main():
    counts = [0]*6
    for a in range(5):
        for b in range(5-a):
            counts[0] += 1
            for pair in simplex_pairs(a, b):
                check_interleave(pair)
                counts[1] += 1
            basis = []
            for word in all_words(a, b):
                check_section(word)
                counts[2] += 1
                if nondegenerate(word):
                    check_contraction(word)
                    basis.append(word)
                    counts[3] += 1
                    counts[4] += len(homotopy(word))
            if a+b <= 3:
                tested, check = check_hom_kernel(basis)
                counts[5] += tested
            if (a, b) == (2, 1):
                diagonal = ((0, 0), (1, 0), (2, 1))
                require(collect((y, complementary(y).get(diagonal, 0)) for y in basis)
                        == {diagonal: 1}, "cochain in kernel")
                negative("Hom primitive sign", lambda: check({diagonal: 1}, 2, False))
    negative("shuffle boundary", lambda: check_interleave(((0, 1), (0, 1)), False))
    negative("section has an early face",
             lambda: check_section(((0, 0), (0, 1), (1, 1)), True))
    print("simplex pairs", counts[0], "tensor words", counts[1])
    print("section tests", counts[2], "normalized words", counts[3])
    print("homotopy terms", counts[4], "nonzero kernel cochains", counts[5])
    print("three incorrect conventions rejected")


if __name__ == "__main__":
    main()
