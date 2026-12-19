"""Supplementary finite checks for T26. Uses only the Python standard library."""
from itertools import product
from math import comb, factorial
from pathlib import Path
import re


def check(condition):
    if not condition:
        raise ValueError("rejected comparison")


def rejected(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("negative test was accepted")


def nonzero_count(p, k):
    return (p ** k - 1) // 2


def orthogonal_counts():
    # Mixed signs on 1+2 coordinates over F5. Enumerate rank via minors.
    ranks = [0] * 4
    fixed = [0] * 4
    for a, b, c, d, e, f in product(range(5), repeat=6):
        det = a*(d*f-e*e)-b*(b*f-e*c)+c*(b*e-d*c)
        minors = (a*d-b*b, a*f-c*c, d*f-e*e, a*e-b*c,
                  b*e-c*d, b*f-c*e)
        rank = (3 if det % 5 else 2 if any(x % 5 for x in minors)
                else int(any((a, b, c, d, e, f))))
        ranks[rank] += 1
        if b == c == 0:
            fixed[rank] += 1
    check(ranks[1] == 2*nonzero_count(5, 3))
    check(fixed[1] == 2*(nonzero_count(5, 1) + nonzero_count(5, 2)))
    check(sum(fixed) == 625)
    rejected(lambda: check(sum(fixed) == 125))
    print("symmetric 3x3 over F5", ranks, "fixed", fixed)


def support(n):
    axes = [set() for _ in range(1 << n)]
    for p in range(1 << n):
        for x in range(1 << (2*n)):
            if (x & ((1 << n)-1) & p) == 0 and ((x >> n) & ~p) == 0:
                axes[p].add(x)
    for p, a in enumerate(axes):
        check(len(a) == 1 << n)
        for q, b in enumerate(axes):
            check(len(a & b) == 1 << (n - (p ^ q).bit_count()))
    for x in range(1 << (2*n)):
        check(any(x in a for a in axes) == ((x & (x >> n) & ((1 << n)-1)) == 0))
    return (1 << n)*factorial(n)


def odd_part_at_least_five(n):
    for r in (2, 3):
        while n % r == 0:
            n //= r
    return n > 1


def line_checks():
    check(460815505920 % 81 == 0 and 460815505920 % 243 != 0)
    check(161280 % 81 != 0)
    check(next(i for i in range(1, 55) if pow(2, i, 81) == 1) == 54)
    count = 0
    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for e in range(4, 26):
            q = prime ** e
            if q % 4 != 1:
                continue
            count += 1
            check(odd_part_at_least_five(q - 1))
            inner = (q - 1) // 4
            field = inner
            if e % 2 == 0:
                q0 = prime ** (e // 2)
                field = (q0 - 1) ** 2 // 4
                if e % 4 == 2:
                    check(odd_part_at_least_five(q0 - 1))
                else:
                    check(q0 % 8 == 1 and (q - 1) % 16 == 0)
                if prime == 3:
                    check(odd_part_at_least_five(q0 + 1))
            h = 3 if e % 2 == 0 else 2
            order = q * (q - 1) * (q + 1) * e // 2
            sylow_log = (order & -order).bit_length() - 1
            check(field > max(sylow_log + h, (prime + 1) * h))
            for k in range(1, h + 1):
                cost = inner if k >= 2 else field
                check(cost > (6 if prime == 3 else 31) * k)
            for a in range(2, e + 1):
                check((prime ** (a - 1) - 1) * (prime + 1) >=
                      prime ** a - 1)
    rejected(lambda: check((9 - 1)**2 // 4 > 6 * 3))
    rejected(lambda: check(odd_part_at_least_five(25 - 1)))
    print("split line sample", count, "orders and G3 constants passed")


def main():
    orthogonal_counts()
    line_checks()
    check(all(comb(p, 4) % p == 0 for p in (5, 7, 11, 13)))
    rejected(lambda: check(comb(3, 3) % 3 == 0))
    print("axis bounds", [support(n) for n in range(1, 5)])
    rejected(lambda: check(support(5) % 5 != 0))
    cases = [(d, f) for d in range(1, 65) for f in range(1, d+1)
             if d % f == 0 and (2*d-5)*f <= 2*d]
    check(all(2*d+3*f < 4*max(d, 4) for d, f in cases))
    rejected(lambda: check(2*3+3*3 < 4*3))
    print("opposite sample d<=64", len(cases), "survivors", 0)
    root = Path(__file__).resolve().parent
    for note in root.glob("*.md"):
        data = note.read_text(encoding="utf8")
        for link in re.findall(r'\]\(([^)\s]+)\)', data):
            if "://" not in link:
                check((root / link.split("#")[0]).is_file())
        check(data.count("$$") % 2 == 0)
    print("local targets and paired display delimiters passed")
    print("negative tests rejected", 6)


if __name__ == "__main__":
    main()

