"""Fixed binary checks for rows 16 and 23. See Exceptional.md."""
from collections import Counter
from functools import lru_cache
from itertools import chain
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "B7/data"


def ident(n):
    return tuple(1 << i for i in range(n))


def action(B):
    # For each byte of a row, table of all sums of the corresponding rows.
    lookup = []
    for i in range(0, len(B), 8):
        tab = [0]
        for row in B[i:i+8]:
            tab += [x ^ row for x in tab]
        lookup.append(tab)
    m = len(lookup)

    def act(v):
        x = 0
        for tab, b in zip(lookup, v.to_bytes(m, "little")):
            x ^= tab[b]
        return x

    return act


# Bounded cache is only an optimization. Matrix comparisons are exact.
act = lru_cache(maxsize=48)(action)


def mul(A, B):
    assert len(A) == len(B)
    return tuple(map(act(B), A))


def power(A, r):
    assert r >= 0
    B = ident(len(A))
    while r:
        if r & 1:
            B = mul(B, A)
        r //= 2
        if r:
            A = mul(A, A)
    return B


def inverse(A):
    n = len(A)
    I = ident(n)
    M = [row | (1 << (n + i)) for i, row in enumerate(A)]
    for i in range(n):
        j = next(j for j in range(i, n) if M[j] & (1 << i))
        M[j], M[i] = M[i], M[j]
        for k in range(n):
            if k != i and M[k] & (1 << i):
                M[k] ^= M[i]
    B = tuple(x >> n for x in M)
    assert mul(A, B) == mul(B, A) == I
    return B


def words(A, W):
    n = len(next(iter(A.values()))) if isinstance(A, dict) else len(A[0])
    L = []
    for w in W:
        x = ident(n)
        for i in w:
            if isinstance(A, dict):
                x = mul(x, A[i])
            else:
                assert 0 <= int(i) < len(A)
                x = mul(x, A[int(i)])
        L.append(x)
    return L


def elementary(G):
    I = ident(len(G[0]))
    L = [I]
    for i, g in enumerate(G):
        assert power(g, 3) == I
        assert all(mul(g, h) == mul(h, g) for h in G[:i])
        N = [mul(x, g) for x in L]
        L += N + [mul(x, g) for x in N]
    assert len(set(L)) == 3 ** len(G)
    return L


def reject(f):
    try:
        f()
    except AssertionError:
        return
    raise ValueError("corrupt input accepted")


def marked(pos):
    d = json.loads((DATA / "sporadic.json").read_bytes())
    row = json.loads((ROOT / "Shared/catalogue_data/words.json").read_bytes())["rows"][pos]
    name = {16: "Co2", 23: "Th"}[pos]
    D = d[name]
    for key in ("name", "generators", "words"):
        assert D[key] == row[key]
    assert row["name"] == name
    if pos == 16:
        n, radix = 22, 2
        raw = D["seeds"]
    else:
        n, radix = 248, 16
        lines = (DATA / "ThImages.txt").read_text(encoding="ascii").splitlines()
        assert len(lines) == 8*n
        raw = [lines[i:i+n] for i in range(0, len(lines), n)]
    assert len(raw) == D["generators"]
    assert all(len(M) == n and all(len(x)*(1 if radix == 2 else 4) == n
                                  for x in M) for M in raw)
    A = [tuple(int(s[::-1], radix) for s in M) for M in raw]
    I = ident(n)
    signs = list(chain.from_iterable((g, inverse(g)) for g in A))
    W = D["words"]
    assert words(signs, W) == [I] * len(W)
    # Deleting a nonidentity letter from a valid word must break the equality.
    bad = next(w[1:] for w in W if w and signs[w[0]] != I)
    assert words(signs, [bad]) != [I]
    print(name, "matrix dimension", n, "signed relators", len(W),
          "letters", sum(map(len, W)), "deletion rejected")
    if pos == 16:
        seeds = A
        gens = words(A, D["q"])
        roots = words(gens, D["d"])
    else:
        seeds = words(signs, [[2*(abs(z)-1) + (z < 0) for z in w] for w in D["std"]])
        c, d = words(dict(zip("ab", seeds)), D["w"])
        gens = words({"c": c, "d": d}, D["p"])
        assert len(gens) == 10
        roots = [mul(gens[5], gens[6])] + gens[7:]
    assert len(roots) == 4
    assert power(seeds[0], 2) == power(seeds[1], 5 if pos == 16 else 3) == I
    assert all(g != I for g in seeds)
    assert len(elementary(roots)) == 81
    reject(lambda: elementary(roots[:-1] + roots[:1]))
    local = D["local"]
    L = list(seeds)
    for i, j in local["prog"]:
        assert 0 <= j < len(L) and i < len(L)
        L.append(mul(L[i], L[j]) if i >= 0 else power(L[j], -i))
    t = L[local["inv"]]
    assert t != I and power(t, 2) == I
    M = [L[i] for i in local["outs"]]
    assert len(elementary(M)) == 27 and all(mul(t, g) == mul(g, t) for g in M)
    print(name, "81 products, repeat rejected, 27 products centralized by involution")
    return gens


