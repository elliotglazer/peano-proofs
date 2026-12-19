"""Independent boundary and mutation checks for Maximum and its supporting notes."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import re


def check(value, name):
    if not value:
        raise ValueError(name)


def reject(operation, name):
    try:
        operation()
    except ValueError:
        return
    raise ValueError("accepted mutation " + name)


def compose(a, b):
    # One-based images, with signs. Act by b then a.
    return tuple((1 if j > 0 else -1) * a[abs(j) - 1] for j in b)


def short_exchange(s):
    r = len(s) // 3
    one = tuple(range(1, 3*r + 1))
    z12 = tuple(-i if i <= 2*r else i for i in one)
    z23 = tuple(-i if i > r else i for i in one)
    z13 = tuple(i if r < i <= 2*r else -i for i in one)
    check(compose(s, s) == z23, "signed exchange square")
    inv = compose(s, z23)
    check(compose(inv, s) == one, "signed exchange inverse")
    check(compose(z12, compose(s, z12)) == inv, "exchange inversion")
    check(compose(inv, compose(z12, s)) == z13, "third sign")
    check(compose(z12, z13) == z23, "three signs")


def span(*args):
    result = {0}
    for v in args:
        result |= {x ^ v for x in result}
    return frozenset(result)


def hyperplanes():
    n = 0
    for functional in range(1, 16):
        A = {x for x in range(1, 16) if (functional & x).bit_count() % 2 == 0}
        check(len(A) == 7, "hyperplane order")
        for j in range(5):
            check(any(x & (1 | (1 << j)) == 0 for x in A), "P2 two omissions")
            n += 1
    reject(lambda: check(any(x & 7 == 0 for x in range(1, 8)), "P2"),
           "three omissions")
    return n


def compact_orthogonal(A):
    # x,z occupy bits zero and one. The four occupies bits two and three.
    tests = 0
    for c in range(1, 32):
        if c in A or c == 16:
            continue
        low = c & 3
        y = c & 12
        if low.bit_count() + bool(y) == 1:
            uv = (1, 2) if y else (low ^ 3, 4)
            S = span(*uv, c)
        else:
            S = span(1, 2, y or 4)
        check(len(S) == 8 and len(S & A) > 1, "V2 witness")
        tests += 1
    return tests


def all_subspaces():
    systems = {span(*v) for v in combinations(range(1, 32), 3)}
    systems = {A for A in systems if len(A) == 8}
    check(len(systems) == 155, "Gaussian coefficient")
    reject(lambda: compact_orthogonal(span(8, 16)), "rank two")
    return sum(compact_orthogonal(A) for A in systems)


def valuation(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def read_ledger():
    source = Path(__file__).resolve().parents[2] / "HighRank/projective/45-orders.md"
    rows = {}
    for line in source.read_text(encoding="utf8").splitlines():
        row = re.fullmatch(r"\|(\d+)\|[^|]*\|\$([^$]+)\$\|[^|]*\|[^|]*\|", line)
        if not row:
            continue
        key = int(row[1])
        check(key not in rows, "duplicate row")
        factors = row[2].translate(str.maketrans("", "", "{}")).split(r"\,")
        powers = {}
        for item in factors:
            base, *power = map(int, item.split("^"))
            check(base > 1 and all(base % d for d in range(2, isqrt(base)+1)),
                  "prime")
            check(base not in powers and len(power) <= 1, "factor")
            powers[base] = power[0] if power else 1
        rows[key] = prod(p**e for p, e in powers.items())
    check(sorted(rows) == list(range(26)), "index range")
    rows[14] *= 6
    print("order input SHA256", sha256(source.read_bytes()).hexdigest())
    probes = [(13, 1), (16, 41), (10, 121), (10, 61), (18, 1), (16, 73), (16, 1181)]
    expected = [[19, 20, 24, 25], [25], [25], [], [25], [], []]
    for (v, divisor), indices in zip(probes, expected):
        found = [i for i, order in rows.items() if order % (3**v * divisor) == 0]
        check(found == indices, "3-valuation and prime")
    print("divisibility rows", list(zip(probes, expected)))
    return rows


def simple(family, q, h, sign):
    r = h // 2
    if family == "A":
        return (q ** (h*(h-1)//2) * prod(q**j - sign**j for j in range(2, h+1))
                // gcd(h, q-sign))
    if family == "C" or h % 2:
        return q ** (r*r) * prod(q**(2*j) - 1 for j in range(1, r+1)) // 2
    return (q ** (r*(r-1)) * (q**r - sign) * prod(q**(2*j) - 1 for j in range(1, r))
            // gcd(4, q**r - sign))


def limits(family, k, h, other, low, central):
    check(h >= {"A": 5, "C": 6, "O": 9}[family], "K1 minimum")
    if k == 3:
        if family == "A" and h == 5:
            check(other >= 4 and (other > 5 or low), "K4 A5")
        if family == "A" and h == 6:
            check(other >= 4 or low, "K4 A6")
        if family == "C" and h == 6:
            check((other >= 6 and (other > 6 or low)) or
                  (other == 4 and central and low), "K4 C6")
        if family == "C" and h == 8:
            check(other >= 6 or low, "K4 C8")
        if family == "O" and h == 9:
            check(other >= 8, "K4 O9")
        if family == "O" and h == 10:
            check(other >= 8 or low, "K4 O10")
    if family == "C" and k == 5 and h == 6:
        check(other >= 4, "K4 C6 at five")

def natural_blocks(family, q, n):
    step = 2 if family == "C" else 1
    for other in range(step, n//2 + 1, step):
        yield "split", family, q, n - other, other
    if not n % 2:
        if family != "C" or not n % 4:
            yield "extension", family, q*q, n//2, 0
        if family in "CO":
            yield "dual", "A", q, n//2, 0
    if family == "A":
        yield "polarity", "O", q, n, 0
        if n % 2 == 0:
            yield "polarity", "C", q, n, 0
    if isqrt(q)**2 == q:
        yield "descent", family, isqrt(q), n, 0


def all_endpoints(rows):
    minima = {}
    counts = Counter()
    small = set()

    def verify(stage, target, k, h, other, central=False):
        check(h >= {"A": 5, "C": 6, "O": 9}[target], "K1 dimension")
        minima[target] = min(h, minima.get(target, h))
        counts[stage] += 1
        if stage == "P6":
            return
        # Use only the source inequalities actually invoked in Maximum.
        low = q == 3 and ((family == "A" and d <= 10) or
                          (family == "C" and d <= 14))
        if low:
            check(m < rows[25], "order exclusion at source")
        limits(target, k, h, other, low, central)
        if h >= {"A": 7, "C": 10, "O": 11}[target] or k not in (3, 5, 9):
            return
        small.add((target, k, h, other, low, central))
        products = {simple(target, k, h, sign) for sign in (-1, 1)}
        if other >= (8 if target == "O" else 4):
            products = {x * simple(target, k, other, sign)
                        for x in products for sign in (-1, 1)}
        eligible = [index for index, order in rows.items() if any(order % x == 0 for x in products)
                    and not (index == 25 and low)]
        if target == "C" and k == 3 and h == 6 and other == 4:
            check(central and family == "C" and d == 10 and q == 3, "center needed")
            check(m < rows[24] and m < rows[25], "both large groups excluded")
            eligible = [j for j in eligible if j not in (19, 20, 24, 25)]
        check(not eligible, "remaining divisibility candidate")

    for family, minimum, size in (("A", 9, 2), ("C", 10, 2), ("O", 17, 4)):
        step = 2 if family == "C" else 1
        for q in (3, 5, 7, 9, 25, 27, 49):
            for d in range(minimum, 41, step):
                m = max(simple(family, q, d, sign) for sign in (-1, 1))
                for n in range(d, d + size + 1, step):
                    verify("P4", family, q, n-2*size, 2*size, central=True)
                    if n > d:
                        check(min(simple(family, q, n, sign) for sign in (-1, 1)) > m,
                              "P3 order increase")
                    for kind, target, k, h, other in natural_blocks(family, q, n):
                        verify(kind if n > d else "P6", target, k, h, other)
                verify("P2", family, q, d-size, 0)
                verify("P2", family, q, d, 0)
        reject(lambda: limits(family, 7, minimum-step-2*size, 2*size, False, True),
               "lower threshold")
    check(minima == {"A": 5, "C": 6, "O": 9}, "P5 exact minima")
    reject(lambda: limits("C", 3, 6, 4, True, False), "drop centrality")
    reject(lambda: limits("O", 3, 9, 0, True, False), "drop opposite space")
    reject(lambda: limits("A", 3, 5, 5, False, False), "drop order exclusion")
    print("natural cases", sorted(counts.items()), "minima", sorted(minima.items()))
    print("small signatures", len(small), "total", sum(counts.values()))


if __name__ == "__main__":
    short_exchange((1, 3, -2))
    short_exchange((1, 2, 5, -6, -3, 4))
    reject(lambda: short_exchange((1, 2, 5, 6, -3, 4)), "changed quaternion sign")
    print("signed exchange A and O passed")
    print("P2 omissions", hyperplanes(), "V2 witnesses", all_subspaces())
    all_endpoints(read_ledger())
    print("positive and mutation tests passed")
