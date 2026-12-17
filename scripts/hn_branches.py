"""Finite examples for BR, §§3, 4 and 8. All arithmetic is exact."""
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd


def check(value, label):
    if not value:
        raise ValueError(label)


def test_block(n, occupied):
    """Reach every required position by signed steps as in the proof of (14)."""
    u = min(occupied)
    steps = [s - u for s in occupied]
    length = max(steps)
    g = gcd(*steps)
    check(length > 0 and 0 <= u <= u + length < n, "block")
    paths = {0: []}
    queue = deque([0])
    while queue:
        a = queue.popleft()
        for step in steps:
            dst = (a + step) % length
            if dst not in paths:
                paths[dst] = paths[a] + [step]
                queue.append(dst)
    checked = 0
    for i in range(u % g, n, g):
        v = next(x for x in occupied if (x - i) % (2*g) == 0)
        goal = (i - v) // 2
        shifts = []
        a = 0
        for step in paths[goal % length]:
            shifts.append(step)
            a += step
            if a >= length:
                shifts.append(-length)
                a -= length
        shifts += [length if a < goal else -length] * (abs(goal - a) // length)
        check(len(shifts) <= 3*n, "path length")
        w = 0
        for step in shifts:
            x = v + 2*w - u + min(0, 2*step)
            check(max(abs(x), abs(x + abs(step))) <= 6*n, "indices")
            w += step
        check(v + 2*w == i, "endpoint")
        checked += 1
    return checked


def check_rotations(j):
    check(j >= 4 and j % 4 == 0, "quarter turns")
    points = []
    for a in range(j // 4):
        x = F(j*j - a*a, j*j + a*a)
        y = F(2*j*a, j*j + a*a)
        for _ in range(4):
            points.append((x, y))
            x, y = -y, x
    check(len(set(points)) == j and all(x*x + y*y == 1 for x, y in points), "rotations")
    differences = {(x-u, y-v) for x, y in points for u, v in points}
    checked = 0
    for (a, b), (c, d) in product(differences, repeat=2):
        determinant = a*d - b*c
        if determinant:
            check(abs(determinant) >= F(1, 16*j**8), "determinant")
            checked += 1
    return checked


def check_row(row):
    """Recover the first Walsh coefficients of Im product(1+i r_a e_a)."""
    check(sum(a*a for a in row) <= 1, "row norm")
    k = len(row)
    coefficients = [F(0)] * k
    for signs in product((1, -1), repeat=k):
        real, imag = F(1), F(0)
        for a, sign in zip(row, signs):
            real, imag = real - a*imag*sign, imag + a*real*sign
        check(abs(imag) < 2, "uniform bound")
        for i, sign in enumerate(signs):
            coefficients[i] += sign*imag
    check([v / 2**k for v in coefficients] == list(row), "Walsh coefficients")


def main():
    positions = 0
    for n in range(2, 13):
        for mask in range(1, 1 << n):
            if mask.bit_count() > 1:
                positions += test_block(n, [j for j in range(n) if (mask >> j) & 1])
    print("propagated residue positions", positions)
    pairs = sum(check_rotations(j) for j in (4, 8, 12, 16, 24))
    print("ordered nonparallel differences", pairs)
    rows = 0
    for k in range(1, 5):
        for row in product((F(0), F(1, 2), F(-1, 2), F(3, 4), F(-3, 4)), repeat=k):
            if sum(a*a for a in row) <= 1:
                check_row(row)
                rows += 1
    print("sign identities", rows)
    check((positions, pairs, rows) == (86449, 103744, 220), "coverage")
    check(F(96*101**2, 3200**2)*(1 + F(10, 512)) < F(1, 8), "short pairs")
    loss = F(101*301, 20000)*(1 + F(56, 512))*F(100, 99)*F(27, 511)
    check(loss + F(1024, 2**18)*(1 + F(36, 512)) < F(1, 8), "midpoints")
    check(2*16/F(5, 2)**6 < F(1, 4), "union")
    check(sum(F(1, j) for j in (16, 128, 8, 4, 32)) == F(61, 128), "aggregate error")
    for i in range(1, 2049):
        tau = F(1, 32*i)
        check(8*ceil(24/tau**2) <= 2**18*i*i, "degree")
    print("rational margins 4, degree ceilings 2048")


if __name__ == "__main__":
    main()
