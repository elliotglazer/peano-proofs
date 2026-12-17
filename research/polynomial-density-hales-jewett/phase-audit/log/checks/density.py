"""Finite diagnostics for the R38 localization and suffix arguments."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product


def check(test):
    if not test:
        raise ValueError("density diagnostic rejected")


def parity(x):
    return bin(x).count("1") & 1


@lru_cache(maxsize=None)
def cells(k):
    return tuple(combinations(range(k), 2))


@lru_cache(maxsize=None)
def mono(k, x):
    return x + sum(((x >> i) & (x >> j) & 1) << (k + l)
                   for l, (i, j) in enumerate(cells(k)))


def evaluate(k, q, x):
    return parity(q & mono(k, x))


def masks(k):
    # Work from complements of codimension-two subspaces as truth tables.
    planes = set()
    for a, b in combinations(range(1, 1 << k), 2):
        def f(x):
            return parity(a & x) | parity(b & x)
        q = sum(f(1 << i) << i for i in range(k))
        q += sum((f((1 << i) + (1 << j)) ^ f(1 << i) ^ f(1 << j))
                 << (k + l) for l, (i, j) in enumerate(cells(k)))
        check(all(evaluate(k, q, x) == f(x) for x in range(1 << k)))
        planes.add(q)
    return sorted(planes), sorted({a ^ b for a in planes for b in planes})


def rank(rows):
    rows = list(rows)
    result = 0
    while any(rows):
        pivot = max(rows)
        rows = [min(row, row ^ pivot) for row in rows]
        result += 1
    return result


@lru_cache(maxsize=None)
def rows(k, pairs):
    r = [0] * k
    for l, (i, j) in enumerate(cells(k)):
        if pairs & (1 << l):
            r[i] |= 1 << j
            r[j] |= 1 << i
    return tuple(r)


def suffix_rank(r, l):
    return rank(x >> l for x in r[l:])


@lru_cache(maxsize=None)
def predictors(k, pairs):
    polar = rows(k, pairs)
    pred = []
    for i in range(k):
        # Solve only in strictly later columns, never reading loop i.
        later = ((1 << k) - 1) ^ ((1 << (i+1)) - 1)
        for y in range(0, 1 << k, 1 << (i+1)):
            if all(parity(polar[j] & (y ^ (1 << i))) == 0
                   for j in range(i + 1, k)):
                check(y & ~later == 0)
                pred.append(y)
                break
        else:
            pred.append(0)
    return tuple(pred)


def run_length(k, q):
    for i, y in enumerate(predictors(k, q >> k)):
        if (q >> i) & 1 != evaluate(k, q, y):
            return i
    return k


def suffix_test(k):
    full, sums = masks(k)
    check(not set(full).intersection(sums))
    histogram = Counter()
    losses = bad_without_loss_test = predictions = 0
    for q in full + sums:
        score = sum(1-2*evaluate(k, q, x) for x in range(1 << k))
        score = Q(score, 1 << k)
        if q in full:
            check(score == -Q(1, 2))
            continue
        check(score in [1, Q(1, 2), Q(1, 4)])
        histogram[score] += 1
        r = rows(k, q >> k)
        check(rank(r) <= 4)
        prefix = run_length(k, q)
        for l in range(1, k-1):
            if suffix_rank(r, l) == rank(r):
                check(prefix >= l)
                predictions += 1
            else:
                losses += 1
                if prefix < l:
                    bad_without_loss_test += 1
    if k >= 3:
        check(bad_without_loss_test > 0)
    print("k", k, "planes", len(full), "sums", len(sums),
          "means", sorted((str(t), n) for t, n in histogram.items()),
          "forced", predictions, "drops", losses,
          "false unqualified", bad_without_loss_test)


def independence(k):
    # Conditional on ALL nonloop bits and all later loops, exactly
    # one completion of the first l loops passes the l predictions.
    total = 0
    for pairs in range(1 << len(cells(k))):
        counts = [Counter() for _ in range(k)]
        for loops in range(1 << k):
            length = run_length(k, loops | (pairs << k))
            for l in range(1, length+1):
                counts[l-1][loops >> l] += 1
        for l, counter in enumerate(counts, 1):
            check(len(counter) == 1 << (k-l))
            check(all(n == 1 for n in counter.values()))
            total += len(counter)
    print("all later-loop conditions", k, total)


def walsh(x):
    table = list(x)
    length = 1
    while length < len(table):
        for j in range(len(table)):
            if j & length == 0:
                a, b = table[j], table[j | length]
                table[j], table[j | length] = a+b, a-b
        length *= 2
    return table


def localization(k):
    full, sums = masks(k)
    n = 1 << (k+len(cells(k)))
    err_constant = 0
    tables = []
    if k == 2:
        for pattern in range(1 << n):
            tables.append([1-2*((pattern >> j) & 1) for j in range(n)])
    else:
        for a in range(1, 129):
            tables.append([1 if (pow(2+a, j+1, 257)+17*j) % 251 < 81
                           else -1 for j in range(n)])
    fourth = lower = 0
    for s in tables:
        W = walsh(s)
        h = walsh([w if i in full else 0 for i, w in enumerate(W)])
        # Here h is scaled by n. Averaging h^2 over n costs denominator n^3.
        check(sum(x**3 for x in h) == 0)
        W2 = walsh([x*x for x in h])
        check(not any(x for i, x in enumerate(W2) if i not in sums))
        m = Q(sum(s), n)
        A = Q(sum(x*x for x in h), n**3)
        B = 1 - m*m - A
        H4 = Q(sum(x**4 for x in h), n**5)
        D = Q(sum(W[i]**2 for i in sums if i), n**2)
        check(H4 <= 6*A + B)
        fourth += 1
        if not -1 < m <= 0:
            continue
        u = -m
        check(A*A * max(Q(0), 2*u-(1+u)*B/(1-m*m))**2
              <= D * (6*A+B-A*A))
        lower += 1
    # Mix a fixed negative constant with a full character equally.
    # The joint mean equals -1/2 but its conditional mean is not constant.
    m = -Q(1, 2)
    A = Q(1, 2)
    B = 1 - m*m - A
    u = -m
    lhs = A*A * max(0, 2*u-(1+u)*B/(1-m*m))**2
    check(0 < lhs <= Q(1, 4) * (6*A+B-A*A))
    err_constant += 1
    print("localization", k, "fourth", fourth, "local", lower,
          "constant required", err_constant)


def arithmetic():
    a, p, q = Q(81, 250), Q(52, 1000), Q(66, 1000)
    u = 1-2*a
    v = 1-u*u
    check(3*v/5 > Q(5, 12))
    check(Q(69, 100)*Q(12, 125) >= q)
    check(2*u-(1+u)*Q(2, 5) > 0)
    gain = 2*u*p/(1+u) - p*p/(4*q*(1+u)**2)
    weaker = Q(213, 10000)
    count = a*a + a*(1-a)*(-Q(1, 2)+weaker)
    check(gain > weaker and Q(11, 200)*Q(2, 5) > weaker)
    check(count > Q(1, 10000))
    check(count < Q(13, 100000))
    print("gain", gain, "count", count, "margin", count-Q(1, 10000))


if __name__ == "__main__":
    for k in (2, 3, 4, 5):
        suffix_test(k)
    independence(5)
    localization(2)
    localization(3)
    arithmetic()
