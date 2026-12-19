"""Finite diagnostics for UnitRanks and UnitGraph. Python 3.10+, assertions enabled."""
from itertools import product

M = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
bar = (0, 1, 3, 2)
trace = (0, 0, 1, 1)
star = tuple(tuple(M[x][bar[y]] for y in range(4)) for x in range(4))


def scale(c, v):
    return tuple(M[c][x] for x in v)


def add(v, u):
    return tuple(x ^ y for x, y in zip(v, u, strict=True))


def h(v, u):
    t = 0
    for a, b in zip(v, u, strict=True):
        t ^= star[a][b]
    return t


def axes(n):
    return tuple(tuple(int(i == j) for i in range(n)) for j in range(n))


def transvection(v, u):
    return add(u, scale(h(u, v), v))


def nlines(n):
    return (4**n + (-2)**n - 2) // 6


def polar_line(v):
    return scale(bar[next(x for x in v if x)], v)


def fourier():
    word = ((1, 0, 0, 1), (1, 0, 0, 2), (1, 3, 3, 1), (1, 3, 3, 3))
    a = axes(4)
    for v in word:
        assert h(v, v) == 0
        a = tuple(transvection(v, u) for u in a)
    assert a == ((1, 1, 1, 0), (1, 2, 3, 0), (1, 3, 2, 0), (0, 0, 0, 1))
    f = tuple(v[:3] for v in a[:3])

    def act(g, v):
        u = (0, 0, 0)
        for c, x in zip(v, g, strict=True):
            u = add(u, scale(c, x))
        return u

    def mul(b, c):
        return tuple(act(b, v) for v in c)

    e = axes(3)
    t = tuple(scale(i + 1, x) for i, x in enumerate(e))
    p = (e[1], e[2], e[0])
    assert mul(f, f) == (e[0], e[2], e[1])
    assert mul(f, t) == mul(mul(p, p), f)
    assert mul(f, p) == mul(t, f)
    assert mul(mul(t, p), mul(t, p)) != e
    assert {polar_line(act(f, b)) for b in e}.isdisjoint(e)
    assert all(h(f[i], f[j]) == (i == j) for i, j in product(range(3), repeat=2))
    print("Fourier word and the two conjugation identities verified")


def weights():
    for s in range(3, 15):
        chars = set()
        for i in range(s):
            u = tuple((int(i == k) - int(i == s - 1)) % 3 for k in range(s - 1))
            assert any(u) and u not in chars
            chars.update((u, tuple(-x % 3 for x in u)))
        assert len(chars) == 2 * s
        chars = set()
        for i, j in product(range(s), repeat=2):
            if i == j:
                continue
            u = tuple(int(i == k) - int(j == k) for k in range(s))
            chars.add(tuple((x - u[-1]) % 3 for x in u[:-1]))
        assert len(chars) == (2 if s == 3 else s * (s - 1))
    for w in range(5, 101):
        n = nlines(w)
        assert n == 1 + 4 * nlines(w - 2) + 2 ** (2 * w - 3)
        assert 2 * (1 + 2 ** (2 * w - 3)) > n
        assert 1 + 4 * n + 2 ** (2 * w + 1) == nlines(w + 2)
        assert 2 * (1 + 4 * n) < nlines(w + 2)
        assert n % (1 + 4 * nlines(w - 2)) and n % (1 + 2 ** (2 * w - 3))
    print("Character and subdegree checks through s=14 and w=100")


def add_relation(pivots, row):
    while row:
        i = row.bit_length() - 1
        if i not in pivots:
            pivots[i] = row
            return
        row ^= pivots[i]


def singular_additivity(w):
    v = [u for u in product(range(4), repeat=w) if any(u) and not h(u, u)]
    idx = {x: i for i, x in enumerate(v)}
    assert len(v) == 3 * nlines(w)
    pivots = {}
    for i, x in enumerate(v):
        for j in range(i):
            u = add(x, v[j])
            if u in idx:
                assert h(x, v[j]) in (0, 1)
                add_relation(pivots, (1 << i) ^ (1 << j) ^ (1 << idx[u]))
    assert len(v) - len(pivots) == 2 * w
    print(f"w={w} additive phase space has binary dimension {len(v) - len(pivots)}")


def graph(w):
    v = tuple(product(range(4), repeat=w))
    lines = {polar_line(x) for x in v if any(x) and not h(x, x)}
    assert len(lines) == nlines(w)
    l = min(lines)
    assert sum(h(l, b) == 0 for b in lines) == 1 + 4 * nlines(w - 2)
    q = [(x, t) for x in v for t in range(4) if trace[t] == h(x, x)]
    zero = (0,) * w
    assert len(q) == 2 ** (2 * w + 1)

    def mul(a, b):
        return (add(a[0], b[0]), a[1] ^ b[1] ^ h(b[0], a[0]))

    def inv(a):
        return (a[0], bar[a[1]])

    def gram(b, c):
        return star[b[0]][c[-1]] ^ h(b[1:-1], c[1:-1]) ^ star[b[-1]][c[0]]

    def left(a, u):
        b = u[1:-1]
        return ((u[0] ^ M[u[-1]][a[1]] ^ h(b, a[0]),)
                + add(b, scale(u[-1], a[0])) + (u[-1],))

    d = (0,) + zero + (1,)
    e = (1,) + zero + (0,)
    first = [(t,) + b + (0,) for b in lines for t in range(4)]
    second = [left(inv(a), d) for a in q]
    pts = [e] + first + second
    assert len(pts) == len(set(map(polar_line, pts))) == nlines(w + 2)
    assert all(gram(p, p) == 0 for p in pts)
    assert sum(gram(d, p) == 0 for p in first) == nlines(w)
    assert sum(gram(d, p) == 0 for p in second) == 1 + 3 * nlines(w)
    for a in q:
        assert mul(a, inv(a)) == (zero, 0)
        assert (gram(d, left(inv(a), d)) == 0) == (a[1] == 0)
    for a in q[::419]:
        for b in q:
            assert left(mul(a, b), d) == left(a, left(b, d))
            assert (gram(left(inv(a), d), left(inv(b), d)) == 0) == (
                mul(a, inv(b))[1] == 0)
        for b in lines:
            point = (0,) + b + (0,)
            assert gram(left(inv(a), d), left(inv(a), point)) == 0
            assert (gram(d, left(inv(a), point)) == 0) == (h(a[0], b) == 0)
    # A deliberately wrong constant phase fails commutation in one fiber.
    a = (l, 1)
    b = (scale(2, l), 1)
    assert a[1] == b[1] == 1 and mul(a, inv(b))[1] != 1
    print(f"w={w}: {len(pts)} polar points, fibers, products, phases, negative phase")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    fourier()
    weights()
    singular_additivity(5)
    graph(5)
