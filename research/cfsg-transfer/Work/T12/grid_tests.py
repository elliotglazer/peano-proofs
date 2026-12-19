"""Small independent checks for T12 §§8,11–14. No external data."""
from collections import Counter
from itertools import permutations, product


def closure(identity, generators, multiply):
    seen, queue = {identity}, [identity]
    generators = tuple(generators)
    for x in queue:
        for g in generators:
            y = multiply(x, g)
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return frozenset(seen)


def semilinear():
    # B^j t^e h^d, with inversion and exponent 5 on the cyclic group.
    one, half, t, h = (0, 0, 0), (4, 0, 0), (0, 1, 0), (0, 0, 1)
    all_elements = list(product(range(8), range(2), range(2)))

    def mul(u, v):
        j, e, d = u
        k, f, c = v
        return ((j + (-1)**e * 5**d * k) % 8, e ^ f, d ^ c)

    powers = {x: len(closure(one, [x], mul)) for x in all_elements}
    assert max(powers.values()) == 8
    rotation = (2, 0, 0)
    axis = closure(one, [rotation], mul)
    subgroups = [closure(one, [t], mul)]
    for subgroup in subgroups:
        for g in all_elements:
            if g not in subgroup:
                enlarged = closure(one, [*subgroup, g], mul)
                if enlarged not in subgroups:
                    subgroups.append(enlarged)

    outcomes = Counter()
    for subgroup in subgroups:
        quarters = {g for g in subgroup if mul(g, g) == half}
        if not quarters:
            continue
        eighths = {g for g in subgroup if powers[g] == 8}
        if eighths:
            assert closure(one, [mul(g, g) for g in eighths], mul) == axis
            for g in eighths:
                inverse = next(x for x in subgroup if mul(g, x) == one)
                commutator = mul(mul(mul(inverse, t), g), t)
                assert closure(one, [commutator], mul) == axis
        else:
            assert all(g[0] % 2 == 0 for g in subgroup)
            assert all(mul(mul(t, g), mul(t, g)) == one for g in quarters)
        outcomes[bool(eighths)] += 1
    # Replacing the pure reflection by a field involution loses inversion.
    assert mul(mul(h, rotation), mul(h, rotation)) != one
    assert len(subgroups) == 11 and outcomes == Counter({False: 3, True: 3})
    print("08 semilinear", len(all_elements), "subgroups through t", len(subgroups),
          "quarters without/with eighths", outcomes[False], outcomes[True])


def compose(p, r):
    return tuple(p[i] for i in r)


def conjugate(p, g):
    result = list(p)
    for i in range(len(p)):
        result[g[i]] = g[p[i]]
    return tuple(result)


def centralizer(group, x):
    return frozenset(g for g in group if compose(g, x) == compose(x, g))


def even(p):
    return sum(x > y for i, y in enumerate(p) for x in p[:i]) % 2 == 0


def width(p):
    # Call on involutions or the identity.
    return sum(i != j for i, j in enumerate(p)) // 2


def flips(n, *pairs):
    p = list(range(n))
    for i, j in pairs:
        p[i], p[j] = j, i
    return tuple(p)


def orientation():
    one = tuple(range(6))
    symmetric = set(permutations(one))
    alternating = {p for p in symmetric if even(p)}
    odd = {p for p in symmetric - alternating if compose(p, p) == one}
    f = flips(6, (0, 1), (2, 3))
    t = flips(6, (0, 2), (1, 3))
    z = flips(6, (0, 1), (4, 5))
    h = flips(6, (4, 5))
    four = closure(one, [f, t], compose)
    normalizer = {g for g in alternating
                  if {conjugate(p, g) for p in four} == four}
    fixed_four = {u for u in odd if four <= centralizer(alternating, u)}
    fixed_norm = {u for u in fixed_four if normalizer <= centralizer(alternating, u)}
    assert len(normalizer) == 24 and len(fixed_four) == 4 and fixed_norm == {h}
    assert len(odd) == 30 and all(len(centralizer(alternating, u)) == 24 for u in odd)
    assert len(centralizer(alternating, f)) == 8
    triple = (h, compose(h, z), compose(compose(h, z), f))
    assert all(width(x) == 1 for x in triple)
    induced = set()
    for g in alternating:
        images = tuple(conjugate(a, g) for a in triple)
        if set(images) == set(triple):
            induced.add(images)
    assert len(induced) == 6
    assert closure(one, centralizer(alternating, h) |
                   centralizer(alternating, compose(h, z)), compose) == alternating
    # A wrong field involution centralizes the four but spoils the triple.
    wrong = compose(h, f)
    assert wrong in fixed_four - fixed_norm and width(wrong) == 3
    print("11–12 field involutions", len(odd), "fix four/normalizer", len(fixed_four),
          len(fixed_norm), "triple permutations", len(induced))


