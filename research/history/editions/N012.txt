"""Exact finite checks for the inverse theorem in the sums and products paper.

Run with Python 3.10 or later. The calculations use only integers and rational
numbers. They test finite instances of the identities, not the general theorem.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

Number = int | Fraction
Point = tuple[Number, Number, Number]
Subgroup = tuple[int, ...]

# Fixed independently of the loops, including checks nested inside each case.
EXPECTED = {
    "moduli": 5,
    "periods": 199,
    "inverse denominator checks": 398,
    "Heisenberg return identities": 2_388,
    "isolation targets": 1_023,
    "isolation directions": 4_607,
    "other vertices": 78_048,
    "face intersections": 8_569,
    "loss orders": 100,
    "loss bounds": 400,
    "box averages": 1_944,
    "boxes": 75_168,
    "subgroup comparisons": 162,
    "correction roots": 67,
    "correction cubes": 300_763,
    "correction disagreements": 17_292,
    "basis tables": 258,
    "face eliminations": 3_186,
    "normal-form face sums": 7_966,
    "signed summands": 36_084,
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def multiply(left: Point, right: Point) -> Point:
    """Heisenberg multiplication in upper triangular matrix coordinates."""
    x, y, z = left
    a, b, c = right
    return x + a, y + b, z + c + x * b


def inverse(point: Point) -> Point:
    x, y, z = point
    return -x, -y, x * y - z


def choose_two(x: Number) -> Fraction:
    return Fraction(x * (x - 1), 2)


def path(x: Number) -> Point:
    return x, x, choose_two(x)


def weight_two(point: Point) -> tuple[Number, ...]:
    x, y, z = point
    return 1, x, y, z, choose_two(x), x * y, choose_two(y)


def polynomial(x: Number) -> Point:
    return 3 * x + 2, 3 - x, 5 * choose_two(x) - 2 * x + 7


def defect(step: Number, base: Number) -> Point:
    return multiply(polynomial(base + step), inverse(polynomial(base)))


def check_periods(counts: Counter[str]) -> None:
    for prime, exponent in ((5, 1), (5, 2), (7, 1), (7, 2), (11, 1)):
        m = prime**exponent
        # A shift by m returns the same coset. Multiplication by m alone
        # still leaves denominator m in the inverse central coordinate.
        central = weight_two(inverse(path(Fraction(1, m))))[3]
        require((m * central).denominator == m, f"Central denominator at {m=}")
        counts["moduli"] += 1

        for t in range(-m, m + 1):
            u = Fraction(t, m)
            back = inverse(path(u))
            shift = multiply(back, path(u + 1))
            require(shift == (1, 1, 0), f"Right period at {m=}, {t=}")
            for power in (6, 2):
                cleared = (value * m**power for value in weight_two(back))
                require(
                    all(value.denominator == 1 for value in cleared),
                    f"Inverse evaluation at {m=}, {t=}, {power=}",
                )
                counts["inverse denominator checks"] += 1
            counts["periods"] += 1

            for y, z in product((-3, 0, 1, 4), (-2, 0, 3)):
                v = Fraction(y, m)
                context = f"{m=}, {t=}, {y=}, {z=}"
                joined = multiply(defect(u, z + v), defect(v, z))
                require(joined == defect(u + v, z), f"Return identity at {context}")
                integral = all(value.denominator == 1 for value in defect(t, z))
                require(integral, f"Lattice condition at {context}")
                counts["Heisenberg return identities"] += 1


def response(vertex: int, direction: tuple[int, int]) -> int:
    offset, mask = direction
    return offset + (mask & vertex).bit_count()


def check_isolation(counts: Counter[str]) -> None:
    """Encode sets of cube coordinates by their bit masks."""
    for k in range(1, 8):
        vertices = range(1 << k)
        full = (1 << k) - 1
        for r in range(k + 1):
            small = [v for v in vertices if v.bit_count() <= r]
            for target in small:
                # Coordinate tests handle smaller or equally large supports.
                # One cardinality test handles each remaining support size.
                directions = [(0, 1 << i) for i in range(k) if target & (1 << i)]
                directions += [(-j, full) for j in range(target.bit_count() + 1, r + 1)]
                context = f"{k=}, {r=}, {target=}"
                require(len(directions) == r, f"Direction count at {context}")
                for direction in directions:
                    moved = abs(response(target, direction))
                    require(0 < moved <= k, f"Target movement at {context}, {direction=}")
                    counts["isolation directions"] += 1
                for other in small:
                    if other != target:
                        fixed = any(response(other, d) == 0 for d in directions)
                        require(fixed, f"Unfixed vertex at {context}, {other=}")
                        counts["other vertices"] += 1
                counts["isolation targets"] += 1

            large = [v for v in vertices if v.bit_count() > r]
            faces = [v for v in vertices if v.bit_count() == k - r]
            for support, face in product(large, faces):
                require(
                    (support & face) != 0,
                    f"Disjoint supports at {k=}, {r=}, {support=}, {face=}",
                )
                counts["face intersections"] += 1


def check_loss_bounds(counts: Counter[str]) -> None:
    for n in range(1, 101):
        size = 2**n
        delta = Fraction(1, 2 ** (8 * n + 20))
        bad = (3 + size) * delta
        losses = (
            2 * size * n * bad,
            size**2 * (size + 1) * delta,
            (size**2 + size) * delta,
            (8 * n + 8) * size * delta,
        )
        for index, loss in enumerate(losses, start=1):
            require(loss < Fraction(1, 2), f"Loss {index} at {n=}")
            counts["loss bounds"] += 1
        counts["loss orders"] += 1


def box_average(
    values: tuple[int, ...], groups: tuple[Subgroup, ...], counts: Counter[str]
) -> Fraction:
    """Average the vertex product over a root and independent subgroup steps."""
    order = len(values)
    total = 0
    for root in range(order):
        for steps in product(*groups):
            vertices = [root]
            for step in steps:
                vertices += [v + step for v in vertices]
            total += prod(values[v % order] for v in vertices)
            counts["boxes"] += 1
    counts["box averages"] += 1
    return Fraction(total, order * prod(map(len, groups)))


def check_subgroups(counts: Counter[str]) -> None:
    distribution = (
        (Fraction(2, 7), (0,)),
        (Fraction(1, 7), (0, 2)),
        (Fraction(4, 7), (0, 1, 2, 3)),
    )
    for values in product((-1, 0, 1), repeat=4):
        for a in (1, 2):
            beta = sum(
                weight * box_average(values, (group,) * a, counts)
                for weight, group in distribution
            )
            combined = Fraction(0)
            for (p, left), (q, right) in product(distribution, repeat=2):
                # In Z/4 the subgroups are nested, so their sum is the larger.
                joined = max(left, right, key=len)
                steps = (left,) * (a - 1) + (right,) * (a - 1) + (joined,)
                combined += p * q * box_average(values, steps, counts)
            require(
                combined >= beta ** (2 ** (2 * a - 1)),
                f"Subgroup concatenation at {values=}, {a=}",
            )
            counts["subgroup comparisons"] += 1


def check_correction(counts: Counter[str]) -> None:
    """Recover an affine function modulo 67 after corrupting its value at zero."""
    p = 67

    def affine(x: int) -> int:
        return (5 * x + 4) % p

    def observed(x: int) -> int:
        return (affine(x) + int(x % p == 0)) % p

    for x in range(p):
        histogram = [0] * p
        for u, v in product(range(p), repeat=2):
            prediction = (observed(x + u) + observed(x + v) - observed(x + u + v)) % p
            histogram[prediction] += 1
            counts["correction cubes"] += 1
            if prediction != observed(x):
                counts["correction disagreements"] += 1
        require(2 * histogram[affine(x)] > p * p, f"Affine majority at {x=}")
        retained = 2 * histogram[observed(x)] >= p * p
        require(retained == (x != 0), f"Correction support at {x=}")
        counts["correction roots"] += 1

    require(
        16 * counts["correction disagreements"] < p**3,
        "The disagreement rate reached 1/16",
    )


def check_normalization(counts: Counter[str]) -> None:
    """Test the linear normalization on every coordinate basis vector."""
    for k in range(1, 6):
        vertices = range(1 << k)
        for r in range(k):
            faces = [v for v in vertices if v.bit_count() == k - r]
            for source in vertices:
                table = [int(v == source) for v in vertices]
                # Every proper subset has a smaller mask. Descending order
                # ensures that a removed coefficient cannot reappear.
                for mask in reversed(vertices):
                    if mask.bit_count() > r:
                        coefficient = table[mask]
                        for v in vertices:
                            if (v & mask) == v:
                                table[v] -= coefficient
                        counts["face eliminations"] += 1
                context = f"{k=}, {r=}, {source=}"
                reduced = all(table[v] == 0 for v in vertices if v.bit_count() > r)
                require(reduced, f"Normalization at {context}")
                counts["basis tables"] += 1

                for face in faces:
                    for base in vertices:
                        if base & face:
                            continue
                        total = 0
                        for v in vertices:
                            if (v & face) == v:
                                total += (-1) ** v.bit_count() * table[v | base]
                                counts["signed summands"] += 1
                        expected = 0
                        if (source & ~face) == base:
                            expected = (-1) ** (source & face).bit_count()
                        require(
                            total == expected,
                            f"Face sum at {context}, {face=}, {base=}",
                        )
                        counts["normal-form face sums"] += 1


def main() -> None:
    counts: Counter[str] = Counter()
    check_periods(counts)
    check_isolation(counts)
    check_loss_bounds(counts)
    check_subgroups(counts)
    check_correction(counts)
    check_normalization(counts)

    if dict(counts) != EXPECTED:
        differences = [
            f"{name} expected {EXPECTED.get(name, 0)}, got {counts[name]}"
            for name in sorted(EXPECTED.keys() | counts.keys())
            if counts[name] != EXPECTED.get(name)
        ]
        raise ValueError("Unexpected check totals\n" + "\n".join(differences))
    for name in EXPECTED:
        print(f"{name:32} {counts[name]:>8,}")


if __name__ == "__main__":
    main()
