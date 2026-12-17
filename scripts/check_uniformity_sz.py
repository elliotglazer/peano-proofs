#!/usr/bin/env python3
"""Exact finite checks for polynomial recurrence, Section 5.

Run without arguments under Python 3.11 or later. These tests address
the translations of the two errors in (14) and the finite approximation
estimate in the kernel lemma. They do not test a bound on Turing jumps
or the general recurrence theorem.
"""
from fractions import Fraction
from itertools import product
from math import comb


def require(condition, message):
    if not condition:
        raise AssertionError(message)


class Generator:
    """Reproduce the reference stream, including unsigned 32-bit wraparound."""

    def __init__(self):
        self.state = 1451

    def pick(self, limit):
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return (self.state >> 6) % limit


def conditional_errors(size, modulus, kernels, tensors, phi, f):
    """Yield (left side, correct bound, both shifted, neither shifted).

    A point x = c + modulus*r has residue c and row r in a fibre of
    length size. K_i(x,y) depends only on the difference of the two rows.
    L_i(x,y) is arbitrary on that fibre. Each phi_i has modulus at most
    one. All four terms are multiplied by size**3 to clear denominators.
    """
    n = size * modulus
    count = len(kernels)
    rows = range(size)
    pairs = tuple(product(range(count), rows))
    e1 = [0] * modulus
    e2 = [0] * modulus
    for x in range(n):
        r, c = divmod(x, modulus)
        g = 0
        for i, y in pairs:
            k = kernels[i][(y - r) % size]
            g += k * phi[i][c + modulus * y]
            e2[c] += 2 * count * size * (k - tensors[i][x][y]) ** 2
        e1[c] += 2 * (size * f[x] - g) ** 2

    for shift in range(n):
        for c in range(modulus):
            error = 0
            for r in rows:
                x = c + modulus * r
                approx = sum(tensors[i][x][y] * phi[i][(c + modulus * y + shift) % n]
                             for i, y in pairs)
                error += (size * f[(x + shift) % n] - approx) ** 2
            d = (c + shift) % modulus
            yield error, e1[d] + e2[c], e1[d] + e2[d], e1[c] + e2[c]


def check_conditional():
    pick = Generator().pick
    checked = both_bad = neither_bad = 0
    for size, modulus in product(range(2, 5), range(2, 7)):
        n = size * modulus
        for trial in range(60):
            count = 1 + pick(2)
            kernels = [[pick(3) - 1 for _ in range(size)] for _ in range(count)]
            tensors = []
            for kernel in kernels:
                tensor = []
                for x in range(n):
                    row = x // modulus
                    tensor.append([kernel[(y - row) % size] + (0 if pick(8) else pick(3) - 1)
                                   for y in range(size)])
                tensors.append(tensor)
            phi = [[pick(3) - 1 for _ in range(n)] for _ in range(count)]
            f = [pick(2) for _ in range(n)]
            comparisons = conditional_errors(size, modulus, kernels, tensors, phi, f)
            for index, (error, bound, both, neither) in enumerate(comparisons):
                if error > bound:
                    shift, residue = divmod(index, modulus)
                    raise AssertionError(f"(14) failed at {size=}, {modulus=}, {trial=}, "
                                         f"{shift=}, {residue=}")
                both_bad += error > both
                neither_bad += error > neither
                checked += 1
    require((checked, both_bad, neither_bad) == (48600, 405, 6109),
            f"Unexpected counts for (14): {checked=}, {both_bad=}, {neither_bad=}")
    print(f"(14): {checked} comparisons passed. Incorrect placements failed "
          f"{both_bad} times (both shifted) and {neither_bad} times (neither shifted).")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def apply_scaled_kernel(v, size):
    """Apply size**2 times the kernel operator to consecutive fibre blocks.

    Take a_1 = 1 and a_i = 2 times the indicator of row i-1 for i >= 2.
    A ternary vector on a fibre has exact coefficients given by the row
    zero value and half the differences from that value, all bounded by
    one. This also applies to every translate. Averaging the tensors
    a_i x a_i over translations gives K(x,y) = 1 + 4(size-1)/size if
    x = y and 1 otherwise. Averaging over y divides again by size.
    """
    out = []
    for start in range(0, len(v), size):
        block = v[start:start + size]
        common = size * sum(block)
        out.extend(common + 4 * (size - 1) * x for x in block)
    return out


