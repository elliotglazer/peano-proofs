"""LA-C1. Exercise the word maps, independently of any chosen Boolean chart."""
from itertools import combinations, product

B = (0, 1, 2, 1)
PALETTE = (0, 1, 2)
ZERO = 2
R = ((0, 1), (1, 2), (0, 2), (0, 1, 2))
SITES = tuple(product(range(len(B)), (0, 1)))
PAIRS = {n: tuple(combinations(range(n), 2)) for n in range(5)}


def require(ok, context):
    if not ok:
        raise RuntimeError(context)


def maps(n, k):
    """All allowed maps from k to n. -1 denotes an unused site."""
    for owner in product(range(-1, k), repeat=n):
        if not set(range(k)) <= set(owner):
            continue
        slots = [((0, 0), (0, 1)) if i >= 0 else SITES for i in owner]
        links = [PALETTE if min(owner[i], owner[j]) < 0 else (ZERO,)
                 for i, j in PAIRS[n]]
        for entries in product(*slots):
            for colors in product(*links):
                yield owner, entries, colors


def apply(m, x):
    owner, entries, colors = m
    word, edge = x
    n = len(owner)
    letters = tuple((word[t][0], (word[t][1] + a) % 2) if t >= 0 else (v, a)
                    for t, (v, a) in zip(owner, entries))
    links = []
    for (i, j), color in zip(PAIRS[n], colors):
        t, u = owner[i], owner[j]
        if min(t, u) < 0:
            links.append(color)
        elif t == u:
            links.append(B[word[t][0]])
        else:
            links.append(edge[PAIRS[len(word)].index(tuple(sorted((t, u))))])
    return letters, tuple(links)


def lift(m):
    """New first letter is an unchanged prefix of size one."""
    owner, entries, colors = m
    return ((0,) + tuple(i + 1 if i >= 0 else -1 for i in owner),
            ((0, 0),) + entries, (ZERO,) * len(owner) + colors)


def extend(letter, crossings, tail):
    return (letter,) + tail[0], crossings + tail[1]


def check():
    inner = list(maps(2, 1))
    outer = list(maps(3, 2))
    one = [((s,), ()) for s in SITES]
    two = [(s, (c,)) for s in product(SITES, repeat=2) for c in PALETTE]
    require(len(inner) == 100 and len(outer) == 1776, 'map inventory')
    full = switches = comps = crossing_rows = 0
    inner_dicts = [(m[0], [apply(m, x) for x in one]) for m in inner]
    for t in outer:
        table = {x: apply(t, x) for x in two}
        for x in two:
            for r in PALETTE:
                # A p-prefix keeps the first of the two sites active. 
                # Its crossing to q may be any color. The second site's
                # crossing to q in the prefix slice is always ZERO.
                letter = ((r + 1) % len(B), x[0][0][1])
                full_word = apply(lift(t), extend(letter, (r, ZERO), x))
                wanted = tuple(r if j == 0 else ZERO for j in t[0])
                require(full_word == extend(letter, wanted, table[x]), 'prefix')
                full += 1
        for alpha, choices in enumerate(R):
            for start, end in combinations(choices, 2):
                for a, b in product((0, 1), repeat=2):
                    letters = ((alpha, a), (alpha, b))
                    u = table[letters, (start,)]
                    v = table[letters, (end,)]
                    changed = [pair for pair, c, d in zip(PAIRS[3], u[1], v[1])
                               if c != d]
                    expected = [pair for pair in PAIRS[3]
                                if {t[0][i] for i in pair} == {0, 1}]
                    require(changed == expected and changed, 'physical edges')
                    for i, j in changed:
                        require(u[0][i][0] == u[0][j][0] == alpha, 'colors')
                    switches += 1
        for source, images in inner_dicts:
            active = tuple(j >= 0 and source[j] == 0 for j in t[0])
            require(any(active), 'empty composite')
            values = [table[x] for x in images]
            base = values[0]
            for x, y in zip(SITES, values):
                for i, used in enumerate(active):
                    want = (x[0], x[1] ^ base[0][i][1]) if used else base[0][i]
                    require(y[0][i] == want, 'offset addition')
                for k, (i, j) in enumerate(PAIRS[3]):
                    want = B[x[0]] if active[i] and active[j] else base[1][k]
                    require(y[1][k] == want, 'composite pair')
            comps += 1
            for r in PALETTE:
                step = tuple(r if j >= 0 else ZERO for j in source)
                actual = tuple(step[j] if j >= 0 else ZERO for j in t[0])
                require(actual == tuple(r if used else ZERO for used in active),
                        'lift composition')
                crossing_rows += 1
    # An earlier Boolean chart might detect any single wrong crossing.
    # Replacing the zero pair color by the local coding's zero fails here.
    t = next(m for m in outer if m[0][0] == -1)
    v = extend(SITES[0], (ZERO, ZERO), two[0])
    a, b, c = lift(t)
    good = apply((a, b, c), v)
    bad = apply((a, b, (0,) + c[1:]), v)
    require(good[1][0] == ZERO and bad[1][0] != ZERO, 'negative crossing control')
    # Adjacent changes allowed by R_1={1,2} cannot reach unavailable 0.
    require(all(c != 0 for c in R[1]), 'negative switch control')
    print(f'LA-C1 maps {len(inner)} then {len(outer)}')
    print(f'whole prefix coordinates {full}, switches {switches}')
    print(f'composites {comps}, crossing vectors {crossing_rows}')
    print('wrong zero and unavailable color controls distinguished')


if __name__ == '__main__':
    check()
