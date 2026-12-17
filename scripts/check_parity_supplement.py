"""Finite checks for the paper on counts of polynomial configurations.

Python 3.11+, standard library. Run from the repository root, without
arguments. Laurent supports are sets of signed (X,Y,Z,W) exponents.
The two model calculations at the end are diagnostics only.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import comb, gcd
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "research" / "quadratic-parity-113.json"
ZERO = (0, 0, 0, 0)
ONE = {ZERO}
SUPPORT_113 = {1: 42, 3: 42, 4: 26, 7: 3}
SUPPORT_143 = {1: 84, 3: 42, 4: 14, 7: 3}
SUPPORT_27 = {7: 3, 10: 3, 14: 3, 17: 3, 30: 3, 40: 2,
              42: 3, 51: 3, 56: 2, 68: 2}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        check(key not in obj, "duplicate key")
        obj[key] = value
    return obj


def decode(source):
    obj = json.loads(source, object_pairs_hook=unique_keys)
    check(type(obj) is dict and obj.keys() == {"variables", "multipliers"}, "fields")
    check(obj["variables"] == ["x", "y", "u", "v"], "variable order")
    blocks = obj["multipliers"]
    check(type(blocks) is dict and blocks.keys() == {"1", "3", "4", "7"}, "times")
    result = {}
    for t, size in SUPPORT_113.items():
        rows = blocks[str(t)]
        check(type(rows) is list and len(rows) == size, "block length")
        terms = set()
        for row in rows:
            check(type(row) is list and len(row) == 4 and
                  all(type(a) is int for a in row), "signed exponent")
            terms.add(tuple(row))
        check(len(terms) == size, "repeated multiplier")
        result[t] = terms
    return result


def add(*vectors):
    return tuple(map(sum, zip(*vectors, strict=True)))


def scale(n, vector):
    return tuple(n * a for a in vector)


def shift(vector, support):
    return {add(vector, term) for term in support}


def D(t):
    return {ZERO, (t, 0, t*t, 0), (0, t, 0, t*t)}


def side(s, swap=False, legacy=False):
    """Multipliers of the identity for 1 + U_s^2 (or 1 + V_s^2)."""
    A, B = (2*s, 0, 2*s*s, 0), (0, 2*s, 0, 2*s*s)
    U, V = (s, 0, 7*s*s, 0), (0, s, 0, 7*s*s)
    if swap:
        A, B, U, V = B, A, V, U
    if legacy:
        first = D(s) ^ shift(add(A, scale(2, U)), D(s))
        last = {B}
    else:
        first = shift(add(B, scale(2, V)), D(s))
        last = {ZERO, A}
    blocks = {s: first, 3*s: D(3*s), 4*s: last}
    return U, {t: shift(scale(-1, A), terms) for t, terms in blocks.items()}


def extend(result, offset, blocks):
    for t, terms in blocks.items():
        result.setdefault(t, set()).symmetric_difference_update(shift(offset, terms))


def four_times(legacy=False):
    result = {7: D(7)}
    for swap in (False, True):
        u, blocks = side(1, swap, legacy)
        for j in range(7):
            extend(result, scale(2*j, u), blocks)
    return result


def ten_times():
    result = {7: D(7)}
    u, _ = side(1)
    v, _ = side(1, swap=True)
    p, a = side(10)
    q, b = side(14)
    r, c = side(17)
    check(add(p, q, scale(-1, r)) == scale(7, u), "moment identity")
    extend(result, ZERO, a)
    extend(result, scale(2, p), b)
    extend(result, scale(14, u), c)
    return {t: shift(scale(-14, v), terms) for t, terms in result.items()}


def expand(blocks):
    """Multiply independently over the integers, before reducing mod 2."""
    total = Counter()
    for t, rows in blocks.items():
        for x, y, z, w in rows:
            total[x, y, z, w] += 1
            total[x+t, y, z+t*t, w] += 1
            total[x, y+t, z, w+t*t] += 1
    return total


def verify(blocks, sizes, odd=ONE, histogram=None):
    check({t: len(rows) for t, rows in blocks.items()} == sizes, "support sizes")
    total = expand(blocks)
    check({r for r, m in total.items() if m % 2} == odd, "wrong parity")
    hist = dict(sorted(Counter(total.values()).items()))
    if histogram is not None:
        check(hist == histogram, "multiplicities")
    return sum(total.values()), len(total), total[ZERO], hist


def certificates():
    u, blocks = side(1)
    base = verify(blocks, {1: 3, 3: 3, 4: 2}, {ZERO, scale(2, u)}, {1: 2, 2: 11})
    print("Eight translates, raw terms, distinct exponents, origin, histogram:", base)
    literal = decode(DATA.read_text(encoding="utf8"))
    check(four_times() == literal, "113-term factorization")
    for blocks, sizes, histogram in (
        (four_times(legacy=True), SUPPORT_143, {2: 209, 3: 1, 4: 2}),
        (literal, SUPPORT_113, {1: 1, 2: 165, 4: 2}),
        (ten_times(), SUPPORT_27, {1: 1, 2: 40}),
    ):
        stats = verify(blocks, sizes, histogram=histogram)
        length = sum(sizes.values())
        print(length, "terms", sorted(sizes.items()), stats,
              "cutoff", Fraction(3*length-1, 6*length),
              "count at 1/2", Fraction(1, 16*length))
    check(Fraction(1, 2)*(Fraction(23, 2)-11)/32 == Fraction(1, 128),
          "quadratic count at 1/2")


def phase_samples():
    """Count all corners in two small Gram-invariant sets."""
    for m, h, weights in ((7, (1, 1, 1), (1, -2, 1)), (15, (1, 0), (1, 1))):
        points = list(product(range(m), repeat=len(h)))

        def dot(x, y):
            return sum(a*b*c for a, b, c in zip(x, reversed(y), weights, strict=True)) % m

        check(dot(h, h) == 0, "isotropy")
        half = pow(2, -1, m)
        qform = {x: half*dot(x, x) % m for x in points}
        chosen = set()
        for x, y in product(points, repeat=2):
            common = dot(x, y)
            a, b = qform[x] - common, qform[y] - common
            if (a - 2*b + a*b) % m <= m//3:
                chosen.add((x, y))
        counts = []
        for q in range(m):
            move = {x: tuple((a + q*b) % m for a, b in zip(x, h, strict=True))
                    for x in points}
            counts.append(sum((move[x], y) in chosen and (x, move[y]) in chosen
                              for x, y in chosen))
        check(counts[0] == len(chosen), "zero step")
        check(all(v == counts[1] for q, v in enumerate(counts) if gcd(q, m) == 1),
              "unit count")
        check(counts[0] != counts[1], "constant control")
        if m == 15:
            check(counts[3] != counts[1], "nonunit control")
        expected = ([60221] + [15435]*6 if m == 7 else
                    [22317, 4765, 4765, 5211, 4765, 9627, 5211, 4765,
                     4765, 5211, 9627, 4765, 5211, 4765, 4765])
        check(counts == expected, "example counts")
        print("All multiples of h modulo", m, counts)


# Sparse formal vector polynomials modulo constants in n. A key gives the
# degree in n, component (0 or 1), and powers of all previously added lags.
def degree(p):
    return max(k[0] for k in p)


def lead(p):
    d = degree(p)
    return frozenset((k, v) for k, v in p.items() if k[0] == d)


def difference(p, q):
    return {k: c for k in p.keys() | q.keys() if (c := p.get(k, 0) - q.get(k, 0))}


def weight(row):
    check(row and all(row), "zero exponent")
    check(len({frozenset(p.items()) for p in row}) == len(row), "collision")
    check(degree(row[0]) == max(map(degree, row)), "mark below maximum")
    return tuple(len({lead(p) for p in row if degree(p) == d}) for d in range(4, 0, -1))


def duplicate(p, shifted):
    return {(d-k, coord, lags+(k,)): c*comb(d, k)
            for (d, coord, lags), c in p.items()
            for k in range(d if shifted else 1)}


def next_row(row):
    old = weight(row)
    all_terms = [duplicate(p, False) for p in row]
    all_terms.extend(duplicate(p, True) for p in row if degree(p) > 1)
    check(weight(all_terms) == old, "duplication changed weight")
    mark = all_terms[0]
    choices = range(1, len(all_terms))
    j = min(choices, key=lambda i: degree(all_terms[i]))
    if degree(all_terms[j]) == degree(mark):
        j = max(choices, key=lambda i: degree(difference(mark, all_terms[i])))
    result = [difference(p, all_terms[j]) for i, p in enumerate(all_terms) if i != j]
    check(weight(result) < old, "nondecreasing row")
    return result


def marked_examples():
    pool = []
    for d in range(1, 5):
        for variant in range(4):
            p = {(d, 0, ()): 1}
            if variant == 1:
                p[d, 1, ()] = -1
            if variant == 2:
                p[max(1, d-1), 1, ()] = 2
            if variant == 3:
                p[d, 0, ()] = -2
            pool.append(p)
    rows = [[p] for p in pool]
    rows.extend([p, q] for p, q in product(pool, repeat=2)
                if degree(p) >= degree(q) and p != q)
    steps = stopped = 0
    for row in rows:
        weight(row)
        for _ in range(6):
            if degree(row[0]) == 1:
                break
            row = next_row(row)
            steps += 1
        stopped += degree(row[0]) > 1
    check((len(rows), steps, stopped) == (160, 712, 104), "rows covered")
    print("Fresh marked rows, nonlinear transitions, capped examples:",
          len(rows), steps, stopped)


if __name__ == "__main__":
    certificates()
    phase_samples()
    marked_examples()
