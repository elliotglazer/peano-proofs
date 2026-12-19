"""Check FS on the five-space. Pure Python 3, assertions enabled."""

from collections import Counter
from itertools import product

one = bytes(range(256))
w = tuple(product(range(3), repeat=5))
index = {v: i for i, v in enumerate(w)}


def reflection(v):
    d = sum(x*x for x in v) % 3
    assert d
    action = []
    for y in w:
        k = (-2 * d * sum(x*z for x, z in zip(v, y))) % 3
        action.append(index[tuple((z+k*x) % 3 for x, z in zip(v, y))])
    a = bytes(action)+one[len(w):]
    assert a.translate(a) == one
    return a


def generated(gens, bound):
    group, todo = {one}, [one]
    while todo:
        a = todo.pop()
        for g in gens:
            b = a.translate(g)
            if b not in group:
                group.add(b)
                assert len(group) <= bound
                todo.append(b)
    return group


def span(candidates, target, bound):
    gens, group = [], {one}
    for a in sorted(candidates):
        if a not in group:
            gens.append(a)
            group = generated(gens, bound)
            if len(group) == target:
                break
    return group


def main():
    axes = [tuple(int(i == j) for j in range(5)) for i in range(5)]
    triples = []
    single = [reflection(a) for a in axes]
    pairs = [reflection(tuple(a-b for a, b in zip(axes[0], axes[j])))
             for j in range(1, 5)]
    signs = [single[0].translate(g) for g in single[1:]]
    cycles = [pairs[0].translate(g) for g in pairs[1:]]
    plane = reflection((1, 1, 1, 1, 0))
    so_gens = signs+[single[0].translate(g) for g in pairs+[plane]]
    so = generated(so_gens, 51840)
    mon = generated(signs+cycles, 960)
    extra = single[0].translate(plane)
    s = generated(signs+cycles+[extra], 25920)
    assert mon <= s <= so and len(mon) == 960
    assert len(s) == 25920 and len(so) == 51840
    assert not (set(so_gens) <= s)
    # Bound by enumerating the order-two elements and every commuting pair.
    inv = sorted(g for g in so if g != one and g.translate(g) == one)
    fours = {tuple(sorted((a, b, a.translate(b))))
             for i, a in enumerate(inv) for b in inv[i+1:]
             if a.translate(b) == b.translate(a)}
    print("SO, involutions, fours", len(so), len(inv), len(fours))
    cube = {g for g in s if g != one and g.translate(g).translate(g) == one}
    counts = Counter()
    total = len(fours)
    while fours:
        u = min(fours)
        fours.remove(u)
        orbit, n = [u], 1
        while orbit:
            v = orbit.pop()
            for g in so_gens:
                # A generator need not be an involution. Compute the inverse.
                gi = bytearray(256)
                for i, j in enumerate(g):
                    gi[j] = i
                t = tuple(sorted(g.translate(a).translate(gi) for a in v))
                if t in fours:
                    fours.remove(t)
                    orbit.append(t)
                    n += 1
        fixed = {g for g in cube if any(g.translate(x) == x.translate(g) for x in u)}
        d = span(fixed, len(s), len(s))
        assert len(d) in (960, 25920) and d <= s
        counts[len(d)] += n
        triples.append((n, len(d)))
    assert sum(counts.values()) == total and len(counts) == 2
    print("four orbit, generated order", sorted(triples))
    print("four counts by generated order", sorted(counts.items()))
    a = single[0].translate(single[1]).translate(single[2]).translate(single[3])
    centralizer = {g for g in s if a.translate(g) == g.translate(a)}
    odd = span(centralizer & cube, 288, len(centralizer))
    assert len(centralizer) == 576 and len(odd) == 288
    assert centralizer & cube <= odd
    assert len(s)//len(centralizer) == 45
    assert len(mon)//len(mon & centralizer) == 5
    assert len(s)//len(mon) == 27
    assert len(s)//len(odd) < 5*27
    print("class size, centralizer, odd-generated, monomial class", 45, 576, 288, 5)


if __name__ == "__main__":
    main()
