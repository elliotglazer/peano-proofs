"""Finite diagnostics for the transport, component and section lemmas.
All groups here are examples. This file does not enumerate possible CFSG inputs.
"""
from itertools import permutations, product
from collections import deque
from functools import lru_cache


def table(objects, times, identity):
    labels = [identity] + [x for x in objects if x != identity]
    index = {x: i for i, x in enumerate(labels)}
    assert len(index) == len(labels)
    return tuple(tuple(index[times(x, y)] for y in labels) for x in labels)


def symmetric(n, alternating=False):
    els = [p for p in permutations(range(n)) if not alternating or
           sum(p[i] > p[j] for i in range(n) for j in range(i+1, n)) % 2 == 0]
    return table(els, lambda a, b: tuple(a[i] for i in b), tuple(range(n)))


def prime_part(n, p):
    m = 1
    while n % p == 0:
        m *= p
        n //= p
    return m


def cyclic(n):
    return table(range(n), lambda i, j: (i+j) % n, 0)


def product_group(a, b):
    return table(product(range(len(a)), range(len(b))),
                 lambda x, y: (a[x[0]][y[0]], b[x[1]][y[1]]), (0, 0))


def sl2(p):
    elements = [(a, b, c, d) for a, b, c, d in product(range(p), repeat=4)
                if (a*d - b*c) % p == 1]

    def mul(x, y):
        a, b, c, d = x
        e, f, g, h = y
        return ((a*e+b*g) % p, (a*f+b*h) % p, (c*e+d*g) % p, (c*f+d*h) % p)

    return table(elements, mul, (1, 0, 0, 1))


