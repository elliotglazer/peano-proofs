"""Optional finite diagnostics for the coefficient supplement. No floating point."""
from fractions import Fraction as F
from math import comb, factorial
import platform


def check(value):
    if not value:
        raise ArithmeticError("finite diagnostic failed")


def positions(entries):
    data = []
    for row, z in enumerate(entries):
        for j in range(abs(z).bit_length()):
            if (abs(z) >> j) & 1:
                data.append((row, j, 1 if z > 0 else -1))
    return data


def graph(entries, wrong_order=False, wrong_signs=False):
    data = positions(entries)
    n = 1 << len(data)
    diag = [1 << sum(exponent for j, (_, exponent, _) in enumerate(data)
                      if mask & (1 << j)) for mask in range(n)]

    def operator(creation, row, vector):
        result = [F(0)] * n
        for mask, value in enumerate(vector):
            if not value:
                continue
            for j, (owner, _, sign) in enumerate(data):
                bit = 1 << j
                if owner != row or bool(mask & bit) == creation:
                    continue
                factor = 1 if creation else sign
                if bin(mask & (bit - 1)).count("1") % 2 and not wrong_signs:
                    factor = -factor
                result[mask ^ bit] += factor * value
        return result

    def scale(vector, invert):
        return [(x / c if invert else x * c) for x, c in zip(vector, diag)]

    checks = 0
    for S in range(n):
        units = [F(i == S) for i in range(n)]
        for i, coefficient in enumerate(entries):
            # One column of the two compositions. Compare *every* other subset.
            A = scale(units, not wrong_order)
            B = scale(operator(True, i, A), wrong_order)
            C = scale(operator(False, i, units), not wrong_order)
            D = scale(operator(True, i, C), wrong_order)
            y = operator(False, i, B)
            for h in range(n):
                check(y[h] + D[h] == coefficient * units[h])
                checks += 1
    return checks


def jets():
    # The linearized log times polynomial solves y0-y when u=1,u'=y0.
    tests = 0
    for p in range(-5, 7):
        y = F(2) ** p
        for m in range(1, 9):
            def multiply(x, z):
                return [sum(x[h] * z[j-h] for h in range(j+1)) for j in range(m)]

            log = [F(0)] + [F((-1) ** (j-1), j) / y**j for j in range(1, m)]
            solution = [F(0)] * m
            power = [F(1)] + [F(0)] * (m-1)
            for j in range(m):
                solution = [a + y*b/factorial(j+1) for a,b in zip(solution, power)]
                power = multiply(power, log)
            # Translate the Taylor polynomial in y-y0 to powers of y.
            raw = [sum(comb(j,h) * (-y)**(j-h) * solution[j] for j in range(h,m))
                   for h in range(m)]
            back = [sum(comb(j,h) * y**(j-h) * raw[j] for j in range(h,m))
                    for h in range(m)]
            check(back == solution)
            correction = multiply(back, log)
            for l in range(1, m+1):
                check(correction[:l] == [F(j == 1) for j in range(l)])
                tests += 1
    return tests


if __name__ == "__main__":
    print("Python", platform.python_version())
    entries = [(1,), (-1,), (0, 0), (1, 2, 4, -8, 0),
               (7, -2, 5), (-13, 0, 3), (0, 6, -6)]
    print("subset matrix entries checked", sum(graph(z) for z in entries))
    for flags, label in [((True, False), "inverted diagonal"),
                         ((False, True), "unsigned exterior basis")]:
        try:
            graph((3, -1), *flags)
        except ArithmeticError:
            print("rejected", label)
        else:
            raise ArithmeticError("negative test did not fail")
    print("jet truncations checked", jets())

