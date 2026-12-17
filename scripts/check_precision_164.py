"""Arithmetic examples for the period, counting and gluing arguments of
the sums and products paper. Standard library, Python 3.11 or later.
The examples supply no assumption to the mathematical argument.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, floor, prod


def require(test, data):
    if not test:
        raise ArithmeticError(data)


def binomial(x, j):
    return Q(prod(x - i for i in range(j)), factorial(j))


def evaluate(coefficients, n):
    return sum(c * binomial(n, j) for j, c in enumerate(coefficients))


def interpolate(fn, degree):
    row = [fn(n) for n in range(degree + 1)]
    result = []
    while row:
        result.append(row[0])
        row = [b - a for a, b in zip(row, row[1:])]
    return tuple(result)


def multiply(a, b):
    x, y, z = a
    u, v, w = b
    return (x + u, y + v, z + w + x * v)


def inverse(a):
    x, y, z = a
    return (-x, -y, x * y - z)


def in_lattice(a):
    return all(value.denominator == 1 for value in a)


def reduce_orbit(coefficients):
    # y first, then x, then z.  Multiplication is on the right.
    x, y, z = coefficients
    delta_y = tuple(-floor(c) for c in y)
    corrected_z = interpolate(
        lambda n: evaluate(z, n) + evaluate(x, n) * evaluate(delta_y, n),
        2,
    )
    return tuple(tuple(c - floor(c) for c in row) for row in (x, y, corrected_z))


def at(coefficients, n):
    return tuple(evaluate(row, n) for row in coefficients)


def check_orbits():
    tested = samples = 0
    for a, b, c, d in product((Q(-11, 3), Q(-2), Q(1, 2), Q(17, 5)), repeat=4):
        data = ((a, b), (c, d), (a * d, b - c, a * b + c * d))
        reduced = reduce_orbit(data)
        require(all(0 <= x < 1 for row in reduced for x in row), data)
        tested += 1
        for n in (-29, -9, -2, -1, 0, 1, 2, 8, 23):
            before, after = at(data, n), at(reduced, n)
            require(in_lattice(multiply(inverse(before), after)), (n, data))
            samples += 1
    before, after = (Q(1, 2), 1, 0), (Q(1, 2), 0, 0)
    bad = multiply(inverse(before), after)
    require(bad == (0, -1, Q(1, 2)) and not in_lattice(bad), bad)
    print(f"orbits={tested}, integer samples={samples}, independent rounding rejected")


def check_periods():
    tested = samples = 0
    for p, b, r in product((3, 5, 7, 11, 13), (1, 2, 3), range(1, 9)):
        if p <= r + 1:
            continue
        m = p ** b
        period = m ** (r + 1)
        factor = binomial(Q(-1, m), r)
        require(factor.denominator == m ** r, (p, b, r, factor))
        require((Q(period // p, m) * factor).denominator > 1, (p, b, r))
        for x in (-3 * m - 1, -1, 0, 1, 3, 2 * m + 1):
            for j in range(r + 1):
                test = Q(period, m) * binomial(Q(-x, m), j)
                require(test.denominator == 1, (p, b, r, x, j, test))
                samples += 1
        tested += 1
    # At P=2, r=2 the factorial is no longer a unit.
    bad = 4 * binomial(Q(-1, 2), 2)
    require(bad == Q(3, 2), bad)
    print(f"period cases={tested}, evaluation samples={samples}, "
          f"shorter periods rejected={tested}, excluded prime gives {bad}")


def check_counts():
    # Solve the successive congruences for weights 1,1,2. Then compare
    # entire paths in the right quotient, after reducing each value.
    counts = []
    for m in (1, 2, 3, 4, 5, 7):
        seen, extra = set(), False
        for a, b, j, k in product(range(m), repeat=4):
            c2 = (Q(a*b, m*m) + Q(j, m)) % 1
            c1 = ((k - comb(m, 2)*c2)/m) % 1
            require((m*c2-Q(a*b, m)) % 1 == (m*c1+comb(m, 2)*c2) % 1 == 0, (m, c1, c2))
            extra |= bool((m*m*c1) % 1 or (m*m*c2) % 1)

            def rep(n):
                x, y, z = Q(a*n, m), Q(b*n, m), n*c1+n*(n-1)//2*c2
                return x % 1, y % 1, (z-x*(y//1)) % 1

            path = tuple(map(rep, range(m)))
            require(all(rep(n) == path[n % m] for n in range(-m, m+1)), (m, path))
            seen.add(path)
        require(len(seen) == m**4 and extra == (m % 2 == 0), (m, len(seen), extra))
        counts.append((m, len(seen), extra))
    print('Heisenberg paths (m, count, extra denominator):', counts)


def check_gluing():
    total = wrong = 0
    for m, k in ((2, 1), (2, 2), (2, 3), (3, 2)):
        H = range(m)
        grid = list(product(H, repeat=k))
        bits = list(product((0, 1), repeat=k))

        def change(z, i, b):
            return z[:i]+(b % m,)+z[i+1:]

        def pred(x, h, z):
            # Formal linear combination of entries of rho with integer signs.
            e = Counter()
            for a in bits:
                v = tuple(j*d for j, d in zip(a, h))
                key = ((x+sum(v)) % m, tuple((p-u) % m for p, u in zip(z, v)))
                e[key] += (-1)**sum(a)
            return e

        for x, h, z, i, v in product(H, grid, grid, range(k), H):
            diff = pred(x, h, z)
            diff.subtract(pred(x, change(h, i, v), z))
            root = (x+h[i]) % m
            other = change(h, i, v-h[i])
            bad = diff.copy()
            bad.update(pred(root, other, z))
            wrong += int(any(bad.values()))
            diff.update(pred(root, other, change(z, i, z[i]-h[i])))
            require(not any(diff.values()), (m, k, x, h, z, i, v))
            total += 1
    require(total == 2370 and wrong > 0, (total, wrong))
    print('Formal gluing identities', total, 'failures without offset correction', wrong)


def check_constants():
    for k in range(1, 1001):
        theta = Q(1, 2**(3*k+4))
        eta = 2**(k+1)*theta
        B = 2**k * (42*k**2 + 254*k**2 * 2**k * (2+k/theta))
        E = 1 + 2**k * (1+8*2**k)*B
        xi = theta/(2*B)
        e = 254*k**2*xi
        require(6*k*2**k*theta < Q(1, 2) and 2*k*4**k*theta <= Q(1, 16), k)
        require(k*e/theta <= theta, k)
        require(2**(k+1)*k*eta < Q(1, 2), k)
        require(max(2**(k+1), 2**k+1)*theta < Q(1, 2**(2*k)), k)
        require(8*k+2*k*(16*k+1) <= 42*k**2, k)
        require(2*(1+3*42*k**2) <= 254*k**2, k)
        require(E < 50000*k**3*2**(7*k), k)
    print("cocycle inequalities checked for 1 <= k <= 1000")


if __name__ == "__main__":
    check_orbits()
    check_periods()
    check_counts()
    check_gluing()
    check_constants()
