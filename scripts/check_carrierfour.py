"""Arithmetic regressions for Stable cohomotopy of an affine orbit space.

Run with Python 3.10+ from the release root. No files and no random input.
The topological statements have proofs in the manuscript.
"""

from collections import Counter
from math import comb, gcd, isqrt


def check(condition, description):
    if not condition:
        raise ValueError(description)


def partitions(n, ceiling):
    if not n:
        yield ()
        return
    for j in range(min(n, ceiling), 0, -1):
        for tail in partitions(n - j, j):
            yield (j,) + tail


def valuation(a, p):
    check(a > 0, "positive argument required")
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def determinant(p, substitute):
    """Return counts and sums of valuations, retaining multiplicities."""
    lim = 3 * p - 4
    count = [1] + [0] * lim
    exponent = [0] * (lim + 1)
    for j in range(1, lim + 1):
        lead = comb(2 * p, p) if substitute and j == 2 * p - 1 else j + 1
        v = valuation(lead, p)
        for i in range(j, lim + 1):
            count[i] += count[i - j]
            exponent[i] += exponent[i - j] + v * count[i - j]
    return count, exponent


def thom_row(p, partition, include_fresh_term=True):
    """Read a coefficient of (5) by reversing both summands on monomials."""
    target = (p - 1,) + partition
    row = Counter()
    for i, t in enumerate(target):
        if t < p - 1 or (i == 0 and not include_fresh_term):
            continue
        old = t - (p - 1)
        powers = target[:i] + (old,) + target[i + 1:]
        src = tuple(sorted((j for j in powers if j), reverse=True))
        row[src] += 1
        if old:
            row[src] += old
    return (
        row[partition] == 1 + partition.count(p - 1)
        and row[partition] % p != 0
        and all(src == partition or len(src) > len(partition) for src in row)
    )


def check_thom(primes):
    triangular = newton = indices = endpoint = 0
    for p in primes:
        if p <= 17:
            for j in range(2 * p - 2):
                for part in partitions(j, j):
                    check(thom_row(p, part), "Thom power block")
                    triangular += 1
        if p > 127:
            continue
        check(comb(2 * p, p) % p == 2, "normal Newton number")
        newton += 1
        count, exponent = determinant(p, True)
        for n in range(1, 3 * p - 3):
            expected = sum(count[n - j] for j in (p - 1, 2 * p - 2) if j <= n)
            check(exponent[n] == expected, "valuation of product matrix")
            indices += 1
        if p <= 19:
            n = 3 * p - 4
            total = value = 0
            for part in partitions(n, n):
                total += 1
                value += part.count(p - 1)
            check((total, value) == (count[n], exponent[n]), "direct endpoint")
            endpoint += total
    return triangular, indices, newton, endpoint


def lens(p, use_floor=False):
    q = 2 * (p - 1)
    d = q - 1
    previous = [[], [d], [d, q], [d, q, 2 * d + 1]]
    count = 0
    for r, expected in enumerate(previous, 1):
        degrees = []
        for j in range(r * (p - 1)):
            e = (j + int(not use_floor)) // 2
            if all(pow(a, e, p) == 1 for a in range(1, p)) and j:
                degrees.append(j)
            count += 1
        if degrees != expected:
            return 0
    check((p - 2) % p and (p - 2) + (p - 1) == 2 * p - 3, "top operation")
    return count


