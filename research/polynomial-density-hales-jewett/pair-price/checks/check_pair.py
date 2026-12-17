"""Finite diagnostics for px:finite, px:rectangle, px:rows, px:selected.
Python 3.9 standard library. All complex arithmetic below is on Gaussian
integers smaller in modulus than 2**30 and exact as binary64 pairs.
The remaining arithmetic uses integers and pairs of integers (Fraction).
"""
from fractions import Fraction as F
from itertools import product

U = (1, -1, 1j, -1j)


def require(ok):
    if not ok:
        raise ArithmeticError("pair diagnostic failed")


def povm():
    # Matrix and reading coordinates in the order 00,01,10,11.  Matrices
    # recorded in units of 1/8, with the two basis outcomes last.
    effects = [(1, z.conjugate(), z, 1) for z in U]
    readings = [(0, 4 * z, 4 * z.conjugate(), 0) for z in U]
    effects += [(4, 0, 0, 0), (0, 0, 0, 4)]
    readings += effects[-2:]
    require([sum(a[i] for a in effects) for i in range(4)] == [8, 0, 0, 8])
    for i, j in product(range(4), repeat=2):
        require(sum(a[i] * b[j] for a, b in zip(effects, readings))
                == 16 * (i == j))
    # Reversing the reading convention fails on the 01 slot.
    require(sum(a[1] * b[2] for a, b in zip(effects, readings)) == 0)
    print("px:finite 6 effects, 16 entry contractions, conjugate reversal rejected")


def rectangle():
    # Two copies per side. Counters retain exact powers of four.
    bits = list(product(range(2), repeat=2))
    differences = [tuple(a - b for a, b in zip(x, y))
                   for x, y in product(bits, repeat=2)]
    tested = 0
    zero_error = 0
    for phases in product(U, repeat=4):
        def weight(x, y):
            w = 1
            for i, j in product(range(2), repeat=2):
                if x[i] * y[j] == 1:
                    w *= phases[2 * i + j]
                if x[i] * y[j] == -1:
                    w *= phases[2 * i + j].conjugate()
            return w

        signed = sum(weight(x, y) for x, y in product(differences, repeat=2))
        require(signed.imag == 0 and 0 <= signed.real <= 256)
        r = [[weight(x, y) for y in bits] for x in bits]
        gram = sum(sum((z * w.conjugate() for z, w in zip(row, other)), 0)
                   * sum((z.conjugate() * w for z, w in zip(row, other)), 0)
                   for row, other in product(r, repeat=2))
        require(gram == signed)
        for masks in product((1, -1), repeat=8):
            h = sum(masks[i] * masks[4 + j] * r[i][j]
                    for i, j in product(range(4), repeat=2))
            lhs = (h.conjugate() * h).real ** 2
            # (|h|/16)^4 <= signed/256
            require(lhs <= 256 * signed.real)
            zero_error += (lhs == 256 * signed.real)
            tested += 1
    print(f"px:rectangle {tested} masked phase inequalities, {zero_error} equalities")


def walk():
    checked = 0
    for d in range(1, 13):
        # Uniform generator-or-zero raw law on Z/d. Each increment chooses
        # a single x, then takes (epsilon-epsilon') x. Denominator 8.
        steps = [(b - c) * x for b, c, x in product(range(2), repeat=3)]
        counts = [0] * d
        counts[0] = 1
        old = F(1)
        for depth in range(1, 41):
            counts = [sum(counts[(y - v) % d] for v in steps)
                      for y in range(d)]
            require(sum(counts) == 8 ** depth)
            new = F(counts[0], 8 ** depth)
            require(F(1, d) <= new <= old)
            old = new
            checked += 1
    # In Z/2 the difference of two independent lazy draws from uniform rows
    # has return probability 10/16. A single repeated row gives 12/16.
    wrong = sum((b * x - c * y) % 2 == 0
                for b, c, x, y in product(range(2), repeat=4))
    right = 2 * sum((b - c) * x % 2 == 0
                    for b, c, x in product(range(2), repeat=3))
    require((wrong, right) == (10, 12))
    print(f"px:rows {checked} return inequalities, repeated-row 12/16 vs 10/16")


def select():
    checked = 0
    for d in range(1, 7):
        for cap in range(d, 14):
            cs = [F(1)]
            for ell in range(1, cap + 1):
                if ell == d:
                    continue
                z = 1 / (F(1, d) - F(1, ell))
                cs = [z * (a - b / ell) for a, b in
                      zip([F(0)] + cs, cs + [F(0)])]
            size = sum(map(abs, cs))
            for m in range(1, 30):
                x = F(1, m)
                value = sum(a * x ** i for i, a in enumerate(cs))
                for j in (1, 3, 9):
                    delta = abs((d * x) ** j * value - int(d == m))
                    require(delta <= size * F(d, cap + 1) ** j)
                    if m <= cap:
                        require(delta == 0)
                    checked += 1
    print(f"px:selected {checked} spectral interpolation checks")


if __name__ == "__main__":
    povm()
    rectangle()
    walk()
    select()
