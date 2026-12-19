"""Arithmetic checks accompanying T14. No group order calculation by enumeration."""

from hashlib import sha256
from itertools import combinations
from json import loads
from math import gcd, prod
from pathlib import Path


def require(value):
    if not value:
        raise AssertionError("T14 check failed")


def expected(center, arms):
    symbols = center + "".join(arms)
    letters = sorted(symbols)
    require(len(letters) == len(set(letters)))
    edges = {
        tuple(sorted((x, y)))
        for arm in arms
        for x, y in zip(center + arm, arm)
    }
    words = [x * 2 for x in letters]
    words.extend(
        (x + y) * (3 if (x, y) in edges else 2)
        for x, y in combinations(letters, 2)
    )
    words.append("".join(center + arm[:2] for arm in arms) * 10)
    return {tuple(2 * (ord(c) - 97) for c in word) for word in words}


def included(row, center, arms):
    words = set(map(tuple, row["words"]))
    return row["generators"] == 1 + sum(map(len, arms)) and (
        expected(center, arms) <= words
    )


def full_25(row):
    spider_group = expected("a", ("bcde", "fghi", "jkl"))
    f312 = tuple(2 * (ord(c) - 97) for c in "ajklbcf" * 9)
    return row["generators"] == 12 and len(row["words"]) == 80 and (
        set(map(tuple, row["words"])) == spider_group | {f312}
    )


def valuations(number):
    values = {}
    for prime in range(2, 102):
        if number % prime:
            continue
        while number % prime == 0:
            values[prime] = values.get(prime, 0) + 1
            number //= prime
    require(number == 1)
    return values


