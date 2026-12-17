#!/usr/bin/env python3
"""Small integer checks of the current Lie algebra and exterior signs.

The mode is the integer p in x*u**p. A basis wedge is an increasing
tuple of distinct (mode, vector number) pairs, ordered lexicographically.
All calculations use Python integers, including doubled Gaussian entries.
This script contains all its inputs.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product


def require(test, why):
    if not test:
        raise ValueError(why)


def epsilon(i, j):
    """[e_i,e_j] = c e_k in the zero-based index convention."""
    if i == j:
        return 0, 0
    return (1 if (j-i) % 3 == 1 else -1), 3-i-j


def add_gaussian(*xs):
    return sum(x for x, y in xs), sum(y for x, y in xs)


def mul_gaussian(p, q):
    x, y = p
    a, b = q
    return x*a-y*b, x*b+y*a


def mat(A, B):
    return tuple(add_gaussian(*(mul_gaussian(A[2*i+t], B[2*t+j])
                                for t in range(2)))
                 for i, j in product(range(2), repeat=2))


def elementary_bracket():
    z = (0, 0)
    # Each of these matrices represents 2*e_i.
    E = [(z, (0, 1), (0, 1), z), (z, (1, 0), (-1, 0), z),
         ((0, -1), z, z, (0, 1))]
    for i, j in product(range(3), repeat=2):
        c, k = epsilon(i, j)
        ab, ba = mat(E[i], E[j]), mat(E[j], E[i])
        require(add_gaussian(ab[0], ab[3]) == (-2*int(i == j), 0),
                "invariant pairing")
        for (x, y), (a, b), (m, n) in zip(ab, ba, E[k]):
            require((x-a, y-b) == (2*c*m, 2*c*n), "bracket")


def wedges(N, first=(1, 0)):
    if N == 0:
        yield ()
    for p in range(first[0], N+1):
        for i in range(first[1] if p == first[0] else 0, 3):
            for remnant in wedges(N-p, (p, i+1)):
                yield ((p, i),) + remnant


def term(out, scalar, word):
    if scalar and len(set(word)) == len(word):
        changes = sum(x > y for x, y in combinations(word, 2))
        out[tuple(sorted(word))] += scalar * (-1)**changes


def trim(x):
    return {k: v for k, v in x.items() if v}


@lru_cache(maxsize=None)
def boundary(w):
    out = defaultdict(int)
    for a, b in combinations(range(len(w)), 2):
        p, i = w[a]
        q, j = w[b]
        c, k = epsilon(i, j)
        term(out, (-1)**(a+b+1) * c,
             ((p+q, k),)+w[:a]+w[a+1:b]+w[b+1:])
    return trim(out)


@lru_cache(maxsize=None)
def twice_d(w):
    out = defaultdict(int)
    for a, (p, i) in enumerate(w):
        for r, j in product(range(1, p), range(3)):
            c, k = epsilon(i, j)
            term(out, (-1)**a * c,
                 w[:a]+((r, j), (p-r, k))+w[a+1:])
    return trim(out)


@lru_cache(maxsize=None)
def adjoint(i, w):
    out = defaultdict(int)
    for a, (p, j) in enumerate(w):
        c, k = epsilon(i, j)
        term(out, c, w[:a]+((p, k),)+w[a+1:])
    return trim(out)


def combine(*columns):
    out = defaultdict(int)
    for scale, col in columns:
        for w, value in col.items():
            out[w] += scale*value
    return trim(out)


def apply(op, col):
    return combine(*((n, op(w)) for w, n in col.items()))


def laplace(N):
    words = list(wedges(N))
    require(len(set(words)) == len(words), "basis enumeration")
    transposed = {w: {} for w in words}
    for w in words:
        for v, n in boundary(w).items():
            transposed[v][w] = 2*n
    nonempty = 0
    for w in words:
        require(twice_d(w) == transposed[w], "transpose formula")
        require(not apply(boundary, boundary(w)), "b^2")
        require(not apply(twice_d, twice_d(w)), "d^2")
        lhs = combine((1, apply(boundary, twice_d(w))),
                      (1, apply(twice_d, boundary(w))))
        casimir = {}
        for i in range(3):
            def a(x):
                return adjoint(i, x)
            require(apply(a, boundary(w)) == apply(boundary, a(w)),
                    "adjoint bracket compatibility")
            casimir = combine((1, casimir), (1, apply(a, a(w))))
        require(lhs == combine((2*N, {w: 1}), (1, casimir)), "Laplacian")
        nonempty += int(bool(lhs))
    print(f"N={N:2d}  basis={len(words):4d}  nonzero Laplacian columns={nonempty:4d}")
    return len(words)


def controls():
    # The determinant wedge of three order-one modes is invariant.
    top = ((1, 0), (1, 1), (1, 2))
    require(all(not adjoint(i, top) for i in range(3)), "invariance test")
    require(not twice_d(top) and boundary(top), "orientation form")
    require(apply(twice_d, boundary(top)) == {top: 6}, "N=3 contraction")
    # A premature cutoff to the first jet deletes every term of b(top).
    early = {w: n for w, n in boundary(top).items()
             if all(p == 1 for p, i in w)}
    require(not early and not apply(twice_d, early), "first-jet control")
    # Omitting the constant Casimir fails even in mode one.
    low = ((1, 0),)
    require(not twice_d(low) and not boundary(low), "first-mode control")
    print("negative controls detected | early order-1 cutoff | missing Casimir")


if __name__ == "__main__":
    elementary_bracket()
    count = sum(laplace(n) for n in range(13))
    controls()
    print(f"passed | 9 matrix pairs | {count} wedges through total mode 12")

