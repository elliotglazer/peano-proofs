"""LA-C2. Independent finite sampling, carrier and recurrence checks."""
from collections import Counter
from itertools import combinations, product
from math import comb


def requirement(condition):
    if not condition:
        raise AssertionError


def sample(n, v, m, k, d):
    """Check every intermediate V and admissible successive block choice."""
    counts = Counter()
    for V in combinations(range(n), v):
        for flags in product(range(m + 1), repeat=v):
            assignment = [(flags[j], i) for j, i in enumerate(V) if flags[j]]
            if assignment != sorted(assignment):
                continue
            sizes = tuple(flags.count(t) for t in range(1, m + 1))
            if any(b < k or b % d for b in sizes):
                continue
            counts[sizes, tuple(i for _, i in assignment)] += 1
    for sizes in set(s for s, _ in counts):
        h = sum(sizes)
        for union in combinations(range(n), h):
            requirement(counts[sizes, union] == comb(n - h, v - h))
    return sum(counts.values())


def cells(n, ordered):
    return {(i,) for i in range(n)} | {
        (i, j) for i in range(n) for j in range(n) if ordered or i <= j}


def pools():
    checks = 0
    for n, m in ((3, 1), (5, 2), (6, 3)):
        for ordered in (False, True):
            physical = cells(n, ordered)
            for cuts in combinations(range(1, n), m - 1):
                starts = (0,) + cuts
                owner = {i: sum(1 for c in cuts if c <= i) for i in range(n)}
                assigned = Counter()
                for i in range(n):
                    assigned[(i,)] += 1
                    for j in range(starts[owner[i]]):
                        assigned[(j, i)] += 1
                        if ordered:
                            assigned[(i, j)] += 1
                    for j in range(starts[owner[i]], starts[owner[i]] +
                                   sum(owner[t] == owner[i] for t in range(n))):
                        if ordered or i <= j:
                            assigned[(i, j)] += 1
                requirement(assigned == Counter(physical))
                for active in product((False, True), repeat=n):
                    if not all(any(active[i] and owner[i] == j for i in range(n))
                               for j in range(m)):
                        continue
                    logical = cells(m, ordered)
                    for letter in logical:
                        altered = {c for c in physical if all(active[i] for i in c)
                                   and tuple(owner[i] for i in c) == letter}
                        requirement(bool(altered))
                        for c in altered:
                            requirement(len(c) == len(letter))
                            if len(c) == 2 and c[0] == c[1]:
                                requirement(letter[0] == letter[1])
                        checks += 1
    return checks


def recurrence():
    checked = 0
    for s in (2, 3):
        for mod in (3, 6, 9):
            family = {i for i in range(mod) if i != 1}
            domain = cells(2, True)
            for B in ({0: 0}, {0: 0, 1: 0}, {0: 0, 1: 1}):
                active = {c for c in domain if all(i in B for i in c)}
                ext = sorted(domain - active)
                def value(c, a):
                    return (sum((j + 1) * (i + 1) for j, i in enumerate(c)) + 1) * a + len(c)
                keys = sorted(cells(max(B.values()) + 1, True))
                eta = [range(2 if len(c) == 1 else s) for c in keys]
                targets = [dict(zip(keys, w)) for w in product(*eta)]
                delta = {sum(value(c, w[tuple(B[i] for i in c)]) for c in active) % mod
                         for w in targets}
                expected = sum(all((z + d) % mod in family for d in delta)
                               for z in range(mod))
                for exterior in product(*(range(2 if len(c) == 1 else s) for c in ext)):
                    fixed = dict(zip(ext, exterior))
                    totals = set()
                    for template in targets:
                        full = fixed.copy()
                        for cell in domain - fixed.keys():
                            full[cell] = template[tuple(B[i] for i in cell)]
                        totals.add(sum(value(c, a) for c, a in full.items()) % mod)
                    actual = sum(all((g + d) % mod in family for d in totals)
                                 for g in range(mod))
                    requirement(expected == actual)
                    checked += 1
    return checked


if __name__ == '__main__':
    for p in ((6, 4, 2, 1, 1), (8, 6, 2, 2, 2), (7, 5, 3, 1, 1)):
        print('LA-C2 choice counts', p, sample(*p))
    print('orientation and exterior tests', pools())
    print('recurrence count comparisons', recurrence())
