"""Replay a bounded check of the integral crossing identity, ERPR-X1.

This test gives no asymptotic conclusion.  All energies below are doubled.
The normal ordered coefficients are computed from exterior basis operations,
with no use of a contraction identity or of the proposed determinant formula.
"""

from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, prod


# h(I), h(J) <= 11/2 and h(A), h(B) <= 4, in ordinary energy units.
FIELD_LIMIT = 11
EXTERNAL_LIMIT = 8
SHIFTS = range(-4, 5)


def energy(state):
    return 2 * sum(state) + len(state)


@cache
def states(level):
    """All increasing tuples at this exact doubled energy."""
    if level == 0:
        return ((),)
    # Each nonempty state has a unique greatest index.
    return tuple(
        base + (last,)
        for last in range((level + 1) // 2)
        for base in states(level - 2 * last - 1)
        if not base or base[-1] < last
    )


def states_through(limit):
    return tuple(state for level in range(limit + 1) for state in states(level))


def sign(word):
    """Sign of the stable permutation that sorts word."""
    inversions = sum(a > b for i, b in enumerate(word) for a in word[:i])
    return (-1) ** inversions


@cache
def mode_coefficient(indices, output, source):
    """Matrix entry of the only possible Laurent mode of Y_indices.

    The Laurent power is (energy(output)-energy(source)-energy(indices))/2.
    A creation uses an index in output and a deletion one in source, since
    deletions act first.  Type 0 is creation and type 1 is deletion.
    """
    value = 0
    choices = tuple(
        (kind, j)
        for kind, state in enumerate((output, source))
        for j in state
    )
    for ops in product(choices, repeat=len(indices)):
        # Sort stably into normal order. The divided derivative of order
        # k of z^(-j-1) has coefficient (-1)^k binom(j+k,k).
        coefficient = sign([kind for kind, _ in ops]) * prod(
            comb(j, k) if kind == 0 else (-1) ** k * comb(j + k, k)
            for (kind, j), k in zip(ops, indices)
        )
        if not coefficient:
            continue
        current = set(source)
        for kind, j in reversed(sorted(ops, key=lambda op: op[0])):
            if (j in current) != (kind == 1):
                coefficient = 0
                break
            coefficient *= (-1) ** sum(i < j for i in current)
            current ^= {j}
        if current == set(output):
            value += coefficient
    return value


def matrix_entry(left, right, output, source, level):
    """Sum a product of two field entries over the intermediate states."""
    return sum(
        mode_coefficient(left, output, mid) * mode_coefficient(right, mid, source)
        for mid in states(level)
    )


def target(left, right):
    """Signed minor of the binomial kernel by permutation expansion."""
    return (-1) ** (comb(len(left), 2) + sum(left)) * sum(
        sign(order) * prod(comb(i + j, i) for i, j in zip(left, order))
        for order in permutations(right)
    )


def products(left, right, output, source, shift):
    """The two products after multiplication by (z-w)^L.

    Extract the coefficient of z^(-shift-1) w^shift.  For exponent a on w
    in the multiplier the two intermediate shifts are opposite.
    """
    degree = (energy(left) + energy(right)) // 2 - 1
    first = second = 0
    for a in range(degree + 1):
        weight = (-1) ** a * comb(degree, a)
        change = 2 * (shift - a) + energy(right)
        first += weight * matrix_entry(
            left, right, output, source, energy(source) + change
        )
        second += weight * matrix_entry(
            right, left, output, source, energy(source) - change
        )
    return first, second


def main():
    fields = tuple(state for state in states_through(FIELD_LIMIT) if state)
    external = states_through(EXTERNAL_LIMIT)
    pairs = Counter()
    checked = Counter()
    mismatches = Counter()
    for left, right in product(fields, repeat=2):
        m = len(left)
        if len(right) != m:
            continue
        pairs[m] += 1
        minor = target(left, right)
        for shift, output, source in product(SHIFTS, external, external):
            if energy(output) != energy(source):
                continue
            first, second = products(left, right, output, source, shift)
            expected = minor if output == source else 0
            signed_second = (-1) ** (m * m) * second
            if first - signed_second != expected:
                raise ValueError(
                    "Crossing identity failed",
                    left, right, shift, output, source,
                    first - signed_second, expected,
                )
            checked[m] += 1
            # Negative control. Reverse the sign of the second product only.
            if first + signed_second != expected:
                mismatches[m] += 1

    if (
        dict(pairs) != {1: 36, 2: 36, 3: 4}
        or dict(checked) != {1: 3564, 2: 3564, 3: 396}
        or dict(mismatches) != {1: 1693, 2: 2943, 3: 343}
    ):
        raise ValueError("Unexpected coverage or control", pairs, checked, mismatches)

    print("m  field_pairs  checked_entries  reversed_sign_failures")
    for m in sorted(pairs):
        print(m, pairs[m], checked[m], mismatches[m], sep="  ")
    print("Verified entries", sum(checked.values()))
    print("Reversed-sign failures", sum(mismatches.values()))


if __name__ == "__main__":
    main()
