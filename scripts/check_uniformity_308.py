"""Bounded checks for the Smith--Toda paper, using only the standard library.

Run with Python 3.9 or later.  The output gives the numbers of tests in
the cross-review.  None of these computations constructs an attaching map.
"""

from itertools import combinations, product
from math import isqrt


def check(condition, *case):
    if not condition:
        raise AssertionError(case)


def prism():
    """Pair the new nondegenerate simplices of the horn prism in section 2.1a."""
    cases = chains = upper = lower = deletions = 0

    for n in range(1, 7):
        for m, k in product(range(6), range(n + 1)):
            cases += 1

            def visit(path):
                # A new chain hits every column and all rows except possibly k.
                # Thus we can skip one row only when that row is k.
                x, y = path[-1] if path else (-1, -1)
                if y == m and (x == n or (x == n - 1 and k == n)):
                    yield path
                last_row = min(n, x + 1 + (x == k - 1))
                for a in range(max(0, x), last_row + 1):
                    for b in range(max(0, y), min(m, y + 1) + 1):
                        if (a, b) != (x, y):
                            yield from visit(path + ((a, b),))

            def pair(path):
                if len({x for x, _ in path} - {k}) < n:
                    return None
                if len({y for _, y in path}) < m + 1:
                    return None
                if k:
                    b = max(y for x, y in path if x == k - 1)
                    rank = b
                else:
                    b = min(y for x, y in path if x == 1)
                    rank = m - b
                return (k, b), rank, (k, b) in path

            for path in visit(()):
                chains += 1
                point, rank, is_upper = pair(path)
                if not is_upper:
                    lower += 1
                    enlarged = tuple(sorted(path + (point,)))
                    check(all(v[1] <= w[1] for v, w in zip(enlarged, enlarged[1:])),
                          "incomparable insertion", n, m, k, path)
                    check(pair(enlarged) == (point, rank, True),
                          "wrong insertion", n, m, k, path)
                    continue
                upper += 1
                for j, vertex in enumerate(path):
                    deletions += 1
                    face = path[:j] + path[j + 1:]
                    target = pair(face)
                    if vertex == point:
                        check(target == (point, rank, False),
                              "wrong paired face", n, m, k, path)
                    elif target is not None:
                        _, new_rank, new_upper = target
                        check(new_rank < rank or (new_rank == rank and new_upper),
                              "wrong order", n, m, k, path, face)

    check(lower == upper, "unmatched chains")
    return cases, chains, upper, deletions


def subdivision():
    """Check the retraction from the second subdivision in section 5.1a."""
    cases = flags = inclusions = 0
    for n in range(1, 6):
        full = (1 << (n + 1)) - 1
        for k in range(n + 1):
            cases += 1
            vertex = 1 << k

            def allowed(face):
                return face not in (0, full, full ^ vertex)

            def retract(flag):
                largest = next((f for f in reversed(flag) if allowed(f)), 0)
                return largest | (0 if allowed(flag[-1]) else vertex)

            def extensions(flag):
                old = flag[-1] if flag else 0
                complement = full ^ old
                add = complement
                while add:
                    extended = flag + (old | add,)
                    yield extended
                    yield from extensions(extended)
                    add = (add - 1) & complement

            for flag in extensions(()):
                flags += 1
                target = retract(flag)
                check(allowed(target), "outside horn", n, k, flag)
                if all(map(allowed, flag)):
                    check(target == flag[-1], "not last vertex", n, k, flag)
                if len(flag) > 1:
                    for j in range(len(flag)):
                        inclusions += 1
                        sub = retract(flag[:j] + flag[j + 1:])
                        check(sub | target == target, "order failure", n, k, flag)

    return cases, flags, inclusions


def odd_primes(bound):
    for p in range(3, bound + 1, 2):
        if all(p % q for q in range(3, isqrt(p) + 1, 2)):
            yield p


