"""Finite checks for the counting and coefficient corollaries.

Use direct assignment of every cell, separately computing the active sum
from the group coefficients. Check translation by every exterior, including
both mixed orientations. Include a probe with genuinely different costs
for ij and ji, a probe with a noncyclic group, and negative controls.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def require(condition):
    if not condition:
        raise ValueError("count or translation mismatch")


def groups():
    # q=4 denotes the Klein four-group. All others are cyclic.
    for q in (2, 3, 4, 5, 6):
        table = tuple(tuple((x ^ y) if q == 4 else (x + y) % q
                            for y in range(q)) for x in range(q))
        require(all(sorted(r) == list(range(q)) for r in table))
        yield q, table


def allocations():
    num = forms = 0
    for n in range(1, 9):
        for v in range(1, n + 1):
            for m in range(1, min(4, v) + 1):
                for k, mod in product([1, 2], repeat=2):
                    smallest = mod * ((k + mod - 1) // mod)
                    for sizes in product(range(smallest, v + 1, mod), repeat=m):
                        h = sum(sizes)
                        if h > v:
                            continue
                        freq = Counter()
                        for subset in combinations(range(n), v):
                            for active in combinations(subset, h):
                                freq[active] += 1
                                num += 1
                        require(len(freq) == comb(n, h))
                        require(set(freq.values()) == {comb(n - h, v - h)})
                        for d, e in product((1, 2, 3), (1, 2, 3, 5)):
                            for ordered in (True, False):
                                def length(s):
                                    return s*s if ordered else s*(s + 1)//2
                                direct = d**(n - h)*e**(length(n) - length(h))
                                first = d**(n - v)*e**(length(n) - length(v))
                                second = d**(v - h)*e**(length(v) - length(h))
                                require(first*second == direct)
                                require(second <= d**v * e**(v*v))
                                forms += 1
    print('size allocations', num, 'exterior counts', forms)


def check(q, add, blocks, d, e, variant):
    n = 2
    m = len(blocks)
    color = {s: i for i, b in enumerate(blocks) for s in b}
    cells = [(s,) for s in range(n)] + list(product(range(n), repeat=2))
    outer = [a for a in cells if not set(a) <= set(color)]
    template = [(s,) for s in range(m)] + list(product(range(m), repeat=2))

    def coefficient(index, value):
        if variant == 1:
            return (index + 2*value + value*index*index + 1) % q
        if variant == 4:
            return (value * (int(index == n+1) - int(index == n+2))) % q
        if variant == 2:
            return int(index == n + 1) * value % q
        return (index*variant + value*value + variant*value) % q

    def total(pairs):
        z = 0
        for a, b in pairs:
            z = add[z][coefficient(cells.index(a), b)]
        return z

    def words(domain):
        return [dict(zip(domain, word)) for word in product(
            *(range(d if len(a) == 1 else e) for a in domain))]

    fillings = words(template)
    active = set()
    forced_symmetric = set()
    for w in fillings:
        step = total([((s,), w[i,]) for i, b in enumerate(blocks) for s in b] +
                     [((s, t), w[i, j]) for i, b in enumerate(blocks)
                      for j, c in enumerate(blocks) for s in b for t in c])
        active.add(step)
        if all(w[i, j] == w[j, i] for i, j in product(range(m), repeat=2)):
            forced_symmetric.add(step)

    def masks(xs):
        return [sum(1 << add[g][a] for a in set(xs)) for g in range(q)]

    def sizes(positions):
        return tuple(sum(1 for mask in positions if mask & A == mask)
                     for A in range(1 << q))

    target = sizes(masks(active))
    tested = lost = 0
    for fixed in words(outer):
        sums = set()
        for w in fillings:
            sums.add(total([(a, fixed[a] if a in fixed else
                             w[tuple(color[s] for s in a)]) for a in cells]))
        shift = total(fixed.items())
        require(sums == {add[shift][a] for a in active})
        require(sizes(masks(sums)) == target)
        outside = total((a, b) for a, b in fixed.items()
                        if not any(s in color for s in a))
        lost += int(sums != {add[outside][a] for a in active})
        tested += 1 << q
    return tested, lost, int(sizes(masks(forced_symmetric)) != target)


def main():
    allocations()
    tests = mixed = transpose = 0
    for q, addition in groups():
        for blocks in (((0,),), ((1,),), ((0, 1),), ((0,), (1,))):
            for d, e in ((1, 3), (2, 3), (3, 1), (3, 2)):
                for v in (1, 2, 3, 4):
                    x, y, z = check(q, addition, blocks, d, e, v)
                    tests += x
                    mixed += y
                    transpose += z
    require(mixed > 0 and transpose > 0)
    print('group subset comparisons', tests, 'mixed failures', mixed,
          'transpose failures', transpose)


if __name__ == '__main__':
    main()
