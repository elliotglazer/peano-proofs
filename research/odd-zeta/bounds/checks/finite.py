"""Optional, deterministic sanity checks. No claims rely on these tests."""
from itertools import product
from math import comb, factorial, prod


def v2(n):
    if not n:
        raise ValueError("zero has no finite valuation")
    return (abs(n) & -abs(n)).bit_length() - 1


def require(ok):
    if not ok:
        raise ValueError("failed diagnostic")


def determinant(matrix):
    """Fraction-free elimination on a fresh integer matrix."""
    a = [list(row) for row in matrix]
    sign, divisor = 1, 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            row = next((j for j in range(k + 1, len(a)) if a[j][k]), None)
            if row is None:
                return 0
            a[row], a[k] = a[k], a[row]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                quotient, residue = divmod(
                    a[k][k] * a[i][j] - a[i][k] * a[k][j], divisor
                )
                require(not residue)
                a[i][j] = quotient
        divisor = a[k][k]
    return sign * a[-1][-1]


def conjugation():
    tested, wrong_sign_rejected, bad_center_rejected = 0, 0, 0
    # Independent delta inputs, one per column of each linear array.
    for N in (4, 8, 16):
        for u, m, n in product(range(1, 2 * N, 2), range(-3, 4), (3, 5, 7)):
            perm = [(u * (2 * j + 1) // 2) % N for j in range(N)]
            weight = [(-2 * j - 1) ** n for j in range(N)]
            for t in range(N):
                # Delta winding B(t)=1. No root translation.
                require((weight[perm[t]] - u**n * weight[t]) % N == 0)
                bad_center_rejected += int(
                    ((-2 * perm[t]) ** n - u**n * (-2 * t) ** n) % N != 0
                )
                # Delta root cocycle c(t)=1. No initial winding label.
                shift = weight[(t - u * m) % N] - weight[t]
                formula = sum(
                    comb(n, j) * (2 * u * m) ** j * (-2 * t - 1) ** (n - j)
                    for j in range(1, n + 1)
                )
                require((shift - formula) % N == 0)
                wrong_sign_rejected += int((shift + formula) % N != 0)
                tested += 1
    require(wrong_sign_rejected > 0 and bad_center_rejected > 0)
    print("finite moment basis tests", tested)
    print("rejections, wrong shift sign", wrong_sign_rejected)
    print("rejections, omitted centering", bad_center_rejected)


def witness():
    # Every small formal Kummer vector with the required product character.
    # The test makes no assertion of Galois realizability of a given vector.
    tested = 0
    for c in product(range(4), repeat=8):
        if sum(c) % 4 != 2:
            continue
        for n in range(3, 18, 2):
            val = 2 * n * sum(x * (-2 * j - 1) ** (n - 1) for j, x in enumerate(c))
            require(v2(val) == 2)
        tested += 1
    print("formal witnesses, eight odd weights", tested)
    for k in range(1, 9):
        ns = tuple(range(3, 2 * k + 2, 2))
        matrix = [[4 * n * 5 ** (i * n) for n in ns] for i in range(k)]
        observed = v2(determinant(matrix))
        expected = 2 * k + sum(2 + v2(b - a) for a in ns for b in ns if a < b)
        require(observed == expected <= 2 * k + 3 * k**3)
        if k > 1:
            matrix[-1] = matrix[0]
            require(determinant(matrix) == 0)
        print("Vandermonde k and valuation", k, observed)


def interpolation():
    for k, d in ((0, 7), (1, 6), (2, 5), (2, 7), (3, 7)):
        ns = (1,) + tuple(range(3, 2 * k + 2, 2))
        powers = [j for j in product(range(d + 1), repeat=k + 1)
                  if sum(a * b for a, b in zip(j, ns)) <= d]
        u0 = 2 * k + 3 * k**3
        step = 2**u0
        # Vary every origin with the first coordinate, including across weights.
        points = [(2 * i + 1,) + tuple((n + i)**2 + step * b
                                      for n, b in zip(ns[1:], j))
                  for i, *j in powers]
        matrix = [[prod(t**a for t, a in zip(point, exp)) for exp in powers]
                  for point in points]
        expected = prod(
            2**i * factorial(i) * prod(step**a * factorial(a) for a in j)
            for i, *j in powers
        )
        actual = determinant(matrix)
        require(actual == expected)
        ell = (4 * (d + 1) - 1).bit_length()
        bound = len(powers) * d * (k * (u0 + d.bit_length()) + ell)
        require(v2(actual) <= bound)
        print("interpolation k,d,rank,valuation,bound",
              k, d, len(powers), v2(actual), bound)


if __name__ == "__main__":
    conjugation()
    witness()
    interpolation()

