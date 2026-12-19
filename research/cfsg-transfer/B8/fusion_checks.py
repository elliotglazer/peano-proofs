"""Diagnostics for Fusion, WeakClosure, Unitary, Nonclosed. Python 3.10+."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod

if not __debug__:
    raise RuntimeError("Please run with assertions enabled.")


def parity(x):
    return x.bit_count() & 1


# Q with quotient V = U + U* in hyperbolic coordinates.
V = range(256)
basis = [1 << i for i in range(8)]


def cocycle(x, y):
    return parity((x & 15) & (y >> 4))


def norm(x):
    return cocycle(x, x)


def polar(x, y):
    return cocycle(x, y) ^ cocycle(y, x)


def nonalt(r, x):
    # Swap e_i and f_i on the first r hyperbolic pairs.
    mask = (x ^ (x >> 4)) & ((1 << r)-1)
    return x ^ (17*mask)


def alt(r, x):
    # Alternating shear using the first r/2 standard 2-by-2 alternating blocks.
    a = (x >> 4) & ((1 << r)-1)
    return x ^ ((a & 5) << 1) ^ ((a & 10) >> 1)


for fn, ranks in ((nonalt, (1, 2, 3, 4)), (alt, (2, 4))):
    for r in ranks:
        tau = [fn(r, x) for x in V]
        moved = {x ^ tau[x] for x in V}
        fixed = [x for x in V if x == tau[x]]
        assert len(moved) == 2**r and len(fixed) == 2**(8-r)
        assert all(tau[tau[x]] == x and norm(tau[x]) == norm(x) for x in V)
        assert all(not polar(x, y) for x in moved for y in fixed)
        # Every lift on Q has the form (x,s) -> (tau(x),s+quad(x)+linear(x)).
        bad = [(a, b) for a, b in combinations(basis, 2)
               if cocycle(a, b) ^ cocycle(tau[a], tau[b])]
        quad = [sum(bool(x & a) and bool(x & b) for a, b in bad) & 1 for x in V]
        assert all(quad[x ^ y] ^ quad[x] ^ quad[y] ==
                   cocycle(x, y) ^ cocycle(tau[x], tau[y]) for x in V for y in V)
        total = vanishing = 0
        for mask in V:
            lift = [quad[x] ^ parity(mask & x) for x in V]
            if any(lift[tau[x]] != lift[x] for x in V):
                continue
            total += 1
            assert all(lift[w] == norm(w) for w in moved)
            zero = not any(lift[x] for x in fixed)
            vanishing += zero
            # The set of differences x^{-1} x^t in the semidirect product.
            diffs = {(x ^ tau[x], norm(x) ^ lift[x] ^ cocycle(x, tau[x])) for x in V}
            assert len(diffs) == len(moved)*(1 if zero else 2)
            assert ((0, 1) in diffs) != zero
            if zero:
                f = dict(diffs)
                pre = {x ^ tau[x]: x for x in V}
                assert all(f[u ^ v] == f[u] ^ f[v] ^ polar(u, pre[v])
                           for u in moved for v in moved)
        assert total == 2**(8-r)
        assert vanishing == (2**r if fn == alt else 0)
print("All six moved-space models and all their involutory extraspecial lifts OK")


# Alternating matrices on a binary four-space. Exterior coordinates use complementary pairs.
def pf(a):
    return parity((a & 7) & (a >> 3))


forms = range(64)
good = [a for a in forms if pf(a)]
assert len(good) == 28
assert all(any(parity(a & s) == parity(b & s) == 0 for s in good)
           for a in forms for b in forms)
odd = prod((1 << i)-1 for i in range(5, 12))
assert odd == 67680026672805855
assert [odd % (449+140*m) for m in range(9)] == [195, 434, 405, 121, 524, 1059, 15, 1030, 717]
assert [n for n in (311, 759, 1207) if odd % n == 0] == [759]
assert 759*16*prod(16-2**i for i in range(4)) == 244823040
singular = [a for a in V if a and not norm(a)]
assert len(singular) == 135
assert all(sum(polar(a, b) for b in singular) == 64 for a in singular)
assert 270*140//3 == 12600 == 8*135*70//6
assert 270*128 == 34560
print("All 4096 alternating-matrix pairs, neighborhood counts and orbit indices OK")


# F4 = F2[w]/(w^2+w+1), low-endian successive two-bit coordinates.
times = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
bar = [times[a][a] for a in range(4)]


def coeff(x, i):
    return (x >> (2*i)) & 3


def weight(x):
    return sum(bool(coeff(x, i)) for i in range(6))


def scale(x, a):
    return sum(times[coeff(x, i)][a] << (2*i) for i in range(6))


def conjugate(x):
    return sum(bar[coeff(x, i)] << (2*i) for i in range(6))


def table(n):
    row = [times[a][bar[b]] for a in range(4) for b in range(4)]
    h = [[0]]
    for _ in range(n):
        h = [[h[i][j] ^ row[4*a+b] for j in range(len(h)) for b in range(4)]
             for i in range(len(h)) for a in range(4)]
    return h


h = table(4)
axes = [1, 4, 16, 64]
ones = [x for x in V if h[x][x] == 1]
rot = [[scale(x, a) for x in range(4096)] for a in range(4)]


def coordinate_sum(cols, x, field):
    y = 0
    for i, c in enumerate(cols):
        a = coeff(x, i)
        y ^= rot[bar[a] if field else a][c]
    return y


# Enumerate every orthonormal basis, and therefore every linear and semilinear action.
perps = {x: {y for y in ones if not h[x][y]} for x in ones}
orders = Counter()
for a in ones:
    for b in perps[a]:
        tmp = perps[a] & perps[b]
        for c in tmp:
            for d in tmp & perps[c]:
                cols = (a, b, c, d)
                for field in (0, 1):
                    orders["all", field] += 1
                    if all(coordinate_sum(cols, v, field) == u for u, v in zip(axes, cols)):
                        W = {v ^ coordinate_sum(cols, v, field) for v in V}
                        orders[field, len(W), all(h[w][w] == 0 for w in W)] += 1
assert orders == {
    ("all", 0): 77760, ("all", 1): 77760,
    (0, 1, True): 1, (0, 4, True): 45, (0, 16, True): 270,
    (1, 16, True): 108, (1, 16, False): 1620,
}
print("155520 unitary and semilinear actions OK. Involution counts 45, 270, 108, 1620")


def line(x):
    return min(x, rot[2][x], rot[3][x])


def points(m):
    return [x for x in range(1, 4**m) if not weight(x) % 2 and line(x) == x]


lines = points(4)
assert len(lines) == 45
assert all(sum(not h[x][y] for y in lines) == 13 for x in lines)
assert all(any(not h[x][v] for x in lines) for v in V)


def trans(x, y):
    return y ^ rot[h[y][x]][x]


for x, y in combinations(lines, 2):
    commute = all(trans(x, trans(y, a)) == trans(y, trans(x, a)) for a in axes)
    assert commute == (not h[x][y])
    if commute:
        assert len({a ^ trans(x, trans(y, a)) for a in V}) == 16
    else:
        for a in axes:
            b = a
            for _ in range(3):
                b = trans(x, trans(y, b))
            assert a == b
print("All 990 pairs of unitary directions OK")


# A separate diagnostic on the classical polar space. This is not assumed in the proof.
h2 = table(2)


def h6(x, y):
    return h[x & 255][y & 255] ^ h2[x >> 8][y >> 8]


P = points(6)
assert len(P) == 693
nb = [sum(1 << j for j, y in enumerate(P) if i != j and not h6(x, y))
      for i, x in enumerate(P)]
assert all(m.bit_count() == 180 for m in nb)
assert all((nb[i] & nb[j]).bit_count() == (51 if nb[i] >> j & 1 else 45)
           for i, j in combinations(range(len(P)), 2))
assert 181 + 3*(181-45) < 693
assert 180 * 32 * 4 == 512 * 45
assert 45 * 1728 == 77760 and 54 * 2**5 == 1728
assert all(times[a][times[a][a]] == 1 for a in (1, 2, 3))
print("Reference six-dimensional polar graph OK. 693 vertices, degree 180, intersections 51 and 45")


# Singleton calculation for a support-four vector v = (1,1,1,1).
v = 85
E = {a for a in V if not (a & 170) and weight(a) % 2 == 0}
allowed = {a for a in V if a not in (0, v) and weight(a) in (2, 4)
           and weight(a ^ v) == weight(a)}
assert allowed | {0, v} == E | {a for a in V if (a & 170) == 170}


def permute(p, a):
    return sum(coeff(a, i) << (2*p[i]) for i in range(4))


kernel = [p for p in permutations(range(4)) if all(permute(p, a) ^ a in (0, v) for a in E)]
assert len(kernel) == 4 and {p[0] for p in kernel} == set(range(4))
for u in E - {0, v}:
    t1 = v
    i = next(i for i in range(4) if not coeff(u, i))
    t2 = v ^ (2 << (2*i))
    assert weight(t1 ^ t2) == 1 and weight(t1) == weight(t2) == 4
    assert all(coeff(t1, j) == coeff(t2, j) for j in range(4) if coeff(u, j))
print("Monomial intersections and commutator choices OK")