def weights():
    """Check the multiplier characters, slopes and boundary-row identities."""
    primes = multipliers = degrees = arities = slopes = indices = 0
    for p in odd_primes(97):
        primes += 1
        half = (p - 1) // 2
        power = lambda j: (j + 1) // 2
        first_even = next(j for j in range(1, 2 * p)
                          if power(j) % (p - 1) == 0)
        first_odd = next(j for j in range(2 * p)
                         if (power(j) + half) % (p - 1) == 0)
        check((first_even, first_odd) == (2 * p - 3, p - 2), "characters", p)
        for a in range(1, p):
            multipliers += 1
            perm = [a * x % p for x in range(p)]
            inversions = sum(x > y for x, y in combinations(perm, 2))
            sign = (-1 if inversions % 2 else 1) % p
            check(sign == pow(a, half, p), "determinant", p, a)
            for j in range(p - 1):
                degrees += 1
                twisted = sign * pow(a, power(j), p) % p
                check(twisted == pow(a, half + power(j), p), "twist", p, a, j)
                if j == p - 2:
                    check(twisted == 1, "top class", p, a)

        for k in range(p * p):
            arities += 1
            length, b = divmod(k, p)
            c = length + int(b > 0)  # smallest integer with k <= cp
            if b <= 1:
                check(length * (p - 2) >= k - (2 * c + 1), "odd", p, k)
            if not b:
                check(length * (2 * p - 3) >= 2 * k - 3 * c, "even", p, k)

        for j in range(11):
            for mask in range(1 << j):
                slopes += 1
                selected = [i for i in range(j) if mask & (1 << i)]
                r = len(selected)
                mass = 3 ** j - sum(3 ** i for i in selected)
                check(2 * mass >= 3 ** j + 1, "mass", j, mask)
                check(-r + r % 2 + 2 * (r == 0) >= 2 * (1 - r), "z", j, mask)
                check(1 - r + (r == 0) >= 2 * (1 - r), "h", j, mask)

        for u, v, m in product(range(-12, 13), range(-9, 10), range(-14, 15)):
            indices += 1
            check(2 * (p * u + v) + 2 * (p - 1) * m ==
                  2 * p * (u + m) + 2 * v - 2 * m, "row", p, u, v, m)
    return primes, multipliers, degrees, arities, slopes, indices


def height():
    cases = 0
    for n in range(1, 501):
        start = 2 + 4 * 2 ** n + 2 * n
        for a in range(n):
            cases += 1
            remaining = start - 2 * (2 ** (a + 1) - 1) - 2 * (2 ** (a + 1) + a)
            check(remaining >= 6 and (remaining == 6) == (a == n - 1), n, a)
    return cases,


def coefficients():
    """Expand both sides in R[Z]/(Z^(r+1)), R=(Z/p^2)[e]/(pe,e^2).

    A coefficient is a pair (ordinary part, coefficient of e).
    The tests for h^u use a separate formula from polynomial multiplication.
    """
    cases = powers = right = left = max_r = 0
    for p in odd_primes(31):
        p2 = p * p

        def times(x, y):
            result = [(0, 0)] * (r + 1)
            if x == result or y == result:
                return result
            # The only nonzero products contain an ordinary coefficient.
            # Split off the terms from the two ordinary parts without
            # double counting a product in which both are ordinary.
            for i, (c, e) in enumerate(x):
                if c:
                    for j in range(r - i + 1):
                        d, f = y[j]
                        old, eps = result[i + j]
                        result[i + j] = (old + c * d) % p2, (eps + c * f) % p
            for j, (d, f) in enumerate(y):
                if d:
                    for i in range(r - j + 1):
                        old, eps = result[i + j]
                        result[i + j] = old, (eps + d * x[i][1]) % p
            return result

        a = 0
        while p ** (a + 1) <= 361:
            s, r = p ** a, p ** (a + 1)
            max_r = max(max_r, r)
            for repetition in range(3):
                cases += 1
                state = 71 * p + 61 * a + 73 * repetition + 175

                def draw(bound):
                    nonlocal state
                    state = (48271 * state) % 2147483647
                    return state % bound

                base = [(0, 0), (p, 0)]
                g = [0, 1]
                for i in range(2, r + 1):
                    base.append((p * draw(p) if i < r else 1 + draw(p - 1), 0))
                    g.append(draw(p))
                h = [(int(i == p), g[i]) for i in range(r + 1)]
                hpow = apow = [(1, 0)] + [(0, 0)] * r
                substituted = [(0, 0)] * (r + 1)
                for u in range(1, r + 1):
                    powers += 1
                    hpow = times(hpow, h)
                    apow = times(apow, base)
                    ordinary, eps = h[u]
                    for j in range(r + 1):
                        right += 1
                        k = j - p * (u - 1)
                        expected = (int(j == p * u), (u * g[k]) % p if k >= 0 else 0)
                        check(hpow[j] == expected, "power", p, a, repetition, u, j)
                        old, old_eps = substituted[j]
                        val, nil = apow[j]
                        substituted[j] = ((old + ordinary * val) % p2,
                                          (old_eps + ordinary * nil + eps * val) % p)
                    if u > s:
                        check(hpow[r] == (0, 0), "above", p, a, u)
                    if u == s:
                        check(hpow[r] == (1, g[p] if not a else 0), "leading", p, a)
                for j in range(r + 1):
                    left += 1
                    check(substituted[j] == (0, base[j][0] % p),
                          "substitution", p, a, repetition, j)
            a += 1
    return cases, powers, right, left, max_r


def main():
    for test, expected in (
        (prism, (162, 90930, 45465, 442164)),
        (subdivision, (20, 62276, 246672)),
        (weights, (24, 1034, 63700, 65792, 49128, 330600)),
        (height, (125250,)),
        (coefficients, (66, 6000, 1395354, 6066, 361)),
    ):
        observed = test()
        check(observed == expected, test.__name__, observed, expected)
        print(test.__name__, *observed)


if __name__ == "__main__":
    main()
