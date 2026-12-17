"""Exact diagnostics for px:transport, px:diagram, px:compression and px:rect.
Python 3.9+. Elements of F_2^2 plus its dual are packed x + 4*y.
All arithmetic is by integers, including the Fourier shear test at p=3.
"""
from collections import Counter
from itertools import product


def require(ok):
    if not ok:
        raise ArithmeticError("diagram diagnostic failed")


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def times(a, b):
    # Complex numbers in Z[omega], omega^2 = -1-omega.
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1]


def shear():
    V = list(product(range(3), repeat=2))
    omega = ((1, 0), (0, 1), (-1, -1))

    def pairing(a, b):
        return a[0]*b[0]+a[1]*b[1]

    def plus(a, b):
        return ((a[0]+b[0]) % 3, (a[1]+b[1]) % 3)

    def relation(f):
        h0 = next(h for h in V if f[h] != (0, 0))
        out = set()
        for v, w in product(V, repeat=2):
            num = f[plus(h0, v)]
            den = times(f[h0], omega[pairing(w, h0) % 3])
            if num != (0, 0) and all(
                    times(f[plus(h, v)], den) ==
                    times(times(f[h], omega[pairing(w, h) % 3]), num)
                    for h in V):
                out.add((v, w))
        return out

    tested = bad_sign = 0
    for l, m, n in product(range(3), repeat=3):
        def mv(u):
            a, b = u
            return ((l*a+m*b) % 3, (m*a+n*b) % 3)
        phase = {h: 2*pairing(h, mv(h)) % 3 for h in V}
        R = relation({h: omega[phase[h]] for h in V})
        require(R == {(h, mv(h)) for h in V})
        for sign in (-1, 1):
            out = {}
            for h in V:
                z = (0, 0)
                for a, u in product(V, repeat=2):
                    v = phase[u]-pairing(a, u)+sign*a[0]*a[1]+pairing(a, h)
                    z = add(z, omega[v % 3])
                out[h] = z  # includes common factor 9
            expected = {(plus(v, (-sign*w[1], -sign*w[0])), w) for v, w in R}
            wrong = {(plus(v, (sign*w[1], sign*w[0])), w) for v, w in R}
            require(expected == relation(out))
            bad_sign += expected != wrong
            z = sum(v == (0, 0) for v, _ in expected)
            require(z*sum(w != (0, 0) for w in out.values()) == 9)
            tested += 1
    print(f"px:transport {tested} exact F3 Fourier shears, "
          f"{bad_sign} reversed signs rejected")


def spaces():
    old = {frozenset((0,))}
    while True:
        new = old | {U | frozenset(x ^ v for x in U)
                     for U in old for v in range(16) if v not in U}
        if new == old:
            return sorted(new, key=lambda U: (len(U), tuple(sorted(U))))
        old = new


def dot(x, y):
    return bin(x & y).count("1") % 2


def act(A, x):
    return dot(A, x)+2*dot(A >> 2, x)


def tr(A):
    return A & 9 | ((A & 2) << 1) | ((A & 4) >> 1)


def perp(L):
    return frozenset(x for x in range(16)
                     if all(dot(x & 3, y >> 2) == dot(y & 3, x >> 2)
                            for y in L))


def vertical(L):
    return {u >> 2 for u in L if u % 4 == 0}


def annihilator(L):
    return {v for v in range(4) if all(dot(v, x & 3) == 0 for x in L)}


def compress(J, L):
    return frozenset(v+4*act(tr(J), u >> 2) for v in range(4)
                     for u in L if act(J, v) == (u & 3))


def scores(space):
    # F_2^2 graphs indexed by J. All F_2^4 -> F_2^2 kernels by row masks.
    graphs = [frozenset(x+4*act(A, x) for x in range(4)) for A in range(16)]
    kernels = [frozenset(x for x in range(16) if not dot(x, a) and not dot(x, b))
               for a, b in product(range(16), repeat=2)]
    g = {L: [len(L & T) for T in graphs] for L in space}
    k = {L: [len(L & T) for T in kernels] for L in space}
    return g, k


