"""Replay the triality comparison over F8 with all 24 matrix rows.

There is no input group database. Matrices come from the signed node
operators in integral.py. Vectors are packed using three bits per entry
in the polynomial basis of F2[c]/(c^3+c+1). All products act on columns.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

from integral import (AXES, DIMS, GRAPH, N, NODES, RSTAR, SSTAR, W,
                      WEIGHTS, cycle, integral_checks, neg)


F = range(8)
F2 = range(2)
FSTAR = range(1, 8)
ROOTS = ((0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 1, 1),
         (1, 0, 1, 1), (1, 1, 1, 1), (1, 1, 2, 1))
PARAMETERS = (F, F2, F, F, F2, F2)
BASIS = (1, 2, 4)


def product8(a, b):
    result = 0
    while a:
        if a & 1:
            result ^= b
        a >>= 1
        b <<= 1
        if b & 8:
            b ^= 11
    return result


MUL = tuple(tuple(product8(a, b) for b in F) for a in F)
SQ = tuple(MUL[a][a] for a in F)
FOUR = tuple(SQ[SQ[a]] for a in F)
TR = tuple(a ^ SQ[a] ^ FOUR[a] for a in F)
INV = (0,) + tuple(MUL[SQ[a]][FOUR[a]] for a in FSTAR)



def power(a, n):
    t = 1
    for _ in range(n % 7):
        t = MUL[t][a]
    return t


def diag(entries):
    return tuple(x << (3*i) for i, x in enumerate(entries))


ONE = diag([1]*24)
LOW = sum(ONE)
HIGH = LOW << 2


def times_c(v):
    carry = (v & HIGH) >> 2
    return ((v & (LOW | (LOW << 1))) << 1) ^ carry ^ (carry << 1)


@lru_cache(maxsize=256)
def multiples(B):
    return tuple(z for r in B for z in (r, times_c(r), times_c(times_c(r))))


def combine(v, basis):
    ans = 0
    while v:
        b = v & -v
        ans ^= basis[b.bit_length()-1]
        v ^= b
    return ans


def mm(A, B):
    expanded = multiples(B)
    return tuple(combine(v, expanded) for v in A)


def word(*factors):
    ans = ONE
    for a in factors:
        ans = mm(ans, a)
    return ans


def conjugate(g, x, invg=None):
    return mm(mm(g, x), g if invg is None else invg)


def permutation(p):
    return tuple(ONE[p.index(i)] for i in DIMS)


def twist(A, graph=GRAPH):
    # Direct entries give an independent check on the packed products.
    result = [0]*24
    for i, row in enumerate(A):
        for j in DIMS:
            result[graph[i]] |= SQ[(row >> (3*j)) & 7] << (3*graph[j])
    return tuple(result)


def check_field():
    assert all(MUL[a][INV[a]] == 1 for a in FSTAR)
    assert set(TR) == {0, 1} and TR[1] == 1
    assert all(SQ[FOUR[a]] == a for a in F)
    assert all(MUL[MUL[a][b]][c] == MUL[a][MUL[b][c]]
               and MUL[a][b ^ c] == (MUL[a][b] ^ MUL[a][c])
               for a, b, c in product(F, repeat=3))
    for a, b in product(F, repeat=2):
        assert mm(diag([a]*24), diag([b]*24)) == diag([MUL[a][b]]*24)
    assert times_c(sum(7*v for v in ONE)) == sum(MUL[2][7]*v for v in ONE)
    print("F8 basis 1,c,c^2 with c^3=c+1, checked all scalar triples and all 24 positions")


def x(matrix, t):
    rows = list(ONE)
    for (i, j), sign in matrix.items():
        assert sign in (-1, 1) and i != j
        rows[i] ^= t << (3*j)
    return tuple(rows)


def ordinary_nodes():
    diagonal = {}
    for j in NODES:
        w = permutation(W[j])
        for t in FSTAR:
            u = x(N[j, 1], t)
            n = word(u, x(N[j, -1], INV[t]), u)
            h = mm(n, w)
            assert h == diag(power(t, v[j]) for v in WEIGHTS)
            diagonal[j, t] = tuple(h[i] >> (3*i) for i in range(8) if AXES[i] > 0)
        for a, b in product(F, repeat=2):
            d = 1 ^ MUL[a][b]
            if d:
                value = mm(x(N[j, 1], a), x(N[j, -1], b))
                assert value == word(x(N[j, -1], MUL[b][INV[d]]),
                                     diag(power(d, v[j]) for v in WEIGHTS),
                                     x(N[j, 1], MUL[a][INV[d]]))
    def on_axis(i, t):
        z = 1
        for j, u in enumerate(t):
            z = MUL[z][diagonal[j, u][i]]
        return z

    assert len({tuple(on_axis(i, t) for i in NODES)
                for t in product(FSTAR, repeat=4)}) == 7**4
    print("ordinary rank-one formulas, 2401 independent restricted torus values")


def fixed_letter(matrices, root, t):
    if cycle(root) == root:
        assert t < 2
        return x(matrices[root], t)
    y = cycle(root)
    z = cycle(y)
    return word(x(matrices[root], t), x(matrices[y], SQ[t]), x(matrices[z], FOUR[t]))


def make_letters(matrices):
    seen = {a for a in matrices if min(a) >= 0}
    assert len(seen) == 12
    for root in ROOTS:
        for a in {root, cycle(root), cycle(cycle(root))}:
            seen.remove(a)
    assert not seen
    rows = tuple(tuple(fixed_letter(matrices, root, t) for t in field)
                 for root, field in zip(ROOTS, PARAMETERS))
    for group in rows:
        assert len(set(group)) == len(group)
        assert group[0] == ONE and all(twist(m) == m for m in group)
        for a, b in product(range(len(group)), repeat=2):
            assert mm(group[a], group[b]) == group[a ^ b]
    inverse_graph = tuple(GRAPH.index(i) for i in DIMS)
    assert twist(rows[0][2], inverse_graph) != rows[0][2]
    assert twist(rows[0][2], tuple(DIMS)) != rows[0][2]
    assert twist(x(matrices[ROOTS[0]], 2)) != x(matrices[ROOTS[0]], 2)
    flattened = [m for group in rows for m in group[1:]]
    assert len(set(flattened)) == 24
    print("six fixed positive groups, 24 nonidentity matrices, all additive laws")
    print("controls rejected: inverse graph, omitted graph, single leg")
    return rows


def rank_one(lifts, reflector):
    def multiply2(u, v):
        return tuple(MUL[u[2*i]][v[j]] ^ MUL[u[2*i+1]][v[j+2]]
                     for i, j in product(F2, repeat=2))

    size = len(lifts)
    gens = [((1, i, 0, 1), lifts[i]) for i in BASIS if i < size]
    gens.append(((0, 1, 1, 0), reflector))
    identity = (1, 0, 0, 1)
    images = {identity: ONE}
    todo = [identity]
    expected = size*(size*size-1)
    for m in todo:
        for g, actual in gens:
            p = multiply2(g, m)
            value = mm(actual, images[m])
            if p not in images:
                todo.append(p)
                images[p] = value
                assert len(todo) <= expected
            assert images[p] == value
    assert expected == len(images) == len(set(images.values()))
    assert all((MUL[a][d] ^ MUL[b][c]) == 1 for a, b, c, d in images)
    return images


def reverse_key(g):
    a, b, c, d = g
    return d, b, c, a


def reflections(matrices, rows):
    A, B, C, D, E, L = rows
    r, s = permutation(RSTAR), permutation(SSTAR)
    assert twist(r) == r and twist(s) == s and mm(r, r) == mm(s, s) == ONE
    assert word(*([r, s]*6)) == ONE and word(*([r, s]*3)) != ONE
    for a in F:
        assert conjugate(r, A[a]) == fixed_letter(matrices, neg(ROOTS[0]), a)
        assert conjugate(r, C[a]) == D[SQ[a]]
        assert conjugate(r, D[a]) == C[FOUR[a]]
        assert conjugate(s, A[a]) == C[a] and conjugate(s, D[a]) == D[a]
    b, e, l = B[1], E[1], L[1]
    assert conjugate(s, b) == fixed_letter(matrices, neg(ROOTS[1]), 1)
    assert conjugate(s, e) == l and conjugate(r, b) == e and conjugate(r, l) == l
    J = rank_one(A, r)
    Y = rank_one(B, s)
    K = {t: J[t, 0, 0, INV[t]] for t in FSTAR}
    for t in FSTAR:
        h = K[t]
        assert twist(h) == h == diag(power(t, w[3]+2*w[1]+4*w[0]) for w in WEIGHTS)
        assert conjugate(r, h) == K[INV[t]]
        assert all(mm(g, h) == mm(h, g) for g in (b, s, e, l))
        assert h == word(A[t], fixed_letter(matrices, neg(ROOTS[0]), INV[t]), A[t], r)
        for group, u in ((A, SQ[t]), (C, SQ[t]), (D, power(t, 3))):
            for a in F:
                assert conjugate(h, group[a], K[INV[t]]) == group[MUL[u][a]]
    assert conjugate(r, C[2]) != D[2] and conjugate(s, e) != b
    print("rank-one groups", len(J), len(Y), "torus", len(K), "fixed reflections and scalar actions")
    print("r interchanges C(a),D(a^2), s interchanges A(a),C(a) and fixes D pointwise")
    return r, s, J, Y, K


def ordered_products(rows):
    table = {ONE: ()}
    for group in rows:
        extended = {}
        for matrix, index in table.items():
            for a, t in enumerate(group):
                value = mm(matrix, t)
                assert value not in extended
                extended[value] = index + (a,)
        table = extended
    assert len(table) == 4096
    return table


def pairings(rows, table):
    tested = nontrivial = 0
    values = set()
    rejected = 0
    for i, j in combinations(range(6), 2):
        for a, b in product(PARAMETERS[i], PARAMETERS[j]):
            p = mm(rows[i][a], rows[j][b])
            coeff = table[mm(p, p)]  # both inputs have square one
            tested += 1
            nontrivial += int(any(coeff))
            u, v = MUL[a][FOUR[b]], MUL[FOUR[a]][b]
            if (i, j) == (0, 1):
                assert coeff[:3] == (0, 0, MUL[a][b])
            elif (i, j) == (0, 2):
                assert coeff[:4] == (0, 0, 0, u ^ v)
                values.add(u ^ v)
            elif (i, j) == (0, 3):
                assert coeff == (0, 0, 0, 0, TR[u], 0)
                rejected += TR[u] != TR[MUL[a][b]]
            elif (i, j) == (1, 4):
                assert coeff == (0, 0, 0, 0, 0, MUL[a][b])
            elif (i, j) == (2, 3):
                assert coeff == (0, 0, 0, 0, 0, TR[u])
            else:
                assert not any(coeff)
    assert values == set(F) and rejected > 0
    assert all(any(TR[MUL[a][FOUR[b]]] for b in F) for a in FSTAR)
    assert all(any(TR[MUL[a][FOUR[b]]] for a in F) for b in FSTAR)
    print("distinct positive products", len(table), "bracket tests", tested, "nontrivial", nontrivial)
    print("AC reaches every D coordinate, omitting fourth power in AD fails", rejected, "pairs")


def generated_by(expected, gens):
    todo = [ONE]
    marked = set(todo)
    for a in todo:
        for s in gens:
            x = mm(s, a)
            if x not in marked:
                assert x in expected
                todo.append(x)
                marked.add(x)
    return marked == expected


def at_projective_point(u, x):
    # Use index 8 for infinity.
    a, b, c, d = u
    v, w = (a, c) if x == 8 else (MUL[a][x] ^ b, MUL[c][x] ^ d)
    return MUL[v][INV[w]] if w else 8


def subgroups(rows, table, r, s, J, Y, K):
    A, B, C, D, E, L = rows
    b, e, l = B[1], E[1], L[1]
    V = {ONE, e, l, mm(e, l)}
    U = set(table)
    Q = {u for u, y in table.items() if not y[0]}
    S = {u for u, y in table.items() if not y[1]}
    E0 = {u for u, y in table.items() if not any(y[:3])}
    W = Q & S
    X = {conjugate(s, u) for u in W}
    assert (len(Q), len(S), len(W), len(X), len(E0)) == (512, 2048, 256, 256, 32)
    simple_positive = [A[i] for i in BASIS] + [b]
    assert generated_by(U, simple_positive)
    assert generated_by(Q, C[1:] + D[1:] + (b, e, l))
    assert generated_by(S, A[1:] + C[1:] + D[1:] + (e, l))
    assert generated_by(W, C[1:] + D[1:] + (e, l))
    assert generated_by(E0, D[1:] + (e, l))
    assert all(mm(u, u) == ONE for u in E0)
    assert {u for u in Q if mm(u, e) == mm(e, u)} == W
    assert {conjugate(s, u) for u in Q} & Q == E0 == X & Q
    assert all(mm(w, x) in S for w in W for x in X)
    assert W == {mm(d, c) for d, c in product(E0, C)}
    assert X == {mm(d, a) for d, a in product(E0, A)}
    assert {mm(conjugate(K[2], u, K[INV[2]]), u) for u in E0} == set(D)
    assert {conjugate(r, g) for g in D} == set(C)
    assert {conjugate(s, g) for g in C} == set(A)
    assert all(mm(u, l) == mm(l, u) for u in Q)
    assert {u for u in S if mm(u, K[2]) == mm(K[2], u)} == V
    assert Q & set(J.values()) == {ONE}
    KY = {mm(k, v) for k, v in product(K.values(), Y.values())}
    assert len(KY) == 42 and KY & S == {ONE}
    for generator in simple_positive[:-1] + [r]:
        assert {conjugate(generator, q) for q in Q} == Q
    for gen, inv in ((b, b), (s, s), (K[2], K[INV[2]])):
        assert {conjugate(gen, u, inv) for u in S} == S
    assert {conjugate(y, l, Y[reverse_key(g)]) for g, y in Y.items()} == V - {ONE}
    assert word(b, s, b, s, b, s) == ONE and mm(b, s) != ONE
    print("orders Q,S,W,X,E0", len(Q), len(S), len(W), len(X), len(E0))
    print("parabolics QJ, S(KxY), common chamber", len(Q)*len(J), len(S)*len(KY), len(U)*len(K))
    return Q, simple_positive


def check_lifts(rows, Q, J, r):
    A, B, C, D, E, L = rows
    b, e, l = B[1], E[1], L[1]
    lifts = [conjugate(a, b) for a in A] + [e]
    alternate = [mm(g, l) for g in lifts]
    assert len(set(lifts + alternate)) == 18
    assert all(mm(g, g) == ONE for g in lifts)
    assert all(word(g, h, g, h) == l for g, h in combinations(lifts, 2))
    assert generated_by(Q, lifts)
    total = word(*lifts)
    assert total in (ONE, l) and word(*alternate) == mm(total, l)
    triple_lookup = {}
    for p, u in J.items():
        inverse = J[reverse_key(p)]
        assert mm(u, inverse) == ONE
        action = tuple(at_projective_point(p, v) for v in range(9))
        assert all(conjugate(u, g, inverse) == lifts[a] for g, a in zip(lifts, action))
        assert not sum(i > j for i, j in combinations(action, 2)) % 2
        triple = tuple(action[i] for i in (8, 0, 1))
        assert triple not in triple_lookup
        triple_lookup[triple] = inverse
    assert len(triple_lookup) == 9*8*7
    changes = Counter()
    for q in Q:
        mask = 0
        for i, g in enumerate(lifts):
            qg = mm(q, g)
            if qg != mm(g, q):
                assert qg == mm(alternate[i], q)
                mask |= 1 << i
        changes[mask] += 1
    assert changes == Counter({i: 2 for i in range(512) if not i.bit_count() % 2})
    assert {conjugate(g, e) for g in (r, mm(r, l))} == {b}
    assert word(A[1], D[1], A[1], D[1]) == e != mm(e, l)
    print("nine lifts generate Q, ordered product l exponent", int(total == l))
    print("projective actions", len(triple_lookup), "even sign patterns", len(changes), "kernel 2")
    return lifts, alternate, triple_lookup


def check_apartment(rows, r, s, J, K):
    A, B, C, D, E, L = rows
    b, e, l = B[1], E[1], L[1]
    p = [l]
    for _ in range(5):
        p.append(conjugate(r, conjugate(s, p[-1])))
    assert len(set(p)) == 6 and p[1] == b and p[5] == e
    for i, x in enumerate(p):
        assert conjugate(r, x) == p[-i % 6]
        assert conjugate(s, x) == p[(-1-i) % 6]
        assert mm(K[2], x) == mm(x, K[2])
        assert mm(x, p[i-1]) == mm(p[i-1], x)
        g, h = p[i-1], p[(i+1) % 6]
        assert word(g, h, g, h) == x
        q = mm(x, p[(i+3) % 6])
        assert word(q, q, q) == ONE != q
    assert all(mm(g, p[3]) == mm(p[3], g) for g in J.values())
    assert conjugate(mm(l, r), p[3]) != p[3]
    assert all(mm(g, p[3]) == mm(p[3], g) for g in A)
    print("apartment points 6, opposite products order 3, J centralizes p3")
    print("controls rejected: r*l at opposite point, e*l in forced AD pairing")
    return tuple(p)


def point_orbit(gens, l):
    points = [l]
    labels = {l: 0}
    # transporters and inverse transporters for the Schreier test
    transport = [(ONE, ONE)]
    action = [[] for g in gens]
    for i, u in enumerate(points):
        for motion, g in zip(action, gens):
            v = conjugate(g, u)
            if v not in labels:
                labels[v] = len(points)
                points.append(v)
                forward, back = transport[i]
                transport.append((mm(g, forward), mm(back, g)))
                assert len(points) <= 819
            motion.append(labels[v])
    assert len(points) == 819
    assert all(m[m[i]] == i for m in action for i in range(819))
    return points, labels, action, transport


def stabilizer_check(gens, action, transport, lifts, alternate, lookup, Q):
    # For every transition, use three marked indices to read off j in h=qj.
    pair = {x: i for line in (lifts, alternate) for i, x in enumerate(line)}
    assert len(pair) == 18
    marks = (lifts[8], lifts[0], lifts[1])
    tests = 0
    for g, motion in zip(gens, action):
        for source, target in enumerate(motion):
            f, f_inv = transport[source]
            t, t_inv = transport[target]
            h = word(t_inv, g, f)
            h_inv = word(f_inv, g, t)
            assert mm(h, h_inv) == ONE
            triple = tuple(pair[conjugate(h, m, h_inv)] for m in marks)
            assert mm(h, lookup[triple]) in Q
            tests += 1
    order = len(transport)*len(Q)*len(lookup)
    assert tests == 4914 and order == 211341312
    print("Schreier transitions", tests, "all residuals in QJ, independent order", order)


def orbit_indices(start, moves, bound, unordered=False):
    todo = [start]
    labels = {start: 0}
    for item in todo:
        for move in moves:
            target = tuple(move[i] for i in item)
            if unordered:
                target = tuple(sorted(target))
            if target not in labels:
                labels[target] = len(todo)
                todo.append(target)
                assert len(todo) <= bound
    assert len(todo) == bound
    return todo


def distances(adj, source):
    d = {source: 0}
    queue = deque([source])
    paths = Counter({source: 1})
    while queue:
        v = queue.popleft()
        for w in adj[v]:
            if w not in d:
                d[w] = 1+d[v]
                queue.append(w)
            if d[w] == 1+d[v]:
                paths[w] += paths[v]
    assert len(d) == len(adj) and max(d.values()) == 6
    assert all(paths[i] == (len(adj[i]) if h == 6 else 1) for i, h in d.items())
    layers = Counter(d.values())
    return tuple(layers[i] for i in range(7))


def incidence_check(points, labels, moves, p):
    l, e = p[0], p[-1]
    chamber = tuple(sorted((labels[l], labels[e], labels[mm(l, e)])))
    lines = orbit_indices(chamber, moves, 2457, unordered=True)
    adj = [set() for i in range(len(points) + len(lines))]
    for line, (a, b, c) in enumerate(lines, len(points)):
        assert mm(points[a], points[b]) == points[c]
        for pt in (a, b, c):
            adj[pt].add(line)
            adj[line].add(pt)
    assert all(len(a) == (9 if i < 819 else 3) for i, a in enumerate(adj))
    assert distances(adj, 0) == (1, 9, 18, 144, 288, 2304, 512)
    assert distances(adj, 819) == (1, 3, 24, 48, 384, 768, 2048)
    panel = tuple(labels[x] for x in p)
    assert all(len(adj[panel[i-1]] & adj[panel[i]]) == 1 for i in range(6))
    assert all(tuple(sorted(m[i] for i in chamber)) == chamber and m[0] == 0
               for m in moves[:-2])
    apartments = orbit_indices(panel, moves[:-2], 4096)
    assert len({frozenset(a) for a in apartments}) == 4096
    print("point and line orbits", len(points), len(lines), "diameter 6, girth 12")
    print("positive orbit of apartments through the chamber", len(apartments))


def main():
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python -B check.py [TeX file with both tables]")
    matrices = integral_checks(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
    check_field()
    ordinary_nodes()
    rows = make_letters(matrices)
    r, s, J, Y, K = reflections(matrices, rows)
    table = ordered_products(rows)
    pairings(rows, table)
    Q, positive = subgroups(rows, table, r, s, J, Y, K)
    lifts, alternate, lookup = check_lifts(rows, Q, J, r)
    p = check_apartment(rows, r, s, J, K)
    gens = positive + [r, s]
    points, labels, motion, transport = point_orbit(gens, p[0])
    stabilizer_check(gens, motion, transport, lifts, alternate, lookup, Q)
    incidence_check(points, labels, motion, p)
    print("all checks passed")


if __name__ == "__main__":
    main()
