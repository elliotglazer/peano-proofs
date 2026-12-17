"""Finite diagnostics for the label density and the predictor residual.
Standard library only. The manuscript does not rely on their results.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

SITES = range(2)
ALPHABET = tuple(product(SITES, repeat=2))
Z4 = range(4)
GROUPS = (((0,), Z4), ((0, 2), (0, 2)))
SCALE = 2 * 4**4


def require(ok, issue):
    if not ok:
        raise RuntimeError(issue)


def edges(n):
    return tuple(combinations(range(n), 2))


def words(n):
    return tuple(product(product(ALPHABET, repeat=n),
                         product(SITES, repeat=len(edges(n)))))


def table(n, ww):
    old, tilted = Counter(), Counter()
    for subgroups in GROUPS:
        for pattern in product(SITES, repeat=n):
            gs = [subgroups[t] for t in pattern]
            visible = [(j, a, b) for j, (a, b) in enumerate(ww)
                       if tuple(p[0] for p in a) == pattern]
            mass = SCALE // (2 * 4 * prod(map(len, gs)))
            for chi in product(*gs):
                linear = [sum(p[1] * c for p, c in zip(a, chi))
                          for j, a, b in visible]
                quad = [sum(bb * chi[l] * chi[r]
                            for bb, (l, r) in zip(b, edges(n)))
                        for j, a, b in visible]
                for seed in Z4:
                    marks = bytearray(len(ww))
                    for (j, _, _), v, y in zip(visible, linear, quad):
                        marks[j] = 1 + (seed + v + y) % 4
                    key = chi, bytes(marks)
                    old[key] += mass
                    if not any(chi):
                        tilted[key] += mass * prod(map(len, gs))
    require(sum(old.values()) == sum(tilted.values()) == SCALE * 2**n,
            'wrong total mass')
    for point, value in tilted.items():
        require(value <= 4**n * old[point], 'failed domination')
    return old, tilted


def maps(n, m, ww, index):
    for tags in product(range(-1, m), repeat=n):
        kept = [i for i in tags if i >= 0]
        if kept != sorted(kept) or set(kept) != set(range(m)):
            continue
        omitted = [i for i, j in enumerate(tags) if j < 0]
        cross = [e for e in edges(n) if any(tags[i] < 0 for i in e)]
        blocks = tuple(tuple(i for i, j in enumerate(tags) if j == s)
                       for s in range(m))
        for sites in product(ALPHABET, repeat=len(omitted)):
            sa = dict(zip(omitted, sites))
            for bits in product(SITES, repeat=len(cross)):
                sb = dict(zip(cross, bits))
                projection = []
                for letters, adj in ww:
                    named = dict(zip(edges(m), adj))
                    a = tuple(sa[i] if t < 0 else letters[t]
                              for i, t in enumerate(tags))
                    b = []
                    for i, j in edges(n):
                        x, y = tags[i], tags[j]
                        if x < 0 or y < 0:
                            b.append(sb[i, j])
                        elif x == y:
                            b.append(letters[x][0])
                        else:
                            b.append(named[x, y])
                    projection.append(index[(a, tuple(b))])
                yield blocks, projection


def check_labels():
    ww = [words(n) for n in range(4)]
    laws = [table(n, w) for n, w in enumerate(ww)]
    nmap = 0
    zero_labels = 0
    for n in range(4):
        index = {w: i for i, w in enumerate(ww[n])}
        for m in range(n + 1):
            target = laws[m]
            for blocks, projection in maps(n, m, ww[m], index):
                nmap += 1
                old, tilted = Counter(), Counter()
                for (chi, z), mass in laws[n][0].items():
                    marks = bytes(z[j] for j in projection)
                    if not any(marks):
                        continue
                    labels = tuple(sum(chi[i] for i in block) % 4
                                   for block in blocks)
                    if not any(labels):
                        zero_labels += 1
                        step = 1 << len(edges(m))
                        for j in range(0, len(marks), step):
                            require(len(set(marks[j:j+step])) == 1,
                                    'forbidden change after grouping')
                    key = labels, marks
                    old[key] += mass
                    edit = laws[n][1].get((chi, z), 0)
                    if edit:
                        tilted[key] += edit
                require(old == target[0] and tilted == target[1],
                        'restriction failed')
    naive = sum(4**3 * v for (chi, _), v in laws[3][0].items()
                if not any(chi))
    require(naive != SCALE * 8, 'the negative control failed')
    print('ordered maps', nmap, 'retained zero-label tests', zero_labels)
    print('dimension three mass', 8, 'naive mass', Fraction(naive, SCALE))


def check_predictor():
    # A fresh independent positive-bit count is irrelevant to this test.
    # The auxiliary code sees two independent counts with mean log 2 each.
    # X = 1 iff exactly one count vanishes. The old zero indicators are fair.
    outcomes = tuple(product((False, True), repeat=2))
    old_mean = Fraction(sum(u != v for u, v in outcomes), 4)
    for i in range(2):
        for y in (False, True):
            sub = [p for p in outcomes if p[i] == y]
            require(Fraction(sum(u != v for u, v in sub), len(sub)) == old_mean,
                    'singleton control')
    changed_mean = 1 - Fraction(1, 4)
    first = old_mean / 4
    require(first > Fraction(1, 9), 'union of the two sets not detected')
    log2_lower = sum(Fraction(1, j * 2**j) for j in range(1, 9))
    second_lower = log2_lower**2 / 16
    require(second_lower > Fraction(1, 34), 'joint query not detected')
    print('predictor means', old_mean, changed_mean,
          'residual', first, 'next residual lower bound', second_lower)


if __name__ == '__main__':
    check_labels()
    check_predictor()
