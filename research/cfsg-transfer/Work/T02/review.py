"""Independent T01 review. Enumerate the half-differences in VI.14.1.

The input is the range 1 <= s/30 <= 280 and the signed equations
for a pair of trace j. No imported modules or external data.
"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def roots(s, a, j):
    # The sum M = 2a, with a congruent to 1 modulo 4.
    # The roots are a-t and a+t. In particular t = j-a mod 8.
    # Solve the cross product, allowing a denominator of either sign.
    den = s - (720 if j == 5 else 1200)
    if den == 0:
        return []
    target = den * a * a - j * j * s * (2 * a - 1)
    if den < 0:
        den = -den
        target = -target
    t = (j - a) % 8
    out = []
    while den * t * t <= target:
        if den * t * t == target:
            u, v = a - t, a + t
            if all((z - j) % 8 == 0 and z * (z - j) > 0 and z * (z + 7*j) >= 0
                   for z in (u, v)):
                out.append((u, v))
        t += 8
    return out


def compute():
    hits = []
    for k in range(1, 281):
        s = 30 * k
        # a z = 15 k. The two signs of z are both tested.
        for z in range(-15*k, 15*k + 1):
            if z == 0 or (15*k) % z:
                continue
            a = (15*k) // z
            if a % 4 != 1 or a == 1:
                continue
            r = s - z
            if r <= 0:
                continue
            for pair_a in roots(s, a, 5):
                for pair_b in roots(s, a, -3):
                    hits.append((s, 2*a, z, r, pair_a, pair_b))
    return hits


if __name__ == "__main__":
    hits = compute()
    require(hits == [(1470, -14, -105, 1575, (-35, 21), (-35, 21)),
                     (1470, 210, 7, 1463, (77, 133), (77, 133))],
            "unexpected list of signed pairs")
    print("signed arrays", hits)
    retained = [r for _, _, _, r, _, _ in hits if r % 3 or r % 27 == 0]
    require(retained == [1463], "valuation filter")
    print("index at five", retained)
    require(roots(720, 105, 5) == [] and roots(1200, 105, -3) == [],
            "zero denominator accepted")
    require(roots(1470, 101, 5) == [] and roots(1470, -3, -3) == [],
            "perturbed sum accepted")
    print("zero denominators and perturbed sums rejected")