def check_orders():
    raw = (Path(__file__).resolve().parents[2] / "Shared/catalogue_data/words.json").read_bytes()
    require(sha256(raw).hexdigest() == "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198")
    rows = loads(raw)["rows"]
    require(len(rows) == 26)
    for i, center, arms in ((24, "e", ("dcba", "fgh", "ijk")),
                            (25, "a", ("bcde", "fghi", "jkl"))):
        require(included(rows[i], center, arms))
        shortened = dict(rows[i], words=[w for w in rows[i]["words"] if len(w) != 90])
        require(not included(shortened, center, arms))
        broken = dict(rows[i], words=rows[i]["words"][1:])
        require(not included(broken, center, arms))
        print(i, "universal relators", len(expected(center, arms)), "of", len(rows[i]["words"]))
    require(full_25(rows[25]))
    shortened = dict(rows[25], words=[w for w in rows[25]["words"] if len(w) != 63])
    require(included(shortened, "a", ("bcde", "fghi", "jkl")) and not full_25(shortened))
    wrong = dict(shortened, words=shortened["words"] + [[0] * 63])
    require(not full_25(wrong))
    f23 = prod([31671, 28160, 3159, 288, 35, 3, 8, 3, 2])
    y332 = prod([28160, 728, 243, 72, 6, 5, 4, 3, 2])
    require(y332 * 31671 == 2 * f23)
    y433 = y332 * 2370830336 * 27143910000
    y443 = y433 * 97239461142009186000
    orders = {
        0: 7920, 1: 95040, 2: 443520, 3: 10200960, 4: 244823040,
        5: 175560, 6: 604800, 7: 50232960, 8: 501397585920 * 173067389,
        9: 44352000, 10: 898128000, 11: 4030387200, 12: 145926144000,
        13: 448345497600, 14: 6 * 460815505920,
        15: prod([120, 336, 22275, 47104, 98280]),
        16: prod([2300, 891, 896, 192, 10, 12]),
        17: prod([11178, 4125, 28, 64, 6]), 18: 64561751654400,
        19: f23, 20: 306936 * f23, 21: 273030912000000,
        22: 51765179004000000,
        23: prod([12096, 3, 17472, 143127000]), 24: y433, 25: y443
    }
    require(all(orders[14] % (122760 * 58653 * k) == 0 for k in (32, 64, 96, 128)))
    require(y433 == 4 * 4154781481226426191177580544000000)
    require(y443 == 2 * 808017424794512875886459904961710757005754368000000000)
    sp = lambda r: 3 ** (r * r) * prod(3 ** (2 * j) - 1 for j in range(1, r + 1)) // 2
    require(y433 // 4 < sp(6) < 3 ** 78 < y443 // 2 < sp(8))
    require(sp(5) < 3 ** 55 < y433 // 4 and 2 * 3 ** 99 < y443 // 2)
    print("25 full signed list OK; N24 < PSp12(3) < 3^78 < N25 < PSp16(3)")
    require(set(orders) == set(range(26)))
    require([orders[i] for i in (15, 16, 17, 23)] ==
            [4157776806543360000, 42305421312000, 495766656000, 90745943887872000])
    vals = {i: valuations(value) for i, value in orders.items()}
    maxima = [max(exponent for group in vals.values() for prime, exponent in group.items()
                  if prime >= minimum) for minimum in (3, 5, 7)]
    require(maxima == [20, 9, 6])
    require(all(gcd(orders[i], 61 * 73 * 1181) == 1 for i in vals if vals[i].get(3, 0) >= 16))
    trigger = lambda x: x % (3 ** 16 * 41) == 0 or x % (3 ** 18) == 0
    require([i for i in orders if trigger(orders[i])] == [25])
    require(all(orders[i] % (3 ** 10 * x) != 0 for x in (11 ** 2, 61)
                for i in range(25)))
    require([i for i in orders if orders[i] % (3 ** 13) == 0] == [19, 20, 24, 25])
    require(not trigger(3 ** 17) and not trigger(3 ** 15 * 41))
    print("order multiples", len(vals), "maxima", maxima, "P1 triggers", [25])


def adjoint_valid(rank, sign):
    for x in range(1 << rank):
        co = x ^ ((1 << rank) - 1)
        if ((-1) ** x.bit_count()) != sign * ((-1) ** co.bit_count()):
            return False
        gamma = lambda z: sign ** z.bit_count() * (-1) ** sum(j for j in range(rank) if z & (1 << j))
        for i in range(rank):
            if x & (1 << i):
                continue
            low = (1 << i) - 1
            if ((-1) ** (x & low).bit_count()) * gamma(x | (1 << i)) != (
                    sign * ((-1) ** (co & low).bit_count()) * gamma(x)):
                return False
    return True


def check_bounds():
    require(all(adjoint_valid(r, (-1) ** r) for r in range(3, 11)))
    require(all(not adjoint_valid(r, -((-1) ** r)) for r in range(3, 11)))
    for m in range(8, 50):
        phi = sum(gcd(m, a) == 1 for a in range(1, m + 1))
        require(3 ** phi > 2 * m)
    require(3 ** 2 < 2 * 6)
    for n in range(38, 48, 2):
        j = 4 * ((n - 6) // 8)
        require(n < 3 * j and 2 * j <= n - 6)
    require(3 * (4 * ((36 - 6) // 8)) == 36)
    for n in range(26, 64, 2):
        j = 4 * ((n - 2) // 8)
        require(n < 3 * j and 2 * j <= n - (2 if n % 4 else 4))
    require(3 * (4 * ((24 - 2) // 8)) == 24)
    require([x * (x - 1) // 2 for x in range(6, 13)] == [15, 21, 28, 36, 45, 55, 66])
    require({x * (x - 1) // 2 for x in range(6, 13)} &
            {r * (r - d) for r in range(1, 10) for d in (0, 1)} == {36})
    print("adjoints 3..10, cyclotomic 8..49, orthogonal 38..46, degree 6..12 OK")
    print("smaller orthogonal 26..62 OK")
    for b in range(9, 30):
        require(3 ** (b * b - 5 * b - 4) > 4 * b)
        if b >= 11:
            require(3 ** (b * b - 9 * b - 16) > 4 * b)
    for b in range(10, 30, 2):
        require(3 ** ((b * b - 5 * b - 8) // 2) > 8 * b)
        if b >= 12:
            require(3 ** ((b * b - 9 * b - 22) // 2) > 8 * b)
    require(10 * 10 - 9 * 10 - 16 < 0 and 10 * 10 - 9 * 10 - 22 < 0)
    require(2 * (6 + 6 - 4) - 6 == 10)
    require(2 * (6 + 6 - 3) - 6 > 10)
    for n, j in [(18, 8), (20, 8), (22, 8), (24, 8)]:
        ambient = list(range(2, n, 2))
        extended = list(range(4, n, 4))[: (n // 2 - 1) // 2]
        require([a for a in ambient if a % j == 0] == [8, 16])
        require([a for a in extended if a % j == 0] == [8, 16])
        require(3 ** (n // 2 - 2) > 4 * n * n)
    require([a for a in range(2, 13, 2) if a % 4 == 0] == [4, 8, 12])
    print("smaller A/C exponent bounds, degree 10 relations and five pair endpoints OK")


if __name__ == "__main__":
    check_orders()
    check_bounds()
