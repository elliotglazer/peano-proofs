"""Exact census of initial Cartesian squares for the five-label planar obstruction.
Run from the repository root. No packages outside the standard library.
"""
from collections import Counter, defaultdict, deque
from heapq import heapify, heappop, heappush
from itertools import islice, product
from math import gcd, isqrt, lcm

from hn_double import parameters, scalars


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def words(c, start=1):
    if c == 0:
        yield ()
    for a in range(c-1, start-1, -1):
        if any(a % (r*r) == 0 for r in range(2, isqrt(a)+1)):
            continue
        for t in range(c-a, 0, -1):
            for sign in (-1, 1):
                for rest in words(c-a-t, a+1):
                    yield ((a, sign*t),)+rest


def coordinates(n):
    cfg = parameters(259025)
    bound = cfg["J"] + 1400*cfg["m"]+4
    require(bound == 3675224216591647215455397868 and 2**91 < bound < 4*10**27 < 2**92,
            "order exponent")
    # In these shells no rank or height cutoff can apply.
    data = [(q, v) for cost in range(1, 13) for q in range(1, cost+1)
            for v in words(cost-q) if gcd(q, *(t for a, t in v)) == 1]
    require(1 <= n <= len(data) == 1275 and cfg["J"] >= 12 and cfg["H"]["top"] >= 4,
            "coordinate range")
    require([sum(1 for q, v in data if q+sum(a+abs(t) for a, t in v) == c)
             for c in range(1, 13)] == [1, 0, 2, 6, 10, 20, 34, 70, 110, 196, 304, 522],
            "shell counts")
    require(data[:n] == list(islice(scalars(cfg["H"], cfg["J"]), n)), "scalar order")
    d = lcm(*(q for q, v in data[:n]))
    xs = [tuple((a, t*(d//q)) for a, t in v) for q, v in data[:n]]
    require(len(set(xs)) == n, "duplicate scalar")
    return d, xs


def subtract(x, y):
    z = dict(x)
    for a, b in y:
        z[a] = z.get(a, 0)-b
    return tuple(sorted((a, b) for a, b in z.items() if b))


def square(x):
    out = defaultdict(int)
    for a, s in x:
        for b, t in x:
            g = gcd(a, b)
            out[a*b//(g*g)] += g*s*t
    return tuple(sorted((a, b) for a, b in out.items() if b))


def graph(n):
    d, xs = coordinates(n)
    entries = defaultdict(list)
    for i, x in enumerate(xs):
        entries[()].append((i, i))
        for j in range(i):
            key = square(subtract(x, xs[j]))
            entries[key].extend(((i, j), (j, i)))
    unit = ((1, d*d),)
    pairs, directions = [], {}
    for key, xlist in entries.items():
        ylist = entries.get(subtract(unit, key), ())
        for (a, b), (c, e) in product(xlist, ylist):
            u, v = n*a+c, n*b+e
            require(u != v, "loop")
            if u < v:
                pairs.append((u, v))
            step = subtract(xs[a], xs[b]), subtract(xs[c], xs[e])
            directions[step] = u, v
    require(len(pairs) == len(set(pairs)), "repeated edge")
    return d, xs, pairs, directions


def adjacency(n, edges):
    out = [set() for _ in range(n)]
    for u, v in edges:
        require(0 <= u < v < n, "endpoints")
        out[u].add(v)
        out[v].add(u)
    return out


def triangles(adj):
    return sum(1 for u, row in enumerate(adj) for v in row if u < v
               for w in row.intersection(adj[v]) if v < w)


def collapse(adj):
    parent = list(range(len(adj)))

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, row in enumerate(adj):
        for v in row:
            if u < v:
                common = row.intersection(adj[v])
                if len(common) > 1:
                    w = root(min(common))
                    for z in common:
                        w, b = sorted((w, root(z)))
                        parent[b] = w
    reps = [root(x) for x in range(len(adj))]
    ids = {v: i for i, v in enumerate(sorted(set(reps)))}
    classes = [ids[x] for x in reps]
    edges = {tuple(sorted((classes[u], classes[v]))) for u, row in enumerate(adj)
             for v in row if u < v}
    return classes, adjacency(len(ids), edges)


def greedy(adj):
    masks, degree = [0]*len(adj), list(map(len, adj))
    colour = [0]*len(adj)
    queue = [(0, -d, u) for u, d in enumerate(degree)]
    heapify(queue)
    while queue:
        a, b, u = heappop(queue)
        if colour[u] or a != -masks[u].bit_count() or b != -degree[u]:
            continue
        m = masks[u]
        bit = (m+1) & ~m
        colour[u] = bit.bit_length()
        for v in adj[u]:
            if not colour[v]:
                degree[v] -= 1
                masks[v] |= bit
                heappush(queue, (-masks[v].bit_count(), -degree[v], v))
    return colour


def read_colours(s, size):
    digits = ''.join(s.split())
    require(len(digits) == size and set(digits) <= set("123"), "colour data")
    return list(map(int, digits))


def verify(edges, colour, k):
    require(all(1 <= c <= k for c in colour), "palette")
    require(all(colour[u] != colour[v] for u, v in edges), "equal neighbours")


def extend(adj, digits):
    # The numbering is by least original index on each contraction.
    take = list(range(len(adj)))
    sizes = []
    while True:
        f, new = collapse(adj)
        if len(adj) == len(new):
            break
        take = [f[u] for u in take]
        sizes.append(len(new))
        adj = new
    deg = list(map(len, adj))
    todo = deque(i for i, d in enumerate(deg) if d <= 2)
    removed = []
    while todo:
        u = todo.popleft()
        removed.append(u)
        for v in adj[u]:
            deg[v] -= 1
            if deg[v] == 2:
                todo.append(v)
    core = [u for u, d in enumerate(deg) if d >= 3]
    require(len(core)+len(removed) == len(adj), "partition")
    colours = [0]*len(adj)
    # The check below uses the saved digits. Search can be replayed separately.
    for u, c in zip(core, read_colours(digits, len(core)), strict=True):
        colours[u] = c
    require(all(not colours[v] or colours[u] != colours[v]
                for u in core for v in adj[u]), "improper core")
    for u in reversed(removed):
        taken = {colours[v] for v in adj[u]} - {0}
        require(len(taken) <= 2, "deletion")
        colours[u] = min({1, 2, 3} - taken)
    print("quotient orders", sizes, "core", len(core))
    return [colours[v] for v in take]


def reproduce(adj):
    """Recreate the submitted certificate. No calls to the certificate reader."""
    while True:
        _, new = collapse(adj)
        if len(adj) == len(new):
            break
        adj = new
    live = set(range(len(adj)))
    while True:
        new = {v for v in live if len(adj[v] & live) >= 3}
        if new == live:
            break
        live = new
    core = sorted(live)
    order = sorted(range(len(core)), key=lambda u: (4*(u+1) % len(core), u))
    index = {core[u]: j for j, u in enumerate(order)}
    result = greedy([[index[w] for w in adj[core[u]] if w in live] for u in order])
    return ''.join(str(result[index[v]]) for v in core)


def opposite(v):
    return tuple((a, -t) for a, t in v)


def floor_step(direction):
    x, y = (dict(t) for t in direction)
    return 30*(x.get(1, 0)+x.get(2, 0)+y.get(1, 0)) + 3*sum(
        v.get(a, 0) for v in (x, y) for a in (5, 6))


def directions_at_389(d):
    require(d % 30 == 0, "scale")

    def v(q, *terms):
        return tuple((a, t*(d//q)) for a, t in terms)

    rows = [
        (v(1, (1, 1)), (), {2}),
        (v(2, (1, 1)), v(2, (3, 1)), {1, 3}),
        (v(2, (2, 1)), v(2, (2, 1)), {1, 3}),
        (v(3, (1, 1)), v(3, (2, 2)), {2}),
        (v(3, (1, 2)), v(3, (5, 1)), {1, 3}),
        (v(3, (3, 1)), v(3, (6, 1)), {1, 3}),
        (v(5, (1, 4)), v(5, (1, 3)), {2}),
        (v(6, (1, 4), (2, -1)), v(6, (1, 4), (2, 1)), {1, 3}),
        (v(10, (2, 7)), v(10, (2, 1)), {1, 3}),
    ]
    all_steps = set()
    for x, y, residues in rows:
        orbit = {(a, b) for i, j in [(x, y), (y, x)] for a in [i, opposite(i)]
                 for b in [j, opposite(j)]}
        require({floor_step(z) % (4*d) for z in orbit} == {d*r for r in residues},
                "residue")
        all_steps.update(orbit)
    return all_steps


def main():
    from pathlib import Path
    path = Path(__file__).resolve().parents[1]/"research"/"hn-prefix-753.txt"
    digits = path.read_text("ascii")
    rows = [
        (29, 6, 786, 0, 8),
        (30, 6, 844, 24, 16),
        (31, 6, 902, 48, 16),
        (64, 12, 4602, 128, 24),
        (128, 60, 19870, 1200, 24),
        (256, 420, 77930, 5220, 56),
        (320, 420, 119914, 5220, 56),
        (389, 420, 199140, 16748, 64),
        (390, 420, 199566, 16748, 72),
        (753, 2520, 719172, 59848, 152),
    ]
    for n, den, count, tris, nsteps in rows:
        d, xs, pairs, steps = graph(n)
        adj = adjacency(n*n, pairs)
        result = d, len(pairs), triangles(adj), len(steps)
        require(result == (den, count, tris, nsteps), "census")
        print(n, n*n, *result)
        if n == 29:
            require(xs[:2] == [(), ((1, -d),)], "first edge")
            axes = {((1, i*d),) for i in (-1, 1)}
            diag = {((2, i*d//2),) for i in (-1, 1)}
            require(set(steps) == {(x, ()) for x in axes} | {((), y) for y in axes}
                    | set(product(diag, diag)), "first steps")
            for x, y in steps:
                a, b = dict(x), dict(y)
                require((a.get(1, 0)+b.get(1, 0)+2*a.get(2, 0)) % (2*d) == d,
                        "two-colour formula")
        if n == 30:
            require([xs[i] for i in (0, 2, 8, 29)] ==
                    [(), ((1, d),), ((1, d//2),), ((3, -d//2),)], "first triangle")
        if n <= 256:
            c = greedy(adj)
            verify(pairs, c, 2 if n == 29 else 3 if n <= 128 else 4)
            if n in (128, 256):
                counts = [8561, 7254, 569] if n == 128 else [34691, 28738, 2104, 3]
                require([c.count(i+1) for i in range(len(counts))] == counts,
                        "greedy counts")
        if n == 320:
            require(xs[-1] == ((1, -d), (2, -5*d)), "scalar 320")
            f, small = collapse(adj)
            g = greedy(small)
            require(len(small) == 99039 and [g.count(i) for i in range(1, 5)] ==
                    [54182, 43215, 1636, 6], "quotient counts")
            verify(pairs, [g[v] for v in f], 4)
            del small
        if n == 389:
            require(xs[-1] == ((2, 5*d//3),), "scalar 389")
            require(set(steps) == directions_at_389(d), "direction table")
        if n == 390:
            require(xs[-1] == ((2, -d//3), (3, -d//3)), "scalar 390")
            bad = (((2, -d//3), (3, d//6)), ((1, -d//6), (6, -d//3)))
            require(bad in steps and floor_step(bad) == -16*d, "failed linear formula")
        if n == 753:
            c = extend(adj, digits)
            import sys
            if sys.argv[1:] == ["--search"]:
                require(reproduce(adj) == ''.join(digits.split()), "search result")
                print("recovered submitted certificate")
            require(len(c) == n*n, "full count")
            verify(pairs, c, 3)
            require(Counter(c) == {1:313017, 2:224043, 3:29949}, "lift counts")
            print("three colours", sorted(Counter(c).items()))
            u, v = pairs[0]
            c[u] = c[v]
            rejects = [
                (lambda: read_colours('1', 2), "colour data"),
                (lambda: read_colours('14', 2), "colour data"),
                (lambda: verify(pairs, c, 3), "equal neighbours"),
                (lambda: verify([(0, 1)], [0, 2], 3), "palette"),
                (lambda: extend(adjacency(4, [(i, j) for i in range(2)
                                               for j in (2, 3)]), '1'), "colour data"),
                (lambda: adjacency(2, [(1, 1)]), "endpoints"),
                (lambda: extend(adjacency(4, [(i, j) for i in range(4)
                                               for j in range(i+1, 4)]), '1'), "endpoints"),
            ]
            for trial, message in rejects:
                try:
                    trial()
                except ValueError as err:
                    require(str(err) == message, "wrong rejection")
                else:
                    raise ValueError("invalid input accepted")
            print(len(rejects), "rejected controls")
        del adj, pairs, steps


if __name__ == "__main__":
    main()
