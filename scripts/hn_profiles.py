"""Verify the three-distance example in Colour distributions on finite distance graphs.

All calculations are rational, including the two evaluations of the Taylor
polynomial. No numerical optimizer or approximation to pi is used.
"""

from fractions import Fraction as Q
from math import factorial

DISTANCES = (6, 7, 8)
WEIGHTS = (15, -14, 15)
MESH = 256
TERMS = 48
ERROR = Q(1, 10**16)
LIMIT = 3 * MESH


def require(condition, description):
    if not condition:
        raise ValueError(description)


def polynomial(z):
    """Horner evaluation and a separate calculation with integer coefficients."""
    require(type(z) is Q and abs(z) <= 24, "Taylor argument")
    value = Q(1)
    for j in range(TERMS, 0, -1):
        value = 1 - z * z * value / ((2 * j) * (2 * j + 1))
    a, b = z.as_integer_ratio()
    f = factorial(2 * TERMS + 1)
    numerator = sum(
        (-a * a) ** j * b ** (2 * (TERMS - j)) * (f // factorial(2 * j + 1))
        for j in range(TERMS + 1)
    )
    require(value == Q(numerator, f * b ** (2 * TERMS)), "Horner mismatch")
    return value


def test_nodes(values):
    require(len(values) == LIMIT + 1, "incomplete mesh")
    require(all(type(v) is Q for v in values), "inexact mesh")
    require(all(1000 * v > -2161 for v in values), "node lower bound")
    require(min(values) == values[164], "minimum index")


def analytic_bounds():
    require(Q(24**98, factorial(99)) < ERROR, "Taylor remainder")
    at_point = [polynomial(Q(13 * d, 20)) for d in DISTANCES]
    require(1000 * max(at_point) < -169, "vector assignment")
    require(-Q(169, 1000) + ERROR < -Q(1, 6), "vector margin")
    total = sum(WEIGHTS)
    absolute = sum(map(abs, WEIGHTS))
    require((total, absolute) == (16, 44), "normalization")
    tail = sum(Q(abs(w), 3 * d * total) for w, d in zip(WEIGHTS, DISTANCES))
    second = sum(Q(abs(w) * d**2, 3 * total) for w, d in zip(WEIGHTS, DISTANCES))
    cutoff = Q(169, 1250)
    require(tail == Q(17, 128) < cutoff, "tail")
    require(second == Q(1093, 24) < 46, "second derivative")
    cost = Q(2161, 16000) + Q(46, 8 * MESH**2) + ERROR * Q(absolute, total)
    require(cost < cutoff, "interpolation")
    separation = (Q(1, 7) - cutoff) * Q(total, absolute)
    require(separation == Q(134, 48125), "separation")
    print("Tail, curvature, strict separation:", tail, second, separation)
    return separation


def node_bounds():
    rows = [
        [polynomial(Q(d * i, MESH)) for d in DISTANCES]
        for i in range(LIMIT + 1)
    ]
    values = [sum(w * v for w, v in zip(WEIGHTS, row)) for row in rows]
    test_nodes(values)
    print("Grid points and minimum index:", len(values), values.index(min(values)))

    # Deliberate errors, including an all-positive score of the same total mass.
    positive = [
        sum(Q(16 * abs(w), 44) * v for w, v in zip(WEIGHTS, row)) for row in rows
    ]
    bad = list(values)
    bad[164] = -Q(2161, 1000)
    rounded = list(values)
    rounded[1] = 0.0
    cases = (
        (values[:-1], "incomplete mesh"),
        (bad, "node lower bound"),
        (rounded, "inexact mesh"),
        (positive, "node lower bound"),
        (values[::-1], "minimum index"),
    )
    for trial, reason in cases:
        try:
            test_nodes(trial)
        except ValueError as error:
            require(str(error) == reason, "unexpected rejection")
        else:
            raise ValueError("invalid trial passed")
    print("Rejected mesh controls:", len(cases))


def partial_sinh_bound(x):
    # Beyond degree 11 the ratio between terms is at most x^2 / (12*13).
    require(0 < x < 2, "sinh argument")
    return sum(x**j / factorial(j) for j in range(1, 11, 2)) + 2 * x**11 / factorial(11)


def selection(separation):
    t = 38
    u = 1024 * 4 * t**2
    s = 256 * t**2
    require(partial_sinh_bound(Q(7, 8)) < 1, "sine lifting")
    require(partial_sinh_bound(Q(11, 7)) < Q(7, 3), "symmetric test")
    require(Q(1, 64) + Q(2, 512**2) < Q(1, 60), "count correction")
    require(Q(9, 5) * (Q(11, 80) + Q(1, 60 * 16)) + Q(1, 2500 * 16) < Q(1, 4),
            "all palettes")
    root_error = Q(1, 10) + Q(1, 512) + Q(1, 60 * 16) + Q(1, 50)
    require(root_error < Q(1, 8), "Hellinger error")
    require(Q(3, 8192) + Q(1, 32768) < Q(1, 2500), "grid and polarization")
    sign_exponent = Q(498, 1000) * 149 * Q(11, 80)**2
    require(sign_exponent > Q(14, 10), "sign exponent")
    require(sum(Q(139, 100)**j / factorial(j) for j in range(9)) > 4, "log four")
    require(Q(1, 2) + Q(1, 600) * Q(400, 399) < Q(502, 1000), "Taylor bound")
    require(Q(21, 240) - 2 * (Q(1, 24) + Q(52, 100 * 24**2)) > Q(1, 500),
            "degree exponent")
    require(21 * 75 < 1600, "general degree")
    variance = sum(Q(w, 44)**2 for w in WEIGHTS)
    require(variance == Q(646, 1936), "quadratic test variance")
    exponent = 255 * (Q(7, 1280) - Q(51, 100) * variance / 64)
    require(exponent > Q(71, 100), "union bound")
    require(sum(Q(7, 10)**j / factorial(j) for j in range(5)) > 2, "log two")
    joint_error = Q(7, 3) * (Q(7, 160 * t) + Q(1, 60 * t**2)) + Q(3, 8 * u)
    require(joint_error < separation, "no strict gap")
    require(21 * s // 10 == 776294, "degree")
    print("Joint error and slack:", joint_error, separation - joint_error)
    print("Degree per distance:", 21 * s // 10)


if __name__ == "__main__":
    gap = analytic_bounds()
    node_bounds()
    selection(gap)
