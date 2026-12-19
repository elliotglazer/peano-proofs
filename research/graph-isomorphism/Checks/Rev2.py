"""Reproduce the supplementary integer examples of Notes/G2.md.

Run python -B -X utf8 Checks/Rev2.py from the graph-isomorphism directory.
The input is the mathematical ranges below. No dependencies or other files.
"""
from math import comb, factorial


def check(test, detail):
    if not test:
        raise ArithmeticError(detail)


def ell(n):
    return n.bit_length() - 1


def fallback(m, k):
    h = min(k, m - k)
    return m + 2 <= (h + 1) ** 2


def product_bound():
    first = second = checked = 0
    for m in range(2, 201):
        order = factorial(m)
        for k in range(1, m // 2 + 1):
            check(fallback(m, k) == fallback(m, m - k), (m, k))
            if not fallback(m, k):
                continue
            x = comb(m, k)
            check(order <= x ** (8 * k), (m, k, "factorial"))
            if k ** 4 <= m ** 3:
                first += 1
            else:
                check(order <= x ** (2 * k), (m, k, "second branch"))
                second += 1
            for r in range(1, 5):
                check(8 * k + r <= 9 * ell(x ** r), (m, k, r, "exponent"))
                checked += 1
    print(f"Product bound: first branch {first}, second {second}, exponent tests {checked}")
    for s, order in [(11, 7920), (12, 95040), (23, 10200960), (24, 244823040)]:
        limit = s ** (2 * ell(s) - 1)
        check(order <= limit, (s, order, limit))
        print(f"Mathieu degree {s}: {order} <= {limit}")


def valuation(x, p):
    check(x > 0 and p >= 2, (x, p))
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def affine_bound():
    counts = {2: 0, 3: 0}
    for p in (2, 3, 5, 7, 11, 13, 17, 31, 127, 257):
        prime = 3 if p == 2 else 2
        v = 0
        for i in range(1, 129):
            add = valuation(p ** i - 1, prime)
            v += add
            if p == 2:
                expected = 0 if i % 2 else 1 + valuation(i // 2, 3)
                check(add == expected and v <= i, (p, i, v))
            else:
                check(add <= ell(p + 1) + valuation(i, 2), (p, i, add))
                check(2 ** v <= (2 * (p + 1)) ** i, (p, i, v))
            counts[prime] += 1
    print(f"Affine valuations: {counts[2]} at 2 and {counts[3]} at 3")


def negative_cases():
    # The action on complements of letters is natural. A test on k alone
    # wrongly declares a fallback although the order exceeds the dispatcher cap.
    h = 21
    m = 2 ** h
    k = m - 1
    check(m + 2 <= (k + 1) ** 2 and not fallback(m, k), "complement test")
    # Compare just the binary exponents in (m/2)^(m/2) and m^(24953*h).
    lower, cap = (h - 1) * (m // 2), 24953 * h * h
    check(lower > cap, "order lower bound")
    print(f"Rejected raw subset-size test at m=2^{h}: {lower} > {cap}")

    # Sending a changed coordinate j to sigma(j) requires sigma inverse
    # as the subscript read by an output coordinate.
    sigma = (1, 2, 0)
    point = (0, 1, 2)
    out = tuple(point[sigma.index(i)] for i in range(3))
    wrong = tuple(point[sigma[i]] for i in range(3))
    check(all(out[sigma[j]] == point[j] for j in range(3)), "coordinate read")
    check(any(wrong[sigma[j]] != point[j] for j in range(3)), "wrong coordinate read")
    print(f"Three directions: accepted {out}, rejected {wrong}")


if __name__ == "__main__":
    product_bound()
    affine_bound()
    negative_cases()
