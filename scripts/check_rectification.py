"""Exact finite controls for Signed sphere tests and rectification over varying primes.

Python 3.11+, stdlib. All finite domains are specified below.
These examples inspect indices and signs. They prove no stable comparison.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


def require(ok, message):
    if not ok:
        raise ValueError(message)


def reject(test, expected):
    try:
        test()
    except ValueError as exc:
        if str(exc) == expected:
            return
        raise
    raise ValueError("accepted invalid data " + expected)


def parity(order):
    return sum(x > y for i, x in enumerate(order) for y in order[i + 1:]) % 2


def evaluate(slots, spheres):
    """The evaluation assigns a single independent sphere tag to each slot."""
    require(len(slots) == len(spheres), "length")
    require(len(set(slots)) == len(slots), "slot collision")
    require(len(set(spheres)) == len(spheres), "parameter collision")
    return dict(zip(slots, spheres))


def pair_permutations():
    count = splits = diagonals = 0
    for q, n, p in product(range(6), range(1, 4), (1, 3, 5)):
        base = tuple(product(range(q), range(n), range(p)))
        ordinary = evaluate(base, base)
        for order in permutations(range(q)):
            slots = tuple((order[a], i, j) for a, i, j in base)
            require(evaluate(slots, slots) == ordinary, "augmentation")
            require(parity(slots) == (n * p * parity(order)) % 2, "block sign")
            require(parity([(x, b) for x in slots for b in range(2)]) == 0,
                    "complex block sign")
            count += 1
            for s in range(q + 1):
                mid = n * p * s
                first, last = slots[:mid], slots[mid:]
                require(evaluate(first, first) | evaluate(last, last) == ordinary,
                        "ordered product")
                splits += 1
            if p > 1 and q:
                diagonal = tuple((a, i) for a, i, _ in slots)
                require(len(set(diagonal)) == n * q, "diagonal count")
                reject(lambda: evaluate(slots, diagonal), "parameter collision")
                diagonals += 1
    print(f"complete pairs = {count}, product splits = {splits}, repeated diagonals rejected = {diagonals}")


def rectangular():
    count = 0
    for q, p in product(range(5), (3, 5)):
        for rows in permutations(range(q)):
            for cols in permutations(range(p)):
                image = tuple(product(rows, cols))
                by_letter = tuple((i, j) for j in cols for i in rows)
                # Move the j-th letter of old slot i to slot i*p+j.
                restored = tuple(by_letter[j*q+i] for i in range(q) for j in range(p))
                require(image == restored, "rectangle")
                expected = (p * parity(rows) + q * parity(cols)) % 2
                require(parity(image) == expected, "permutation sign")
                count += 1
    print(f"rectangular reorderings = {count}")


def odd(winding):
    require(winding % 2 == 1, "winding")


def stems_and_frames():
    for k in range(-120, 121):
        half_turns = 2*k + 1
        odd((half_turns + half_turns) // 2)
    count = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for D in range(2*p - 2):
            for s in range(1, 2*p):
                k = 1 + D // (s + 1)
                require(factorial(k) % p, "nonunit factorial")
                count += 1
        # First inadmissible D, with s = 1.
        k = 1 + (2*p-2)//2
        reject(lambda: require(factorial(k) % p, "nonunit factorial"), "nonunit factorial")
    print(f"odd windings = 241, bar endpoints = {count}, inadmissible endpoints rejected = 8")


def check_track(hb, pu, iv, dw, dW, recorded):
    c = -hb + pu - iv - dw
    # i'Y = Z - c + dW and F_L y = Y - v.
    # Subtract the common Z in i' F_L y and F_G z.
    left = (-c + dW - iv) - (-pu)
    require(recorded == left and left == hb + dw + dW, "track")


def flag():
    triples = deleted = changes = pairs = 0
    for hb, pu, iv, dw, dW in product(range(-2, 3), repeat=5):
        check_track(hb, pu, iv, dw, dW, hb + dw + dW)
        triples += 1
    for a in range(4):
        n = 2*(a+1)
        for mask in range(1 << n):
            present = tuple(i for i in range(n) if mask & (1 << i))
            # Leading contraction with a commuting even variable at each bit.
            twice = Counter()
            for i, x in enumerate(present):
                rest = present[:i] + present[i+1:]
                d1 = mask ^ (1 << x)
                require(d1 < mask and d1.bit_count() == len(present)-1, "deletion")
                deleted += 1
                for j, y in enumerate(rest):
                    tag = (tuple(sorted((x, y))), d1 ^ (1 << y))
                    twice[tag] += (-1)**(i+j)
                    pairs += 1
                if x % 2 == 0:  # e_j in the interleaved order
                    j = x//2
                    for subset in range(1, 1 << j):
                        replacement = sum(1 << (2*k) for k in range(j) if subset & (1 << k))
                        if d1 & replacement:
                            continue
                        new = d1 | replacement
                        require(new < mask, "higher term not earlier")
                        require(2 + 2*new.bit_count() > 2*len(present), "higher order")
                        changes += 1
            require(all(v == 0 for v in twice.values()), "leading differential")
    print(f"collar tracks = {triples}, deletions = {deleted}, ordered pairs = {pairs}, higher terms = {changes}")


def dimension(pivots):
    return 2*len(pivots) + 2*sum(a-j for j, a in enumerate(pivots, 1))


def pivots():
    ambient = fixed = missing = 0
    for D in range(1, 11):
        for r in range(1, D+1):
            for a in combinations(range(1, D+2), r):
                if a[-1] == D+1:
                    require(dimension(a) >= 2*D+2, "ambient dimension")
                    ambient += 1
            for a in combinations(range(1, D+2), r+1):
                if a[0] == 1:
                    old = tuple(i-1 for i in a[1:])
                    require(dimension(a) == dimension(old)+2, "fixed line")
                    fixed += 1
                else:
                    require(dimension(a) >= 4*(r+1), "missing fixed line")
                    missing += 1
    print(f"pivot lists with new ambient = {ambient}, fixed line = {fixed}, missing line = {missing}")


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def scale(c, a):
    return (c*a[0], c*a[1])


def conj(a):
    return (a[0], -a[1])


def gram_ok(M, den):
    n = len(M)
    for i in range(n):
        for j in range(i, n):
            entries = [mul(conj(row[i]), row[j]) for row in M]
            dot = tuple(sum(term[u] for term in entries) for u in range(2))
            require(dot == (den**2 * (i == j), 0), "unitary")


def matrix(y):
    """R with z = 4 y / (4+n), c = (4-n)/(4+n), n = ||y||^2 <= 4."""
    n = sum(a*a+b*b for a, b in y)
    den = 4+n
    require(n <= 4, "negative c")
    M = []
    for i, u in enumerate(y):
        row = []
        for j, v in enumerate(y):
            x, k = scale(-2, mul(u, conj(v)))
            row.append((x + den*(i == j), k))
        M.append(row + [scale(4, u)])
    M.append([scale(-4, conj(t)) for t in y] + [(4-n, 0)])
    return M, den


def frames():
    count = boundary = 0
    for d in range(5):
        for y in product(((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)), repeat=d):
            M, den = matrix(y)
            gram_ok(M, den)
            count += 1
            boundary += (M[-1][-1] == (0, 0))
    print(f"unitary disk matrices = {count}, boundary frames = {boundary}")


def negatives():
    reject(lambda: evaluate([1], [1, 2]), "length")
    reject(lambda: evaluate([1, 1], [1, 2]), "slot collision")
    reject(lambda: evaluate([1, 2], [1, 1]), "parameter collision")
    reject(lambda: require(evaluate([1, 2], [2, 1]) == evaluate([1, 2], [1, 2]),
                           "partial swap"), "partial swap")
    reject(lambda: odd(0), "winding")
    reject(lambda: check_track(1, 0, 0, 2, 3, 3), "track")  # missing W
    reject(lambda: check_track(1, 0, 0, 2, 3, 2), "track")  # flipped w
    reject(lambda: check_track(1, 0, 0, 2, 3, 4), "track")  # flipped H
    M, den = matrix([(0, 1), (1, 0)])
    M[-1][0] = scale(-1, M[-1][0])
    reject(lambda: gram_ok(M, den), "unitary")
    reject(lambda: matrix([(1, 0)]*5), "negative c")
    print("extra negative controls rejected = 10")


if __name__ == "__main__":
    pair_permutations()
    rectangular()
    stems_and_frames()
    flag()
    pivots()
    frames()
    negatives()
