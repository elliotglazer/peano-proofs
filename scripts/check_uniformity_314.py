#!/usr/bin/env python3
"""Finite stress tests for (D18), D.9 and (G24) of the chromatic Smith paper.

Run with Python 3.9+ and the standard library. The default tests use a fixed
pivot order and compare with dense elimination. Pass --diagnose-v8 to replay
the exploratory insertion-order pivot counts, which are not reliable ranks.
No topology verifier or unbounded witness search is implemented here.
"""

import argparse
from collections import Counter
from math import inf


def check(condition, detail):
    """Keep checks active even when Python is run with optimization."""
    if not condition:
        raise AssertionError(detail)


# The final three entries are the corrected total rank, first failure degree
# and number of degrees with nontrivial kernel after deleting a_{2,1}.
# All sparse and dense positive tests must have full column rank separately.
OPERATION_CASES = (
    # p, bound, number of polynomial variables, total columns, deletion data
    (2, 36, 5, 756, 716, 3, 30),
    (3, 78, 3, 463, 449, 16, 13),
    (5, 106, 2, 123, 119, 48, 4),
    (7, 118, 2, 49, 47, 96, 2),
)


def add_mod(vector, row, value, p):
    value = (vector.get(row, 0) + value) % p
    if value:
        vector[row] = value
    else:
        vector.pop(row, None)


def sparse_rank(columns, p):
    """Use the SAME total row order on every column in this matrix."""
    pivots = {}
    for source in columns:
        col = source.copy()
        while col:
            row = min(col)
            factor = col[row]
            if row not in pivots:
                inv = pow(factor, -1, p)
                pivots[row] = {r: v * inv % p for r, v in col.items()}
                break
            for r, v in pivots[row].items():
                add_mod(col, r, -factor * v, p)
    return len(pivots)


