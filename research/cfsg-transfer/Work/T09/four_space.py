"""Independent finite checks for TwoCrossing K3--K10 and TwoCentralizer L1--L4."""
from collections import Counter
from itertools import combinations, permutations, product


def check(ok):
    if not ok:
        raise ValueError("finite comparison failed")


# The binary coefficients of 1 and omega are the two low bits.
def mul(x, y):
    twice = ((x << 1) ^ (7 if x & 2 else 0))
    return (x if y & 1 else 0) ^ (twice if y & 2 else 0)


F = tuple(range(4))
F1 = F[1:]
sq = [mul(x, x) for x in F]
check(sq == [0, 1, 3, 2])
check(all(mul(i, sq[i]) == 1 for i in F1))


def vec(e, t, a=0):
    return e | (t << 2) | (a << 4)


def parts(x):
    return (x & 3, (x >> 2) & 3, (x >> 4) & 3)


def linear(images, x):
    value = 0
    for i, y in enumerate(images):
        if x & (1 << i):
            value ^= y
    return value


def planes():
    # GL4(2) on the binary space (e,a), with A the second plane.
    v = range(16)
    a = frozenset(vec(0, z) for z in F)
    graphs = {frozenset(vec(e, mul(t, e)) for e in F) for t in F}
    all_planes = {frozenset((0, x, y, x ^ y)) for x, y in combinations(v[1:], 2)}
    check(len(all_planes) == 35)
    # J2, all ways of extending the two given pure planes to a partition.
    pure = a, frozenset(F)
    others = [p for p in all_planes if all(len(p & r) == 1 for r in pure)]
    spreads = [tail for tail in combinations(others, 3) if len(set.union(
        *(set(p) for p in tail))) == 10]
    check(len(spreads) == 2)
    for tail in spreads:
        for target in tail:
            pairs = {x & 3: x >> 2 for x in target}
            k = next(j for j in (2, 3) if all(
                pairs[mul(2, e)] == mul(j, pairs[e]) for e in F))
            g = [vec(mul(2, x & 3), mul(k, x >> 2)) for x in v]
            invariant = {p for p in all_planes if frozenset(g[x] for x in p) == p}
            check(invariant == set(pure + tail))
    # K2, three distinct rank-one translates cannot be disjoint.
    bad = 0
    for mapping in product(F, repeat=2):
        if len({linear(mapping, i) for i in F}) != 2:
            continue
        translates = [set(vec(e, linear(mapping, mul(j, e))) for e in F)
                      for j in F1]
        check(all(len(x & y) == 2 for x, y in combinations(translates, 2)))
        bad += 1
    check(bad == 9)
    # K4, enumerate the stabilizer without imposing semilinearity.
    stabilizer = set()
    for images in permutations(v[1:], 4):
        if frozenset((0, images[2], images[3], images[2] ^ images[3])) != a:
            continue
        g = tuple(linear(images, x) for x in v)
        if len(set(g)) == 16 and {frozenset(g[x] for x in p) for p in graphs} == graphs:
            stabilizer.add(g)
    models = set()
    for u, w, t, h in product(F1, F1, F, (F, sq)):
        models.add(tuple(vec(mul(u, h[x & 3]),
                             mul(w, h[x >> 2]) ^ mul(t, mul(u, h[x & 3])))
                         for x in v))
    check(stabilizer == models and len(models) == 72)
    print("J2 spreads 2, K2 rank-one maps 9, K4 stabilizer 72")


def squares():
    # K5--K6. All binary plane maps commuting with omega, and all
    # F4-lines in P0/A. Polarization fixes the mixed term of the square.
    maps = {tuple(linear(f, x) for x in F) for f in product(F, repeat=2)
            if all(linear(f, mul(2, x)) == mul(2, linear(f, x)) for x in F)}
    check(maps == {tuple(mul(b, x) for x in F) for b in F})
    lines = {frozenset(vec(mul(c, x), mul(c, y)) for c in F)
             for x, y in product(F, repeat=2) if x or y}
    check(len(lines) == 5)
    counts = []
    for b in F:
        q = [mul(e ^ b, t) for e, t, _ in map(parts, range(16))]
        zeros = {x for x in range(16) if not q[x]}
        check(len(zeros) == 7)
        counts.append(sum(line <= zeros for line in lines))
        if b:
            for z in zeros - set(F):
                e, t, _ = parts(z)
                h = vec(mul(2, e), mul(2, t))
                check(q[h] != 0 and q[h] == q[z ^ h])
    check(counts == [2, 1, 1, 1])
    print("K5-K6 singular lines by beta", counts)


