"""Local checks for LineRoots through LineGlue. No model of G is assumed."""

from itertools import product
from math import gcd


def closure(one, mul, *gens):
    inputs = list(gens)
    seen, queue = {one}, [one]
    for x in queue:
        for y in inputs:
            z = mul(x, y)
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return seen


def wreath(m):
    # i < m encodes R^i, m+i encodes R^i x.
    def di(a, b):
        u, i = divmod(a, m)
        v, j = divmod(b, m)
        return (u ^ v) * m + ((i + (-1)**u * j) % m)

    def mul(g, h):
        a, b, u = g
        i, j, v = h
        if u:
            i, j = j, i
        return di(a, i), di(b, j), u ^ v

    def sq(g):
        return mul(g, g)

    def generated(*gens):
        return closure(one, mul, *gens)

    def red(g):
        assert g != one and sq(g) == one
        a, b, u = g
        return u == 1 or a * b == 0 or (min(a, b) >= m and (a - b) % 2 == 0)

    one = (0, 0, 0)
    c = m // 2
    t, d, z = (0, c, 0), (c, 0, 0), (c, c, 0)
    x, y, rot, rho = (m, 0, 0), (0, m, 0), (1, 0, 0), (0, 0, 1)
    s = generated(x, rot, rho)
    assert len(s) == 8 * m * m
    assert {g for g in s if all(mul(g, a) == mul(a, g)
                                for a in (x, rot, rho))} == {one, z}
    invol = {g for g in s if g != one and sq(g) == one}
    roots = {g for g in s if sq(g) == z}
    nonred = {g for g in invol if not red(g)}
    red_pairs = {g for g in invol if g != z and red(g) and red(mul(z, g))}
    sing = {g for g in invol if red(g) and not red(mul(z, g))}
    crosses = {g for g in invol if g != z and not red(g)
               and not red(mul(z, g))}
    assert crosses == {(a, b, 0) for a in range(m, 2 * m)
                       for b in range(m, 2 * m) if (a - b) % 2}
    assert all(any(mul(j, g) == mul(g, j) and mul(j, g) in nonred
                   for j in crosses) for g in nonred - crosses - {z})
    assert len(sing) == 2 * m
    # Generators from LinePair (1). Check quotient and coordinate tests.
    r1, r2 = (1, 1, 0), (1, m - 1, 0)
    s1, s2 = mul(mul(t, rho), mul(x, y)), mul(t, rho)
    a1, a2 = generated(r1, s1), generated(r2, s2)
    assert sq(s1) == sq(s2) == z
    assert len(a1) == len(a2) == 2 * m and a1 & a2 == {one, z}
    assert all(mul(g, h) == mul(h, g) for g in a1 for h in a2)
    for a in (a1, a2):
        assert invol & a == {z}
    base = {mul(g, h) for g in a1 for h in a2}
    assert base == {(a, b, u) for a, b, u in s
                    if a // m == b // m and (a - b) % 2 == 0}
    assert roots == (a1 | a2) & roots and invol & base == red_pairs | {z}
    pure1, pure2 = roots & a1, roots & a2
    assert {mul(g, h) for g in pure1 for h in pure2} == red_pairs
    assert len(pure1) * len(pure2) == 2 * len(red_pairs)
    assert all(mul(mul(x, a), x) in a2 for a in a1)
    assert all(mul(mul(rot, a), (m - 1, 0, 0)) in grp
               for grp in (a1, a2) for a in grp)

    # Elementary planes, diagonal four, sign of the swap.
    colors = {}
    for i, j in product(range(m // 2), repeat=2):
        xi, yj = (m + i, 0, 0), (0, m + j, 0)
        w = generated(t, d, xi, yj)
        assert len(w) == 16 and w - {one} <= invol
        colors[i, j] = sum(red(g) for g in w - {one})
        assert colors[i, j] == (10 if (i - j) % 2 == 0 else 6)
        assert len({g for g in w & nonred}) + colors[i, j] == 15
        if colors[i, j] == 6:
            e0 = generated(z, mul(xi, yj))
            assert e0 - {one} <= nonred
            assert len((e0 - {one, z}) & crosses) == 2
        else:
            five = w & nonred
            assert len(five) == 5 and generated(*five) == w
            assert {mul(a, b) for a in five for b in five
                    if a != b} == w - five - {one}
    assert set(colors.values()) == {6, 10}
    print("m", m, "S", len(s), "roots", len(roots), "paired lifts",
          len(red_pairs), "mismatched", len(crosses))


def field_checks():
    count = 0
    for p in range(3, 500, 2):
        if any(p % j == 0 for j in range(2, p)):
            continue
        f = 0
        while p**(f+1) <= 100000:
            f += 1
            r = p**f
            if r < 5:
                continue
            count += 1
            delta = 1 if r % 4 == 1 else -1
            m = (r - delta) & -(r - delta)
            k = (r - delta) // m
            n = (r + delta) // 2
            assert (m >= 4 and k % 2 == n % 2 == 1
                    and gcd(r - delta, n) == 1 and n >= 3)
            assert (r*r - 1) // 2 == m * k * n
            assert gcd((r*r - 1) // 2, delta * r - 1) == m * k
            assert delta * r % (2 * m) == 1 + m
            for l in range(1, f):
                assert p**l % (2 * n) not in {1, 2*n - 1}
            for ell in range(3, f + 1, 2):
                if f % ell == 0:
                    assert p**(2*f//ell) < min(n, r - delta)
                    assert p**(f//ell) + 1 < (r - delta) // 2
            # LineTriangles: centre, torus denominator and unit-vector count.
            eps = -delta
            a = r - eps
            assert gcd(a, 4) == 2 and gcd(a, 3) in (1, 3)
            assert gcd(a, r*r + eps*r + 1) == gcd(a, 3)
            if a % 3 == 0:
                assert (r*r + eps*r + 1) % 9 == 3
            if eps == -1:
                assert 2*(r*r-2*r-1)*(r**3-2*r-1) > r*r*(r**3+1)
    assert (3 - 1) // 2 == 1  # r=3 needs the separate six-letter argument.
    print("prime powers", count)


if __name__ == "__main__":
    for m0 in (4, 8, 16, 32):
        wreath(m0)
    field_checks()
