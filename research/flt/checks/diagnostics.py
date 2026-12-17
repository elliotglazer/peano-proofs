"""Small exact diagnostics for the FLT article. No proof uses these checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def check(value, name):
    if not value:
        raise ArithmeticError(name)


def integer_checks():
    cubes = {pow(j, 3, 9) for j in range(9)}
    fifth = {pow(j, 5, 25) for j in range(25) if j % 5}
    check(cubes == {0, 1, 8}, "cubes modulo nine")
    check(fifth == {1, 7, 18, 24}, "unit fifth powers")
    check(all(sum(t) % 25 for t in product(fifth, repeat=3)), "fifth-power sum")
    print("Residues", sorted(cubes), sorted(fifth))
    # Finite grid for the two choices of simultaneous rounding.
    grid = tuple(F(j, 8) for j in range(5))
    worst = max(
        min(sum(t * t for t in x), sum((F(1, 2) - t) ** 2 for t in x))
        for x in product(grid, repeat=5)
    )
    check(worst <= F(5, 8), "rounding bound on grid")
    check(worst == 2*F(1, 2)**2 + F(1, 4)**2, "grid extremum")
    print("Squared rounding error on grid", worst)


def height_checks():
    r = F(27, 40)
    a, b = F(6, 7) / r, F(8, 7) / r
    check(1 < a < b < 2, "interval order")
    check(r * a == F(6, 7) == 2 - r * b, "breakpoints")
    check(F(6, 7) * (1/a - 1/b) + 2/b - 1 == 2*r - 1 == F(7, 20),
          "constant term")
    check(a*b/2 == F(24, 49) / r**2, "logarithm argument")
    diff = 3*24**4*40**8 - 4*49**4*27**8
    check(diff > 0 and (a*b/2)**4 > F(4, 3), "fourth powers")
    check(sum(F((-1)**j, 2*j+1) for j in range(8)) > F(3, 4),
          "lower sum in pi estimate")
    print("Breakpoints", a, b, "fourth-power difference", diff)
    # The same strict logarithmic margin fails for the other contact.
    check((F(12, 25) / r**2)**4 < F(4, 3), "negative test at five")
    print("Negative test at m = 5 rejected the logarithmic margin")


def is_prime(n):
    return n > 1 and all(n % i for i in range(2, n))


def failing_leaf(b, d, start):
    for p in range(start, d+1):
        if is_prime(p):
            for z in range(1, b+1):
                for x in range(1, z):
                    for y in range(x, z):
                        if x**p + y**p == z**p:
                            return p, x, y, z
    return None


def box_checks():
    check(failing_leaf(12, 11, 5) is None, "small finite test")
    leaf = failing_leaf(12, 11, 2)
    check(leaf == (2, 3, 4, 5), "negative test at exponent two")
    check(gcd(*leaf[1:]) == 1, "primitive witness")
    print("Small box passed, negative test gives", leaf)


if __name__ == "__main__":
    integer_checks()
    height_checks()
    box_checks()

