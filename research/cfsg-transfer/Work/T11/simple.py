"""Row 23. The small permutation action and the binary center test."""
from math import prod
from check import ONE, check, generators, reject, table, times

V = 169720319809010288949091017432519311611331200254331707931486496194912723188
N = 17472
STAB = (0, 1, 2, 3, 4, 6)


def independent(basis, x):
    while x and x.bit_length() in basis:
        x ^= basis[x.bit_length()]
    if x:
        basis[x.bit_length()] = x
    return bool(x)


def fixed(g, tabs, seed):
    check(seed and all(times(seed, tabs[i]) == seed for i in STAB), 'fixed row')
    basis = {}
    for i in STAB:
        for x in ONE:
            col = sum(y for y, r in zip(ONE, g[i]) if x & r)
            independent(basis, x ^ col)
    check(len(basis) == 247, 'fixed space')
    return len(basis)


def span(tabs, seed):
    basis, rows = {}, [seed]
    independent(basis, seed)
    for x in rows:
        for a in tabs:
            y = times(x, a)
            if independent(basis, y):
                rows.append(y)
    check(len(basis) == 248, 'span')
    return len(basis)


def action(tabs, seed, cap):
    rows, index = [seed], {seed: 0}
    image = [[] for _ in tabs]
    for x in rows:
        for a, perm in zip(tabs, image):
            y = times(x, a)
            if y not in index:
                check(len(rows) < cap, 'degree cap')
                index[y] = len(rows)
                rows.append(y)
            perm.append(index[y])
    check(len(rows) == cap and all(len(set(p)) == cap for p in image), 'degree')
    return image


def orbit_size(subgroup, point):
    seen, orbit = {point}, [point]
    for x in orbit:
        for p in subgroup:
            y = tuple(p[i] for i in x)
            if y not in seen:
                check(len(seen) < 36288, 'stabilizer cap')
                seen.add(y)
                orbit.append(y)
    check(len(orbit) == 36288, 'short tuple orbit')
    return len(orbit)


def suborbits(subgroup):
    seen, reps, sizes = set(), [], []
    for i in range(N):
        if i in seen:
            continue
        seen.add(i)
        orbit = [i]
        for x in orbit:
            for p in subgroup:
                y = p[x]
                if y not in seen:
                    seen.add(y)
                    orbit.append(y)
        reps.append(i)
        sizes.append(len(orbit))
    check(reps[0] == 0 and sizes[0] == 1 and sum(sizes) == N, 'partition')
    return reps, sizes


def block(group, point):
    parent = list(range(N))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    todo = [(0, point)]
    for x, y in todo:
        i, j = root(x), root(y)
        if i == j:
            continue
        parent[max(i, j)] = min(i, j)
        for p in group:
            todo.append((p[i], p[j]))
    check(all(root(i) == 0 for i in range(N)), 'proper class')
    return N


def valuations():
    factors = [(2, 3), (3, 5), (5, 3), (19, 1), (31, 1)]
    check(prod(p**b for p, b in factors) == 143127000, 'factorization')
    check(36288*N % 49 == 0, 'subgroup factor')
    for p, b in factors:
        check(prod(p**i - 1 for i in range(1, b+1)) % 49 != 0, 'automorphism')
    print('Sylow automorphism test', len(factors))


if __name__ == '__main__':
    g = generators()
    tabs = [table(a) for a in g]
    reject('fixed row', fixed, g, tabs, 0)
    reject('span', span, tabs[:7], V)
    print('constraint rank, cyclic span', fixed(g, tabs, V), span(tabs, V))
    reject('degree cap', action, tabs[:7], V, 5)
    group = action(tabs[:7], V, N)
    subgroup = [group[i] for i in STAB]
    reject('short tuple orbit', orbit_size, subgroup, (1, 857))
    print('degree, stabilizer orbit', N, orbit_size(subgroup, (1, 857, 17471)))
    reps, sizes = suborbits(subgroup)
    print('representatives', *reps)
    print('sizes', *sizes)
    reject('proper class', block, group, 0)
    print('forced classes', *[block(group, r) for r in reps[1:]])
    valuations()
    print('negative controls passed 5')
