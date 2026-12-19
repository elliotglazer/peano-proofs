"""Run with python -B lines.py, without arguments or external data.

Check two finite implications from CFSG/RankThree/PartOne/NF7J at
a41915e0ff87cecea74bdae2913db9b498a39c90.  See Departures.md, Case 23.
The calibration of the frame and the group-theoretic hypotheses on
its root groups and torus lines are inputs to these implications.
"""

from itertools import combinations, product


# FinCore 10-31. Entry (i,j) is bit 3*i+j.
IDENTITY = 1 + 16 + 256
OCT = (254, 443, 103, 188, 92, 116, 122, 460)
LINES = (239, 351)  # Odd 254-325
BASE = (84, 167, 313, 458)  # EvenTab 14
SEED = (84, 124, 167)  # EvenCore 192-226


def require(condition, message):
    if not condition:
        raise ValueError(message)


def row_sums(b):
    """All eight binary linear combinations of the three rows of b."""
    x, y, z = b & 7, (b >> 3) & 7, b >> 6
    return (0, x, y, x ^ y, z, x ^ z, y ^ z, x ^ y ^ z)


SUMS = tuple(row_sums(b) for b in range(512))


def mul(a, b):
    rows = SUMS[b]
    return rows[a & 7] | (rows[(a >> 3) & 7] << 3) | (rows[a >> 6] << 6)


def matrices():
    gl = [a for a in range(512) if len(set(SUMS[a])) == 8]
    require(len(gl) == 168, "invertible matrices")
    inv = {}
    for a in gl:
        choices = [b for b in gl if mul(a, b) == IDENTITY]
        require(len(choices) == 1 and mul(choices[0], a) == IDENTITY, "inverse")
        inv[a] = choices[0]
    two = {a for a in gl if a != IDENTITY and mul(a, a) == IDENTITY}
    four = {a for a in gl if mul(a, a) in two}
    require((len(two), len(four)) == (21, 42), "matrix orders")
    conjugations = [{a: mul(mul(g, a), inv[g]) for a in two | four} for g in gl]
    for c in conjugations:
        require({c[x] for x in two} == two and {c[x] for x in four} == four,
                "conjugation on each set")
    return inv, two, four, conjugations


def pair_orbits(four, inv, conjugations):
    """Model4 156 ff. Exchange, conjugate, and invert simultaneously."""
    orbit = {}
    for x, y in product(sorted(four), repeat=2):
        if (x, y) in orbit:
            continue
        for a, b in [(x, y), (inv[x], inv[y])]:
            for c in conjugations:
                for pair in [(c[a], c[b]), (c[b], c[a])]:
                    require(orbit.setdefault(pair, (x, y)) == (x, y), "overlapping orbits")
    require(len(orbit) == 42**2 and len(set(orbit.values())) == 8, "pair orbits")
    return orbit


def odd(four, inv, conjugations):
    """FinCore 41-46, 108-114. Count immediate, propagated, and open cases."""
    require(len(set(OCT)) == 8 and set(OCT + LINES) <= four, "odd labels")
    require(all(inv[x] == OCT[i ^ 1] for i, x in enumerate(OCT)), "octagon inverse")
    require(inv[239] == 351, "line alternatives")
    orbit = pair_orbits(four, inv, conjugations)

    def classify(at, other):
        yes, no = set(), set()  # pairs forced to commute, or forced not to
        if other is not None:
            yes.add(orbit[254, other])
        for i, j in product(range(8), repeat=2):
            target = no if (j - i) % 8 in (3, 4, 5) else yes
            target.add(orbit[at[i], at[j]])
        if yes & no:
            return 0
        # Every order-four label commuting with both ends of a length-three
        # forward arc must commute with both of its interior labels.
        while True:
            size = len(yes)
            for h, i in product(four, range(8)):
                if orbit[h, at[i]] in yes and orbit[h, at[(i + 3) % 8]] in yes:
                    yes.add(orbit[h, at[(i + 1) % 8]])
                    yes.add(orbit[h, at[(i + 2) % 8]])
            if yes & no:
                return 1
            if len(yes) == size:
                return 2

    counts, control = [0] * 3, [0] * 3
    for flips in product((0, 1), repeat=4):
        # Position j mod 4 is occupied by one inverse pair, four places apart.
        at = tuple(OCT[2 * j + (flips[j] ^ side)] for side in (0, 1) for j in range(4))
        for other in LINES:
            counts[classify(at, other)] += 1
        control[classify(at, None)] += 1
    require(counts == [24, 8, 0], "odd cases")
    require(control == [12, 2, 2], "dropping the forced commuting pair")
    print("Odd: 8 pair orbits, 24 immediate and 8 propagated conflicts, 0 survivors.")
    print("Odd control: 2 of 16 placements survive without the extra line condition.")


def even(two, conjugations):
    """EvenCore 16-25, 70-149, 180-245. Work with unordered sets of labels."""
    require(len(set(BASE)) == 4 and set(BASE + SEED) <= two, "even labels")
    blocks = {frozenset(c[t] for t in BASE) for c in conjugations}
    require(len(blocks) == 21 and set().union(*blocks) == two, "torus blocks")
    mates = {frozenset(pair) for block in blocks for pair in combinations(block, 2)}

    # Suppose two labels determine the same line. Every conjugate edge
    # identifies two lines too. Find a forbidden equality in that component.
    excluded = 0
    for x, y in combinations(sorted(two), 2):
        edges = {(c[x], c[y]) for c in conjugations}
        same = {x}
        while True:
            size = len(same)
            for a, b in edges:
                if a in same or b in same:
                    same.update((a, b))
            if len(same) == size:
                break
        require(any(frozenset((x, z)) in mates for z in same), "possible equal lines")
        excluded += 1
    require(excluded == 210, "distinctness count")

    def closure(seed):
        require(all(frozenset(pair) in mates for pair in combinations(seed, 2)),
                "initial lines must commute")
        known = set(seed)
        sizes = [len(known)]
        while True:
            # Apply all implications from this round before starting the next.
            enlarged = known.union(*(block for block in blocks if len(block & known) >= 2))
            if enlarged == known:
                break
            known = enlarged
            sizes.append(len(known))
        limit = (3 ** len(seed) - 1) // 2
        return sizes, limit

    sizes, limit = closure(SEED)
    require(sizes == [3, 9, 19, 21] and sizes[-1] > limit == 13, "even count")
    smaller, bound = closure((84, 167))
    require(smaller == [2, 4] and smaller[-1] == bound == 4, "two-line control")
    print("Even: 21 blocks, 210 unequal pairs, closure 3, 9, 19, 21 exceeds 13.")
    print("Even control: the two-line closure has 4 lines, meeting its bound.")


if __name__ == "__main__":
    inverses, involutions, order_four, actions = matrices()
    odd(order_four, inverses, actions)
    even(involutions, actions)
