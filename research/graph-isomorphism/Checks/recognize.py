"""Finite checks of the stabilizer chain and of product recognition in G5.

Run with Python 3, without -O. No packages or source trees are needed.
The recognition tests exercise the reconstruction step even when computing
the order first would lead straight to the small-order answer.
"""
from itertools import combinations, permutations, product
from math import comb, factorial


def mul(g, h):
    return tuple(g[i] for i in h)


def inv(g):
    a = [None] * len(g)
    for i, x in enumerate(g):
        a[x] = i
    return tuple(a)


def close(n, generators):
    e = tuple(range(n))
    todo = [e]
    seen = {e}
    for x in todo:
        for s in generators:
            y = mul(s, x)
            if y not in seen:
                todo.append(y)
                seen.add(y)
    return seen


def chain(n, base, generators):
    """Lists are sets of actual permutations. The expression DAG is implicit."""
    e = tuple(range(n))
    levels = [set() for _ in base]
    if base:
        levels[0] = set(generators) | {inv(s) for s in generators}

    def orbit_reps(i):
        a = base[i]
        todo, reps = [a], {a: e}
        for x in todo:
            for s in levels[i]:
                if s[x] not in reps:
                    todo.append(s[x])
                    reps[s[x]] = mul(s, reps[x])
        return reps

    def sift(g, start):
        factors = []
        for j in range(start, n):
            u = rows[j].get(g[base[j]])
            if u is None:
                return j, g, factors
            factors.append(u)
            g = mul(inv(u), g)
        assert g == e
        return n, e, factors

    def first_failure():
        for i in range(n):
            for x, u in rows[i].items():
                for s in levels[i]:
                    z = mul(inv(rows[i][s[x]]), mul(s, u))
                    j, g, _ = sift(z, i + 1)
                    if j < n:
                        return i, j, g
        return None

    count = -1
    while True:
        rows = [orbit_reps(i) for i in range(n)]
        new = sum(map(len, rows))
        assert count < new <= n * n
        count = new
        failure = first_failure()
        if failure is None:
            return levels, rows, sift
        i, j, g = failure
        for h in range(i + 1, j + 1):
            levels[h].update((g, inv(g)))


def chain_tests():
    n = 4
    e = tuple(range(n))
    base = (2, 1, 3, 0)
    pairs = list(product(list(permutations(e)), repeat=2))
    for generators in pairs + [()]:
        levels, rows, sift = chain(n, base, generators)
        G = close(n, generators)
        order = 1
        for i, level in enumerate(levels):
            assert close(n, level) == {x for x in G if all(x[a] == a for a in base[:i])}
            order *= len(rows[i])
        assert order == len(G)
        for g in permutations(e):
            j, _, factors = sift(g, 0)
            assert (j == n) == (g in G)
            if j == n:
                z = e
                for w in factors:
                    z = mul(z, w)
                assert z == g
    assert chain(0, (), ())[2]((), 0) == (0, (), [])
    print("S4: all 576 ordered generator pairs, empty generators, 24 queries per case")
    print("S0: empty base and trivial sift")


def product_group(m, k, r):
    """Alt(m)^r with cyclic rotation of the coordinates."""
    points = list(product(tuple(combinations(range(m), k)), repeat=r))
    d = len(points)
    # Independent labelling of the vertices. Only generators go to the recognizer.
    points = points[1::2][::-1] + points[::2]
    pos = {x: i for i, x in enumerate(points)}
    generators = [tuple(pos[x[1:] + x[:1]] for x in points)]
    for j in range(m - 2):
        s = {j: j+1, j+1: j+2, j+2: j}
        generators.append(tuple(pos[(tuple(sorted(s.get(a, a) for a in x[0])),) + x[1:]]
                                for x in points))
    assert d == comb(m, k) ** r
    return points, generators


