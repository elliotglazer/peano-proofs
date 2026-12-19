"""Small binary checks for the independent review of VI.5-7.

The proofs are uniform. These examples test the flag, orbit and graph
arguments directly. No external data. Python 3.10+ standard library only.
"""
from itertools import product


def require(test, name):
    if not test:
        raise ValueError(name)


def linear_maps(r, s):
    for images in product(range(1 << s), repeat=r):
        row = [0]
        for a in images:
            row += [x ^ a for x in row]
        yield tuple(row)


def binary_three():
    group = [m for m in linear_maps(3, 3) if len(set(m)) == 8]
    require(len(group) == 168, "GL3 size")
    index = {g: n for n, g in enumerate(group)}
    unit = index[tuple(range(8))]
    prod = [[index[tuple(g[x] for x in h)] for h in group] for g in group]

    def order(i):
        a = i
        for n in range(1, 169):
            if a == unit:
                return n
            a = prod[a][i]
        raise ValueError("order bound")

    def closure(i, j):
        queue = [unit]
        found = {unit}
        for a in queue:
            for b in (prod[a][i], prod[a][j]):
                if b not in found:
                    found.add(b)
                    queue.append(b)
        return frozenset(found)

    rotations = [i for i in range(168) if order(i) in (3, 7)]
    pairs = 0
    subgroups = set()
    for i, j in product(rotations, repeat=2):
        if prod[i][j] == prod[j][i]:
            continue
        h = closure(i, j)
        if len(h) % 2:
            require(len(h) == 21, "odd noncommuting rotations")
            pairs += 1
            subgroups.add(h)
    require((len(rotations), pairs, len(subgroups)) == (104, 2688, 8),
            "rotation census")
    print("GL3 rotations, ordered odd noncommuting pairs, groups",
          len(rotations), pairs, len(subgroups))
    return [tuple(group[i] for i in sorted(h)) for h in subgroups]


def flags(groups):
    points = set(range(1, 8))

    def plane(x, y):
        return frozenset((x, y, x ^ y))

    def transported(g, f):
        return frozenset(g[i] for i in f)

    planes = {plane(x, y) for x in points for y in points if x != y}
    require(len(planes) == 7, "planes")
    comparisons = 0
    for group in groups:
        for f in planes:
            rotations = [g for g in group
                         if transported(g, f) == f and any(g[i] != i for i in f)]
            require(len(rotations) == 2, "plane rotation count")
            for h in f:
                marks = {i: f if i in f else plane(h, i) for i in points}
                require({l for l in planes if all(marks[i] == l for i in l)} == {f},
                        "unique common mark")
                preserving = [g for g in group
                              if all(marks[g[i]] == transported(g, marks[i])
                                     for i in points)]
                require(preserving == [tuple(range(8))], "flag stabilizer")
                for g in rotations:
                    v, = (u for u in points if g[u] == u)
                    require(v not in f, "fixed point location")
                    choices = points - f - {v, h ^ v}
                    require(len(choices) == 2, "outside choices")
                    for u in choices:
                        require(v not in marks[u], "missing axis")
                        require(transported(g, marks[u]) != marks[g[u]],
                                "rotated witness")
                        comparisons += 1
                    require(v in marks[h ^ v], "invalid outside choice")
    require(comparisons == 672, "comparison count")
    print("flag patterns, rotated witnesses", len(groups)*21, comparisons)


def graph_check():
    def connected(l, m_rows, all_columns):
        # The row y omits precisely x = Ly and all x with Mx = y.
        rows = [mask & ~(1 << a) for a, mask in zip(l, m_rows)]
        if any(mask == 0 for mask in rows):
            return False
        seen = rows[0]
        while True:
            before = seen
            for mask in rows:
                if mask & seen:
                    seen |= mask
            if seen == before:
                return seen == all_columns

    for r in (2, 3):
        l_maps = list(linear_maps(r, 3))
        m_maps = list(linear_maps(3, r))
        masks = [tuple(sum(1 << x for x, v in enumerate(m) if v != y)
                       for y in range(1 << r)) for m in m_maps]
        require(not connected(l_maps[0], masks[1], 255), "zero L accepted")
        require(not connected(l_maps[1], masks[0], 255), "zero M accepted")
        total = 0
        for l, m_rows in product(l_maps[1:], masks[1:]):
            require(connected(l, m_rows, 255), "disconnected graph")
            total += 1
        require(total == (2**(3*r) - 1)**2, "map census")
        print("connected graphs on", 2**r, "rows and 8 columns", total)


if __name__ == "__main__":
    flags(binary_three())
    graph_check()
    print("excluded flag choices and zero maps rejected")

