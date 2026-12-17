"""Finite controls for colored common links and a masked scalar correction."""
from itertools import product
from math import comb


def check(b):
    if not b:
        raise ArithmeticError("link diagnostic failed")


def signs():
    sizes = []
    for k in range(7):
        n = 2**k
        D = [[(-1)**bin(x & y).count("1") for y in range(n)] for x in range(n)]
        check(sum(map(sum, D)) == n)
        for x, y in product(range(n), repeat=2):
            check(sum(a*b for a, b in zip(D[x], D[y])) == n * (x == y))
            # Two colors 0 and 2. Color 1 remains available for all other links.
            first = tuple(0 if i == x else 1 for i in range(n)) + (0,)*n
            second = (1,)*n + tuple(1 if i == y else 0 for i in range(n))
            changed = {i for i in range(2*n) if first[i] != second[i]}
            check(changed == {x, n+y})
            links = {(i, n+j): 1+D[i][j] for i, j in ((x, y),)}
            check(links[x, n+y] in (0, 2))
        sizes.append(n)
    print("px:links binary character signs and two changed blocks at sizes", *sizes)


def raw():
    total = hits = wrong = 0
    for singleton in product(range(2), repeat=3):
        for edges in product(range(3), repeat=3):
            total += 1
            hits += singleton == (0, 0, 0) and edges == (2, 0, 2)
    check(hits * 2**3 * 3**comb(3, 2) == total)
    wrong = hits * 2**3 * 2**comb(3, 2)
    check(wrong != total)
    print("raw prescription", hits, "hit in", total, "binary-only denominator", wrong)


def masked_correction():
    # H=F_2^2 with dot pairing, A and A-perp are its first and second axes.
    # The correction is (-1)^sum C_ij r_i r_j on active pairs.
    # Pair 12 unavailable, pair colors 0 and 1 coded, color 2 also represents 1.
    agreements = broken = count = 0
    for a in product(range(4), repeat=3):
        r = tuple(x & 1 for x in a)
        y = tuple(x >> 1 for x in a)
        for u, v in product(range(3), repeat=2):
            mask = [(0, 1, int(u != 0)), (0, 2, int(v != 0))]
            def factor(z):
                return (-1)**(sum(w*z[i]*z[j] for i, j, w in mask) % 2)
            raw_factor = factor(r)*factor(y)
            corrected = raw_factor*factor(r)
            check(corrected == factor(y))
            broken += raw_factor != factor(y)
            if u == 2 or v == 2:
                # Use the collapsed 1 representative one edge at a time.
                old = (1 if u == 2 else u)*y[0]*y[1]+(1 if v == 2 else v)*y[0]*y[2]
                check(corrected == (-1)**(old % 2))
                agreements += 1
            count += 1
    check(broken > 0 and agreements > 0)
    print("px:mask + px:cov", count, "corrected phases,", agreements,
          "using an extra representative,", broken, "wrong uncorrected")


if __name__ == "__main__":
    signs()
    raw()
    masked_correction()