def dense_rank(columns, p):
    """Independently row-reduce the rectangular matrix, reversing row order."""
    if not columns:
        return 0
    rows = sorted(set().union(*columns), reverse=True)
    matrix = [[col.get(row, 0) for col in columns] for row in rows]
    rank = 0
    for j in range(len(columns)):
        pivot = next((i for i in range(rank, len(rows)) if matrix[i][j]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        top = matrix[rank]
        for i in range(rank + 1, len(rows)):
            lower = matrix[i]
            if lower[j]:
                # Multiply through by the invertible pivot to avoid division.
                matrix[i] = [(top[j] * u - lower[j] * v) % p
                             for u, v in zip(lower, top)]
        rank += 1
    return rank


def historical_v8_count(columns, p):
    """Reproduce a discarded diagnostic, solely to locate two old overcounts.

    Using the first inserted row of a different dictionary for every column
    need not produce triangular pivots. Bound the replay to the maximum
    observed loop depth of five. This count never supplies the tested rank.
    """
    table = {}
    for source in columns:
        col = source.copy()
        iterations = 0
        while col:
            iterations += 1
            check(iterations <= 5, "unexpected historical replay path")
            key, value = next(iter(col.items()))
            if key not in table:
                inverse = pow(value, -1, p)
                table[key] = {k: v * inverse % p for k, v in col.items()}
                break
            for k, v in table[key].items():
                add_mod(col, k, -value * v, p)
    return len(table)


def operation_columns(p, limit, mode):
    """Yield the matrix of positive operations separately in every degree.

    The exponent slots are Z_1,...,Z_L followed at odd primes by X_0,...,X_L.
    Z_0 equals 1. A row key is (positive operation index, output exponents),
    with index -1 for the odd-primary Bockstein.
    """
    check(mode in ("sparse", "dense", "deletion"), mode)
    odd = p != 2
    polynomial = []
    i = 1
    while True:
        degree = 2 * p**i - 2 if odd else 2**i - 1
        if degree > limit:
            break
        polynomial.append(degree)
        i += 1
    count = len(polynomial)
    exterior = [2 * p**i - 1 for i in range(count + 1)] if odd else []
    degrees = polynomial + exterior
    unit = (0,) * len(degrees)
    words = [[] for _ in range(limit + 1)]

    def generate(index, degree, powers):
        if index == len(degrees):
            words[degree].append(powers)
            return
        upper = (limit - degree) // degrees[index]
        if index >= count:
            upper = min(upper, 1)
        for exponent in range(upper + 1):
            generate(index + 1, degree + exponent * degrees[index],
                     powers + (exponent,))

    generate(0, 0, ())
    series = []
    for slot in range(len(degrees)):
        letter = list(unit)
        letter[slot] = 1
        terms = [(0, tuple(letter), 1)]
        if slot < count:
            # Slot i-1 stands for generator Z_i, so r=i gives a constant.
            i = slot + 1
            for r in range(1, i + 1):
                coeff = 0
                if r == 1:
                    coeff = 1 + slot % (p - 1)
                    if mode == "deletion" and i == 2:
                        coeff = 0
                elif mode == "dense":
                    coeff = 1 + (slot + 2 * r) % (p - 1)
                if coeff:
                    target = list(unit)
                    if r < i:
                        target[slot - r] = p**r
                    terms.append(((p**r - 1) // (p - 1), tuple(target), coeff))
        series.append(terms)

    def weight(powers):
        return sum(a * b for a, b in zip(degrees, powers))

    def column(monomial, source_degree):
        # The series fixes exterior letters, already in increasing order.
        product = {(0, unit): 1}
        for slot, multiplicity in enumerate(monomial):
            for _ in range(multiplicity):
                result = {}
                for (a, left), c in product.items():
                    for b, right, h in series[slot]:
                        target = tuple(u + v for u, v in zip(left, right))
                        add_mod(result, (a + b, target), c * h, p)
                product = result
        answer = {}
        shift = 2 * (p - 1) if odd else 1
        for (a, target), value in product.items():
            if a:
                check(weight(target) + shift * a == source_degree, "bad degree")
                add_mod(answer, (a, target), value, p)
        sign = 1
        for slot in range(count, len(degrees)):
            if monomial[slot]:
                target = list(monomial)
                target[slot] -= 1
                if slot > count:
                    target[slot - count - 1] += 1
                check(weight(target) + 1 == source_degree, "bad Bockstein")
                add_mod(answer, (-1, tuple(target)), sign, p)
                sign = -sign
        return answer

    for degree in range(1, limit + 1):
        yield count, degree, [column(word, degree) for word in words[degree]]


def deletion_invariants(p, limit):
    """Count explicit independent kernel elements after deleting a_{2,1}.

    Write c = a_{3,1}/a_{1,1}. The total series fixes Z_2 and
    W = Z_3 - c Z_2^p Z_1. At odd primes it also fixes the Bockstein
    cycles X_2 - Z_2 X_0 and X_3 - c Z_2^p X_1 - W X_0. These form
    part of a triangular change of generators. Their monomials give
    a lower bound, compared with the observed nullity in every degree.
    """
    counts = [1] + [0] * limit
    for i in (2, 3):
        degree = p**i - 1 if p == 2 else 2 * p**i - 2
        for j in range(degree, limit + 1):
            counts[j] += counts[j - degree]
        if p != 2:
            for j in range(limit, degree, -1):
                counts[j] += counts[j - degree - 1]
    return counts


def test_operations(diagnose):
    print("p bound mode columns rank first_failure deficient_degrees")
    deltas = []
    for p, limit, variables, total, deleted, first, failures in OPERATION_CASES:
        explicit = deletion_invariants(p, limit)
        for mode in ("sparse", "dense", "deletion"):
            deficient = []
            ncols = rank = 0
            for count, degree, columns in operation_columns(p, limit, mode):
                check(count == variables, (p, count))
                dimension = sparse_rank(columns, p)
                check(dimension == dense_rank(columns, p), (p, mode, degree))
                expected_kernel = explicit[degree] if mode == "deletion" else 0
                check(len(columns) - dimension == expected_kernel,
                      ("kernel mismatch", p, mode, degree))
                if diagnose:
                    previous = historical_v8_count(columns, p)
                    if previous != dimension:
                        deltas.append((p, mode, degree, dimension, previous))
                ncols += len(columns)
                rank += dimension
                if dimension != len(columns):
                    deficient.append(degree)
            observed = (rank, min(deficient, default=None), len(deficient))
            expected = ((deleted, first, failures) if mode == "deletion"
                        else (total, None, 0))
            check(ncols == total and observed == expected, (p, mode, observed))
            print(p, limit, mode, ncols, rank, observed[1] or "-", len(deficient))
    if diagnose:
        expected = [(2, "deletion", 35, 56, 57), (3, "deletion", 70, 18, 19)]
        check(deltas == expected, deltas)
        print("p mode degree corrected_rank old_v8_pivot_count")
        for row in deltas:
            print(*row)


# The histogram at position j counts subgroups H with loss ell(G,H)=j.
# The subsequent counts use all subgroups, without conjugacy compression.
GROUP_CASES = (
    # (p, a, b, q), histogram, nonmonotone, normal, candidates, edge,
    # proper normal, assigned values, simultaneous thresholds
    ((2, 16, 2, 15), (1, 3, 8, 8, 16), 32, 2277, 2289, 2133, 3012, 11556, 108),
    ((2, 16, 4, 3), (1, 5, 13, 10, 8), 42, 2397, 2436, 1974, 3765, 10323, 111),
    ((2, 32, 2, 15), (1, 3, 9, 8, 16, 16), 72, 6429, 6444, 6150, 10293, 30051, 159),
    ((3, 27, 3, 10), (1, 7, 6), 0, 300, 309, 273, 153, 798, 42),
    ((3, 27, 9, 4), (1, 7, 16, 12), 12, 2238, 2286, 1974, 2631, 8100, 108),
)


def p_valuation(number, p):
    check(number > 0, "positive input required")
    result = 0
    while number % p == 0:
        number //= p
        result += 1
    return result


def subgroup_counts(p, a, b, q):
    """Enumerate C_a semidirect C_b, with the second generator acting by q."""
    check(a == p**p_valuation(a, p) and b == p**p_valuation(b, p),
          "orders must be powers of p")
    check(1 < q < a and pow(q, b, a) == 1, "invalid action")
    group = range(a * b)
    action = [pow(q, j, a) for j in range(b)]
    mul = [[(x % a + action[x // a] * (y % a)) % a
            + a * ((x // a + y // a) % b) for y in group] for x in group]
    inverse = [row.index(0) for row in mul]
    conjugate = [[mul[mul[x][y]][inverse[x]] for y in group] for x in group]

    def adjoin(h, x):
        # The queue enumerates the reachable elements by multiplying by x
        # followed by an arbitrary element of h. Finiteness supplies inverses.
        seen = set(h)
        pending = list(h)
        index = 0
        while index < len(pending):
            y = mul[pending[index]][x]
            index += 1
            if y in seen:
                continue
            for z in h:
                w = mul[y][z]
                if w not in seen:
                    seen.add(w)
                    pending.append(w)
        return tuple(sorted(seen))

    subgroups = [(0,)]
    label = {(0,): 0}
    index = 0
    while index < len(subgroups):
        h = subgroups[index]
        index += 1
        elements = set(h)
        for x in group:
            if x not in elements:
                k = adjoin(h, x)
                if k not in label:
                    label[k] = len(subgroups)
                    subgroups.append(k)

    # Use subgroup IDs for all array indices. The sorted list controls only
    # the order of iteration in the acyclic shortest-path calculation.
    ids = range(len(subgroups))
    order = sorted(ids, key=lambda i: len(subgroups[i]))
    full = label[tuple(group)]
    sets = [set(h) for h in subgroups]
    conj = [[label[tuple(sorted(conjugate[g][x] for x in h))] for g in group]
            for h in subgroups]
    classes = [set(row) for row in conj]
    leq = [[h <= k for k in sets] for h in sets]
    normal = [[leq[h][k] and all(conj[h][x] == h for x in subgroups[k])
               for k in ids] for h in ids]
    dist = [[0 if h == k else inf for k in ids] for h in ids]
    for k in order:
        for h in order:
            if h == k or not normal[h][k]:
                continue
            if any(len(adjoin(subgroups[h], x)) == len(subgroups[k])
                   for x in subgroups[k]):
                for j in order:
                    dist[j][k] = min(dist[j][k], dist[j][h] + 1)
    check(all((dist[h][k] != inf) == leq[h][k] for h in ids for k in ids),
          "chain reachability")
    loss = [dist[h][full] for h in ids]
    check(loss[0] == 2, "unexpected cyclic length from the trivial subgroup")
    # Independent formula for the subgroup generated by the second factor.
    exponent = p_valuation(a, p)
    step = p_valuation(q - 1, p)
    check(step > 0, "nontrivial valuation required")
    complement = label[tuple(range(0, a * b, a))]
    check(loss[complement] == (exponent + step - 1) // step,
          "wrong length at the cyclic complement")

    nonmonotone = normal_cases = candidates = edge = proper = 0
    values = simultaneous = 0
    for target in order:
        t = loss[target]
        nonmonotone += sum(leq[target][k] and loss[k] > t for k in order)
        check(all(loss[j] == t for j in classes[target]), "conjugacy")
        if target == full:
            continue
        for n in (0, 1, 2):
            for m in range(n, n + t):
                # All heights at least this threshold remain possible in G24.
                low = [n if j == full else min(m, n + loss[j]) for j in ids]
                check(low[target] == m, "previous witness failed")
                for k in order:
                    if k not in classes[target]:
                        for h in classes[target]:
                            if normal[h][k]:
                                normal_cases += 1
                                for i in range(low[k], m + 1):
                                    candidates += 1
                                    check(m < i + dist[h][k], (target, k, i, m))
                                    edge += int(m + 1 == i + dist[h][k])
                    else:
                        for j in order:
                            if j != k and normal[j][k]:
                                proper += 1
                                for i in range(low[k], m + 1):
                                    check(m < i + dist[j][k], (k, j, i, m))

                # These are prescribed bits on conjugacy classes. No lift in
                # a topological category is being computed in this finite test.
                assigned = {}
                for j in reversed(order):
                    if j in assigned:
                        continue
                    bit = int(j in classes[target])
                    check(all(value in (0, 1) for value in assigned.values()),
                          "a positive power would alter a prescribed value")
                    for h in classes[j]:
                        assigned[h] = bit
                check(assigned[full] == 0 and assigned[target] == 1, "cone")
                values += len(assigned)

    for n in (0, 1, 2):
        low = [n for _ in ids]
        for j in order:
            if j != full:
                for h in classes[j]:
                    low[h] = max(low[h], n + loss[j])
        for h in order:
            high = min(n + loss[k] + dist[h][k] for k in order if leq[h][k])
            check(low[h] == high == n + loss[h], (h, n, low[h], high))
            simultaneous += 1
    histogram = Counter(loss)
    return (tuple(histogram[i] for i in range(max(loss) + 1)),
            nonmonotone, normal_cases, candidates, edge, proper,
            values, simultaneous)


def test_groups():
    print("p a b q subgroups nonmonotone normal candidates margin_one "
          "proper_normal assigned_values thresholds")
    sums = [0] * 8
    for parameters, *expected in GROUP_CASES:
        observed = subgroup_counts(*parameters)
        check(observed == tuple(expected), (parameters, observed))
        row = (sum(observed[0]), *observed[1:])
        print(*parameters, *row)
        sums = [x + y for x, y in zip(sums, row)]
    check(sums == [176, 158, 13641, 13764, 12504, 19854, 60828, 528], sums)
    print("totals", *sums)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diagnose-v8", action="store_true",
                        help="locate the two superseded exploratory counts")
    args = parser.parse_args()
    test_operations(args.diagnose_v8)
    test_groups()
    print("Finite checks passed.")


if __name__ == "__main__":
    main()