# K7--K10. Use the beta=0 group in coordinates (e,t,a).
U = range(64)
A = frozenset(vec(0, 0, a) for a in F)
V = frozenset(vec(e, 0, a) for e, a in product(F, repeat=2))
Vp = frozenset(vec(0, t, a) for t, a in product(F, repeat=2))
base = [[x ^ y ^ (mul((x >> 2) & 3, y & 3) << 4) for y in U] for x in U]
check(all(base[base[x][y]][z] == base[x][base[y][z]] for x, y, z in product(U, repeat=3)))
check({x for x in U if not base[x][x]} == V | Vp)


def chart(k, i, j, signs=(0, 0, 0, 0), correction=True):
    # k=0 is the determinant action, k=1 a linear interchange,
    # k=2 a semilinear interchange. The signs give arbitrary linear
    # central corrections on the four binary coordinates of U/A.
    f = []
    field = F if k == 1 else sq
    for x in U:
        e, t, a = parts(x)
        if k:
            if correction:
                a ^= mul(e, t)
            e, t = t, e
        f.append(vec(mul(i, field[e]), mul(j, field[t]),
                     mul(mul(i, j), field[a]) ^ linear(signs, x & 15)))
    return f


def hom(f):
    # Testing left multiplication by the generators suffices.
    return f[0] == 0 and len(set(f)) == 64 and all(
        f[base[x][y]] == base[f[x]][f[y]] for x in (1, 2, 4, 8, 16, 32) for y in U)


def lifts():
    cases = Counter()
    for k in range(3):
        for i, j in product(F1, repeat=2):
            if k == 1 and mul(i, j) != 1 or k == 2 and i != j:
                continue
            for signs in product(F, repeat=4):
                f = chart(k, i, j, signs)
                if any(f[f[x]] != x for x in U):
                    continue
                check(hom(f))
                central = {x for x in U if f[x] == x}
                coset = {x for x in U if base[x][f[x]] == 0}
                check(len(central) == (8, 4, 8)[k])
                check(len(coset) * len(central) == 64)
                if k == 0:
                    check(len(central & V) == 4 and len(central & A) == 2)
                    check(any(base[x][y] != base[y][x] for x, y in product(central, repeat=2)))
                if k == 1:
                    check(central == A)
                    preimage = [x for x in U if (x ^ f[x]) in A]
                    check(all(base[x][x] == x ^ f[x] for x in preimage))
                    check({base[x][x] for x in preimage} == A)
                if k == 2:
                    check(len(central & A) == 2)
                    check({x for x in central if not base[x][x]} == central & A)
                cases[k] += 1
    check([cases[k] for k in range(3)] == [144, 48, 48])
    print("K8 involutory actions by coset type", [cases[k] for k in range(3)])
    check(not hom(chart(1, 1, 1, correction=False)))
    check(not hom(chart(2, 1, 1, correction=False)))
    wrong = chart(2, 1, 2)
    check(hom(wrong) and any(wrong[wrong[x]] != x for x in U))
    print("Negative controls reject missing corrections and incompatible scalars")


def second_centralizer():
    # One model for the semilinear interchange in K10, L1--L4.
    f = chart(2, 1, 1)
    p = range(128)
    a, v = 16, 64
    def prod(x, y):
        return base[x & 63][f[y & 63] if x & 64 else y & 63] ^ ((x ^ y) & 64)
    inv = [next(y for y in p if not prod(x, y)) for x in p]
    def conj(x, g):
        return prod(prod(inv[g], x), g)
    def canon(x):
        return min(x, x ^ a)
    d = {x for x in p if (f[x & 63] ^ (x & 63)) in A}
    check(len(d) == 32 and all(prod(x, y) in d for x, y in product(d, repeat=2)))
    check({x for x in d if all(prod(x, y) == prod(y, x) for y in d)} == {0, a})
    check({x for x in p if prod(x, x) == a} <= d)
    invol = {x for x in p if x and not prod(x, x)}
    check(len(invol) == 35 and invol - d == (V | Vp) - A)
    check({conj(v, g) for g in U} == invol - set(U))
    singular = sorted({canon(x) for x in invol & d} - {0})
    check(len(singular) == 5)
    def product_mod_center(xs):
        z = 0
        for x in xs:
            z = prod(z, x)
        return canon(z)
    check(not product_mod_center(singular))
    check(all(product_mod_center(t) for i in range(1, 5) for t in combinations(singular, i)))
    images = {tuple(singular.index(canon(conj(x, g))) for x in singular) for g in p}
    check(len(images) == 4)
    for g in images - {tuple(range(5))}:
        check(sum(i == j for i, j in enumerate(g)) == 1)
        check(sum(all(h[g[i]] == g[h[i]] for i in range(5))
                  for h in permutations(range(5))) == 8)
    print("K10 involutions 35, L1 extraspecial 32, L2 singular 5, L4 centralizers 8")


if __name__ == "__main__":
    planes()
    squares()
    lifts()
    second_centralizer()
    print("PASS")
