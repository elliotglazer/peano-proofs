"""AP-T01..03. Exhaustive small loop-free binary incidence diagnostics."""
from collections import Counter
from itertools import combinations, product


def check(test):
    if not test:
        raise ArithmeticError("atom diagnostic failed")


def parity(t):
    return bin(t).count("1") & 1


def maps(n):
    edges = list(combinations(range(n), 2))
    for flags in range(1 << len(edges)):
        rows = [0] * n
        for a, (i, j) in enumerate(edges):
            if flags >> a & 1:
                rows[i] ^= 1 << j
                rows[j] ^= 1 << i
        yield tuple(sum(parity(x & row) << j for j, row in enumerate(rows))
                    for x in range(1 << n))


def test_mixing():
    # The common shift y disappears after differencing with slot zero.
    # Columns of the difference list span F_2^t iff its t rows are independent.
    tuples, vectors, incompatible = 0, 0, 0
    for n in (2, 3, 4):
        actions = tuple(maps(n))
        space = range(1 << n)
        for t in (1, 2):
            for r in product(space, repeat=t):
                if 0 in r or len(set(r)) != t:
                    continue
                tuples += 1
                frequencies = Counter(tuple(a[x] for x in r) for a in actions)
                for z in product(space, repeat=t):
                    vectors += 1
                    good_pairs = all(parity(x & v) == parity(y & u)
                                     for (x, u), (y, v) in combinations(zip(r, z), 2))
                    good_self = all(not parity(x & u) for x, u in zip(r, z))
                    # All skew forms on F2^t form a space of dimension t(t+1)/2.
                    expected = (len(actions) << (t * (t + 1) // 2)
                                if good_pairs and good_self else 0)
                    check(frequencies[z] << (n * t) == expected)
                    incompatible += int(good_pairs and not good_self)
    check(incompatible > 0)
    print("AP-T01", tuples, "lists,", vectors, "targets,", incompatible,
          "wrong alternating-only support claims")


def test_fibers():
    tests, strict, fullcase = 0, 0, 0
    for n in range(2, 6):
        N = 1 << n
        for a in maps(n):
            # U the graph of identity on F_2^n; l=(0,e_1).
            D = sum(1 for x in range(N) if x == a[x])
            hits = Counter(a[x] ^ x ^ 1 for x in range(N))
            check(len(hits) * D == N and all(v == D for v in hits.values()))
            selected = Counter(a[x] ^ x ^ 1 for x in range(N) if x & 1)
            check(sum(selected.values()) * 2 == N)
            for j in range(1, 6):
                tests += 1
                check(sum(v**j for v in hits.values()) == N * D**(j - 1))
                lhs = sum(v**j for v in selected.values()) << j
                rhs = N * D**(j - 1)
                check(lhs >= rhs)
                strict += int(lhs > rhs)
            fullcase += int(D > 1)
    check(strict and fullcase)
    print("AP-T02", tests, "fiber powers,", strict, "strict lower bounds,",
          fullcase, "noninjective cases")


def test_polar():
    # C is the first axis in H=(F_2)^2. At fixed r on the second
    # axis a coefficient is indexed by (u,r). x is the loop-free bit table.
    # Compare direct C-average of the square to the translated packet identity.
    cases = 0
    negatives = 0
    for n in (1, 2, 3):
        N = 1 << n
        words = range(N)
        coeff = [[(13 * u * r + r + 4 * u + 2) % 11 - 5
                  for u in words] for r in words]
        for a in maps(n):
            for y in words:
                p = [sum(c * (-1)**parity((y ^ a[r]) & u)
                         for u, c in enumerate(row))
                     for r, row in enumerate(coeff)]
                rhs = sum(v*v for v in p)
                lhs = 0
                for t in words:
                    wave = sum(c * (-1)**(parity(y & u) ^ parity(t & r) ^
                                           parity(r & a[u]))
                               for r, row in enumerate(coeff)
                               for u, c in enumerate(row))
                    lhs += wave * wave
                check(lhs == N * rhs)
                wrong = sum(sum(c * (-1)**parity(y & u)
                                for u, c in enumerate(row))**2
                            for row in coeff)
                negatives += int(rhs != wrong)
                cases += 1
    check(negatives)
    print("AP-T03", cases, "polar identities,", negatives,
          "failures after dropping the shift")


if __name__ == "__main__":
    test_mixing()
    test_fibers()
    test_polar()
