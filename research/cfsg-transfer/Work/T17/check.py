"""Finite checks for the binary calculations in T17. No external inputs."""

from itertools import combinations, permutations, product


def require(ok, label):
    if not ok:
        raise ValueError(label)


def reject(test, label):
    try:
        test()
    except ValueError:
        return
    raise ValueError("negative control survived: " + label)


def span(basis):
    out = {0}
    for b in basis:
        out |= {x ^ b for x in out}
    return frozenset(out)


def apply_basis(basis):
    out = [0]
    for b in basis:
        out += [x ^ b for x in out]
    return tuple(out)


def gl(n):
    for basis in permutations(range(1, 1 << n), n):
        if len(span(basis)) == 1 << n:
            yield apply_basis(basis)


def product_map(g, h):
    return tuple(g[x] for x in h)


def rank(g):
    return len({i ^ x for i, x in enumerate(g)}).bit_length() - 1


def fixed(maps):
    return {x for x in range(16) if all(g[x] == x for g in maps)}


def wreath():
    def q(x):
        return int(bool(x & 3)) ^ int(bool(x >> 2))

    def odd(g):
        return sum(g[i] > g[j] for i, j in combinations(range(1, 4), 2)) % 2

    def swap(x):
        return (x >> 2) | ((x & 3) << 2)

    def combine(g, h, exchange):
        a = tuple(g[x & 3] | (h[x >> 2] << 2) for x in range(16))
        return tuple(map(swap, a)) if exchange else a

    planes = tuple(gl(2))
    actions = [(combine(g, h, s), odd(g) == odd(h))
               for g, h, s in product(planes, planes, (0, 1))]
    full = {g for g, _ in actions}
    even = {g for g, equal in actions if equal}
    orthogonal = {g for g in gl(4) if all(q(x) == q(g[x]) for x in range(16))}
    require(len(full) == 72 and full == orthogonal, "orthogonal group")
    require(len(even) == 36, "equal sign subgroup")
    require(sum(rank(g) == 1 for g in full) == 6, "individual signs")
    require(all(rank(g) != 1 for g in even), "forbidden sign")
    z = 5
    stabilizer = [g for g in full if g[z] == z]
    regular = [g for g in even if g[z] == z]
    require(len(stabilizer) == 8 and fixed(stabilizer) == {0, z}, "Sylow eight")
    require(len(regular) == 4 and fixed(regular) == {0, z}, "regular four")
    require(all(product_map(g, g) == tuple(range(16)) for g in regular), "exponent")
    require(all(rank(g) in (0, 2) for g in regular), "individual ranks")
    require(any(len(span(g[x] for g in regular)) == 16 for x in range(16)),
            "regular basis")
    first = span(x ^ g[x] for x in range(16) for g in regular)
    second = span(x ^ g[x] for x in first for g in regular)
    require(len(first) == 8 and second == {0, z}, "successive displacements")
    reject(lambda: require(all(rank(g) != 1 for g in stabilizer), "sign"),
           "enlarging the regular four to its Sylow eight")
    reject(lambda: require(len(fixed(regular)) == 1, "twice rank"),
           "dropping quadraticity from the sharp lower bound")
    print("Orthogonal actions 72, equal signs 36, stabilizers 8 and 4, "
          "successive displacement dimensions 3 and 1")


def tensors():
    vectors = range(1, 16)
    planes = sorted({span((a, b)) for a, b in combinations(vectors, 2)},
                    key=lambda p: tuple(sorted(p)))

    def ruling(triple):
        return all(len(p & q) == 1 for p, q in combinations(triple, 2))

    def opposite(triple):
        require(len(triple) == 3 and ruling(triple), "invalid ruling")
        other = tuple(p for p in planes if all(len(p & q) == 2 for q in triple))
        require(len(other) == 3 and ruling(other), "invalid opposite")
        return other

    rulings = [t for t in combinations(planes, 3) if ruling(t)]
    require(len(planes) == 35 and len(rulings) == 560, "incidence counts")
    for t in rulings:
        u = opposite(t)
        require(t != u and opposite(u) == t, "opposition")
    reject(lambda: opposite((planes[0], planes[0], planes[1])), "repeated plane")

    def shear(w, x):
        return x if x in (0, w) else x ^ w

    for a, b in product(range(1, 4), repeat=2):
        g = tuple(shear(a, x & 3) | (shear(a, x >> 2) << 2) for x in range(16))
        h = apply_basis([((shear(b, 1 << j) & 1) |
                          ((shear(b, 1 << j) >> 1) << 2)) << i
                         for j in range(2) for i in range(2)])
        gh = product_map(g, h)
        require(gh == product_map(h, g), "commuting shears")
        require(rank(g) == rank(h) == rank(gh) == 2, "shear ranks")
        require(len(fixed((g, h))) == 2, "joint codimension")
        require(len({x ^ g[x] ^ h[x] ^ gh[x] for x in range(16)}) == 2,
                "nonquadratic pair")
    print("Tensor planes 35, rulings 560, opposite pairs 280, shear pairs 9")


def deleted():
    def even(x):
        return x | ((x.bit_count() & 1) << 4)

    def permute(p, x):
        return sum(((x >> i) & 1) << p[i] for i in range(5))

    def action(p):
        return tuple(permute(p, even(x)) & 15 for x in range(16))

    def parity(p):
        return sum(p[i] > p[j] for i, j in combinations(range(5), 2)) & 1

    letters = tuple(permutations(range(5)))
    group = {action(p) for p in letters if not parity(p)}
    transpositions = [action(p) for p in letters if sum(i != p[i] for i in range(5)) == 2]
    require(len(group) == 60 and len(transpositions) == 10, "deleted action")
    require(all(rank(g) == 1 for g in transpositions), "rank-one actions")
    pairs = [(g, h) for g, h in combinations(transpositions, 2)
             if product_map(g, h) == product_map(h, g)]
    require(len(pairs) == 15 and all(len(fixed((g, h))) == 4 for g, h in pairs),
            "disjoint transpositions")
    for point in range(5):
        point_group = [action(p) for p in letters if p[point] == point]
        require(fixed(point_group) == {0, 15 & (31 ^ (1 << point))},
                "omitted-letter vector")

    generators = (action((1, 2, 3, 4, 0)), action((1, 2, 0, 3, 4)))
    identity = tuple(range(16))

    def extends(images):
        values = {identity: 0}
        stack = [identity]
        while stack:
            g = stack.pop()
            for h, sh in zip(generators, images):
                gh = product_map(g, h)
                v = values[g] ^ g[sh]
                if gh not in values:
                    values[gh] = v
                    stack.append(gh)
                elif values[gh] != v:
                    return False
        require(values.keys() == group, "generators")
        return True

    solutions = {pair for pair in product(range(16), repeat=2) if extends(pair)}
    principal = {tuple(g[x] ^ x for g in generators) for x in range(16)}
    require(len(solutions) == 16 and solutions == principal, "crossed homomorphisms")
    reject(lambda: require(extends((0, 1)), "cocycle"),
           "inconsistent values on the two generators")
    print("Deleted module transpositions 10, disjoint pairs 15, "
          "principal cocycles 16 of 256 assignments")


if __name__ == "__main__":
    wreath()
    tensors()
    deleted()
    print("Negative controls rejected 4")
