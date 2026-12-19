"""Finite two-group checks for HSFours.md.

Run with python -B -X utf8 hs_fusion.py and NumPy. No external group data.
Multiplication table M[x,y] = xy. Conjugation C[h,x] = h^-1 x h.
"""

from collections import Counter
from itertools import product
import numpy as np


def check(cond):
    if not cond:
        raise ArithmeticError('HS fusion check')


# A right-extension table with new generator x acting by h -> h^x.
def extend(M, alpha, square):
    n = len(M)
    check(2**len(alpha) == n)
    phi = np.zeros(n, np.int32)
    for i, y in enumerate(alpha):
        k = 1 << i
        phi[k:2*k] = M[phi[:k], y]
    if phi[square] != square or len(set(phi)) < n:
        return None
    for i in range(len(alpha)):
        u = 1 << i
        if not np.array_equal(phi[M[u]], M[phi[u], phi]):
            return None
        if M[square, phi[phi[u]]] != M[u, square]:
            return None
    # (g x)(h x) = g square h^x. For (g x)h use the inverse action.
    op = np.argsort(phi)
    return np.block([[M, M+n], [M[:, op]+n, M[:, M[square, phi]]]])


# Normal forms in this order, first generator on the left and low bit first.
z, v, u0, u1, u2, t, s, p, b = (1 << i for i in range(9))


def base():
    M = np.zeros((1, 1), np.int32)
    for y in (0, 0, z, v, z | v):
        M = extend(M, [1 << i for i in range(len(M).bit_length()-1)], y)
    M = extend(M, [z, v, u0, u1 | v, u2 | v | z], 0)
    M = extend(M, [z, v, u0 | z, u1, u2 | v | z, t], 0)
    check(M is not None and len(M) == 128)
    return M


def groups():
    R = base()
    for beta, delta in product(range(2), repeat=2):
        for k in (range(4) if beta else [0]):
            sym = [u0, u1, u2] if beta else [u0 | z, u1 | v, u2 | v | z]
            al = [z, v, *sym, R[t, u1 | u2], R[s, u0 | u2 | v*delta]]
            U = extend(R, al, k+beta*(u0+u1+u2))
            check(U is not None)
            for rho in range(2):
                alpha = [z, z | v, u0, u2, u1 | v*(1-rho), t, R[s, t | u0]]
                square = u0 | t*(1-rho)
                for d in range(32):
                    P = extend(U, [*alpha, U[p, d]], square)
                    if P is not None:
                        yield (beta, delta, k, rho, d), P


def arrays(M):
    global M0, iv, C, ordr, fi, roots
    M0 = M
    iv = np.argmax(M == 0, axis=1)
    e = np.arange(len(M))
    check(np.all(M[iv, e] == 0) and np.all(M[e, iv] == 0))
    C = M[M[iv[:, None], e[None, :]], e[:, None]]
    ordr = np.ones(len(M), np.int64)
    a = e.copy()
    while np.any(a):
        ordr[a != 0] *= 2
        a = M.diagonal()[a]
        check(max(ordr) <= len(M))
    fi = np.sum(C == e[None, :], axis=0)
    roots = np.bincount(M.diagonal(), minlength=len(M))


def closed(*xs):
    L = {0}
    gs = []
    for u in xs:
        if u in L:
            continue
        Q = list(L)
        gs.append(u)
        for x in Q:
            for h in gs:
                y = int(M0[x, h])
                if y not in L:
                    Q.append(y)
                    L.add(y)
    return sorted(L)


def phif(Q):
    return closed(*M0.diagonal()[Q])


def orbits(Q):
    done = set()
    for x in Q:
        if x not in done:
            arr = set(C[Q, x])
            done.update(arr)
            yield x, arr


def basis(Q, ph):
    gs = []
    curr = set(ph)
    reps = [0]
    for x in Q:
        if x not in curr:
            gs.append(int(x))
            reps += list(M0[x, reps])
            curr.update(M0[x, list(curr)])
    check(len(Q) == len(ph)*len(reps))
    return gs, np.array(reps)


