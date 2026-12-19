"""Exhaust the binary column tests of Aschbacher 10.4, Case 8.

The predicates are those of Asc81cPfCheck and Asc81cPfCheckT in
CFSG/Quasithin/Background at a41915e0ff87cecea74bdae2913db9b498a39c90.
All input matrices and words are generated here. No files are read.
"""

from collections import Counter
from itertools import product


def check(ok, message):
    if not ok:
        raise ValueError(message)


def linear(columns):
    """Table of a binary linear map. Bit k selects column k."""
    values = [0]
    for column in columns:
        values += [v ^ column for v in values]
    return tuple(values)


def mul(a, b):
    return tuple(a[v] for v in b)


def power(a, exponent):
    result = tuple(range(len(a)))
    while exponent:
        if exponent & 1:
            result = mul(result, a)
        exponent >>= 1
        if exponent:
            a = mul(a, a)
    return result


def fixed(a):
    return {i for i, v in enumerate(a) if i == v}


def words(a, b, length):
    """Return the distinct values of all positive words, including the empty one.

    A shortest word has shortest prefixes. At each step extend only the
    products newly reached in the preceding step, by right multiplication.
    """
    frontier = {tuple(range(len(a)))}
    reached = frontier.copy()
    for _ in range(length):
        frontier = {mul(w, s) for w in frontier for s in (a, b)} - reached
        if not frontier:
            break
        reached.update(frontier)
    return sorted(reached)


def has_witness(n, a, b, length):
    """Both generators already cube to one. Test the involution criterion."""
    one = tuple(range(1 << n))
    common = fixed(a) & fixed(b)
    for u in words(a, b, length):
        if u != one and mul(u, u) == one:
            sums = {d ^ i ^ v for d in common for i, v in enumerate(u)}
            # At least one or two distinct nonzero vectors, respectively.
            if len(sums - {0}) >= n - 2:
                return True
    return False


def pair_result(n, x, t, rounds):
    one = tuple(range(1 << n))
    if mul(x, t) == mul(t, x):
        return "commute"
    if has_witness(n, x, t, 10):
        return "plain"
    choices = [v for v in words(x, t, 4) if power(v, 3) == one]
    for a, b in product(choices, repeat=2):
        if len(fixed(a) & fixed(b)) >= 2 and has_witness(n, a, b, 4):
            return "changed"
    if n == 3:
        group = set(words(x, t, rounds))
        if len(group) == 21 and one in group and all(
            mul(v, s) in group for v in group for s in (x, t)
        ):
            return "closed"
    return "failure"


def enumerate_columns(n, x):
    one = tuple(range(1 << n))
    pairs = []
    partners = []
    count = 0
    for columns in product(one, repeat=n):
        count += 1
        t = linear(columns)
        # Testing the cube on all vectors is equivalent to testing the basis.
        if power(t, 3) != one or len(fixed(t)) != 1 << (n - 2):
            continue
        if fixed(x) & fixed(t) == {0}:
            pairs.append(t)
        # Partners have their own filter, independent of the pair test.
        if mul(x, t) != mul(t, x) and all(
            power(w, 21) == one for w in words(x, t, 4)
        ):
            partners.append(t)
    return count, pairs, partners


def conjugates(x, t, one):
    # For each accepted c the inverse is c^20.
    return sorted({mul(c, mul(x, power(c, 20))) for c in words(x, t, 2)
                   if power(c, 21) == one})


def violates_law(a, b, one):
    return mul(a, b) != mul(b, a) and any(
        power(w, 21) != one for w in words(a, b, 2)
    )


def triple_counts(x, partners, length):
    """Test every ordered pair, including the diagonal, with first member x."""
    one = tuple(range(len(x)))
    points = {t: conjugates(x, t, one) for t in partners}
    short = {t: set(words(x, t, length)) for t in partners}
    counts = Counter()
    for a, b in product(partners, repeat=2):
        if fixed(x) & fixed(a) & fixed(b) != {0}:
            counts["filtered"] += 1
        elif any(violates_law(s, t, one) for s in points[a] for t in points[b]):
            counts["conjugates"] += 1
        elif b in short[a]:
            counts["member"] += 1
        else:
            counts["failure"] += 1
    return counts


def main():
    # Counts in first-success order. The controls shorten one search at a time.
    expected = {
        3: (512, (0, 24, 0, 24), 24, (0, 288, 288)),
        4: (65536, (2, 366, 144, 0), 144, (6912, 13824, 0)),
    }
    total = 0
    for n in (3, 4):
        x = linear([2, 3] + [1 << k for k in range(2, n)])
        count, pairs, partners = enumerate_columns(n, x)
        total += count
        p = Counter(pair_result(n, x, t, 25) for t in pairs)
        q = triple_counts(x, partners, 6)
        first = tuple(p[k] for k in ("commute", "plain", "changed", "closed"))
        second = tuple(q[k] for k in ("filtered", "conjugates", "member"))
        check(sum(first) == len(pairs), f"Pair failures at n={n}: {p}")
        check(sum(second) == len(partners) ** 2, f"Triple failures at n={n}: {q}")
        observed = count, first, len(partners), second
        check(observed == expected[n], f"Unexpected counts at n={n}: {observed}")
        print(f"n={n}, arrays {count}, pair counts {first}")
        print(f"Partners {len(partners)}, ordered pairs {len(partners)**2}, triple counts {second}")
        if n == 3:
            lost_pairs = sum(pair_result(n, x, t, 4) == "failure" for t in pairs)
            lost_triples = triple_counts(x, partners, 4)["failure"]
            check((lost_pairs, lost_triples) == (24, 60), "Unexpected control results")
            print(f"Control with four closure rounds, pair failures {lost_pairs}")
            print(f"Control with membership length four, triple failures {lost_triples}")
    print(f"Arrays tested {total}, unmodified test failures 0")


if __name__ == "__main__":
    main()