class Group:
    def __init__(self, T):
        self.T = T
        self.n = len(T)
        self.G = G = frozenset(range(len(T)))
        assert all(T[x][0] == x == T[0][x] and set(T[x]) == G for x in G)
        assert all(T[x][T[y][z]] == T[T[x][y]][z] for x in G for y in G for z in G)
        self.inv = inv = [T[x].index(0) for x in G]
        self.conj = [[T[inv[g]][T[x][g]] for x in G] for g in G]
        small = frozenset({0})
        self.gens = {small: ()}
        todo = deque([small])
        while todo:
            H = todo.popleft()
            skip = set(H)
            for x in sorted(G - H):
                if x in skip:
                    continue
                skip.update(T[h][x] for h in H)
                gs = self.gens[H] + (x,)
                L = self.reach(gs)
                if L not in self.gens:
                    self.gens[L] = gs
                    todo.append(L)
        self.subs = sorted(self.gens, key=lambda A: (len(A), sorted(A)))
        self.norm = {A: frozenset(g for g in G if self.act(A, g) == A) for A in self.subs}
        self.cent = {A: frozenset(g for g in G if all(self.conj[g][x] == x for x in A))
                     for A in self.subs}
        assert self.subs[-1] == G
        assert all(len(s) <= self.n.bit_length()-1 for s in self.gens.values())
        self.squares = {x for x in G if x and T[x][x] == 0}
        self.small = small

    def distances(self, letters):
        dist = {0: 0}
        q = deque([0])
        while q:
            x = q.popleft()
            for a in letters:
                y = self.T[x][a]
                if y not in dist:
                    dist[y] = dist[x] + 1
                    q.append(y)
        return dist

    def reach(self, letters):
        return frozenset(self.distances(tuple(letters)))

    def act(self, U, g):
        return frozenset(self.conj[g][u] for u in U)

    def simple(self):
        answer = self.n > 1 and all(self.norm[U] != self.G for U in self.subs[1:-1])
        all_rows = self.n > 1
        for a in range(1, self.n):
            conjugates = {self.conj[g][a] for g in self.G}
            d = self.distances(conjugates)
            assert max(d.values()) < self.n
            assert all(h == 0 or any(self.T[x][s] == h and d[x] < d[h]
                       for x in d for s in conjugates) for h in d)
            all_rows &= len(d) == self.n
        assert all_rows == answer
        return answer

    @lru_cache(None)
    def normal_below(self, U):
        return tuple(L for L in self.subs if L <= U <= self.norm[L])

    def core(self, U, p, comp=False):
        J = [V for V in self.normal_below(U) if
             prime_part(len(V), p) == (1 if comp else len(V))]
        assert all(V <= J[-1] for V in J)
        return J[-1]

    def char(self, U, p):
        Q = self.core(U, p)
        return self.cent[Q] & U <= Q

    def perfect(self, U):
        T, inv = self.T, self.inv
        return self.reach(T[T[x][y]][T[inv[x]][inv[y]]] for x in U for y in U) == U

    def components(self, U):
        seen = {U}
        todo = [U]
        while todo:
            A = todo.pop()
            for L in self.normal_below(A):
                if L not in seen:
                    todo.append(L)
                    seen.add(L)
        return {A for A in seen if len(A) > 1 and self.perfect(A) and
                not any((A & self.cent[A]) < L < A for L in self.normal_below(A)) and
                not A <= self.cent[A]}

    def graph(self):
        T, I = self.T, self.squares
        components = set()
        for a in I:
            part = {a}
            while True:
                more = {b for b in I if any(T[b][x] == T[x][b] for x in part)}
                if more == part:
                    break
                part = more
            components.add(frozenset(part))
        strong = {H for H in self.subs[:-1] if len(H) % 2 == 0 and
                  all(len(H & self.act(H, g)) % 2 for g in self.G - H)}
        assert (len(components) >= 2) == bool(strong)
        if strong:
            for part in components:
                H = frozenset(g for g in self.G if self.act(part, g) == part)
                assert H in strong and (H & I) == part
        return len(components)

    def local(self):
        tests = 0
        for p in [2, 3, 5, 7]:
            for U in self.subs:
                has = self.char(U, p)
                assert has == (len(self.core(U, p, True)) == 1 and not self.components(U))
                tests += 1
                if has:
                    assert all(self.char(V, p) for V in self.normal_below(U))
                    for V in self.subs:
                        if V <= U and prime_part(len(V), p) == len(V):
                            assert self.char(U & self.norm[V], p)
            locals_p = {self.norm[P] for P in self.subs[1:] if prime_part(len(P), p) == len(P)}
            prime_centralizers = {self.cent[P] for P in self.subs if len(P) == p}
            if all(self.char(Z, p) for Z in prime_centralizers):
                assert all(self.char(U, p) for U in locals_p)
        central = [self.cent[U] for U in self.subs if len(U) == 2]
        two_local = {self.norm[P] for P in self.subs[1:] if prime_part(len(P), 2) == len(P)}
        assert all(self.char(H, 2) for H in two_local) == all(
            self.core(H, 2, True) == self.small and not self.components(H) for H in central)
        return tests

    def transfer(self):
        count = 0
        T = self.T
        for p in (2, 3, 5, 7):
            for P in self.subs:
                if len(P) != prime_part(self.n, p) or not self.norm[P] <= self.cent[P]:
                    continue
                count += 1
                rep = {x: min(T[u][x] for u in P) for x in self.G}
                R = sorted(set(rep.values()))
                V = []
                for g in range(self.n):
                    val = 0
                    for r in R:
                        y = T[r][g]
                        k = T[y][self.inv[rep[y]]]
                        assert k in P
                        val = T[val][k]
                    V.append(val)
                assert all(V[T[x][y]] == T[V[x]][V[y]] for x in self.G for y in self.G)
                assert {V[x] for x in P} == P
                K = frozenset(x for x in self.G if V[x] == 0)
                assert K == self.core(self.G, p, True)
                assert len(P)*len(K) == self.n and len(P & K) == 1
        return count

    @lru_cache(None)
    def quotient(self, U, V):
        cosets, lab = [], {}
        for u in sorted(U):
            if u not in lab:
                for v in V:
                    lab[self.T[u][v]] = len(cosets)
                cosets.append(u)
        M = tuple(tuple(lab[self.T[x][y]] for y in cosets) for x in cosets)
        assert len(M)*len(V) == len(U)
        return M, lab

    def sections(self):
        count, pull = 0, 0
        for U in self.subs:
            for V in self.normal_below(U):
                count += 1
                X, q = self.quotient(U, V)
                for W in self.subs:
                    if not V <= W < U:
                        continue
                    B = sorted({q[w] for w in W})
                    for Z in self.normal_below(W):
                        if not V <= Z:
                            continue
                        Y, f = self.quotient(W, Z)
                        D = {q[x] for x in Z}
                        g = {x: min(X[x][z] for z in D) for x in B}
                        pairs = {(f[w], g[q[w]]) for w in W}
                        assert len(pairs) == len(Y) == len(set(g.values()))
                        assert 2*len(Y) <= len(X)
                        phi = dict(pairs)
                        assert all(g[X[phi[i]][phi[j]]] == phi[Y[i][j]]
                                   for i in range(len(Y)) for j in range(len(Y)))
                        pull += 1
        assert count <= min(3**self.n, self.n**(2*(self.n.bit_length()-1)))
        return count, pull


def main():
    assert __debug__
    a5 = symmetric(5, True)
    tests = [("1", cyclic(1)), ("C2", cyclic(2)), ("C3", cyclic(3)), ("C4", cyclic(4)),
             ("V4", product_group(cyclic(2), cyclic(2))), ("C6", cyclic(6)),
             ("S3", symmetric(3)), ("A4", symmetric(4, True)), ("S4", symmetric(4)),
             ("SL2(3)", sl2(3)), ("A5", a5), ("SL2(5)", sl2(5)),
             ("A5xC2", product_group(a5, cyclic(2))), ("S5", symmetric(5))]
    print("group order simple subgroups graph-components characteristic-tests transfers sections pullbacks")
    for label, table_data in tests:
        G = Group(table_data)
        simple = G.simple()
        assert simple == (label in ("C2", "C3", "A5"))
        print(label, G.n, int(simple), len(G.subs), G.graph(), G.local(),
              G.transfer(), *G.sections(), flush=True)
        G.normal_below.cache_clear()
        G.quotient.cache_clear()
    print("Finite examples only. No classification conclusion.")


if __name__ == "__main__":
    main()
