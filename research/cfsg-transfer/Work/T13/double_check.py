"""Independent checks of the small configurations in DoubleQuotient §§4–6."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
import sys


def check(b):
    if not b:
        raise ValueError("failed check")


def powers2(n):
    check(n > 0)
    return n & -n


def pairing(s):
    if not s:
        yield ()
        return
    for k in range(1, len(s)):
        for pairs in pairing(s[1:k] + s[k + 1:]):
            yield ((s[0], s[k]),) + pairs


def perm(n, pairs):
    p = list(range(n))
    for x, y in pairs:
        p[x], p[y] = p[y], p[x]
    return tuple(p)


def pairs(p):
    return tuple((i, x) for i, x in enumerate(p) if i < x)


def compose(a, b):
    return tuple(a[x] for x in b)


def product_is_match(a, b):
    c = compose(a, b)
    return sum(i != x for i, x in enumerate(c)) == 8 and compose(c, c) == tuple(range(len(a)))


def components(vertices, neighbors):
    unseen = set(vertices)
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        k = 0
        while stack:
            x = stack.pop()
            k += 1
            found = unseen.intersection(neighbors(x))
            unseen.difference_update(found)
            stack.extend(found)
        sizes.append(k)
    return sorted(sizes)


def graph(n):
    base = tuple(range(8))
    sets = list(combinations(range(n), 8))
    match = [perm(n, q) for q in pairing(base)]
    check(len(set(match)) == 105)
    within = components(match, lambda a: [b for b in match if product_is_match(a, b)])
    check(within == [105])
    a = match[0]
    neighbors = []
    for s in sets:
        for q in pairing(s):
            b = perm(n, q)
            if product_is_match(a, b):
                neighbors.append(b)
    count = Counter(len(set(base).intersection(i for i, x in enumerate(b) if i != x))
                    for b in neighbors)
    # S_n is transitive on pairs of supports at fixed intersection.
    sizes = components(sets, lambda s: [u for u in sets if len(set(s).intersection(u)) in count])
    sizes = [k * 105 for k in sizes]
    check(sizes == ([105] * 9 if n == 9 else [105 * comb(n, 8)]))
    check(7 not in count)
    print(f"n={n} neighbors by intersection {sorted(count.items())}, components {sizes}")
    return a, neighbors


def orbits(a, b):
    n = len(a)
    rest = set(range(n))
    result = []
    while rest:
        x = min(rest)
        orb = tuple(sorted({x, a[x], b[x], a[b[x]]}))
        rest.difference_update(orb)
        result.append(orb)
    return result


def all_centralizers(a, b):
    # Construct equivariant bijections between isomorphic four-orbits.
    # For a chosen image y of a representative x, all other values are forced.
    obs = orbits(a, b)
    n = len(a)
    four = tuple(range(n)), a, b, compose(a, b)

    def extend(i, p):
        if i == len(obs):
            yield tuple(p)
            return
        x = obs[i][0]
        for y in range(n):
            if y in p:
                continue
            if any((g[x] == x) != (g[y] == y) for g in four):
                continue
            q = p.copy()
            for g in four:
                q[g[x]] = g[y]
            yield from extend(i + 1, q)
    yield from extend(0, [-1] * n)


def even(p):
    return sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2)) % 2 == 0


def lift_square(p):
    # Square exponent in the alternating double cover.
    l = len(pairs(p))
    check(compose(p, p) == tuple(range(len(p))) and l % 2 == 0)
    return (l // 2) % 2


def commutator(a, b):
    check(compose(a, b) == compose(b, a))
    return lift_square(a) ^ lift_square(b) ^ lift_square(compose(a, b))


def shape11(a, neighbors):
    classes = Counter()
    reps = {}
    for b in neighbors:
        orbs = orbits(a, b)
        shape = tuple(sorted(map(len, orbs), reverse=True))
        classes[shape] += 1
        reps[shape] = b
        fixed = [{i for i, x in enumerate(p) if i == x} for p in (a, b, compose(a, b))]
        check(all(len(s) == 3 for s in fixed))
        overlap = {len(x.intersection(y)) for x, y in combinations(fixed, 2)}
        check(overlap == ({3} if shape[1] == 4 else {1}))
    check(set(classes) == {(4, 4, 1, 1, 1), (4, 2, 2, 2, 1)})
    for shape, k in sorted(classes.items()):
        b = reps[shape]
        central = [p for p in all_centralizers(a, b) if even(p)]
        check(len(central) == len(set(central)))
        check(all(compose(p, q) == compose(q, p) for p in central for q in (a, b)))
        support = next(s for s in orbits(a, b) if len(s) == 4)
        twists = {(commutator(p, a), commutator(p, b)) for p in central
                  if all(p[i] == i for i in range(11) if i not in support)}
        check(len(twists) == 4)
        part2 = powers2(len(central) * 2 // len(twists))
        check((len(central), part2) == ((96, 16) if shape[1] == 4 else (16, 8)))
        check(part2 != powers2(2 * len(central)))
        print(f"shape={shape} neighbors={k} |C_A|={len(central)} displacements={len(twists)} |C|_2={part2}")


def normalizers9():
    for label, n, k in [("C9", 9, 1), ("C3xC3", 3, 2)]:
        points = list(product(range(n), repeat=k))
        # Every odd automorphism is counted here along with the even ones.
        # Choose k generator images and test bijectivity on the whole group.
        autos = 0
        for images in product(points, repeat=k):
            values = {tuple(sum(v[i] * images[i][j] for i in range(k)) % n
                            for j in range(k)) for v in points}
            autos += len(values) == 9
        check(autos == (6 if k == 1 else 48))
        check(powers2(9 * autos) < powers2(8 * factorial(4) // 2))
        print(f"{label} automorphisms={autos} regular normalizer 2-part={powers2(9 * autos)}")


if __name__ == "__main__":
    check(len(sys.argv) == 1)
    for n in range(8, 13):
        a, neighbors = graph(n)
        if n == 11:
            shape11(a, neighbors)
    normalizers9()
    print("negative controls ok: nine disconnected, no intersection seven, uncorrected 2-parts false")
