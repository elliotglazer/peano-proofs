"""Exact finite obstruction for four colours at the end of the plane proof.

de Grey (arXiv:1804.02385), section 3, with Heule's V_1939
(arXiv:1805.12181), section 4.1, for each local triple obstruction.
All coordinates are (a + b sqrt(33), c sqrt(3) + d sqrt(11)) / 12.
Run directly in Python >= 3.9. No external files or solvers.
"""


def plus(p, q):
    a, b, c, d = p
    w, x, y, z = q
    return a + w, b + x, c + y, d + z


def turn(v):
    a, b, c, d = v
    m = a - 3*c, b - d, a + c, 3*b + d
    assert all(x % 2 == 0 for x in m)
    return tuple(x // 2 for x in m)


def hexagon(p):
    out = [p]
    for _ in range(5):
        out.append(turn(out[-1]))
    assert turn(out[-1]) == p
    return out


O = (0, 0, 0, 0)
H = hexagon((12, 0, 0, 0))
SEEDS = [H[0], (0, 2, 2, 0), (0, 2, -2, 0), (10, 0, 0, 2), (10, 0, 0, -2)]
U = {u for s in SEEDS for u in hexagon(s)}


def norm(v):
    """144 times squared norm, in basis 1, sqrt(33)."""
    a, b, c, d = v
    return a*a + 33*b*b + 3*c*c + 11*d*d, 2*(a*b + c*d)


def within(v, squared_radius):
    x, y = norm(v)
    x -= 144 * squared_radius
    if x <= 0:
        return y <= 0 or 33*y*y <= x*x
    return y < 0 and x*x <= 33*y*y


def linkage():
    poles = [O] + H + hexagon(plus(H[0], H[1]))
    vert = sorted({plus(x, u) for x in poles for u in [O] + H},
                  key=lambda p: (norm(p)[0], p))
    assert len(poles) == 13 and len(vert) == 31
    assert all(within(p, 7) for p in vert)
    prev, bans = [[] for _ in vert], [[] for _ in vert]
    index = {p: i for i, p in enumerate(vert)}
    for j, p in enumerate(vert):
        for u in H:
            v = index.get(plus(p, u), j)
            if v < j:
                prev[j].append(v)
    for x in poles:
        for parity in (0, 1):
            a, b, c = sorted(index[plus(x, h)] for h in H[parity::2])
            bans[c].append((a, b))
    link = [index[plus(h, h)] for h in H]
    values, counts = [0] * len(vert), [0, 0]
    words = set()
    assert vert[0] == O

    def visit(j):
        counts[0] += 1
        if j == len(vert):
            counts[1] += 1
            words.add(tuple(values[q] for q in link))
            return
        for c in range(4):
            if any(values[i] == c for i in prev[j]):
                continue
            if any(values[i] == c == values[k] for i, k in bans[j]):
                continue
            values[j] = c
            visit(j + 1)

    visit(1)
    pairs = [(a, b) for a in words for b in words if all(i != j for i, j in zip(a, b))]
    assert pairs
    assert all(a[:3] == a[3:] and b[:3] == b[3:] for a, b in pairs)
    return counts, len(words), len(pairs)


def triple():
    """Start with an alternating rim triple in colour 2 (singleton bit masks)."""
    assert len(U) == 30 and all(norm(p) == (144, 0) for p in U)
    v31 = U | {O}
    v151 = {plus(p, q) for p in v31 for q in v31 if within(plus(p, q), 1)}
    vertices = sorted({plus(p, q) for p in v31 for q in v151})
    assert len(v151) == 151 and len(vertices) == 1939
    set_vertices = set(vertices)
    assert all(within(p, 4) and turn(p) in set_vertices for p in vertices)
    index = {p: i for i, p in enumerate(vertices)}
    adj = [sorted(index[q] for u in U if (q := plus(p, u)) in index) for p in vertices]
    assert all(v in adj[w] for v, row in enumerate(adj) for w in row)
    assert sum(map(len, adj)) == 2 * 13374
    order = sorted(range(len(vertices)), key=lambda v: (-len(adj[v]), norm(vertices[v])[0]))
    calls = [0] * (1 + len(vertices))

    def visit(domains, stack, depth):
        calls[depth] += 1
        d = bytearray(domains)
        while stack:
            v, c = stack.pop()
            if not d[v] & c:
                return
            d[v] = c
            for u in adj[v]:
                if d[u] & c:
                    d[u] ^= c
                    if d[u] == 0:
                        return
                    if d[u] & (d[u] - 1) == 0:
                        stack.append((u, d[u]))
        for v in order:
            if d[v] & (d[v] - 1):
                for c in (1, 2, 4, 8):
                    if d[v] & c:
                        visit(d, [(v, c)], depth + 1)
                return
        raise AssertionError("A four-colouring survived the prescribed triple")

    forced = [(index[p], 2) for p in H[::2]] + [(index[O], 1), (index[H[1]], 4)]
    visit(bytes([15]) * len(vertices), forced, 0)
    return sum(calls), max(i for i, k in enumerate(calls) if k)


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    (nodes, good), words, pairs = linkage()
    assert (nodes, good, words, pairs) == (19876, 2832, 28, 36)
    calls, depth = triple()
    assert (calls, depth) == (14269, 18)
    # Two J in K, two K in L. 52 wheels and at most 121 base vertices.
    upper = 121 + 52 * (1939 - 7)
    assert upper == 100585 and upper < 2**17
    # A random translation in the radius 1/10 disk misses the exceptional set.
    assert upper * 100 < 3 * 10**8
    print(f"31 sites, {good} legal tables, {words} boundary words, {pairs} ordered pairs")
    print(f"1939 sites, 13374 selected unit edges, {calls} calls, depth {depth}")
    print(f"No four colours on the construction with at most {upper} vertices")


if __name__ == "__main__":
    main()