def nearest(n, generators):
    """All non-diagonal orbitals, recorded on the ordered pairs."""
    seen = bytearray(n*n)
    lengths = []
    smallest = None
    for x in range(n):
        for y in range(n):
            if x == y or seen[x*n+y]:
                continue
            orbit = [(x, y)]
            seen[x*n+y] = 1
            for a, b in orbit:
                for g in generators:
                    c, d = g[a], g[b]
                    if not seen[c*n+d]:
                        seen[c*n+d] = 1
                        orbit.append((c, d))
            assert len(orbit) % n == 0
            lengths.append(len(orbit) // n)
            if smallest is None or len(orbit) < len(smallest):
                smallest = orbit
    lengths.sort()
    if not lengths or (len(lengths) > 1 and lengths[0] == lengths[1]):
        return lengths, None
    adj = [set() for _ in range(n)]
    for a, b in smallest:
        adj[a].add(b)
    if any(a not in adj[b] for a, b in smallest):
        return lengths, None
    return lengths, adj


def directions(adj):
    """Identify edges in triangles and opposite edges in four-cycles."""
    def edge(a, b):
        return (min(a, b), max(a, b))

    parent = {(a, b): (a, b) for a in range(len(adj)) for b in adj[a] if a < b}

    def find(ab):
        p = ab
        while p != parent[p]:
            p = parent[p]
        parent[ab] = p
        return p

    def join(ab, cd):
        x, y = find(ab), find(cd)
        parent[max(x, y)] = min(x, y)

    for x, nbr in enumerate(adj):
        for y, z in combinations(nbr, 2):
            if z in adj[y]:
                join(edge(x, y), edge(x, z))
            else:
                for w in adj[y] & adj[z]:
                    if w != x:
                        join(edge(x, y), edge(z, w))
                        join(edge(x, z), edge(y, w))
    return {ab: find(ab) for ab in parent}


def quotient(adj, colors, direction):
    f = [-1] * len(adj)
    out = []
    for v in range(len(adj)):
        if f[v] >= 0:
            continue
        todo = [v]
        f[v] = len(out)
        out.append(set())
        for x in todo:
            for y in adj[x]:
                if colors[min(x, y), max(x, y)] != direction and f[y] < 0:
                    f[y] = f[v]
                    todo.append(y)
    for x, y in colors:
        if f[x] != f[y]:
            out[f[x]].add(f[y])
            out[f[y]].add(f[x])
    return f, out


def stars(adj):
    """For every oriented edge recover the star of its unique lost letter."""
    n = len(adj)
    far = []
    for v in range(n):
        todo, dist = [v], [-1]*n
        dist[v] = 0
        for x in todo:
            for y in adj[x]:
                if dist[y] < 0:
                    dist[y] = dist[x] + 1
                    todo.append(y)
        assert min(dist) == 0
        far.append(frozenset(i for i in range(n) if dist[i] == dist[todo[-1]]))
    found = set()
    for x in range(n):
        for y in adj[x]:
            missing = set()
            for z in far[y] - far[x]:
                missing.update(far[z])
            found.add(frozenset(set(range(n)) - missing))
    return found


def recovery_tests():
    # (7,2) is the boundary of the strict valency inequality.
    points, generators = product_group(7, 2, 1)
    vals, adj = nearest(len(points), generators)
    assert vals == [10, 10] and adj is None
    print("boundary m=7 k=2: valencies 10,10")
    cases = [(5, 1, 1), (5, 1, 2), (5, 1, 4), (8, 2, 1), (8, 2, 2),
             (15, 3, 1), (25, 1, 1), (13, 1, 2), (21, 2, 1)]
    for m, k, r in cases:
        points, generators = product_group(m, k, r)
        d = len(points)
        vals, adj = nearest(d, generators)
        assert vals[0] == r*k*(m-k) and adj is not None
        colors = directions(adj)
        axes = sorted(set(colors.values()))
        assert len(axes) == r
        observed = set()
        for axis in axes:
            proj, local = quotient(adj, colors, axis)
            family = stars(local)
            assert len(family) == m
            observed.add(frozenset(frozenset(i for i in range(d) if proj[i] in s)
                                   for s in family))
        true = {frozenset(frozenset(i for i, v in enumerate(points) if a in v[j])
                          for a in range(m)) for j in range(r)}
        assert observed == true
        large = factorial(m)**r * r >= 2**r * d**d.bit_length()
        print(f"m={m} k={k} r={r} d={d} least={vals[0]} axes={len(axes)} "
              f"all stars recovered, above order cut={int(large)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    chain_tests()
    recovery_tests()
