"""Finite certificate for Tori.md. Run with Python 3.10+ (no dependencies)."""
from collections import Counter, deque
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("This verification requires enabled assertions.")


def weight(x):
    return sum(bool((x >> i) & 3) for i in range(0, 8, 2))


V = range(256)
q = [weight(x) % 2 for x in V]
b = [[q[x] ^ q[y] ^ q[x ^ y] for y in V] for x in V]
ones = [x for x in V if q[x]]
planes = [(x, y, x ^ y) for x in ones for y in ones if x < y < x ^ y and q[x ^ y]]
pi = {p: i for i, p in enumerate(planes)}
assert len(planes) == 1120 and len(ones) == 120


def orth(p, r):
    return all(b[x][y] == 0 for x in p[:2] for y in r[:2])


out = [{j for j in range(i+1, len(planes)) if orth(p, planes[j])}
       for i, p in enumerate(planes)]
D = sorted((i, j, k, l) for i, s in enumerate(out) for j in s
           for k in s & out[j] for l in s & out[j] & out[k])
di = {d: i for i, d in enumerate(D)}
base = tuple(pi[tuple(x << i for x in (1, 2, 3))] for i in range(0, 8, 2))
assert len(D) == 11200 and D[0] == base
assert Counter(i for d in D for i in d) == {i: 40 for i in range(len(planes))}


@cache
def rotate(i):
    u, v, w = planes[i]
    g = [x ^ (b[x][v] * w) ^ (b[x][u] * u) for x in V]
    assert (g[u], g[v], g[w]) == (v, w, u)
    assert [q[y] for y in g] == q
    return g


def plane_map(g):
    return [pi[tuple(sorted(g[x] for x in p))] for p in planes]


def move(d, f):
    return di[tuple(sorted(f[i] for i in D[d]))]


def dec_map(g):
    f = plane_map(g)
    return [move(d, f) for d in range(len(D))]


def orbit(gens, seeds):
    todo = deque(seeds)
    seen = set(todo)
    while todo:
        x = todo.popleft()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def word(maps, digits):
    g = list(range(len(maps[0])))
    for i in digits:
        f = maps[int(i)]
        g = [f[x] for x in g]
    return g


def swap(i, j):
    return [x ^ ((((x >> i) ^ (x >> j)) & 3) * ((1 << i) + (1 << j))) for x in V]


basis = [rotate(i) for i in base]
assert word(basis[:3] + [rotate(pi[21, 42, 63])], "223223") == swap(0, 2)
assert word(basis, "000111222333") == list(V)
A = list(map(dec_map, basis))
mirror = [(x & 252) + ((x & 1) << 1) + ((x & 2) >> 1) for x in V]
normal = A + [dec_map(mirror)] + [dec_map(swap(i, i + 2)) for i in (0, 2, 4)]
torus = {c: plane_map(word(basis, [i for i, n in enumerate(c) for _ in range(n)]))
         for c in product(range(3), repeat=4)}


def common(fs):
    axes = {i for d in fs for i in D[d]}
    return [c for c, g in torus.items() if all(g[i] == i for i in axes)]


# Representative -> (normalizer orbit, overlap, generated orbit, short moves, target word).
rows = {
    0:    (1,    81, 1,     [],                         ""),
    1:    (108,  3,  40,    ["527"],                    "4141"),
    28:   (48,   9,  4,     ["5"],                      "41"),
    41:   (243,  1,  11200, ["4124", "5035", "40124"],  "6516054"),
    42:   (1296, 1,  11200, ["4124", "5235"],           "451412455"),
    56:   (1944, 1,  11200, ["4124", "7127", "40124"],  "4513616425"),
    68:   (3888, 1,  11200, ["7", "4124"],              "450043345"),
    5756: (216,  3,  40,    ["4", "5"],                 "4053"),
    5758: (864,  1,  11200, ["4", "40504"],             "524400"),
    5890: (2592, 1,  11200, ["4235", "7236", "40604"],  "5666562"),
}
overlap = {}
for d, (size, count, generated, moves, target) in rows.items():
    block = orbit(normal, [d])
    assert len(block) == size and min(block) == d
    assert overlap.keys().isdisjoint(block) and len(common([d])) == count
    overlap.update(dict.fromkeys(block, count))
    gens = A + [dec_map(rotate(i)) for i in D[d]]
    span = orbit(gens, [0])
    assert len(span) == generated and d in span
    short = [word(gens, w) for w in moves]
    assert all(len(common([s[0]])) >= 9 for s in short)
    assert word(A + short, target)[0] == d
assert len(overlap) == len(D)
print("1120 anisotropic planes, 11200 decompositions, 10 pair orbits and all path words OK")


@cache
def action(i):
    return plane_map(rotate(i))


def close(fs):
    gens = [action(i) for i in {i for d in fs for i in D[d]}]
    todo = deque([0])
    seen = {0}
    while todo:
        d = todo.popleft()
        for g in gens:
            e = move(d, g)
            if e in seen:
                continue
            if overlap[e] == 1:
                return None
            seen.add(e)
            todo.append(e)
    assert fs <= seen
    return frozenset(seen)


pool = frozenset(d for d in overlap if overlap[d] > 1)
assert len(pool) == 373
found = {frozenset([0])}
queue = deque(found)
while queue:
    fs = queue.popleft()
    for d in pool - fs:
        nxt = close(fs | {d})
        if nxt and nxt not in found:
            found.add(nxt)
            queue.append(nxt)
assert len(found) == 29
spectrum = Counter()
singular = {x for x in V if x and not q[x]}
two = {x for x in V if weight(x) == 2}
assert len(singular) == 135 and len(two) == 54
for fs in found:
    if len(fs) == 1:
        continue
    supports = tuple(sorted(sum(bool(a) for a in c) for c in common(fs)))
    axes = set.intersection(*(set(D[d]) for d in fs))
    spectrum[len(fs), len(axes), supports] += 1
    gens = [rotate(i) for i in {i for d in fs for i in D[d]}]
    assert orbit(gens, two) == singular
assert spectrum == {
    (4, 1, (0, 1, 1, 3, 3, 4, 4, 4, 4)): 16,
    (40, 1, (0, 1, 1)): 4,
    (40, 0, (0, 4, 4)): 8,
}
print("Proper families 1 + 16 + 4 + 8, four-space scalar data and singular orbits OK")
