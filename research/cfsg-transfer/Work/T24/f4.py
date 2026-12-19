"""Rank-two subgroups and anisotropic torus tests for the 52-row, q=2."""
from collections import Counter
from itertools import combinations, product
from sporadic import ident, mul, power, elementary, reject

C = ((2, -1, 0, 0), (-1, 2, -2, 0), (0, -1, 2, -1), (0, 0, -1, 2))
e = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))


def scl(a, x):
    return tuple(a*t for t in x)


def add(x, y):
    return tuple(t + u for t, u in zip(x, y))


def reflect(x, i):
    v = sum(t*C[j][i] for j, t in enumerate(x))
    return add(x, scl(-v, e[i]))


def orbit(L, images, limit):
    seen = set(L)
    for x in L:
        for y in images(x):
            if y not in seen:
                assert len(L) < limit
                seen.add(y)
                L.append(y)
    return L


roots = orbit(list(e), lambda x: (reflect(x, i) for i in range(4)), 48)
assert len(roots) == 48
ix = {a: i for i, a in enumerate(roots)}
neg = tuple(ix[scl(-1, a)] for a in roots)
pos = {i for i, x in enumerate(roots) if min(x) >= 0}
assert len(pos) == 24


def compose(w, u):
    return tuple(w[j] for j in u)


def multiply(seq, I, op):
    g = I
    for h in seq:
        g = op(g, h)
    return g


s = [tuple(ix[reflect(x, i)] for x in roots) for i in range(4)]
Id = tuple(range(48))
W = orbit([Id], lambda w: (compose(w, t) for t in s), 1152)
assert len(W) == 1152
assert neg in W
assert all(compose(t, t) == Id for t in s)


def weyl(indices):
    return multiply([s[i] for i in indices], Id, compose)


