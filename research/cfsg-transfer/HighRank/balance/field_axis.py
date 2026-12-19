"""Last pure translation case in PureAxis.md.
Run with Python 3.10+, NumPy and the field_four and hs_* modules.
All bit orders, filters and the variable-axis handoff are proved in the notes.
"""

from collections import Counter
from itertools import product

import numpy as np

import hs_fusion as f
from hs_fusion import check, extend
from field_four import full, rows13

z, v, x, y, s, d, t, h, g = (1 << i for i in range(9))
BASIS = [d, t, h, g]


def rows():
    # h is the reflection translation, g lifts the extra central coset.
    K = next(rows13())[1]
    for wx, wy, i, j in product(range(4), range(4), range(2), range(2)):
        al = [z, v, x | wx, y | wy, s | i*v, d | j*v, t | y | v]
        # The displacement of t under g^2 is v*wy in W.
        for k in range(4):
            sq = 4*(wy ^ v) + k
            if extend(K[:128, :128], al, sq) is None:
                continue
            for u in range(64):
                P = extend(K, [*al, K[h, u]], sq)
                if P is not None:
                    yield (wx, wy, i, j, sq, u), P


def eligible(M):
    L = full(M, t)
    P = list(range(512))
    check(f.cn(P) == [0, z, v, z | v])
    check(f.phif(P) == list(range(32)) and f.closed(*BASIS) == P)
    check(L[:3] == [64, 68, 96] and all(i >= 128 for i in L[3:]))
    check(len(L) in (3, 6))
    masks = [j for j in range(16)
             if all(((i // 32) & j).bit_count() % 2 for i in L)]
    check(masks)
    return L, masks


def automorphisms(M, L):
    # Overcount lifts by allowing every option consistent with the relations
    # used for pruning. The final Cayley edge test is exact.
    idx = np.arange(512)
    dst = f.C
    sq = M.diagonal()
    for A in L[3:]:
        J = idx[dst[:, A] == A]
        ph = f.phif(J)
        check(len(ph) == 2 and 0 < ph[1] < 4)
        zp = ph[1]
        Z = f.cn(J)
        DD = [int(i) for i in J if i not in Z and sq[i] == 0 and i < M[i, zp]]
        xs = M[A, dst[:, A]]
        Fs = np.flatnonzero((sq == xs) & np.isin(sq, DD))
        Ys = sq[xs]
        Qs = np.flatnonzero((Ys > 0) & (Ys < 4) & (Ys != zp))
        for fp in Fs:
            sp = sq[fp]
            for dp in DD:
                if M[sp, dp] == M[dp, sp]:
                    continue
                xp = M[M[dp, dst[fp, dp]], sp]
                if sq[xp] != zp or xp > M[xp, zp]:
                    continue
                if (dst[A, xp] != M[xp, zp] or dst[sp, xp] != xp
                        or dst[dp, xp] != xp or dst[fp, xp] != xp):
                    continue
                cond = ((dst[fp, xs[Qs]] == xs[Qs]) &
                        (dst[dp, xs[Qs]] == xs[Qs]) &
                        (dst[sp, xs[Qs]] == xs[Qs]))
                for qp in Qs[cond]:
                    al = [zp, Ys[qp], xp, xs[qp], sp, dp, A, fp, qp]
                    phi = np.zeros(512, np.int32)
                    for i, a in enumerate(al):
                        w = 1 << i
                        phi[w:2*w] = M[phi[:w], a]
                    if len(np.unique(phi)) != 512:
                        continue
                    if not np.array_equal(phi[M[BASIS]], M[phi[BASIS, None], phi]):
                        continue
                    inner = np.all(f.C[:, BASIS] == phi[phi[BASIS]], axis=1)
                    for k in np.flatnonzero((phi == idx) & inner):
                        yield al, phi, k


def outside(M, phi, k):
    # Involutions in the coset bP, together with the order and elementary
    # count on their fixed subgroup in P. The group table is not needed yet.
    I = np.flatnonzero(M[M[k, phi], np.arange(512)] == 0)
    fix = f.C[I][:, phi] == np.arange(512)
    F = I[(np.sum(fix, axis=1) == 16) &
          (np.sum(fix[:, M.diagonal() == 0], axis=1) == 12)]
    return len(F)


def extension_tests(M, L, masks):
    I = np.flatnonzero((f.fi == 16) & (f.ordr == 2))
    for al, phi, k in automorphisms(M, L):
        # No previously partial involution class of centralizer order 16
        # can stay fixed. All six possible full classes are paired.
        check(not np.any(f.C[:, I] == phi[I]))
        check(all(phi[a] >= 128 for a in L[:3]))
        check(all(phi[a] < 128 for a in L[3:]))
        # Require an invariant character killing the square.
        check(any(((int(k) // 32) & mask).bit_count() % 2 == 0
                  and all(((int(mask) & ((a ^ int(phi[a])) // 32))).bit_count() % 2 == 0
                          for a in BASIS)
                  for mask in masks))
        n = outside(M, phi, k)
        check(n in (0, 96))
        yield n, al, k


def axis(P):
    check(P is not None and len(P) == 1024)
    f.arrays(P)
    T = np.flatnonzero(f.ordr == 16)
    C = f.closed(*T)
    C3 = [i for i in C if f.ordr[i] <= 8]
    D = f.closed(*[i for i in C if f.ordr[i] <= 4])
    check(len(C) == 512 and len(C3) == 256 and len(D) == 128)
    check(f.closed(*C3) == C3)
    check(np.max(f.ordr) == 16 and max(C3) < 512 and t not in C)
    n = int(T[0])
    check(len(f.normal(D)) == 1024 and P[n, n] not in D
          and P[P[n, n], P[n, n]] in D and P[P[t, n], P[t, n]] in D)
    check(max(f.ordr[f.cn(C)]) >= 8)
    check(len(T) == 256)


def main():
    count, ext = Counter(), Counter()
    keep = []
    for key, M in rows():
        L, masks = eligible(M)
        count[len(L)] += 1
        if len(L) == 3:
            continue
        for n, al, k in extension_tests(M, L, masks):
            ext[n] += 1
            if n:
                keep.append((M, al, k))
    print('order 512, number of full candidates', sorted(count.items()), flush=True)
    print('order 1024, potential outside elements', sorted(ext.items()), flush=True)
    check(count == {3: 216, 6: 40} and ext == {0: 1136, 96: 16})
    for M, al, k in keep:
        axis(extend(M, al, k))
    print('axis tests', len(keep), 'OK')


if __name__ == '__main__':
    main()
