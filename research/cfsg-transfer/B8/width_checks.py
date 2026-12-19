"""Finite diagnostics for Width.md, independent of tori.py. Python 3.10+."""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Please leave assertions enabled.")


def rank(vs):
    pivots = {}
    for x in vs:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def span(vs):
    s = {0}
    for v in vs:
        s.update({x ^ v for x in s})
    return frozenset(s)


def compose(a, b):
    return tuple(a[x] for x in b)


def isometries(q):
    size = len(q)
    cols = [1 << i for i in range(size.bit_length()-1)]

    def rec(img):
        if len(img) == size:
            yield tuple(img)
        else:
            for y in range(1, size):
                if y in img:
                    continue
                more = [x ^ y for x in img]
                if [q[x] for x in more] == q[len(img):2*len(img)]:
                    yield from rec(img+more)

    assert 1 << len(cols) == size
    return list(rec([0]))


def subgroups(G):
    # Add an element normalizing a subgroup and squaring into it.
    one = tuple(range(len(G[0])))
    seen = {frozenset([one])}
    todo = list(seen)
    while todo:
        H = todo.pop()
        for g in G:
            if g in H or compose(g, g) not in H:
                continue
            coset = {compose(g, h) for h in H}
            if all(compose(h, g) in coset for h in H):
                K = H | coset
                if K not in seen:
                    seen.add(K)
                    todo.append(K)
    return seen


def d(H):
    phi = {tuple(range(len(next(iter(H)))))}
    for a in H:
        s = compose(a, a)
        if s not in phi:
            phi.update({compose(s, g) for g in phi})
    # The span above can miss products of several squares. Close and verify.
    while True:
        larger = {compose(g, h) for g in phi for h in phi}
        if phi == larger:
            break
        phi = larger
    return len(H).bit_length()-len(phi).bit_length()


def subspaces(n):
    return {span(vs) for j in range(n+1) for vs in combinations(range(1, 1 << n), j)}


def h(H, subs):
    return max(rank(U)-rank(x ^ g[x] for g in H for x in U)
               for U in subs if all(g[x] in U for g in H for x in U))


def q4(x, minus):
    return int((x & 3) == 3) ^ int((x >> 2) != 0 if minus else (x >> 2) == 3)


for minus in (False, True):
    q = [q4(x, minus) for x in range(16)]
    G = isometries(q)
    assert len(G) == (120 if minus else 72)
    subs = subspaces(4)
    assert len(subs) == 67
    data = Counter((d(H), h(H, subs)) for H in subgroups(G))
    assert max(b for b, _ in data) == 2 and max(b+c for b, c in data) == 4
    print("O4", "-" if minus else "+", "size", len(G), "all 2-subgroups by (d,h)", sorted(data.items()))

    def b(x, y):
        return q[x] ^ q[y] ^ q[x ^ y]

    def n(a, x):
        t, u, s = x & 1, (x >> 1) & 15, x >> 5
        return (t ^ b(a, u) ^ s*q[a]) | ((u ^ s*a) << 1) | (s << 5)

    def q6(x):
        return ((x & 1)*(x >> 5)) ^ q[(x >> 1) & 15]

    maps = [tuple(n(a, x) for x in range(64)) for a in range(16)]
    assert all(q6(g[x]) == q6(x) for g in maps for x in range(64))
    assert all(compose(g, h_) == maps[i ^ j]
               for i, g in enumerate(maps) for j, h_ in enumerate(maps))
    assert [x for x in range(64) if all(g[x] == x for g in maps)] == [0, 1]
    assert span(x ^ g[x] for g in maps for x in range(32)) == {0, 1}
    # In the nontrivial extension case the cross-pairing of two four-spaces is perfect.
    rows = [sum(b(1 << i, 1 << j) << j for j in range(4)) for i in range(4)]
    assert rank(rows) == 4 and rank(rows + [x << 4 for x in rows]) == 8

for f in ((0, 0, 0, 0), (1, 0, 0, 0)):
    count = 0
    for entries in product((0, 1), repeat=10):
        m = [[0]*4 for _ in range(4)]
        for v, (i, j) in zip(entries, ((i, j) for i in range(4) for j in range(i+1))):
            m[i][j] = m[j][i] = v
        count += all((sum(x*y for x, y in zip(row, f)) % 2) == row[i]
                     for i, row in enumerate(m))
    assert count == (128 if any(f) else 64)
print("Both six-space kernel checks, rank-eight pairing and symmetric matrix counts OK")

weights = [tuple(a*int(i == j) for j in range(4)) for i in range(4) for a in (1, 2, 4)]
pairs = {tuple((x+y) % 7 for x, y in zip(a, b)): (i, j)
         for (i, a), (j, b) in combinations(enumerate(weights), 2)}
assert len(pairs) == 66 and (0, 0, 0, 0) not in pairs
orbits = {frozenset(tuple((x*a) % 7 for x in v) for a in (1, 2, 4)) for v in pairs}
assert len(orbits) == 22
for block in orbits:
    assert len(block) == 3 and max(sum(bool(x) for x in v) for v in block) <= 2
    assert len({i for v in block for i in pairs[v]}) <= 6
print("All 66 exterior-square weights distinct. 22 orbits, each involving at most six axes")