def charts(i, sign):
    N = [[0]*52 for _ in range(52)]
    a = scl(sign, e[i])
    for j in range(4):
        N[4+ix[a]][j] = abs(C[i][j])
    for j, x in enumerate(roots):
        if x == scl(-1, a):
            N[i][j+4] = 1
        elif add(x, a) in ix:
            b = 1
            while add(x, scl(-b, a)) in ix:
                b += 1
            N[4+ix[add(x, a)]][j+4] = b

    def right(A):
        B = [[0]*52 for _ in range(52)]
        for j, row in enumerate(A):
            for k, t in enumerate(row):
                if t:
                    for h, u in enumerate(N[k]):
                        B[j][h] += t*u
        return B

    R = right(N)
    assert not any(map(any, right(R))) and not any(t % 2 for row in R for t in row)
    return tuple(sum(1 << j for j, x in enumerate(row)
                     if (x + R[k][j]//2 + (k == j)) % 2)
                 for k, row in enumerate(N))


I = ident(52)
X = [charts(i, 1) for i in range(4)]
Y = [charts(i, -1) for i in range(4)]
n = [mul(mul(x, y), x) for x, y in zip(X, Y)]
assert all(g != I and power(g, 2) == I for g in X + Y + n)
assert all(power(mul(x, y), 3) == I for x, y in zip(X, Y))


def check_pairs():
    L = list(range(4))
    R = dict(enumerate(X))
    for i in L:
        for t, g in zip(s, n):
            h = mul(mul(g, R[i]), g)
            j = t[i]
            if j not in R:
                L.append(j)
                R[j] = h
            assert R[j] == h
    assert len(set(R.values())) == len(R) == 48
    assert all(R[neg[i]] == y for i, y in enumerate(Y))
    lengths = Counter(sum(w[i] not in pos for i in pos) for w in W)
    order = 2**24 * sum(cnt * 2**d for d, cnt in lengths.items())
    print("Weyl order", len(W), "length counts", [lengths[i] for i in range(25)])
    print("group order", order)
    assert order == 2**24 * 3**6 * 5**2 * 7**2 * 13 * 17
    pairs, table = set(), {}
    for i, j in combinations(range(4), 2):
        gens = X[i], Y[i], X[j], Y[j]
        m = 4 if (i, j) == (1, 2) else 3 if j == i+1 else 2
        B = orbit([I], lambda x: (mul(x, g) for g in gens), 720)
        assert len(B) == {2: 36, 3: 168, 4: 720}[m]
        k = mul(n[i], n[j])
        assert [p for p in range(1, m+1) if power(k, p) == I] == [m]
        plan = orbit([i, j], lambda a: [s[i][a], s[j][a]], 2*m)
        assert len(plan) == 2*m and all(R[r] in B for r in plan)
        for w in W:
            pairs.update((w[a], w[b]) for a in plan for b in plan
                         if a != b and neg[a] != b)
        table[(i, j)] = len(B)
    assert len(pairs) == 48*46
    print("pair group orders", table, "nonopposite ordered pairs", len(pairs))
    for i, j in ((0, 1), (1, 2), (2, 3)):
        t = [[int(mul(a, b) == mul(b, a)) for b in (X[j], Y[j], n[j])]
             for a in (X[i], Y[i], n[i])]
        assert t == [[0, 1, 0], [1, 0, 0], [0, 0, 0]]
    for i, j in ((0, 1), (3, 2)):
        assert len(orbit([I], lambda h: (mul(h, a) for a in (X[i], Y[i], n[j])), 168)) == 168
    print("three distinguished involution tests, two single-edge generation tests")
    for a, b in ((0, 3), (3, 0)):
        i = 1 if a == 0 else 2
        j = 2 if a == 0 else 1
        assert weyl([a, i])[a] == i
        g = weyl([i, a, j, i, j, a, i])
        A = [s[j], s[b], g]
        H = orbit([Id], lambda w: (compose(w, h) for h in A), 48)
        assert set(H) == {w for w in W if w[a] == a}
        assert len(H) == 48
        print("root", a, "stabilizer", len(H))
    for i, j in ((0, 1), (3, 2)):
        assert power(mul(X[i], X[j]), 2) == R[ix[add(e[i], e[j])]]
    z = ix[add(e[1], e[2])]
    d = ix[add(e[1], scl(2, e[2]))]
    assert power(mul(X[1], X[2]), 2) == mul(R[z], R[d])
    # Verification of every positive pair collection relation in the 52-row.
    sizes = Counter()
    for i, j in combinations(sorted(pos), 2):
        supp = sorted(ix[y] for a, b in product((1, 2), repeat=2)
                      if (y := add(scl(a, roots[i]), scl(b, roots[j]))) in ix)
        val = power(mul(R[i], R[j]), 2)
        found = [S for r in range(len(supp)+1) for S in combinations(supp, r)
                 if multiply([R[k] for k in S], I, mul) == val]
        assert len(found) == 1
        sizes[len(found[0])] += 1
    print("positive commutator lengths", dict(sorted(sizes.items())))
    highest = max(pos, key=lambda h: sum(roots[h]))
    assert highest in {w[0] for w in W}
    assert all(mul(R[highest], R[a]) == mul(R[a], R[highest]) for a in pos)
    assert {j for j in range(4) if s[j][highest] == highest} == {1, 2, 3}
    print("highest root", roots[highest])
    axes = [weyl([int(z) for z in reversed(word)])[0]
            for word in ("", "121", "1213", "12132")]
    for i, j in combinations(axes, 2):
        assert i not in (j, neg[j])
        assert all(add(roots[r], roots[t]) not in ix
                   for r in (i, neg[i]) for t in (j, neg[j]))
    print("orthogonal long roots", [roots[i] for i in axes])
    E = [mul(R[i], R[neg[i]]) for i in axes]
    values = elementary(E)
    reject(lambda: elementary(E[:-1]+E[:1]))
    c = power(mul(X[1], X[0]), 2)
    assert all(mul(c, a) != mul(a, c) for a in values[1:])
    print("81 products, repeat rejected, 80 noncentrality tests")


def check_torus():
    A = list(product(range(3), repeat=4))

    def pair(a, x):
        return sum(i*j for i, j in zip(a, x)) % 3

    fix = {w: {a for a in A if all(pair(a, roots[w[i]]) == a[i] for i in range(4))}
           for w in W}
    assert [w for w in W if len(fix[w]) == 81] == [Id]
    third = [w for w in W if w != Id and compose(compose(w, w), w) == Id]
    assert all(len(fix[w]) == 9 for w in third)
    both = [(w, h) for w, h in combinations(third, 2)
            if compose(w, h) == compose(h, w) != Id]
    assert both and all(len(fix[w] & fix[h]) == 3 for w, h in both)
    print("order-three elements", len(third), "independent commuting pairs", len(both),
          "fixed orders 9 and 3")
    planes = {frozenset(a for a in A if pair(a, x) == 0) for x in A[1:]}
    assert len(planes) == 40
    stats = Counter()
    for H in planes:
        wt = [i for i in pos if all(pair(a, roots[i]) == 0 for a in H)]
        stab = [w for w in W if w != Id and H <= fix[w]]
        assert len(stab) == len(wt) <= 1
        if wt:
            i, w = wt[0], stab[0]
            assert w[i] == neg[i] and compose(w, w) == Id
            assert any(u[j] == i and compose(w, u) == compose(u, s[j])
                       for u in W for j in range(4))
        stats[len(wt)] += 1
    print("hyperplanes by positive roots vanishing", dict(sorted(stats.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    check_pairs()
    check_torus()
