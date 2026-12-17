"""Finite checks of parity tensors and two lift conventions. Python 3.9+."""

from fractions import Fraction
from itertools import product
from math import comb, prod


POINTS = ((0, 0), (1, 0), (0, 1), (1, 1))
DIRECTIONS = ((1, 33), (1, -3), (1, 2), (-4, 1),
              (1, 0), (0, 1), (0, -1), (1, -1))

# Dimension, selected kinds, side, then the recorded counts
# (copies, checks, external slots, code dimension, planar sites, cuts).
CASES = (
    (1, (0,), 3, (3, 3, 0, 0, 1, 8)),
    (2, (0, 1), 2, (4, 7, 6, 3, 3, 20)),
    (3, (0, 1, 2), 2, (8, 19, 33, 22, 8, 44)),
    (4, (0, 3), 2, (16, 28, 24, 12, 10, 54)),
    (4, (0, 1, 2, 3), 2, (16, 47, 124, 93, 14, 66)),
    (3, (0, 1), 3, (27, 42, 30, 15, 12, 58)),
)


def check(actual, expected, where):
    """Keep checks active when Python is run with -O or -OO."""
    if actual != expected:
        raise AssertionError((where, actual, expected))


def rank(rows):
    """Rank over F_2, with each row represented by the bits of an integer."""
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length()
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis)


def box(d, kinds, side):
    """For each p in the lattice, map an internal kind i to its copy p-e_i."""
    copies = list(product(range(1, side + 1), repeat=d))
    checks = {}
    for j, q in enumerate(copies):
        for i in kinds:
            p = tuple(x + (i == k) for k, x in enumerate(q))
            checks.setdefault(p, {})[i] = j
    return copies, sorted(checks.items())


def projected(p):
    return tuple(sum(q * a for q, a in zip(p, axis))
                 for axis in zip(*POINTS))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def test_cuts():
    total = 0
    for d, kinds, side, expected in CASES:
        copies, checks = box(d, kinds, side)
        size, length, s = len(copies), len(checks), len(kinds)
        key = (d, kinds, side)
        rows, external = [], []
        # Each copy gets one bit. Each missing incidence gets a new output.
        for p, internal in checks:
            row = sum(1 << j for j in internal.values())
            for i in kinds:
                if i not in internal:
                    row |= 1 << (size + len(external))
                    external.append((p, i))
            rows.append(row)
        check(length, size - side**(d-s) + s * side**(d-1), key)
        check(len(external), s * (length - size), key)
        check(rank(rows), length, key)
        check(rank(row & ((1 << size) - 1) for row in rows), size, key)
        dim = size + len(external) - length
        check(dim, (s - 1) * (length - size), key)

        cuts = 0
        for direction in DIRECTIONS:
            heights = {p: dot(projected(p), direction) for p, _ in checks}
            shifts = {i: dot(POINTS[i], direction) for i in kinds}
            # Break ties by an infinitesimal displacement towards (1,33).
            # The cut itself uses the original strict inequality.
            ordered = sorted(kinds, key=lambda i: (shifts[i], dot(POINTS[i], (1, 33))))
            spans = []
            for q in copies:
                base = dot(projected(q), direction)
                spans.append((base + min(shifts.values()), base + max(shifts.values())))
            for r in sorted(set(heights.values())):
                high, low = [], []
                forward = reverse = 0
                for j, (p, i) in enumerate(external):
                    bit = 1 << (size + j)
                    if heights[p] > r:
                        high.append(bit)
                        forward += i != ordered[-1]
                        reverse += i != ordered[0]
                    else:
                        low.append(bit)
                high_dim = rank(rows + high) - length
                low_dim = rank(rows + low) - length
                crossings = sum(first <= r < last for first, last in spans)
                case = (key, direction, r)
                check(high_dim >= forward and low_dim >= dim - reverse, True, case)
                check(forward - reverse, crossings, case)
                check(high_dim + low_dim - dim, crossings, case)
                cuts += 1
        sites = len({projected(p) for p, _ in checks})
        check((size, length, len(external), dim, sites, cuts), expected, key)
        total += cuts
    check(total, 250, "cuts")
    print(f"Parity cuts passed {total} cases on {len(CASES)} boxes.")


def outputs_for_two_sites():
    """Linear map on all eight internal slots, before applying the diagonal."""
    _, checks = box(2, (0, 1), 2)
    out = []
    for x in range(256):
        y, j = 0, 0
        for _, internal in checks:
            parity = sum((x >> (2*q + i)) & 1 for i, q in internal.items()) % 2
            if len(internal) == 2:
                if parity:
                    y = None
                    break
            else:
                y |= parity << j
                j += 1
        # Direct check at (2,2) equates slots 2 and 5. The six boundary
        # outputs in lexicographic lattice order copy the following slots.
        reference = None
        if ((x >> 2) & 1) == ((x >> 5) & 1):
            reference = sum(((x >> i) & 1) << k
                            for k, i in enumerate((1, 3, 0, 7, 4, 6)))
        check(y, reference, ("incidence", x))
        out.append(y)
    return out