def tor(p, a, b):
    """Coefficients of b_tensor_e and e_tensor_b on the Moore tensor."""
    d = 2 * p - 3
    boundary = p * a + (-1) ** d * p * b
    top_boundary = ((-1) ** (d + 1) * p, p)
    detected = b % p != 0
    multiple = (a, b) == tuple((b // p) * t for t in top_boundary)
    return boundary == 0 and detected != multiple


def ring(p, sign=-1):
    mod = p * p

    def mul(u, v):
        a, b = u
        c, d = v
        return a * c % mod, (a * d + b * c + sign * p * b * d) % mod

    x = (0, 1)
    px = (0, p)
    if mul(x, x) != (0, mod - p) or mul(x, px) != (0, 0):
        return 0
    for j in range(20):
        a = (j * j + 1, p * j + 2)
        b = (p + j, 2 * j + 3)
        c = (p - j, j * j * j + 1)
        if mul(a, b) != mul(b, a) or mul(mul(a, b), c) != mul(a, mul(b, c)):
            return 0
        if mul(px, a) != (0, p * a[0] % mod):
            return 0
    return 20


# Only monomials with at most one odd letter are used in a coproduct.
# b, z, T denote tau_0, xi_1, tau_1. The scalar unit is the empty word.
def reduced(letter):
    check(letter.count("b") + letter.count("T") <= 1, "unexpected Koszul sign")
    terms = [("", "")]
    for c in letter:
        delta = [(c, ""), ("", c)]
        if c == "T":
            delta.append(("z", "b"))
        terms = [(a + u, b + v) for a, b in terms for u, v in delta]
    return [(a, b) for a, b in terms if a and b]


def coboundary(vector):
    out = Counter()
    for word, n in vector.items():
        for i, letter in enumerate(word):
            for left, right in reduced(letter):
                out[word[:i] + (left, right) + word[i + 1:]] += n * (-1) ** i
    return out


def triple(letter):
    return Counter((a, b, c) for ab, c in reduced(letter) for a, b in reduced(ab))


def cobar(p, factor=2):
    z1 = Counter({("T", "z"): 1, ("z", "bz"): 1, ("z", "T"): -1})
    twice_z2 = Counter({("b", "zz"): 1, ("bz", "z"): 2, ("T", "z"): -2})
    rel = coboundary({("bzz",): 1, ("Tz",): -1})
    if coboundary(z1) != Counter() or coboundary(twice_z2) != Counter():
        return False
    for key in rel.keys() | z1.keys() | twice_z2.keys():
        if (2 * (rel[key] - z1[key]) - factor * twice_z2[key]) % p:
            return False
    for cycle in (z1, twice_z2):
        if (cycle["T", "z"] - cycle["z", "T"]) % p == 0:
            return False
    for letter in ("bzz", "Tz"):
        pairs = Counter(reduced(letter))
        if pairs["T", "z"] != pairs["z", "T"]:
            return False
        tr = triple(letter)
        if 2 * tr["z", "b", "z"] != tr["b", "z", "z"] + tr["z", "z", "b"]:
            return False
    return p != 3 or triple("zzz")["z", "z", "z"] % p == 0


def low_stem_index(p):
    """Integral kernel coordinates, clearing a factor of two which is a unit."""
    cols = ((2 * p, p * p, 0), (-2, 0, p), (0, -3, -3))
    for a, b, c in cols:
        check(p * a - 2 * b + 2 * c == 0, "weight-three cobar square")
    # A kernel vector has coordinates (a,c) in the basis g,h of Lemma 3.
    index = 0
    for a, _, c in cols:
        for u, _, v in cols:
            index = gcd(index, a * v - u * c)
    return valuation(index, p)


def cancellation(p):
    # The example U = F_p[t]/(t^2) detects any attempted lift of (7)
    # from equality in Q to equality in U.
    def times_t(pair):
        return 0, pair[0] % p

    x, y = (1, 0), (1, 1)
    return times_t(x) == times_t(y) and x != y


def main():
    primes = [n for n in range(3, 252) if all(n % i for i in range(2, isqrt(n) + 1))]
    degrees = tensors = rings = cobars = arities = 0
    for p in primes:
        if p <= 127:
            count = lens(p)
            check(count != 0, "character degree list")
            degrees += count
        check(low_stem_index(p) == int(p == 3), "third weight index")
        check(cobar(p), "dual Steenrod coproduct")
        cobars += 1
        for coefficient in range(p):
            check(tor(p, coefficient, coefficient), "Moore tensor and detection")
            tensors += 1
        rings += ring(p)
        d = 2 * p - 3
        check(d + 2 < 2 * d and 2 * d + 1 + d - 2 == 3 * d - 1, "binary")
        for k in range(3, 101):
            first = (k - 2) * d - 1
            check(first + 2 * d + 1 == k * d, "first stable degree")
            check(first + d + 2 < k * d, "top collapse")
            check(k - 2 < first and k - 1 <= first, "parameter dimensions")
            arities += 1
    thom = check_thom(primes)
    check(thom == (43568, 5034, 30, 474493), "Thom control coverage")
    check((degrees, tensors, rings, cobars, arities) == (16880, 6079, 1060, 53, 5194),
          "carrier control coverage")
    print("odd primes through 251 =", len(primes))
    print("lens degrees including degree zero =", degrees)
    print("Moore tensor coefficients, ring products =", tensors, rings)
    print("cobar and stem cases, arity cases =", cobars, arities)
    print("Thom rows, valuations, Newton numbers, endpoint partitions =", *thom)
    bad = {
        "floor character": lens(3, use_floor=True) == 0,
        "Tor sign": not tor(3, 1, -1),
        "trivial square": ring(5, sign=0) == 0,
        "cobar factor": not cobar(5, factor=1),
        "missing fresh root": not thom_row(3, (1,), False),
        "omitted hypersurface": (
            determinant(3, False)[1][-1] != determinant(3, True)[1][-1]
        ),
        "excess cancellation": cancellation(5),
    }
    for name, rejected in bad.items():
        check(rejected, name)
    print("negative controls rejected =", len(bad))


if __name__ == "__main__":
    main()