def co2(gens):
    I = ident(22)
    L = [I]
    ix = {I: 0}
    W = [()]
    for i, x in enumerate(L):
        for j, y in enumerate(gens):
            z = mul(x, y)
            if z not in ix:
                assert len(L) < 729
                ix[z] = len(L)
                L.append(z)
                W.append(W[i] + (j,))
    assert len(L) == 729
    R = [[ix[mul(x, y)] for x in L] for y in gens]
    return [ix[x] for x in gens], W, R


def th(gens):
    # The separating row is used only to recover possible normal forms.
    for v in (1, 2, 3, 4, (1 << 248)-1):
        L = [v]
        for g in gens:
            op = act(g)
            N = list(map(op, L))
            L += N + list(map(op, N))
        if len(set(L)) == 59049:
            break
    assert len(L) == len(set(L)) == 59049
    ix = {x: i for i, x in enumerate(L)}
    W = [()]
    for i in range(10):
        W += [w + (i,)*j for j in (1, 2) for w in W]
    powers = []
    for i, g in enumerate(gens):
        inv = inverse(g)
        for j in range(i, 10):
            x = power(g, 3) if i == j else mul(mul(inv, gens[j]), g)
            k = ix[act(x)(v)]
            assert all(a > i for a in W[k]), (i, j, k, W[k])
            assert words(gens, [W[k]]) == [x]
            if i == j:
                powers.append(k)
    print("Th separating row", v, "cube codes", powers,
          "10 powers and 45 conjugates verified")
    R = [[ix[act(g)(x)] for x in L] for g in gens]
    return [3**i for i in range(10)], W, R


def rank(gens, W, R):
    n = len(W)
    assert all(sorted(row) == list(range(n)) for row in R)
    assert [row[0] for row in R] == gens

    def prod(a, b):
        for j in W[b]:
            a = R[j][a]
        return a

    inverse_gen = [row.index(0) for row in R]

    def inv(a):
        x = 0
        for j in reversed(W[a]):
            x = prod(x, inverse_gen[j])
        return x

    def basis(H):
        B, L = [], [0]
        S = {0}
        for x in H:
            if x not in S:
                B.append(x)
                for y in L:
                    for g in B:
                        z = prod(y, g)
                        if z not in S:
                            S.add(z)
                            L.append(z)
        assert S == set(H)
        return B

    records = Counter()
    best = [81, None]
    full = list(range(n))
    small = [x for x in full if prod(prod(x, x), x) == 0]
    print("Sylow size", n, "orders dividing three", len(small))

    def explore(H, B, T):
        if 3 * best[0] > len(T):
            return
        Z = [x for x in T if all(prod(x, g) == prod(g, x) for g in B)]
        C = basis(Z)
        assert len(Z) == 3**len(C)
        if len(Z) > best[0]:
            best[:] = [len(Z), C]
        D = set(T).difference(Z)
        J = [(g, inv(g)) for g in B]
        reps = []
        while D:
            x = min(D)
            L = [x]
            reps.append(x)
            D.remove(x)
            for s in L:
                adj = [prod(s, s)] + [prod(s, z) for z in C]
                adj.extend(prod(prod(gi, s), g) for g, gi in J)
                for w in adj:
                    if w in D:
                        D.remove(w)
                        L.append(w)
        records[(len(H), len(T), len(Z), len(reps))] += 1
        for x in reps:
            V = [t for t in T if prod(t, x) == prod(x, t)]
            if 3 * best[0] <= len(V):
                K = [t for t in H if prod(t, x) == prod(x, t)]
                assert len(K) < len(H)
                explore(K, basis(K), V)

    explore(full, gens, small)
    print("centralizer counts (order, eligible, central, orbits), frequency")
    for record in sorted(records, reverse=True):
        print(record, records[record])
    print("maximum elementary order", best[0], "larger witness", best[1])
    return best, prod


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for pos, build in ((16, co2), (23, th)):
        G = marked(pos)
        gens, W, R = build(G)
        best, prod = rank(gens, W, R)
        if best[1]:
            basis = [W[i] for i in best[1]]
            assert len(elementary(words(G, basis))) == best[0]
            print("basis words", basis)