def finite():
    space = spaces()
    require(len(space) == 67)
    dual = {L: perp(L) for L in space}
    compressed = {(J, L): compress(J, L) for J in range(16) for L in space}
    g, k = scores(space)
    good_cases = noninj = comparisons = tight = 0
    for U in space:
        require(dual[dual[U]] == U and len(U)*len(dual[U]) == 16)
        require(annihilator(U) == vertical(dual[U]))
    for L, M in product(space, repeat=2):
        U = L & M
        V = frozenset(x ^ y for x in L for y in M)
        for J in range(16):
            all_ok = all(act(tr(J), v) != 0
                         for v in (vertical(V) | annihilator(U)) - {0})
            CJU, CJL, CJM, CJV = (compressed[J, A] for A in (U, L, M, V))
            formula = (len(CJU) == len(U) and len(CJL) == len(L) and
                       len(CJM) == len(M) and len(CJV) == len(V) and
                       CJU == (CJL & CJM) and len(vertical(CJU)) == len(vertical(U)))
            if all_ok:
                require(formula)
                require(dual[CJL] == compressed[J, dual[L]])
                good_cases += 1
            else:
                noninj += not formula
        # Exact two-reading total variation, denominator 512.
        g_counts = Counter(zip(g[L], g[M]))
        k_counts = Counter(zip(k[L], k[M]))
        tv = sum(abs(16*g_counts[z]-k_counts[z]) for z in g_counts.keys() |
                 k_counts.keys())
        # Failure <= (2^z-1) / 4 via the vertical union bound.
        limit = 128*(len(vertical(V))-1)
        require(tv <= limit)
        tight += tv == limit and tv != 0
        comparisons += 1
    require(noninj > 0)
    print(f"px:compression {good_cases} valid probes, "
          f"{noninj} failures without injection")
    print(f"px:rect {comparisons} joint graph/kernel bounds, "
          f"{tight} sharp positive comparisons")


def core():
    def mul(a, b):
        # F4=F2[w]/(w^2+w+1)
        return ((a if b & 1 else 0) ^
                ((0, 2, 3, 1)[a] if b & 2 else 0))

    def scaled(x, c):
        return mul(x % 4, c)+4*mul(x//4, c)
    space = spaces()
    failures = 0
    for U in space:
        K = frozenset(x for x in U if all(scaled(x, c) in U for c in range(4)))
        require(len(K) in (1, 4, 16))
        for J in range(16):
            C = compress(J, U)
            bare = frozenset(x for x in C if all(scaled(x, c) in C
                                                for c in range(4)))
            failures += (bare != compress(J, K))
    require(failures > 0)
    # Even a K-linear one-column probe selecting the first site fails
    # for the graph (x,y)->(Frob(y), Frob(x)) on two K=F4 sites.
    def square(v):
        return mul(v, v)
    R = {(x, y, square(y), square(x)) for x, y in product(range(4), repeat=2)}
    def field_core(S):
        return {r for r in S if all(tuple(mul(z, c) for z in r) in S
                                    for c in range(4))}
    def first(S):
        return {(x, a) for x, y, a, b in S if y == 0}
    require(len(field_core(first(R))) == 4 and len(first(field_core(R))) == 1)
    print(f"px:diagram K-linear probe core test 4 vs 1, "
          f"plus {failures} arbitrary F2-probe failures")


def sign():
    # K = F_3, D = [[0,1],[-1,0]], A = I. M = DA = D.
    D = ((0, 1), (2, 0))
    dim = range(2)
    require(all((D[i][j]+D[j][i]) % 3 == 0 for i, j in product(dim, repeat=2)))
    require(any((2*D[i][j]) % 3 for i, j in product(dim, repeat=2)))
    print("px:diagram odd alternating polar zero, spurious 2D rejected")


def tags():
    # F2 row ell = (1,1,0), basis change columns e1,e2,e1+e2+e3.
    def basis(x):
        return x ^ (3 if x & 4 else 0)
    def ell(x):
        return dot(3, x)
    bad_diag = 0
    for x, y in product(range(8), repeat=2):
        require(ell(basis(x))*ell(basis(y)) == ell(x)*ell(y))
        bad_diag += dot(basis(x) & 3, basis(y)) != dot(x & 3, y)
    require(bad_diag > 0)
    print(f"px:tags rank-one lift fixed, diagonal lift moved {bad_diag}/64")


if __name__ == "__main__":
    shear()
    finite()
    core()
    sign()
    tags()

