"""Optional finite counterchecks for the contact section. No theorem depends on the output."""
from fractions import Fraction
from itertools import permutations, product
from math import comb, gcd


def order(value, prime):
    assert value != 0
    value = abs(value)
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def contacts():
    count = 0
    for bound in range(1, 8):
        for r in range(1, 4):
            for v in product(range(25), repeat=r):
                if max(v) == 0:
                    continue
                a = max(1, max(v) // bound)
                e = [j // a for j in v]
                assert max(e) <= 2 * bound and sum(e) > 0
                loss = sum(v) - 1 - a * (sum(e) - 1)
                assert 0 <= loss * bound <= (r + 1) * max(v)
                if a == 1:
                    assert loss == 0
                count += 1
    assert 1 + 1 - 1 > (1 - 1) + (1 - 1)
    print("Contact rounding profiles", count)
    rows = [(0, 1), (1, 0), (1, -1), (1, 3), (5, 7), (13, -5)]
    count = 0
    for x, y in product(range(-12, 13), range(1, 13)):
        vals = [a * x + b * y for a, b in rows]
        if gcd(x, y) != 1 or 0 in vals:
            continue
        for q in [2, 3, 5, 7, 11, 13]:
            v = [order(t, q) for t in vals]
            i = v.index(max(v))
            a, b = rows[i]
            for j, (c, d) in enumerate(rows):
                if i != j:
                    assert v[j] <= order(a * d - b * c, q)
            count += 1
    # The identity forms on the nonprimitive pair (3,3) fail the estimate at 3.
    pair = (3, 3)
    (a, b), (c, d) = (1, 0), (0, 1)
    vals = [a * pair[0] + b * pair[1], c * pair[0] + d * pair[1]]
    assert min(order(t, 3) for t in vals) > order(a * d - b * c, 3)
    print("Primitive pair and prime tests", count)


def moment_cases():
    count = 0
    for p, s, a in product([2, 3], [2, 3], [2, 3]):
        P = p ** (s - 1)
        D = a * P
        h = sum(Fraction(1, j) for j in range(1, s))
        t = D / h
        omega = t / (1 + t)
        cap = int(5 * D + 4 * t * t) + 1
        mean = var = Fraction(0)
        for j in range(1, s):
            w = p ** j
            q = omega ** (j * w)
            # Sum the masses as integers with the common denominator q.denominator ** cap.
            b, c = q.numerator, q.denominator
            denominator = c ** cap
            tail = denominator
            total = first = second = 0
            for i in range(cap + 1):
                next_tail = (tail // c) * b if i < cap else 0
                mass = tail - next_tail
                total += mass
                first += i * mass
                second += i * i * mass
                tail = next_tail
            assert total == denominator
            first, second = Fraction(first, denominator), Fraction(second, denominator)
            u = q / (1 - q)
            assert first == u * (1 - q ** cap)
            assert second <= 2 * u * u + u
            assert t / (j * w) - 1 <= u <= t / (j * w)
            mean += w * first
            var += w * w * (second - first * first)
        assert D - 3 * P <= mean <= D
        assert 0 <= var <= 6 * t * t
        count += 1
    print("Exact truncated moment examples", count)


def add(p, *polys):
    out = {}
    for poly in polys:
        for exponents, a in poly.items():
            out[exponents] = (out.get(exponents, 0) + a) % p
    return {e: a for e, a in out.items() if a}


def mul(p, *polys):
    out = {(0, 0): 1}
    for poly in polys:
        temp = {}
        for (i, j), a in out.items():
            for (k, l), b in poly.items():
                key = (i + k, j + l)
                temp[key] = (temp.get(key, 0) + a * b) % p
        out = {e: a for e, a in temp.items() if a}
    return out


def deriv_y(poly, p):
    return add(p, {(i, j - 1): j * a for (i, j), a in poly.items() if j})


def penultimate(poly, p):
    return add(p, {(i - 1, j): i * a for (i, j), a in poly.items() if i},
               mul(p, {(p - 1, 0): -1}, deriv_y(poly, p)))


def coefficient_det(polys, d, p):
    matrix = [[{(i, 0): a for (i, j), a in poly.items() if j == k}
               for k in range(d + 1)] for poly in polys]
    out = {}
    for perm in permutations(range(d + 1)):
        inv = sum(perm[i] > perm[j] for i in range(d + 1) for j in range(i + 1, d + 1))
        out = add(p, out, mul(p, {(0, 0): (-1) ** inv},
                              *(matrix[i][perm[i]] for i in range(d + 1))))
    return out


def elimination():
    checks = dets = 0
    for p in [2, 3, 5, 7]:
        for i, j in product(range(2 * p + 1), repeat=2):
            f = {(i, j): 1}
            g = f
            for _ in range(p):
                g = penultimate(g, p)
            assert g == deriv_y(f, p)
            checks += 1
        for d in range(min(5, p)):
            f = add(p, {(p + 1, d): 1},
                    {(i, j): 3 * i + 2 * j + 1 for i in range(3) for j in range(d + 1)})
            stack = [f]
            for _ in range(d):
                stack.append(penultimate(stack[-1], p))
            det = coefficient_det(stack, d, p)
            assert det
            assert max(i for i, _ in det) <= (d + 1) * max(i + p * j for i, j in f)
            dets += 1
        # At d=p the row determinant can fail immediately.
        assert penultimate({(0, p): 1}, p) == {}
    print("Penultimate derivative identities", checks)
    print("Nonzero last-slot determinants", dets)
    print("Rejected removal at degree p", 4)


def evaluate_x(poly, x, p):
    assert all(j == 0 for _, j in poly)
    return sum(a * x ** i for (i, _), a in poly.items()) % p


def correction():
    p = 7
    one, minus = {(0, 0): 1}, {(0, 0): -1}
    d, t = {(0, 0): 2, (1, 0): 1}, {(3, 0): 1}
    u = add(p, t, {(1, 0): 1}, one)
    quotient = add(p, {(1, 0): 1}, minus)
    f = mul(p, d, quotient)
    V = add(p, mul(p, u, f), t)
    multiplier = mul(p, d, u)
    A = {(i, j): a for (i, j), a in multiplier.items() if i < 3}
    C = {(i - 3, j): a for (i, j), a in multiplier.items() if i >= 3}
    assert A and C
    assert multiplier == add(p, A, mul(p, t, C))
    first = add(p, mul(p, d, V), mul(p, minus, A, f))
    second = mul(p, t, d, add(p, one, mul(p, C, quotient)))
    wrong = mul(p, t, d, add(p, one, mul(p, minus, C, quotient)))
    assert first == second
    assert evaluate_x(f, 1, p) == 0 and evaluate_x(first, 1, p) != 0
    assert evaluate_x(wrong, 2, p) != evaluate_x(first, 2, p)
    print("Correction identity and rejected wrong sign", 1)


def bezout_pair(a, b):
    old_r, r, old_x, x, old_y, y = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
        old_y, y = y, old_y - q * y
    return old_r, old_x, old_y


def bezout_list(parts):
    d, coeff = parts[0], [1]
    for a in parts[1:]:
        d, x, y = bezout_pair(d, a)
        coeff = [x * i for i in coeff] + [y]
    assert d == 1
    assert sum(a * b for a, b in zip(parts, coeff)) == 1
    return coeff


def complements(g, b):
    return [g[(i + 1) % 3] ** b[(i + 1) % 3] * g[(i + 2) % 3] ** b[(i + 2) % 3]
            for i in range(3)]


def lift():
    g = [10, 17, 9]
    x = 10 * 17 ** 2 * 9 ** 2
    b = [2, 0, 1]
    ex = [1, 2, 2]
    q = bezout_list(complements(g, b))
    wrong = count = 0
    for prime, s in product([7, 11, 13, 19], [2, 3]):
        modulus = prime ** s
        total = 1
        lifted = []
        for target in g:
            a = 1 + total * (((target - 1) * pow(total, -1, modulus)) % modulus)
            assert a % modulus == target % modulus and gcd(a, total) == 1
            assert 1 <= a <= total * modulus
            lifted.append(a)
            total *= a
        x1 = total ** 2 * ((x * pow(total ** 2, -1, modulus)) % modulus)
        for i in range(3):
            assert x1 % lifted[i] ** ex[i] == 0
            assert (x1 // lifted[i] ** ex[i] - x // g[i] ** ex[i]) % modulus == 0
        parts = complements(lifted, b)
        c = bezout_list(parts)
        q0 = [a % modulus for a in q]
        diff = 1 - sum(a * b for a, b in zip(parts, q0))
        assert diff % modulus == 0
        wrong += int(diff != 0)
        q1 = [a + diff * b for a, b in zip(q0, c)]
        assert sum(a * b for a, b in zip(parts, q1)) == 1
        assert all((a - b) % modulus == 0 for a, b in zip(q, q1))
        count += 1
    assert wrong > 0
    print("Simultaneous CRT and Bezout lifts", count)
    print("Uncorrected coefficient lifts failing exact equality", wrong)


def translate():
    coeff = [1, -2, 0, 3, 41, 7, -3, 1, 5, 11]
    def taylor(c, point, order):
        return sum(a * comb(i, order) * point ** (i - order)
                   for i, a in enumerate(c) if i >= order)
    J, j0 = 4, 2
    checks = 0
    for q, s, z, d in product([2, 3, 5, 7], [2, 3], [-1, 0, 3], [-2, 1]):
        small = z + d * q ** s
        mod = q ** (s * (J + 1 - j0))
        for alpha in range(j0 + 1):
            shifted = sum(taylor(coeff, small, i) * (comb(i, alpha) *
                          (z - small) ** (i - alpha) % mod) for i in range(alpha, J + 1))
            assert (shifted - taylor(coeff, z, alpha)) % mod == 0
            checks += 1
    # For X^5 at the helper 0, J=4 truncation loses the order-2
    # target coefficient 10 * 49^3, exactly divisible by 7^6.
    assert order(taylor([0] * 5 + [1], 49, 2), 7) == 6
    print("Truncated translation coefficients", checks)
    print("Rejected extra power of simulation precision", 1)


def product_jets():
    # Relative base U=X^P and ordinary variable u=Y at the zero centre.
    p = P = 7
    T, J = 11, 2
    q = {}
    original = {(P * i, 0): comb(T, i) % p for i in range(J + 1)}
    for a in range(2 * J + 1):
        partial = {}
        for r in range(a + 1):
            for j in range(T - a + 1):
                exps = (P * r, a - r + j)
                if exps[0] > J * P or exps[1] > J:
                    continue
                value = comb(T, a) * comb(T - a, j) * comb(a, r) * (-1) ** (a - r)
                partial = add(p, partial, {exps: value})
        if a == 2 * J:
            assert q != original and partial.get((P * J, J))
        q = add(p, q, partial)
    assert q == original
    print("Two-increment Taylor truncation and rejected missing mixed term", 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    contacts()
    moment_cases()
    elimination()
    correction()
    lift()
    translate()
    product_jets()
