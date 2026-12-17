"""HA-04. Split quadratic reductions and alternating kernel parity.

Enumerate all maximal totally singular subspaces by exhaustive reduced bases.
Coordinates are v = output in the first half, t = input in the second.
"""
from itertools import combinations, product
from masks import span, rref_lists, dot


def vectors(rows, n, p):
    return frozenset(tuple(sum(a*v[i] for a, v in zip(coeff, rows)) % p
                           for i in range(n))
                     for coeff in product(range(p), repeat=len(rows)))


def logsize(x, p):
    k, y = 0, 1
    while y < x:
        k, y = k + 1, y * p
    assert x == y
    return k


def all_lagrangians(n, p):
    for rows in rref_lists(p, 2*n, n):
        if any(dot(v[:n], v[n:], p) for v in rows):
            continue
        if any((dot(u[:n], v[n:], p) + dot(v[:n], u[n:], p)) % p
               for u, v in combinations(rows, 2)):
            continue
        D = vectors(rows, 2*n, p)
        assert all(not dot(v[:n], v[n:], p) for v in D)
        yield frozenset((v[:n], v[n:]) for v in D)


def tests(n, p):
    spaces = list(all_lagrangians(n, p))
    vert, reductions, dropped, changed = [], 0, 0, 0
    zero = (0,) * n
    for M in spaces:
        k = logsize(sum(t == zero for v, t in M), p)
        vert.append(k)
        Y = {t for v, t in M}
        assert k + logsize(len(Y), p) == n
        for m in range(n+1):
            for rows in rref_lists(p, n, m):
                L = vectors(rows, n, p)
                e = m - logsize(len(L & Y), p)
                D = {(v, t) for v, t in M if all(
                    not dot(v, x, p) for x in rows)}
                # Vertical in the reduced coordinates iff t mod L = 0.
                r = logsize(len({v for v, t in D if t in L}), p)
                # Direct radical of the form on L intersect Y.
                rad = {t for v, t in M if t in L and all(
                    not dot(v, x, p) for x in L & Y)}
                d = logsize(len(rad), p)
                assert (d - (m-e)) % 2 == 0
                defect = logsize(sum(v == zero and t in L for v, t in M), p)
                assert r == k - e + d - defect
                if defect:
                    dropped += 1
                    changed += (r - k - m) % 2
                else:
                    reductions += 1
                    assert (r - k - m) % 2 == 0
                    assert logsize(len(D), p) == n - m
    for i, U in enumerate(spaces):
        for j, V in enumerate(spaces):
            x = logsize(len(U & V), p)
            assert (vert[i] - vert[j] - n + x) % 2 == 0
    assert changed
    print('planes', p, n, len(spaces), 'pairs', len(spaces)**2,
          'admissible', reductions, 'excluded', dropped, 'wrong parity', changed)


def counts(n, p):
    events, alternatives = 0, 0
    for values in product(range(p), repeat=n*(n-1)//2):
        A = [[0]*n for _ in range(n)]
        for (i, j), a in zip(combinations(range(n), 2), values):
            A[i][j] = a
            A[j][i] = (-a) % p
        for m in range(n+1):
            M = {}
            for x in product(range(p), repeat=n):
                y = tuple(dot(a, x, p) for a in A)
                if any(y[m:]):
                    continue
                key = x[:m], y[:m]
                M[key] = M.get(key, 0) + 1
            j = logsize(M[((0,)*m, (0,)*m)], p)
            assert all(z == p**j for z in M.values())
            assert len(M) == p**m
            assert all(dot(*pair, p) == 0 for pair in M)
            pi = len(span((x for x, y in M), p))
            assert (j + pi - n) % 2 == 0
            # Lagrangian containing only the pairs (0,y).
            s = logsize(sum(z for (x,y), z in M.items() if not any(x)), p)
            assert (s - n - m) % 2 == 0
            events += 1
            alternatives += (j-n) % 2
    assert alternatives
    print('count laws', p, n, events, 'wrong without projection correction', alternatives)


if __name__ == '__main__':
    for p in (2, 3):
        for n in (1, 2, 3):
            tests(n, p)
            counts(n, p)
