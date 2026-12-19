"""Marked comparison for Higman-Sims. See HSGlue.md.
Python 3.12. Run here with ../../Shared/catalogue_data/words.json.
Only the literal permutations, not the matrix reconstruction, are needed.
"""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "balance"))
from hs_image import (sm, a, b, one, m, c, inv, prod, fp, t, z, v, u,
                      K, H, P, U0, Y, N, Z, T, kg, center, central, clos,
                      invol, normal, local)
from hs_twists import twists, basis


def test(q):
    sm.require(q, 'marked comparison')


def model(path):
    d = sm.load(path, '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')
    row = d['rows'][9]
    test(row['name'] == 'HS' and row['generators'] == 2 and len(row['words']) == 13)
    gen = a, inv(a), b, inv(b)
    for w in row['words']:
        test(all(0 <= i < 4 for i in w) and prod(*(gen[i] for i in w)) == one)
    local()
    test(c(u, z) == v and U0 == central(K, v) and U0 <= P and N & K == P)
    test(clos(*basis, u) == N and set(kg) <= K)
    test(Z & Y - {z} == set(sm.orbit(v, kg)[0]))
    print('words', len(row['words']), 'common', len(P), 'two-point', len(U0))


def beta():
    f = twists(0, 1)
    gs = sm.closure(U0)[0]
    test(all(c(u, g) in U0 for g in U0))
    candidates = [y for y in N if all(f[c(u, g)] == c(y, f[g]) for g in gs)]

    def extends(y):
        pairs = [(p, f[p]) for p in basis] + [(u, y)]
        h = {one: one}
        queue = [one]
        for x in queue:
            for r, s in pairs:
                a1, b1 = m(x, r), m(h[x], s)
                if a1 in h:
                    if h[a1] != b1:
                        return False
                else:
                    h[a1] = b1
                    queue.append(a1)
        return set(h) == set(h.values()) == N and all(h[k] == f[k] for k in P)

    count = sum(extends(y) for y in candidates)
    test((len(candidates), count) == (4, 2))
    print('beta candidates', len(candidates), 'extensions', count)


def roots(i):
    # P in K maps to P in N by f.
    f = twists(i, 0)
    g = {w: x for x, w in f.items()}
    test(f[v] == v and f[z] == z and {f[x] for x in U0} == U0)
    tr = sm.orbit(v, kg, True)[1]
    special = set()
    r, r0 = 0, 0
    cy = center(Y)
    for x in K:
        if sm.order(x) != 4:
            continue
        r += 1
        y = x
        if m(x, x) != z:
            r0 += 1
            y = c(inv(tr[m(x, x)][0]), x)
            test(y in U0 and m(y, y) == v)
            y = g[c(inv(u), f[y])]
        test(m(y, y) == z)
        test((y in cy) == (fp(x) == 0))
        if y in cy:
            special.add(x)
    test((r, r0, len(special)) == (872, 720, 62))
    print('twist', i, 'roots', r, 'transported', r0, 'special', len(special))
    bad = []
    for cl in sm.classes(N, sm.closure(N)[0]):
        if sm.order(cl[0]) != 4:
            continue
        marks = [g[x] in special for x in cl if x in P]
        test(marks)
        if any(marks) and not all(marks):
            bad.append((len(cl), sum(marks), len(marks)-sum(marks)))
        elif not i:
            test(all((fp(x) == 0) == marks[0] for x in cl))
    test(bad == ([(24, 8, 16)] if i else []))
    print('mixed classes', bad)