def listcentr():
    # Up to P-conjugacy. Enumerate all maximal subgroups of each candidate.
    # Noncentric groups can be pruned together with their subgroups.
    q0 = list(range(len(M0)))
    steps = [1 << i for i in range(len(q0).bit_length()-1)]
    seen = {tuple(q0)}
    work = [q0]
    for Q in work:
        ph = phif(Q)
        gs, reps = basis(Q, ph)
        nq = np.flatnonzero(np.all(np.isin(C[:, gs], Q), axis=1))
        qr = M0[reps[:, None], ph]
        pos = np.full(len(M0), -1, np.int32)
        pos[qr] = np.arange(len(qr))[:, None]
        check(np.all(pos[Q] >= 0))
        yield Q, ph, gs, reps, qr, pos, nq
        for x in range(1, len(qr)):
            cols = [i for i in range(len(qr)) if (i & x).bit_count() % 2 == 0]
            M = tuple(sorted(qr[cols].ravel()))
            if M in seen:
                continue
            # The following generators span ker(x), together with Phi(Q).
            j = (x & -x).bit_length()-1
            bs = ph + [gs[i] if not x >> i & 1 else M0[gs[i], gs[j]]
                       for i in range(len(gs)) if i != j]
            cp = np.flatnonzero(np.all(C[:, bs] == np.array(bs)[None, :], axis=1))
            if not np.all(np.isin(cp, M)):
                continue
            work.append(list(M))
            todo = [M]
            seen.add(M)
            for Y in todo:
                for m in steps:
                    u = tuple(sorted(C[m, list(Y)]))
                    if u not in seen:
                        todo.append(u)
                        seen.add(u)


def colors(d, label):
    Q, ph, gs, reps, qr, pos, nq = d
    cr = np.zeros(len(M0), np.int64)
    cr[Q] = np.sum(C[np.ix_(Q, Q)] == np.array(Q), axis=0)
    nr = np.bincount(M0.diagonal()[Q], minlength=len(M0))
    key = (ordr << 30) + (cr << 16) + nr + (label << 44)
    sig = np.sort(key[qr], axis=1)
    M, inv = np.unique(sig, axis=0, return_inverse=True)
    n = len(qr)
    inv = inv.reshape(n)
    m = np.arange(n)
    while True:
        pair = inv[m ^ m[:, None]]
        nxt = np.column_stack((inv, np.sort(pair*n + inv, axis=1)))
        a, c = np.unique(nxt, axis=0, return_inverse=True)
        if len(a) == len(M):
            return inv
        M, inv = a, c.reshape(n)


def test(d, label):
    Q, ph, gs, reps, qr, pos, nq = d
    outside = sorted(set(nq)-set(Q))
    n = len(reps)
    invol = np.isin(M0.diagonal()[outside], Q)
    k = np.count_nonzero(invol)//len(Q)
    if k & (k+1):
        return None
    cl = colors(d, label)
    if not outside:
        return cl
    diff = pos[C[np.ix_(outside, reps)]] ^ np.arange(n)
    ct = [tuple(np.bincount(cl[row == 0], minlength=n)) for row in diff[invol]]
    if len(set(ct)) > 1:
        return None
    parts = [np.flatnonzero(cl == i) for i in range(max(cl)+1)]
    L = {0}
    # Reject when some outer two-element represented by N_P(Q)
    # acts trivially on all the factors of this invariant filtration.
    for size in sorted({len(v) for v in parts}):
        old = list(L)
        for part in parts:
            if len(part) == size:
                for j in part:
                    if j not in L:
                        L |= {j ^ i for i in L}
        diff = diff[np.all(np.isin(diff[:, list(L)], old), axis=1)]
        if len(diff) == 0:
            return cl
    return None


def survivors(pool, label):
    pos = pool[0][5]
    n = len(pool[0][4])
    lim = {j for j in range(1, n)}
    good = []
    for d in pool:
        cl = test(d, label)
        if cl is None:
            continue
        good.append((d, cl))
        reps = d[3]
        for i in range(max(cl)+1):
            parts = reps[cl == i]
            if len(parts) > 1:
                for r in parts[1:]:
                    y = int(pos[parts[0]] ^ pos[r])
                    lim = {j for j in lim if (j & y).bit_count() % 2 == 0}
    return sorted(lim), good

def normal(Q):
    gs = basis(Q, phif(Q))[0]
    return set(np.flatnonzero(np.all(np.isin(C[:, gs], Q), axis=1)))


def cn(Q):
    return [int(x) for x in Q if all(C[g, x] == x for g in Q)]


def small_option():
    # A normal elementary four inside an elementary group of order 16
    # would have to be W. No B-stable elementary 16 in R contains W.
    R = base()
    arrays(R)
    W = [0, 1, 2, 3]
    alpha = [z, z | v, u0, u2, u1 | v, t, R[s, t | u0]]
    phi = [0]
    for x in alpha:
        phi += [int(R[y, x]) for y in phi]
    count = 0
    for i in range(4, 128, 4):
        for j in range(i+4, 128, 4):
            if ordr[i] != 2 or ordr[j] != 2 or R[i, j] != R[j, i]:
                continue
            Q = closed(z, v, i, j)
            check(len(Q) == 16 and any(phi[x] not in Q for x in Q))
            count += 1
    check(count == 24 and cn(list(range(128))) == W)