def alternating_grid(n):
    # Two disjoint sets of four, and one or two remaining letters.
    one = tuple(range(n))
    b = flips(n, (0, 1), (2, 3))
    f = flips(n, (4, 5), (6, 7))
    e0 = flips(n, (0, 2), (1, 3))
    j0 = flips(n, (4, 6), (5, 7))
    y = flips(n, (0, 1), (4, 5))
    g = flips(n, *[(i, i + 4) for i in range(4)])
    v = compose(b, f)

    def generated(*gens):
        return closure(one, gens, compose)

    # All permutations commuting with b preserve its support and fixed set.
    hb = {prefix + tail for prefix in permutations(range(4))
          if compose(b[:4], prefix) == compose(prefix, b[:4])
          for tail in permutations(range(4, n)) if even(prefix + tail)}
    s = centralizer(hb, f)
    mb = {u for u in hb if u[:4] == one[:4]}
    mf = {conjugate(u, g) for u in mb}
    eb = frozenset(u for u in hb if u[4:] == one[4:])
    assert eb == generated(b, e0)
    fj = generated(f, j0)
    base = generated(b, f, e0, j0)
    assert {u for u in base if width(u) == 2} == (eb | fj) - {one}
    assert sum(width(u) == 4 for u in base) == 9

    # Enumerate all permutations commuting with v, using the four pairs.
    hv = set()
    for perm in permutations(range(4)):
        for mask in range(16):
            heads = tuple(2 * perm[i // 2] + ((i ^ (mask >> (i // 2))) & 1)
                          for i in range(8))
            for tail in permutations(range(8, n)):
                if even(heads + tail):
                    hv.add(heads + tail)
    p = generated(*s, g)
    w = generated(b, f, y)
    assert all(compose(u, v) == compose(v, u) for u in hv)
    assert all({conjugate(z, u) for z in w} == w for u in hv)
    assert len({tuple(conjugate(z, u) for z in (b, f, y)) for u in hv}) == 24
    assert {conjugate(b, u) for u in hv} == w - {one, v}
    assert p <= hv and len(hv) == 3 * len(p) and len(p) == 2 * len(s)
    assert {z for z in p if centralizer(p, z) == p} == {one, v}
    sizes = Counter(len(centralizer(hv, u)) for u in base - {one, v})
    assert all(x & (x - 1) == 0 for x in sizes)
    # The exceptional point v itself has centralizer divisible by three.
    assert len(centralizer(hv, v)) % 3 == 0
    involutions = {z for z in p - {one} if compose(z, z) == one}
    outer = involutions - s

    if n == 9:
        assert sizes == Counter({16: 8, 32: 6}) and len(outer) == 8
        assert (len(hb), len(s), len(mb), len(hv)) == (480, 32, 60, 192)
        assert s == generated(*base, y) and s & mb == fj and s & mf == eb
        assert (involutions & s) - base == {compose(y, u) for u in generated(b, f)}
        assert outer == {conjugate(t, u) for t in (g, compose(y, g)) for u in base}
        # The two intersections inside M_y generate M_y.
        support = {0, 1, 4, 5}
        complement = sorted(set(one) - support)
        my = {tuple(i if i in support else tail[complement.index(i)] for i in one)
              for tail in permutations(complement) if even(tail)}
        assert {z for z in hv if all(z[i] == i for i in support)} == centralizer(my, v)
        assert generated(*(centralizer(my, b) | centralizer(my, f))) == my
        assert len(my) == 60 and len(centralizer(my, b)) == 6
    else:
        assert sizes == Counter({32: 12, 64: 2}) and len(outer) == 8
        assert (len(hb), len(s), len(mb), len(hv)) == (2880, 64, 360, 384)
        x, z = flips(n, (0, 1), (8, 9)), flips(n, (4, 5), (8, 9))
        assert compose(x, z) == y
        assert s & mb == generated(*fj, z) and s & mf == generated(*eb, x)
        assert generated(*(s & mb), *(s & mf)) == s
        assert outer == {conjugate(g, u) for u in s}
        edges = generated(b, f, x, z)
        assert len(edges) == 16 and sum(width(u) == 2 for u in edges) == 10
        assert sum(width(u) == 4 for u in edges) == 5
        adjacent = [flips(n, (i, i + 2), (i + 1, i + 3)) for i in (0, 2, 4, 6)]
        permutations_of_pairs = generated(*adjacent)
        assert len(permutations_of_pairs) == 120
        assert {conjugate(b, u) for u in permutations_of_pairs} == {
            t for t in edges if width(t) == 2}
        assert {conjugate(v, u) for u in permutations_of_pairs} == {
            t for t in edges if width(t) == 4}
    print("A" + str(n), "H_b S H_v P", len(hb), len(s), len(hv), len(p),
          "centralizers", sorted(sizes.items()), "swap involutions", len(outer))


def hyperplanes():
    # D/Z as the even subspace of the five-point permutation module.
    group = list(permutations(range(5)))
    space = {x for x in range(32) if x.bit_count() % 2 == 0}
    singular = {x for x in space if x.bit_count() == 4}

    def apply(g, x):
        return sum(1 << g[i] for i in range(5) if x & (1 << i))

    for point in singular:
        perp = {y for y in space if (point & y).bit_count() % 2 == 0}
        point_stab = [g for g in group if apply(g, point) == point]
        kernel = [g for g in group if all(apply(g, y) == y for y in perp)]
        assert len(perp) == 8 and len(kernel) == 1 and len(point_stab) == 24
        # Point stabilizers alone can have odd order elements.
        assert any(g != tuple(range(5)) and compose(compose(g, g), g) == tuple(range(5))
                   for g in point_stab)
    print("14 singular points", len(singular), "perpendiculars", len(perp),
          "point stabilizers", len(point_stab), "pointwise kernels", len(kernel))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Python assertions required")
    semilinear()
    orientation()
    alternating_grid(9)
    alternating_grid(10)
    hyperplanes()
    print("PASS grid checks")
