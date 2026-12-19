"""Independent permutation tests for Case 95 in Departures.md.

The predicates FC2, FCR, FCB and FCO2 are those of Solomon75Sec5QFC
16-51 and H0 is from Solomon75Sec5QH0 69-94 at the revision in that note.
No source files or generated certificates are inputs.
"""

import argparse
import sys
from itertools import permutations, product
from math import factorial


def centralizer(n):
    """Images of the four ordered pairs, followed by the fixed points."""
    for pairs in permutations(range(4)):
        for flips in product((0, 1), repeat=4):
            first = bytes(2 * pairs[i] + (bit ^ flips[i])
                          for i in range(4) for bit in (0, 1))
            for tail in permutations(range(8, n)):
                yield first + bytes(tail)


def is_even(g):
    return sum(x > y for i, x in enumerate(g) for y in g[i+1:]) % 2 == 0


def cycles(g):
    seen = set()
    result = []
    for i in range(len(g)):
        if i not in seen and g[i] != i:
            cycle = []
            while i not in seen:
                seen.add(i)
                cycle.append(str(i))
                i = g[i]
            result.append("(" + " ".join(cycle) + ")")
    return "".join(result) or "()"


def check(n, omit_b=False):
    def require(test, message):
        if not test:
            raise ValueError(f"n={n} {message}")

    identity = bytes(range(n))
    sigma = bytes(i ^ 1 if i < 8 else i for i in range(n))
    C = set(centralizer(n))
    require(len(C) == 2**4 * factorial(4) * factorial(n-8), "centralizer size")
    require(all(sorted(g) == list(range(n)) for g in C), "invalid permutation")

    # A permutation is its list of images. Substitution computes g after h.
    maps = {g: g + bytes(range(n, 256)) for g in C}
    inverse = {g: bytes(g.index(i) for i in range(n)) for g in C}

    def mul(g, h):
        return h.translate(maps[g])

    def conj(g, h):
        return mul(mul(g, h), inverse[g])

    def comm(g, h):
        return mul(conj(g, h), inverse[h])

    def commutators(group):
        return {comm(g, h) for g in group for h in group}

    def order(g):
        x = g
        for k in range(1, len(C) + 1):
            if x == identity:
                return k
            x = mul(g, x)
        raise ValueError(f"n={n} element order exceeds centralizer size")

    def generate(elements):
        # Each new generator starts a fresh closure under all generators
        # retained so far. In a finite group positive powers supply inverses.
        group = {identity}
        generators = []
        for g in sorted(elements):
            if g in group:
                continue
            generators.append(g)
            todo = list(group)
            while todo:
                x = todo.pop()
                for h in generators:
                    y = mul(h, x)
                    if y not in group:
                        group.add(y)
                        todo.append(y)
        return group

    require(all(mul(g, sigma) == mul(sigma, g) for g in C), "centralizer membership")
    moved = {g: sum(i != j for i, j in enumerate(g)) for g in C}
    orders = {g: order(g) for g in C}
    H0 = generate(g for g in C if is_even(g) and
                  (orders[g] % 2 or
                   (orders[g] == 2 and moved[g] == moved[mul(g, sigma)] == 8)))
    B = {identity}
    if n == 11 and not omit_b:
        B = generate([bytes(range(8)) + bytes((9, 10, 8))])
        require(len(B) == 3, "wrong subgroup on the three fixed points")

    # FC2 and FCB. Test every nonidentity odd-order element, including
    # those in B, to see exactly what removing the exception would change.
    two = {g for g in C if orders[g] & (orders[g] - 1) == 0}
    require(all(8 % orders[g] == 0 for g in two), "FC2 failed")
    failures = {
        b for b in C - {identity} if orders[b] % 2
        and all(orders[mul(b, conj(g, b))] % 2 for g in H0)
    }
    outside = sorted(failures - B)
    require(not outside, "FCB failed outside B at " + ", ".join(map(cycles, outside)))
    require(failures == B - {identity}, "unexpected set of FCB exceptions")

    # FCO2. The group at eleven is the second derived group.
    if n <= 10:
        W = generate(g for g in H0 if orders[g] % 2)
    else:
        derived = generate(commutators(H0))
        W = generate(commutators(derived))
    forbidden = {g for g in C if orders[g] == 2 and n - moved[g] >= 4}
    require(W & forbidden, "FCO2 failed")

    # FCR. Both the first closure and the set S in the second alternative
    # use the entire H0-orbit. They are identical for all its representatives.
    remaining = two - {identity, sigma}
    orbits = survivors = quaternion = 0
    gamma_sizes = set()
    while remaining:
        x = min(remaining)
        S = {conj(g, x) for g in H0}
        require(x in S and S <= remaining, "orbit partition failed")
        remaining -= S
        orbits += 1
        U = generate(S | {sigma})
        if U & forbidden:
            continue
        survivors += 1
        if (len(U) == 8 and {u for u in U if orders[u] == 2} == {sigma}
                and sum(orders[u] == 4 for u in U) == 6):
            quaternion += 1
        gamma = {g for g in C if all(comm(g, t) in B for t in S)}
        gamma_sizes.add(len(gamma))
        if n <= 10:
            good = all(8 % orders[g] == 0 for g in gamma)
        else:
            good = commutators(commutators(gamma)) == {identity}
        require(good, "FCR failed on the orbit of " + cycles(x))

    # Additional counts stated in the note, separate from the four predicates.
    require(len(W & forbidden) == 6, "unexpected forbidden count")
    require(quaternion == 2, "unexpected number of quaternion orbits")
    require(len(gamma_sizes) == 1, "nonuniform Gamma size")
    return (n, len(C), len(H0), len(W), len(W & forbidden), orbits, survivors,
            quaternion, gamma_sizes.pop(), len(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omit-b", action="store_true",
                        help="run only the failing control at n=11 with B trivial")
    args = parser.parse_args()
    try:
        if args.omit_b:
            check(11, omit_b=True)
            print("Control unexpectedly passed", file=sys.stderr)
            return 2
        rows = [check(n) for n in range(8, 12)]
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    print("n C H0 W forbidden_in_W orbits remaining Q8 Gamma odd_exceptions")
    for row in rows:
        print(*row)
    return 0


if __name__ == "__main__":
    sys.exit(main())