def full_transfer():
    # Only the first two rows at beta = delta = rho = 0.
    # Outside R and pA all remaining involution classes are potential labels.
    check(fi[t] == 64)
    full = [x for x, r in orbits(list(range(512))) if ordr[x] == 2 and
            fi[x] == 64 and roots[x] == 0]
    check(len(full) == 5 and t in full and min(set(full)-{t}) >= b)
    check([x for x, r in orbits(list(range(512))) if ordr[x] == 2 and x >= 160]
          == sorted(set(full)-{t}))
    ph = phif(list(range(512)))
    for j in range(16):
        selected = [t] + [x for i, x in enumerate(sorted(set(full)-{t})) if j >> i & 1]
        r = 0
        for x in selected:
            r = M0[r, x]
        if len(selected) % 2 == 0 or r not in ph:
            continue
        T = {int(y) for x in selected+[68] for y in C[:, x]}
        check(len({sum(C[x, y] == y for y in T) for x in selected}) > 1)


def change_basis(A, B, new):
    # Bit i of the old normal form maps to new[i] in B.
    w = [0]
    for x in new:
        w += [int(B[i, x]) for i in w]
    check(len(set(w)) == len(A))
    w = np.array(w)
    check(np.array_equal(w[A], B[w[:, None], w[None, :]]))


def reductions():
    small_option()
    grid = dict(groups())
    check(len(grid) == 24)
    # Each line has two settings d,d+1, interchanged by p -> p v.
    fixed = (1, 0, 0, 0, 10)
    for key, M in grid.items():
        beta, delta, k, rho, d = key
        if d % 2:
            other = grid[(beta, delta, k, rho, d-1)]
            change_basis(M, other, [z, v, u0, u1, u2, t, s, other[p, v], b])
            continue
        if k % 2:
            other = grid[(beta, delta, k-1, rho, d+1-rho)]
            change_basis(M, other, [z, v, u0, u1 | z, u2 | z, t, s, other[p, u0], b])
            continue
        arrays(M)
        pool = list(listcentr())
        lim, local = survivors(pool, np.zeros(len(M), np.int64))
        short = ''.join(map(str, key))
        print("parameters", short, "centric", len(pool), "stable", lim, flush=True)
        if key == (0, 0, 0, 0, 14):
            full_transfer()
        elif key == fixed:
            check(not lim)
        else:
            check(lim)
    return grid[fixed]


def labelset(x, y, flag=False):
    tag = np.zeros(512, np.int64)
    for i in (32, 68, 320*x, 448*y):
        if i:
            tag[C[:, i]] = 1
    if flag:
        tag[z] = 2
    for n in (4, 8):
        e = np.flatnonzero(ordr == n)
        tag[e] = tag[M0.diagonal()[e]]
    check(max(ordr) == 8)
    return tag


def labelled(M):
    arrays(M)
    pool = list(listcentr())
    classes = [(i, len(r)) for i, r in orbits(list(range(512))) if ordr[i] == 2]
    check(classes == [(1,1), (2,2), (28,4), (32,8), (40,8), (64,16),
                      (68,16), (320,16), (448,16)])
    expected = {
        (0,0): [6], (0,1): [2,4,6], (1,0): [], (1,1): [2,4,6]
    }
    for pair, ans in expected.items():
        lim, _ = survivors(pool, labelset(*pair))
        print("flags", pair, "stable", lim)
        check(lim == ans)
    label = labelset(1, 0)
    _, good = survivors(pool, label)
    check([d[2] for d, cl in good] ==
          [[64,128,256], [32,64,128], [8,32,128,320], [4,24,64,384]])
    check([len(d[6])//len(d[0]) for d, cl in good] == [1,2,2,2])
    check([len(d[0]) for d, cl in good] == [512,256,256,128])
    check(max(np.bincount(good[0][1])) == 1)
    # The large essential candidate with cyclic center cannot be omitted.
    check(survivors([d for d in pool if d[2] != good[2][0][2]], label)[0])
    # The local fusion at z permits only the last two proper subgroups.
    _, keep = survivors(pool, labelset(1, 0, True))
    check([d[2] for d, cl in keep] == [good[i][0][2] for i in (0,2,3)])
    print('global and z-local candidates',len(good),len(keep))
    return good


def kernel(local):
    p0, q1, q2, q3 = [d[0] for d, cl in local]
    Y = sorted(set(q2) & set(q3))
    check(len(Y) == 64 and len(normal(Y)) == 512)
    check(cn(Y) == cn(q2) == [0,1,6,7] and cn(q1) == [0,1,2,3] and cn(q3) == [0,1])
    check(phif(Y) == [0,1] and M0[6,6] == z)
    check([h for h in p0 if C[h,6] == 6] == q2)
    for d, cl in local[2:]:
        for i in range(max(cl)+1):
            q = set(d[4][cl == i].ravel())
            check(q <= set(Y) or q.isdisjoint(Y))
    print('Y order',len(Y),'center',cn(Y),'Z-label tests passed')
    return q2, Y


if __name__ == '__main__':
    P = reductions()
    L = labelled(P)
    kernel(L)
    print('first fusion replay OK')
