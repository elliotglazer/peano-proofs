"""PureFour.md and PureAxis.md. Run with Python 3.10+ and NumPy.
No external group data. Right conjugation C[g,x] = g^-1 x g.
The existing hs_* modules supply general table operations and initial groups.
"""

from collections import Counter
from itertools import product

import numpy as np

import hs_four as fo
import hs_fusion as f
import hs_pure as pu
from hs_fusion import check, extend


def twisted():
    z, v, u0, u1, u2, t, s = (1 << i for i in range(7))
    R = f.base()
    ct = Counter()
    for a, i, j, k, r in product(range(2), repeat=5):
        al = [z, z | v, u0 | a*v, u2 | i*z, u1 | j*z | k*v,
              R[t, u1 | u2], R[s, t | u1 | r*v]]
        for sq in range(128):
            M = extend(R, al, sq)
            if M is None:
                continue
            f.arrays(M)
            if np.any(f.ordr[128:] == 2):
                ct['outside'] += 1
                continue
            pool = list(f.listcentr())
            lim, good = f.survivors(pool, np.zeros(256, np.int64))
            check(len(pool) == 147 and pool[0][2] == [8, 64, 128])
            check(lim == [4] and [len(d[0]) for d, cl in good] == [256, 128, 64])
            ct['stable'] += 1
    check(ct == {'outside': 8, 'stable': 8})
    print('twisted', sorted(ct.items()), flush=True)


def four(c, e):
    # c=0 is I, c=1 is cyclic III.
    z, v, x, s, d, t, h, b = (1 << i for i in range(8))
    R = fo.base(e)
    if not e:
        g, b = 128, 256
        U = extend(R, [z, v, x, s, d | x, t | s], 0)
        for w, m in product(range(4), range(8)):
            V = extend(U, [z, v, x, s | x | w, d, t | d, h | m], 0)
            if V is None:
                continue
            if not c:
                yield (w, m), V
                continue
            for k in range(4):
                sq = x | ((w & v) << 4) | k
                al = [z, v | z, x | w, d, s, t | v]
                j = int(np.flatnonzero(V[sq] == 0)[0])
                P = extend(V, [*al, g, V[V[j, h], sq]], sq)
                if P is not None:
                    yield (w, m, k), P
    elif not c:
        yield (), extend(R, [z, v, x, s, d | x | s | z, t | s], s)
    else:
        for w, l in product(range(2), range(4)):
            K = extend(R, [z, v, x, d, s | z, t | x | z], x | s | d | l)
            check(K is not None)
            for k, u in product(range(4), range(32)):
                Q = extend(K, [z, v | z, x | w, d, s, t | v, K[h, u]], x | k)
                if Q is not None:
                    yield (w, l, k, u), Q


def rows03():
    z, v, x, y, s, d, t, h, g = (1 << i for i in range(9))
    R = pu.base(0)
    U = extend(R, [z, v, x, y, s, d | x, t | s], 0)
    for w, m in product(range(4), range(16)):
        M = extend(U, [z, v, x, y, s | x | w, d, t | d, h | m], 0)
        if M is not None:
            yield (w, m), M


def rows13():
    z, v, x, y, s, d, t, h = (1 << i for i in range(8))
    R = pu.base(1)
    K = extend(R, [z, v, x, y, s, d | s | x | z, t | s], s)
    check(K is not None)
    yield (), K


def full(M, t):
    # Necessary centralizer invariant for full members of the given class.
    f.arrays(M)
    S = np.flatnonzero(f.C[:, t] == t)
    check(len(S) == 32)
    cp = pu.ctype(M, S)
    return [g for g, orb in f.orbits(list(range(len(M))))
            if f.ordr[g] == 2 and f.fi[g] == 32
            and pu.ctype(M, np.flatnonzero(f.C[:, g] == g)) == cp]


def t_test(M, t, expected, c=False):
    L = full(M, t)
    check(L == expected)
    if c:
        # The rootless noncentral involutions with a two-member class.
        cand = np.flatnonzero((f.ordr == 2) & (f.roots == 0)
                              & (f.fi == len(M)//2))
        check(cand.tolist() == [2, 3])
    else:
        check(f.cn(list(range(len(M)))) == [0, 1, 2, 3])
    lam = (np.arange(len(M)) & t) != 0
    check(np.array_equal(lam[M], lam[:, None] ^ lam))
    return len(L)


def small():
    cases = [
        ('I/0', four(0, 0), 32, [32, 34], 8, False),
        ('I/1', four(0, 1), 32, [16, 18, 32, 34, 36, 38, 48, 50], 1, False),
        ('cyclic/0', four(1, 0), 32, [32], 8, True),
        ('cyclic/1', four(1, 1), 32, [32, 40, 42], 16, True),
        ('pure/0', rows03(), 64, [64], 16, False),
        ('pure/1', rows13(), 64, [64, 68, 72, 76, 96, 104], 1, False)
    ]
    for name, rows, t, expected, count, c in cases:
        n = 0
        for key, M in rows:
            t_test(M, t, expected, c)
            if name == 'I/1':
                check(all((i & t) or i in [16, 18] for i in expected))
            else:
                check(all(i & t for i in expected))
            n += 1
        check(n == count)
        print(name, n, 'full candidates', expected, flush=True)


if __name__ == '__main__':
    small()
    twisted()
    print('field_four OK')
