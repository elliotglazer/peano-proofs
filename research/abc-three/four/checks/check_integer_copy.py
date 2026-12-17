#!/usr/bin/env python3
"""Small exact coefficient checks for AQW-03. Python 3.9+, standard library."""
from collections import defaultdict
from itertools import product


def require(value, message):
    if not value:
        raise RuntimeError(message)


def selector(a):
    """Coefficients (j,k) of T**j t**k in prod_{0<=b<=2a,b!=a}(T-t**b)."""
    coeff = {(0, 0): 1}
    for b in range(2 * a + 1):
        if b != a:
            work = defaultdict(int)
            for (j, k), c in coeff.items():
                work[j + 1, k] += c
                work[j, k + b] -= c
            coeff = {i: c for i, c in work.items() if c}
    return coeff


def wire_sum(coeff, local_l):
    """Multiply local powers t**(j*L_i), then sum the new diagonal j."""
    result = defaultdict(int)
    for (j, k), c in coeff.items():
        result[k + sum(j * ell for ell in local_l)] += c
    return {e: v for e, v in result.items() if v}


def rows(q, r, h, g, v, multiplier):
    """Return the exponents local to the old sites first, new site last."""
    t = v[0]
    local_l = [q - 1 - h + (r - 1) * t]
    local_l.extend(q - 1 - x for x in v[1:])
    local_l.append(g)
    local_weight = [multiplier * (-h*h + 2*h*(r-1)*t) - (r-1)*t*t]
    local_weight.extend(-2*multiplier*h*x + x*x for x in v[1:])
    local_weight.append(multiplier*g*g)
    return local_l, local_weight


def check(q, r):
    a = r * (q - 1)
    order = a * (a - 1) // 2 + a * a
    sign = (-1) ** a
    multiplier = (r - 1) * (q - 1) ** 2 + 1
    coeff = selector(a)
    seen = {}
    count = passing = 0
    all_powers = {}
    for words in product(range(q), repeat=r + 2):
        h, g, *v = words
        local_l, w = rows(q, r, h, g, v, multiplier)
        require(min(local_l) >= 0, "negative address exponent")
        require(0 <= sum(local_l) <= 2 * a, "out of range")
        key = sum(local_l)
        if key not in seen:
            seen[key] = wire_sum(coeff, local_l)
        shifted = {power + sum(w): c for power, c in seen[key].items()}
        require(not shifted or min(shifted) >= order, "premature term")
        expected = sign if h == g and len(set(v)) == 1 else 0
        require(shifted.get(order, 0) == expected, "wrong copied address")
        for p in (2, 3, 5):
            reduced = {e: c % p for e, c in shifted.items() if c % p}
            require(reduced.get(order, 0) == expected % p, "wrong residue")
        if shifted:
            all_powers.setdefault(min(shifted), shifted)
        count += 1
        passing += int(bool(expected))
    require(len(seen) == 2 * a + 1, "untested selector entry")
    require(passing == q * q, "incorrect output multiplicity")
    for left in all_powers.values():
        for right in all_powers.values():
            result = sum(c * right.get(2 * order - e, 0) for e, c in left.items())
            expected = int(order in left and order in right)
            require(result == expected, "mixed pair reached leading term")
    return count, passing, len(seen)


def main():
    inputs = [(q, r) for q in range(1, 5) for r in range(1, 6)]
    results = [check(q, r) for q, r in inputs]
    count, passing, seen = (sum(values) for values in zip(*results))
    print(f"{len(inputs)} grids, {count} address rows, {seen} selector entries")
    print(f"{passing} leading rows as predicted over Z and modulo 2, 3, 5")
    print("All leading two-copy coefficients agree")
    bad_l, bad_w = rows(2, 2, 1, 0, [1, 0], 1)
    bad = wire_sum(selector(2), bad_l)
    require(bad.get(5 - sum(bad_w), 0) != 0, "failed negative control")
    print("Negative control K=1 gives the predicted false row")


if __name__ == "__main__":
    main()