def elementary():
    for B in (K, H):
        for p in (3, 5):
            elements = {x for x in B if sm.order(x) == p}
            x = min(elements)
            test(set(sm.orbit(x, sm.closure(B)[0])[0]) == elements)
            C = central(B, x)
            test(len(C) == ((24 if B is K else 36) if p == 3 else 20))
            if B is K and p == 3:
                test(len(C & Z) == 3 and len(C & T) == 2)
                E = {y for y in C if sm.order(y) in (1, 2, 4)}
                test(len(E) == 8 and clos(*E) == E and center(E) == {one, z})
                test(clos(*(E & Z)) == (E & Z) | {one})
            if B is K and p == 5:
                test(invol(C) == {z} and any(sm.order(h) == 20 for h in C))
                U = normal(K, clos(x))
                test(any(sm.order(h) == 8 and prod(h, h, h, h) == z for h in U))
            if B is H and p == 3:
                test(len(clos(*elements.intersection(C))) == 9)
            if B is H and p == 5:
                test(len(invol(C)) == 3 and clos(*invol(C)) == invol(C) | {one})
            print('K' if B is K else 'H', 'prime', p, 'orbit', len(elements),
                  'centralizer', len(C))


def table():
    total = 44352000
    chi = {2: 6, 6: 0, 8: 0, 10: 1, 12: 0, 20: -1}
    even = F(0)
    sq = F(22**2, total)
    for B, y in ((K, z), (H, t)):
        rows = []
        for cl in sm.classes(B, sm.closure(B)[0]):
            x = cl[0]
            e = sm.order(x)
            if e % 2 or prod(*([x] * (e // 2))) != y:
                continue
            d = len(B) // len(cl)
            test(len(B) == d * len(cl))
            if y == t:
                test(e in (2, 6, 10))
                w = -2
            else:
                w = (-6 if x in center(Y) else 2) if e == 4 else chi[e]
            even += F(1, d)
            sq += F(w*w, d)
            rows.append((e, d, w))
        print('central power', 'Z' if y == z else 'T', sorted(rows))
    odd = (1 - even - F(1, total) - F(1, 360) - F(1, 500) - F(1, 300)
           - F(1, 7) - F(2, 11) - F(1, 15))
    test(odd == F(1, 25) and sq == F(17473, 31500))
    test(sq + F(16, 360) + F(9, 500) + F(4, 300) + F(1, 7)
         + F(1, 15) + 4*odd == 1)
    print('identity and even square', sq, 'remaining odd mass', odd)


def adjacency():
    def orb(x):
        l = [(0, x)]
        B = set(l)
        for i, j in l:
            for h in (a, b):
                q = (h[i], h[j])
                if q not in B:
                    B.add(q)
                    l.append(q)
        return B
    A = []
    for i in one:
        if not any((0, i) in q for q in A):
            A.append(orb(i))
    test(sorted(map(len, A)) == [100, 2200, 7700])
    E, = [q for q in A if len(q) == 2200]
    test(all(i != j and (j, i) in E for i, j in E))
    nbr = [{j for j in one if (i, j) in E} for i in one]
    for i in one:
        for j in one:
            test(len(nbr[i] & nbr[j]) ==
                 16 * (i == j) + 6 - 6 * ((i, j) in E))
    print('orbital sizes', sorted(map(len, A)))
    return E


def glue():
    adj = adjacency()

    def trace(x):
        f = 2 * fp(x) + 20 - sum(y in adj for y in enumerate(x))
        test(f % 10 == 0)
        return f // 10

    def value(x, B):
        e = sm.order(x)
        if e % 2:
            test(e in ((1, 3, 5) if B is K else (1, 3)))
            return {1: 22, 3: 4, 5: -3}[e]
        if prod(*([x] * (e // 2))) in T:
            test(e in (2, 6, 10))
            return -2
        if e == 4:
            return -6 if fp(x) == 0 else 2
        return {2: 6, 6: 0, 8: 0, 10: 1, 12: 0, 20: -1}[e]

    for B, n in ((K, 3), (N, 5), (P, 7)):
        test(all(trace(x) == value(x, B) for x in B))
        d = sum(trace(x)**2 for x in B)
        a2 = sum(trace(m(x, x)) for x in B)
        test(d == n * len(B) == a2)
        print('order', len(B), 'squares', d, 'square traces', a2, 'norm', n)


if __name__ == '__main__':
    model(sys.argv[1])
    beta()
    for i in (0, 1):
        roots(i)
    elementary()
    table()
    glue()
