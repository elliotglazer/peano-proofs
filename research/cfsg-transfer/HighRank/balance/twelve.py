"""Direct twelve-point recognition. Run with ordinary Python 3.10+.

The two permutations are those of the signed presentation image in SmallImages.
No character table or class names are input. Permutations act on 0,...,11;
the product gh is the map g after h. All arrays are described in Twelve.md.
"""

from collections import Counter
from itertools import combinations
from math import isqrt

A = bytes([3, 1, 8, 5, 2, 7, 6, 11, 9, 10, 4, 0])
B = bytes([10, 0, 2, 11, 7, 8, 1, 9, 5, 4, 3, 6])
E = bytes(range(12))
N = 95040
# 1, t, z, a, b, c, d, e, f, g, h, j, k.
CENT = (N, 240, 192, 36, 54, 32, 32, 10, 12, 6, 8, 8, 10)
LEN = tuple(N // q for q in CENT)
TYPES = ('', '222222', '2222', '3333', '333', '44', '2244',
         '55', '66', '236', '28', '48', '210')
POWER2 = (0, 0, 0, 3, 4, 2, 2, 7, 3, 4, 5, 6, 7)
# P, X, Y, H
COUNTS = (
    (1, 12, 15, 0, 0, 10, 10, 0, 0, 0, 8, 8, 0),
    (1, 12, 31, 0, 32, 18, 18, 0, 0, 32, 24, 24, 0),
    (1, 28, 15, 32, 0, 18, 18, 0, 32, 0, 24, 24, 0),
    (1, 36, 15, 20, 0, 30, 30, 24, 60, 0, 0, 0, 24),
)


def check(condition):
    if not condition:
        raise AssertionError("failed twelve-point check")


def mul(g, h):
    # translates the twelve entries of h by g
    return h.translate(g + bytes(244))


def inv(g):
    r = bytearray(12)
    for j, v in enumerate(g):
        r[v] = j
    return bytes(r)


def conj(x, g):
    return mul(mul(g, x), inv(g))


def closure(*gens):
    for g in gens:
        check(bytes(sorted(g)) == E)
    done, queue = {E}, [E]
    for x in queue:
        for g in gens:
            y = mul(x, g)
            if y not in done:
                done.add(y)
                queue.append(y)
    return done


def cycle(g):
    seen, parts = set(), []
    for x in E:
        n = 0
        while x not in seen:
            n += 1
            seen.add(x)
            x = g[x]
        if n > 1:
            parts.append(n)
    return ''.join(map(str, sorted(parts)))


def orbits(rows, group):
    rem = set(rows)
    while rem:
        x = min(rem)
        part = {conj(x, h) for h in group}
        check(x in part and part <= rem)
        yield x, part
        rem -= part


def section(w, group):
    # Classes with assigned involution w, with centralizer size and square type.
    return sorted((cycle(x), len(group) // len(O), cycle(mul(x, x)))
                  for x, O in orbits(group, group) if w in closure(x))


def pairs(w, group, T, Z):
    hit = Counter()
    for t in group & T:
        for z in group & Z:
            D = closure(mul(t, z))
            if w in D:
                hit[len(D)] += 1
    return hit


def local_tables():
    J = closure(A, B)
    check(len(J) == N)
    T = {x for x in J if mul(x, x) == E and cycle(x) == TYPES[1]}
    Z = {x for x in J if mul(x, x) == E and cycle(x) == TYPES[2]}
    t, z = min(T), min(Z)
    H = {x for x in J if mul(t, x) == mul(x, t)}
    X = {x for x in J if mul(z, x) == mul(x, z)}
    check((len(H), len(X), len(T), len(Z)) == (240, 192, 396, 495))
    nbr = [x for x, O in orbits(Z, X) if len(O) == 6]
    check(len(nbr) == 1)
    i = nbr[0]
    K = closure(z, i)
    check(len(K) == 4)
    Y = {x for x in J if conj(z, x) in K and conj(i, x) in K}
    P = X & Y
    check((len(Y), len(P)) == (192, 64))
    check(pairs(t, H, T, Z) == {2: 15, 6: 60, 10: 120})
    check(pairs(z, X, T, Z) == {4: 48, 8: 192})
    check(192 * 195 + 240 * 240 == N)
    for w, group, indices in [(t, H, [1, 8, 12]), (z, X, [2, 5, 6, 9, 10, 11])]:
        check(section(w, group) == sorted(
            (TYPES[i], CENT[i], TYPES[POWER2[i]]) for i in indices))
    for D, row in zip((P, X, Y, H), COUNTS):
        check(Counter(cycle(x) for x in D) == Counter(dict(zip(TYPES, row))))
    print("local tables, assigned pairs and involution sections OK")


def normalizers():
    for p, a_range, expected in [
        (5, (4,), [(10, 4), (110, 4)]),
        (11, (2, 5, 10), [(11, 5)])]:
        found = [(c, a) for c in range(p, N+1, p) for a in a_range
                 if (c % 4 == 2 if p == 5 else c % 2 == 1)
                 and N % (a*c) == 0 and N // (a*c) % p == 1]
        check(found == expected)
    check(sum(LEN) + 2*(N // 11) == N)
    print("normalizers and class sizes OK")


def average_ok(values):
    return all((s := sum(x*n for x, n in zip(values, ns))) >= 0
               and s % sum(ns) == 0 for ns in COUNTS)


def allowed(centralizer, value, modulus):
    B = isqrt(centralizer-1)
    return range(-B + (value+B) % modulus, B+1, modulus)


def candidates():
    for D in range(2, isqrt(N)+1):
        if N % D:
            continue
        tail = [(t, e, k, a, f)
                for t in allowed(240, D, 4)
                for e in allowed(10, D, 5)
                for k in allowed(10, t, 5) if (e-k) % 2 == 0
                for a in allowed(36, D, 3)
                for f in allowed(12, t, 3) if (a-f) % 2 == 0]
        for z in allowed(192, D, 4):
            slots = [(c, h)
                     for c in allowed(32, D, 2) if (D+z+2*c) % 4 == 0
                     for h in allowed(8, D, 2) if (D+z+2*c+4*h) % 8 == 0]
            for t, e, k, a, f in tail:
                for b in allowed(54, D, 3):
                    for g in allowed(6, z, 3):
                        if (b-g) % 2:
                            continue
                        for c, h in slots:
                            for d, j in slots:
                                # Check P early to avoid most vector operations.
                                s = D+15*z+12*t+10*(c+d)+8*(h+j)
                                if s < 0 or s % 64:
                                    continue
                                u = (D, t, z, a, b, c, d, e, f, g, h, j, k)
                                if not average_ok(u):
                                    continue
                                n = N - sum(x*x*w for x, w in zip(u, LEN))
                                r = -sum(x*w for x, w in zip(u, LEN))
                                if n < 0 or n % 17280 or r % 8640:
                                    continue
                                r //= 8640
                                v = 4*(n//17280)-r*r
                                if v < 0 or v % 11 or isqrt(v//11)**2 != v//11:
                                    continue
                                yield u + (r, isqrt(v//11))


def symmetric_ok(u):
    # Only used for rows zero on order eleven.
    check(u[-2:] == (0, 0))
    return sum((x*x+u[j])*x*w for x, j, w in zip(u, POWER2, LEN)) % (2*N) == 0


def row_test():
    R = list(candidates())
    print("unoriented candidates", len(R), sorted(Counter(x[0] for x in R).items()))
    check(len(R) == len(set(R)) == 18)
    check([(x[0], x[-2:]) for x in R if x[-1]] == [(16, (-1, 1))])
    eleven = [x for x in R if x[0] == 11 and symmetric_ok(x)]
    expected = [(11, -1, 3, -1, 2, c, 2-c, 1, -1, 0, (c-1)//2, (1-c)//2, -1, 0, 0)
                for c in (-1, 3)]
    check(sorted(eleven) == expected)
    rational = [x for x in R if not x[-1] and (x[0] != 11 or x in eleven)]
    check(len(rational) == 15)
    lists = [S for S in combinations(rational, 12)
             if sum(x[0]**2 for x in S) + 1 + 2*16**2 == N]
    check(len(lists) == 20 and all(set(eleven) <= set(S) for S in lists))
    for x in eleven:
        for row, norm in zip(COUNTS, (6, 4, 3)):
            check(sum(n*v*v for n, v in zip(row, x)) == norm*sum(row))
    print("degree eleven forced twice, Hom dimensions 6,4,3")
    # Negative controls, each with a single changed input.
    check(not symmetric_ok(eleven[0][:10]+(1, -1)+eleven[0][12:]))
    check(not average_ok(eleven[0][:2]+(7,)+eleven[0][3:]))
    bad = bytearray(A)
    bad[1] = bad[0]
    try:
        closure(bytes(bad), B)
    except AssertionError:
        pass
    else:
        raise AssertionError("invalid permutation accepted")
    print("three mutation controls OK")


if __name__ == '__main__':
    local_tables()
    normalizers()
    row_test()
