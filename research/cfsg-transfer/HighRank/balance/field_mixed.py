"""Mixed translations in PureMixed.md.
Run with Python 3.10+, NumPy and the modules of PureFour.
The last extension is tested by the fixed-point equations on its two cosets.
"""

import numpy as np
from itertools import product
from collections import Counter

import hs_fusion as f
from hs_fusion import extend, check
from field_four import full

z, v, d, x, y, s, t, h, g, b = (1 << i for i in range(10))


def base():
    R = np.zeros((1, 1), np.int32)
    for sq in (0, 0, 0, v, v):
        R = extend(R, [1 << i for i in range(len(R).bit_length()-1)], sq)
    R = extend(R, [z, v, d | z, x | v, y], 0)
    R = extend(R, [z, v, d, x | z, y | v, s], 0)
    check(R is not None)
    return R


def perm(R, al):
    p = [0]
    for a in al:
        p += [int(R[i, a]) for i in p]
    return np.array(p)


def mix():
    R = base()
    ag = [z, v, d, x | z | v, y | z | v, x | s | v, t | d]
    sq = d | z | v
    av = perm(R, ag)
    check(extend(R, ag, sq) is not None)
    for i, j in product(range(2), repeat=2):
        ab = [z | v, v, d | x | y | i*z | j*v, x, y | i*v, s, t | s]
        bv = perm(R, ab)
        check(extend(R, ab, 0) is not None)
        # h = g^-1 b^-1 g b
        hv = bv[av[bv[np.argsort(av)]]]
        ah = [int(hv[1 << l]) for l in range(7)]
        r0 = R[sq, bv[sq]]
        for k in range(128):
            U = extend(R, ah, k)
            if U is None:
                continue
            hin = int(np.flatnonzero(U[h] == 0)[0])
            V = extend(U, [*ag, U[r0, hin]], sq)
            if V is None:
                continue
            P = extend(V, [*ab, hin, V[g, h]], 0)
            if P is not None:
                yield (i, j, k), P


def search(M, a, i, j):
    Q = np.arange(1024)
    J = Q[f.C[:, a] == a]
    ph = f.phif(J)
    check(len(ph) == 2)
    z1 = ph[1]
    Z = f.cn(J)
    DD = [u for u in J if u not in Z and f.ordr[u] == 2 and u < M[u, z1]]
    disp = M[a, f.C[:, a]]
    bs = Q[(f.ordr == 2) & (f.C[:, z1] == M[z1, v]) & np.isin(disp, DD)]
    gs = Q[(f.ordr == 4) & (M.diagonal() == M[M[disp, z1], v]) & np.isin(disp, DD)]
    for bp in bs:
        sp = disp[bp]
        for gp in gs:
            dp = disp[gp]
            if M[dp, sp] == M[sp, dp]:
                continue
            xp = M[sp, f.C[gp, sp]]
            if M[xp, xp] != v or xp > M[xp, z1] or f.C[bp, xp] != xp:
                continue
            yp = M[M[dp, f.C[bp, dp]], f.iv[xp]]
            if i:
                yp = M[yp, z1]
            if j:
                yp = M[yp, v]
            if M[yp, yp] != v:
                continue
            hp = M[f.iv[gp], f.C[bp, gp]]
            al = [z1, v, dp, xp, yp, sp, a, hp, gp, bp]
            phi = np.zeros(1024, np.int32)
            for w, u in enumerate(al):
                l = 1 << w
                phi[l:2*l] = M[phi[:l], u]
            if len(np.unique(phi)) != 1024:
                continue
            gen = [t, g, b]
            if not np.array_equal(phi[M[gen]], M[phi[gen, None], phi]):
                continue
            inner = np.all(f.C[:, gen] == phi[phi[gen]], axis=1)
            for sq in Q[(phi == Q) & inner]:
                yield phi, sq


def last(M, phi, k):
    # In the outside coset, test the fixed subgroup for every involution.
    I = np.flatnonzero(M[M[k, phi], np.arange(len(M))] == 0)
    fix = f.C[I][:, phi] == np.arange(len(M))
    F = I[(np.sum(fix, axis=1) == 16) & (np.sum(fix[:, M.diagonal() == 0], axis=1) == 12)]
    check(len(F) == 0)
    # No class with centralizer order 16 can become full.
    J = np.flatnonzero((f.fi == 16) & (f.ordr == 2))
    check(not np.any(f.C[:, J] == phi[J]))
    check((k & t) == 0 and np.all((phi & t) == (np.arange(len(M)) & t)))


def main():
    counts = Counter()
    seen = set()
    for (i, j, k), M in mix():
        seen.add((i, j, k))
        check(full(M, t) == [64, 336])
        check(f.cn(list(range(1024))) == [0, v])
        check(len(f.closed(t, g, b)) == 1024)
        lam = np.arange(len(M)) & t
        check(np.array_equal(lam[M], lam[:, None] ^ lam))
        for phi, sq in search(M, 336, i, j):
            last(M, phi, sq)
            counts[(i, j, k)] += 1
    check(seen == set(product([0, 1], [0, 1], [0, 2])))
    check(counts == {k: 16 for k in seen})
    print('order 1024', len(counts), 'full candidates 64 and 336')
    print('order 2048', sum(counts.values()), 'one full class, t-bit detected')


if __name__ == '__main__':
    main()