def test_flips_and_signs():
    out = outputs_for_two_sites()
    diagonal = [sum(3 << (2*j) for j in range(4) if w & (1 << j))
                for w in range(16)]
    code = {out[x] for x in diagonal if out[x] is not None}
    check(len(code), 8, "code size")
    check(all(a ^ b in code for a in code for b in code), True, "linear code")
    phase = [(-1)**bin(x).count("1") for x in range(256)]
    # Use pairs of integers so that complex sums and squared norms are exact.
    inputs = [(3*x - 5, x*x - 11) for x in range(256)]
    original = sum(a*a + b*b for a, b in inputs)
    total = choices = 0
    for flips in range(256):
        image = [(out[x ^ flips], x) for x in diagonal if out[x ^ flips] is not None]
        check((len(image), len(dict(image))), (8, 8), ("multiplicity", flips))
        shift = min(y for y, _ in image)
        recovered = {y ^ shift: x for y, x in image}
        check(set(recovered), code, ("translation", flips))
        check(all(recovered[a ^ b] ^ recovered[a] ^ recovered[b] == recovered[0]
                  for a in code for b in code), True, ("affine", flips))
        # In the descending sweep with kind 1 highest, slots 0,1,3 are free.
        by_free = {(y & 3) | ((y & 8) >> 1): x for y, x in recovered.items()}
        check(set(by_free), set(range(8)), ("free bits", flips))
        ordered_x = [by_free[z] for z in range(8)]
        terms = [(x, out[x ^ flips], a, b) for x, (a, b) in enumerate(inputs)
                 if out[x ^ flips] is not None]
        subtotal = 0
        for signs in range(256):
            # Restore the signed diagonal by a scalar and independent signs
            # on the three free output bits. These are isometries.
            values = [phase[signs & x] for x in ordered_x]
            constant = values[0]
            mask = sum(z for z in (1, 2, 4) if values[z] != constant)
            check(all(values[z] * constant * phase[mask & z] == 1 for z in range(8)),
                  True, ("sign correction", flips, signs))
            # On an arbitrary input sum into the raw outputs, before correction.
            real, imag = [0] * 64, [0] * 64
            for x, y, a, b in terms:
                multiplier = phase[signs & x]
                real[y] += multiplier * a
                imag[y] += multiplier * b
            subtotal += sum(a*a + b*b for a, b in zip(real, imag))
            choices += 1
        check(subtotal, 256 * sum(a*a + b*b for _, _, a, b in terms),
              ("cancellation", flips))
        total += subtotal
    ratio = Fraction(total, choices * original)
    check((choices, original, total, ratio),
          (65536, 217687216640, 7133174714859520, Fraction(1, 2)), "norms")
    print(f"Affine corrections passed all {choices} flip and sign pairs.")
    print(f"Squared norms gave input {original}, sum {total}, mean/input {ratio}.")


def test_lift_moments():
    """Toy row with identical unit input coefficients and centered lifts."""
    n = 8
    independent = Fraction(sum(sum(z)**2 for z in product((-1, 1), repeat=n)), 2**n)
    tied = Fraction(sum((n*z)**2 for z in (-1, 1)), 2)
    check((independent, tied), (n, n*n), "centered row")
    print(f"Row second moments gave {independent} independent and {tied} tied.")


def expansion(positive, subtracted, cutoff):
    """Expand L + (1 - L) on each chunk with a cap on differences."""
    k = len(positive)
    return sum(prod(1 - subtracted[j] if bit else positive[j]
                    for j, bit in enumerate(subset))
               for subset in product((0, 1), repeat=k) if sum(subset) <= cutoff)


def test_lift_reuse():
    """The two occurrences of a lifted map must use the same sample."""
    k, cutoff, u = 4, 1, Fraction(1, 16)
    bound = sum(comb(k, j) * u**j * (1 + u)**(k-j) for j in range(cutoff+1, k+1))
    check(bound, Fraction(1803, 65536), "tail bound")
    for draws in product((1-u, 1+u), repeat=k):
        full = expansion(draws, draws, k)
        kept = expansion(draws, draws, cutoff)
        check(full, 1, ("full expansion", draws))
        check(abs(kept - full) <= bound, True, ("truncation", draws))
    pos, sub = (1+u,) * k, (1-u,) * k
    wrong_full = expansion(pos, sub, k)
    wrong_kept = expansion(pos, sub, cutoff)
    check(wrong_full, (1 + 2*u)**k, "inconsistent expansion")
    check(wrong_kept, (1+u)**k + k*u*(1+u)**(k-1), "inconsistent truncation")
    check(wrong_kept - 1 > bound, True, "hostile lift control")
    print(f"Consistent lifts gave 1 on {2**k} choices, truncation error <= {bound}.")
    print(f"Inconsistent lifts gave {wrong_full} in full and {wrong_kept} truncated.")


if __name__ == "__main__":
    test_cuts()
    test_flips_and_signs()
    test_lift_moments()
    test_lift_reuse()
