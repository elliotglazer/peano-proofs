#!/usr/bin/env python3
"""Exact radial and matching checks for two finite tests in dimension three.

Only integer and rational arithmetic is used.  Python 3.11+, no dependencies.
Run without arguments, also under -O.  No check relies on assert.
"""

from fractions import Fraction as F
from math import factorial, isqrt, lcm
import sys


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def tetrahedron(side, weight):
    """Four vertices of a regular tetrahedron and the centre as mark."""
    require(side > 0 and weight > 0, "bad regular tetrahedron")
    return [(side**2, -6 * weight), (3 * side**2 / 8, 4 * weight)]


def pyramid(radius, height, mark, weight):
    """Equilateral base of circumradius radius, apex and mark on its axis."""
    require(radius > 0 and height > 0 and mark != height and weight > 0,
            "bad marked pyramid")
    return [(3 * radius**2, -3 * weight),
            (radius**2 + height**2, -3 * weight),
            ((mark - height)**2, weight),
            (radius**2 + mark**2, 3 * weight)]


def chain(step, links, weight):
    """One chain inequality on sites 0, step, ..., links*step."""
    require(step > 0 and links >= 2 and weight > 0, "bad chain")
    return [(step**2, links * weight), ((links * step)**2, -weight)]


def floor_scaled(value, scale=10**10):
    return (value.numerator * scale) // value.denominator


def mesh(constant, terms, end, mesh_den, order):
    """Signed lower Taylor sum at j / mesh_den, with j from zero to end*mesh_den."""
    require(mesh_den >= 1 and end >= 1 and order >= 2 and order % 2 == 0,
            "bad mesh")
    require(all(q > 0 and q * end**2 <= 2 * (order + 1) * (3 + 2 * order)
                for q, _ in terms), "bad alternating tail")
    # For the radial tail round each positive distance down in steps of 1/10000.
    tail = F(0)
    curvature = F(0)
    for q, weight in terms:
        lower = F(isqrt((10**8 * q.numerator) // q.denominator), 10**4)
        require(0 < lower and lower**2 <= q, "bad distance floor")
        tail += abs(weight) / lower
        curvature += abs(weight) * q / 3
    denom_q = lcm(*(q.denominator for q, _ in terms))
    denom_c = lcm(constant.denominator, *(w.denominator for _, w in terms))
    atoms = [(int(q * denom_q), int(w * denom_c)) for q, w in terms]
    base = denom_q * mesh_den**2
    scale = factorial(2 * order + 1) * base**order
    denom = denom_c * scale
    # For positive coefficients the lower sum stops at order-1.
    # For negative coefficients it includes the order term.
    coeff = []
    for i in range(order + 1):
        moment = sum(w * (-q)**i for q, w in atoms if i < order or w < 0)
        coeff.append(moment * scale)
        if i < order:
            scale, rem = divmod(scale, base * (2 * i + 2) * (2 * i + 3))
            require(rem == 0, "nonintegral mesh coefficient")
    require(scale == 1, "final scale")
    coeff[0] += int(constant * denom)
    coeff.reverse()
    best = None
    for j in range(end * mesh_den + 1):
        y = 0
        square = j * j
        for c in coeff:
            y = y * square + c
        if best is None or y < best:
            best, node = y, j
    low = F(best, denom)
    return node, low, constant - tail / end, low - curvature / (8 * mesh_den**2)


def transfer(k, degree, gap):
    """Check the strict matching hypothesis with a=12, epsilon=beta=10^-6."""
    alpha = gap * (k - 1) / k
    require(0 < alpha < 1, "bad normalized gap")
    a = 12
    eps = beta = F(1, 10**6)
    # exp(-a) < reciprocal of this polynomial. exp(a*beta) <= 1/(1-a*beta).
    e_lower = sum((F(a**j, factorial(j)) for j in range(61)), F(0))
    require(a * beta < 1, "bad exponential bound")
    factor = (1 - alpha * (1 - 1 / e_lower) + eps) / (1 - a * beta)
    require(0 < factor < 1, "bad transfer factor")
    rhs = k**2 * factor**degree
    require(rhs < 1, "insufficient degree")
    return floor_scaled(rhs)


def check(label, k, side, regular, second, grid, gap, degree, expected):
    r, b = F(side, 1000), F(regular, 10**6)
    terms = [(F(1), F(1))] + tetrahedron(r, b)
    total = (k + 2) * b / (k - 1)
    if label == "marks":
        radius, height, mark, amount = second
        c = F(amount, 10**6)
        terms += pyramid(F(radius, 1000), F(height, 1000), F(mark, 1000), c)
        total += (k + 2) * c / (k - 1)
    elif label == "line":
        for index, links, amount in second:
            c = F(amount, 10**6)
            terms += chain(F(index, 40), links, c)
            total += (links - 1) * c
    else:
        raise ValueError("unknown test")
    constant = F(1, k - 1) - total
    node, low, tail, interpolated = mesh(constant, terms, *grid)
    require(tail > gap, f"{label} k={k} tail")
    require(interpolated > gap, f"{label} k={k} interpolation")
    comparison = transfer(k, degree, gap)
    result = (node, floor_scaled(low), floor_scaled(tail),
              floor_scaled(interpolated), comparison)
    require(result == expected, f"{label} k={k} checksum")
    print(f"{label} k={k} D={degree} g={gap} j={node} "
          f"floor_L={result[1]} floor_tail={result[2]} "
          f"floor_mesh={result[3]} floor_transfer={result[4]}")


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Run without arguments.")
    check("marks", 5, 883, 22338, (550, 586, 335, 40648),
          (32, 128, 80), F(550, 10000), 72,
          (585, 550461283, 788955592, 550426362, 9802233329))
    check("marks", 6, 899, 42963, (578, 1045, 1162, 44353),
          (64, 128, 144), F(1659, 100000), 258,
          (585, 166009170, 239683343, 165963184, 9951749963))
    check("line", 5, 860, 2567,
          ((2, 6, 4268), (3, 8, 1687), (4, 6, 1477), (6, 4, 11668),
           (8, 3, 12698), (12, 2, 22699), (13, 2, 34040)),
          (128, 128, 192), F(6534, 100000), 60,
          (1422, 653592311, 657186109, 653565324, 9984164629))
    check("line", 6, 880, 47400,
          ((2, 8, 3084), (3, 6, 3309), (4, 4, 6073), (5, 3, 481),
           (6, 3, 572), (8, 2, 6405), (9, 2, 15281)),
          (128, 128, 192), F(2033, 100000), 210,
          (582, 203402580, 207207662, 203369919, 9980448489))


if __name__ == "__main__":
    main()
