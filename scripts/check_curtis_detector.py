"""Finite dual bar calculation for Section 9 of research/316-curtis.md.

Run with Python 3.9+ and no third-party dependencies. This checks the
length-two algebra in the indicated degrees. It cannot determine whether
a stable homotopy class exists or what its Hurewicz image is.
"""

from functools import lru_cache


def ensure(ok, msg):
    if not ok:
        raise ValueError(msg)


def odd_choose(n, k):
    """Binomial coefficient modulo two, from the binary expansion."""
    return 0 <= k <= n and (k & n) == k


@lru_cache(maxsize=None)
def coordinates(a, b):
    """Pair Sq^a Sq^b with xi_1^(a+b-3s) xi_2^s using equation (6).

    The bit with index s is the coefficient of that dual basis vector.
    No higher xi can contribute only powers of xi_1 on both sides.
    """
    n = a + b
    return sum(1 << s for s in range(n // 3 + 1) if odd_choose(n - 3 * s, b - s))


@lru_cache(maxsize=None)
def product(a, b):
    """Express Sq^a Sq^b as a sum of admissible pairs or single squares."""
    n = a + b
    mask = coordinates(a, b)
    terms = []
    while mask:
        s = mask.bit_length() - 1
        # The pivot is one and all entries above it are zero.
        col = coordinates(n - s, s)
        ensure(col.bit_length() == s + 1, (a, b, s, col))
        mask ^= col
        terms.append((n - s, s) if s else (n,))
    return tuple(terms)


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def check(j):
    n = 2 ** (j + 1)
    mid = n // 2
    # Work in I tensor_A I. Bits 0,...,n-2 stand for [a|n-a], a=1,...,n-1.
    # Higher bits stand for admissible triples. An admissible word of
    # length at least three always has independent image under multiplication.
    names = {(a, n - a): a - 1 for a in range(1, n)}

    def reduce_at(word, i):
        result = 0
        for term in product(word[i], word[i + 1]):
            new = word[:i] + term + word[i + 2:]
            ensure(len(new) == 2 or new > word, ("order", word, new))
            result ^= normal(new)
        return result

    @lru_cache(maxsize=None)
    def normal(word):
        if len(word) == 3:
            for i in (0, 1):
                if word[i] < 2 * word[i + 1]:
                    return reduce_at(word, i)
        return 1 << names.setdefault(word, len(names))

    mult = [coordinates(a, n - a) for a in range(1, n)]
    for h in (mid, n):
        ensure(all((coordinates(a, h - a) & 1) == 0 for a in range(1, h)),
               ("not primitive", h))
    image_rank = rank(mult)
    ensure(image_rank == n // 3, ("image", j))

    def multiply(row):
        result = 0
        while row:
            i = row.bit_length() - 1
            result ^= mult[i]
            row ^= 1 << i
        return result

    rels = []
    for a in range(1, n - 1):
        for b in range(1, n - a):
            c = n - a - b
            if a < 2 * b and b < 2 * c:
                word = (a, b, c)
                # [ab|c] and [a|bc] represent the same balanced tensor.
                row = reduce_at(word, 0) ^ reduce_at(word, 1)
                ensure(row.bit_length() <= n - 1, ("leftover triple", word))
                ensure(multiply(row) == 0, ("nonrelation", word))
                ensure((row & (1 << (mid - 1))) == 0, ("pairing", word))
                rels.append(row)

    # A kernel element detected by [xi_1^mid | xi_1^mid].
    cycle = 1 << (mid - 1)
    for term in product(mid, mid):
        ensure(len(term) == 2, ("single square", j))
        cycle ^= 1 << names[term]
    ensure(multiply(cycle) == 0, ("not a cycle", j))
    ensure(cycle & (1 << (mid - 1)), ("zero pairing", j))
    r = rank(rels)
    ensure(rank(rels + [cycle]) == r + 1, ("dependent", j))
    dim = n - 1 - image_rank - r
    ensure(dim == 1, ("inconclusive upper bound", j, dim))
    print(f"{j:2d} {n-2:5d} {n:8d} {n-1:5d} {image_rank:6d} {r:9d} {dim:4d}    1")
    normal.cache_clear()


if __name__ == "__main__":
    print(" j  stem internal pairs imRank relations dim pairing")
    for index in range(1, 7):
        check(index)