def check_iterates(f, size, steps):
    """Verify the lemma with zero approximation error in (8) on one input."""
    n = len(f)
    count = size                              # J
    bound = 1 + 1 + 4 * (size - 1)           # B
    scale = bound * size**2                  # P
    # At stage h, y/den = u_h = (I - L/B)^h f and den = P**h.
    # partial/den is the sum of u_j for 0 <= j < h.
    y, den, partial = f, 1, [0] * n
    norm = dot(y, y)
    norms = []
    for h in range(2 * steps):
        image = apply_scaled_kernel(y, size)
        q = dot(y, image)                    # n * den**2 * size**2 * q(u_h)
        next_y = [scale * a - b for a, b in zip(y, image, strict=True)]
        next_norm = dot(next_y, next_y)
        require(q >= 0 and next_norm + scale * q <= scale**2 * norm,
                "Kernel energy inequality failed")
        norms.append(norm)
        if h % 2 == 0:
            pairing = dot(f, y)
            require(pairing == norms[h // 2], "Even-power identity failed")
            require(pairing**2 * size**2 <= count * n * q, "Pairing bound failed")
        partial = [scale * (a + b) for a, b in zip(partial, y, strict=True)]
        den *= scale
        y, norm = next_y, next_norm

    # Squaring the bound for the squared norm removes the square root.
    require(norm**2 * steps <= count * bound * n**2 * den**4,
            "Approximation bound failed")
    require(apply_scaled_kernel(partial, size) ==
            [scale * (den * a - b) for a, b in zip(f, y, strict=True)],
            "Telescoping equality failed")


def check_missing_hypothesis():
    """Dropping (8) can make the conclusion false even on a two-point fibre."""
    # Use just a_1 = 1. Its operator averages the fibre. For f = (1,-1)
    # the average is zero and every residual is f. No constant coefficient
    # approximates f exactly, so the zero-error estimate must fail.
    count, bound, steps = 1, 2, 4
    f = (Fraction(1), Fraction(-1))
    y = f
    for _ in range(2 * steps):
        mean = sum(y) / len(y)
        y = tuple(x - mean / bound for x in y)
    q = (sum(y) / len(y)) ** 2
    require((dot(f, y) / len(y)) ** 2 > count * q,
            "Expected failure of the pairing bound without (8)")
    require((dot(y, y) / len(y)) ** 2 * steps > count * bound,
            "Expected failure of the approximation bound without (8)")


def check_approximation():
    expected = [
        (2, 1, 24, 9), (2, 2, 24, 81), (2, 3, 24, 729), (2, 4, 24, 6561),
        (3, 1, 60, 27), (3, 2, 60, 729), (3, 3, 60, 19683),
        (4, 1, 112, 81), (4, 2, 112, 6561),
    ]
    results = []
    for size in range(2, 5):
        steps = 2 * size * (4 * size - 2)     # N = 2 J B
        for modulus in range(1, 9 // size + 1):
            checked = 0
            seen = set()
            for f in product((-1, 0, 1), repeat=size * modulus):
                # The operator commutes with all permutations of fibres
                # and all permutations within each fibre. Each tested
                # identity or inequality is invariant under these changes.
                # Enumerate every input and replay each distinct orbit once.
                blocks = [tuple(sorted(f[c::modulus])) for c in range(modulus)]
                representative = tuple(x for block in sorted(blocks) for x in block)
                if representative not in seen:
                    check_iterates(representative, size, steps)
                    seen.add(representative)
                checked += 1
            # A fibre is a multiset of three symbols. An orbit is a
            # multiset of these fibres, giving two binomial coefficients.
            types = comb(size + 2, 2)
            require(len(seen) == comb(types + modulus - 1, modulus),
                    "Unexpected number of fibre permutation orbits")
            results.append((size, modulus, steps, checked))
    require(results == expected, f"Unexpected kernel counts: {results}")
    total = sum(row[-1] for row in results)
    require(total == 34461, f"Unexpected number of inputs: {total}")
    print("Kernel (fibre size, modulus, N, inputs):", results)
    print(f"Kernel: {total} ternary inputs passed up to permutations.")
    check_missing_hypothesis()
    print("Omitting (8) failed both the pairing and approximation bounds as expected.")


if __name__ == "__main__":
    check_conditional()
    check_approximation()
