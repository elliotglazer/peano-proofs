"""Exact checks for Vector colourings of Euclidean space at coalescing distances.

Python 3.11+, standard library. No data files, arguments, or floating point.
The table and scalar bounds are used in the article. Finite ranges of odd
dimensions test the symbolic formulae, whose general proofs are in the article.
"""

from fractions import Fraction as F
from math import prod


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def reject(label, operation, *args):
    """Check that the expected condition actually rejects the bad inputs."""
    try:
        operation(*args)
    except ArithmeticError as exc:
        if exc.args == (label,):
            return
        raise
    raise ArithmeticError("accepted bad case: " + label)


def partial(n, x, m):
    value = F(1)
    for j in range(m, 0, -1):
        value = 1 - value * F(x*x, 2*j*(2*j+n-2))
    term = total = F(1)
    for j in range(1, m+1):
        term *= F(-x*x, 2*j*(2*j+n-2))
        total += term
    check(value == total, "summation order")
    check(x*x < 2*m*(2*m+n-2), "decreasing tail")
    return value


def table_row(n, lo, hi):
    check(100*partial(n, 5, 10) < -lo, "first row")
    check(100*partial(n, 8, 13) > hi, "second row")


def check_graph_margin(exponent):
    # rho <= 2**34 theta, T >= 2**exponent / (h rho).
    check(F(2**34+4, 2**(exponent+2)) < F(1, 128), "finite graph")


def scalar_bounds():
    h = F(1, 2**24)
    check(2*F(1, 64)**3/(9*16**2*3) > F(1, 2**31), "energy loss")
    check((17*h)**2/2 < F(1, 2**33), "endpoint loss")
    check(16/(1-h) <= 17 and 8/(1-h) < 9, "frequency")
    check((8+F(1, 32))*h < F(1, 64), "arguments")
    check(F(1, 2**33)-F(2**10, 2**46) > F(1, 2**52), "far")
    check(h == F(1, 2**12)**2 and 2**46 * F(1, 2**12) == 2**34, "scale")
    check(F(21 * 150, 10) == 315, "graph degree")
    check_graph_margin(40)
    check(2**12*(1+4*2**6*19**2) < 2**30, "Sobolev")
    check(3**4+5**4*F(4, 3) < 2**18, "lattice")
    check(2**16*8*900 < 2**35, "cutoff")
    check(2*2*16*2**(48+35) < 2**90, "mass")


def derivative(coeffs):
    """Differentiate an ordinary polynomial in increasing degree order."""
    return [j*coeffs[j] for j in range(1, len(coeffs))]


def check_cutoff():
    # On the transition interval, u = |x|-1 and eta' = -140 u^3 (1-u)^3.
    coeffs = [F(1), F(0), F(0), F(0), F(-140, 4), F(420, 5),
              F(-420, 6), F(140, 7)]
    for order in range(4):
        check(coeffs[0] == int(order == 0) and sum(coeffs) == 0, "joint")
        check(sum(map(abs, coeffs)) <= 2**16, "derivative bound")
        coeffs = derivative(coeffs)


def check_shell_order(n, order):
    check(2*order > n, "summability")
    k = (n-1)//2
    available = k+1 if n % 2 else k+2
    check(order <= available, "required derivatives")


def diff(poly):
    """(a,b) at j denotes (a sin t + b cos t)/t**j."""
    out = [(0, 0)]*(len(poly)+1)
    for j, (a, b) in enumerate(poly):
        c, d = out[j]
        out[j] = c-b, d+a
        out[j+1] = -j*a, -j*b
    return out


def check_phase(poly, k, j, scale):
    check(not any(a or b for a, b in poly[:k]), "small inverse powers")
    a, b = [(0, 1), (-1, 0), (0, -1), (1, 0)][(j-k) % 4]
    check(poly[k] == (scale*a, scale*b), "phase")
    c, d = poly[k+1]
    check(a*c+b*d == 0, "next phase")


def odd_checks():
    y = [(0, 1)]
    count = 0
    for k in range(1, 13):
        # Pass from dimension 2k-1 to 2k+1.
        y = [(0, 0)] + [((1-2*k)*a, (1-2*k)*b) for a, b in diff(y)]
        scale = prod(range(1, 2*k, 2))
        z = y
        for j in range(k+3):
            check_phase(z, k, j, scale)
            z = diff(z)
            count += 1
        # All coefficients of Y'' + 2k Y'/t + Y must vanish.
        second = diff(diff(y))
        first = [(0, 0)] + diff(y)
        for row in zip(second, first, y+[(0, 0)]*2, strict=True):
            for a, b, c in zip(*row, strict=True):
                check(a + 2*k*b + c == 0, "radial equation")
        if k == 2:
            check(y == [(0, 0), (0, 0), (0, -3), (3, 0), (0, 0)], "dimension five")
    check(count == 114, "odd derivative count")
    return count


def main():
    for n, lo, hi in ((2, 17, 17), (3, 19, 12), (4, 13, 5)):
        table_row(n, lo, hi)
    scalar_bounds()
    check_cutoff()
    for n in range(2, 66):
        check_shell_order(n, n//2+1)
    count = odd_checks()

    reject("first row", table_row, 4, 14, 5)
    reject("decreasing tail", partial, 2, 8, 3)
    reject("finite graph", check_graph_margin, 39)
    reject("summability", check_shell_order, 4, 2)
    reject("required derivatives", check_shell_order, 5, 4)
    reject("phase", check_phase, [(0, 0), (-1, 0), (0, 0)], 1, 0, 1)

    print("multiplier entries 6, alternating tails 6, scalar bounds 12")
    print("cutoff orders 4, shell orders 64, radial equations 12")
    print(f"odd derivative pairs {count}, dimension-five formula 1, negative controls 6")


if __name__ == "__main__":
    main()
