"""Build the D4 integral tables, the trilinear tensor, and the Weyl action.

All generators are built from the node and reflection rules. The table in
the TeX fragment and a fingerprint in the catalogue are comparison targets.
"""
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import re


if not __debug__:
    raise RuntimeError("Checks require assertions. Run Python without -O.")

NODES = range(4)
LEGS = (3, 1, 0)
CYCLE = (3, 0, 2, 1)
CARTAN = tuple(tuple(2 if i == j else -int(2 in (i, j))
                     for j in NODES) for i in NODES)
DIMS = range(24)
OM = range(8)
SEEDS = tuple(tuple(int(i == k) for i in NODES) for k in NODES)
UNIT = {(i, i): 1 for i in DIMS}
FINGERPRINT = "8bb1537c0e0cd8d2c63509e8862c76d71c86c28303a94e9c336ef89c7ddda738"


def add(x, y, scale=1):
    return tuple(a + scale*b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def cycle(x):
    return tuple(x[CYCLE.index(i)] for i in NODES)


def reflect(w, i):
    return add(w, CARTAN[i], -w[i])


def orbit(start):
    queue = [SEEDS[start]]
    for v in queue:
        for j in NODES:
            image = reflect(v, j)
            if image not in queue:
                queue.append(image)
                assert len(queue) <= 8
    assert len(queue) == 8
    return tuple(queue)


BLOCKS = tuple(orbit(start) for start in LEGS)
WEIGHTS = sum(BLOCKS, ())
GRAPH = tuple(WEIGHTS.index(cycle(w)) for w in WEIGHTS)
# Eight labels in first-block order, with a negative integer denoting
# the negative of a basis vector of Euclidean four-space.
AXES = (1, 2, 3, -4, 4, -3, -2, -1)
ALPHAS = ((0, 0, 1, 1), (0, 0, 1, -1),
          (0, 1, -1, 0), (1, -1, 0, 0))


def arrow(j, sign):
    return {(WEIGHTS.index(add(w, CARTAN[j], sign)), col): 1
            for col, w in enumerate(WEIGHTS) if w[j] == -sign}


N = {(i, s): arrow(i, s) for i in NODES for s in (1, -1)}


def matadd(A, B, scalar=1):
    T = A.copy()
    for k, x in B.items():
        T[k] = T.get(k, 0) + scalar*x
    return {k: x for k, x in T.items() if x}


def matmul(A, B):
    T = {}
    for (i, j), a in A.items():
        for (h, k), b in B.items():
            if j == h:
                T[i, k] = T.get((i, k), 0) + a*b
    return {k: x for k, x in T.items() if x}


def signed_reflection(i):
    X = matadd(UNIT, N[i, 1])
    Y = matadd(UNIT, N[i, -1], -1)
    return matmul(matmul(X, Y), X)


def permprod(p, q):
    return tuple(p[v] for v in q)


def perm_from_monomial(A):
    cols = {j: i for i, j in A}
    assert len(A) == len(cols) == len(set(cols.values())) == 24
    assert all(abs(x) == 1 for x in A.values())
    return tuple(cols[j] for j in DIMS)


SW = tuple(signed_reflection(i) for i in NODES)
W = tuple(map(perm_from_monomial, SW))
RSTAR = permprod(W[0], permprod(W[1], W[3]))
SSTAR = W[2]


def matrix_fingerprint():
    # Record in the catalogue's sorted-weight order rather than BFS order.
    ordered = sorted(WEIGHTS)
    labels = {w: i for i, w in enumerate(ordered)}
    numbering = [labels[w] for w in WEIGHTS]
    coefficients = [(j, s, 1, sorted((numbering[i], numbering[k], a)
                                       for (i, k), a in N[j, s].items()))
                    for j, s in sorted(N)]
    diagram = [labels[cycle(w)] for w in ordered]
    data = ordered, coefficients, diagram, [1]*24
    return sha256(repr(data).encode("ascii")).hexdigest()


def quad_defect(moves):
    # Coefficients of t and t^2 after substituting v + t*N*v.
    defects = Counter()
    source = dict(moves)
    for base in (0, 8, 16):
        for m in NODES:
            i, j = base+m, base+7-m
            for r, s in product((0, 1), repeat=2):
                if not (r+s) or (r and i not in source) or (s and j not in source):
                    continue
                a = source[i] if r else i
                b = source[j] if s else j
                defects[r+s, min(a, b), max(a, b)] += (-1)**(m+1)
    return {k: v for k, v in defects.items() if v}


def det4(M):
    total = 0
    for p in permutations(NODES):
        sign = (-1)**sum(p[i] > p[j] for i in NODES for j in range(i+1, 4))
        for i, j in enumerate(p):
            sign *= M[i][j]
        total += sign
    return total


def check_weights():
    assert len(set(WEIGHTS)) == 24
    assert all(abs(c) <= 1 for w in WEIGHTS for c in w)
    assert all(block[7-i] == neg(block[i]) for block in BLOCKS for i in OM)
    assert abs(det4(ALPHAS)) == 2 and det4(CARTAN) == 4
    for i, axe in enumerate(AXES):
        assert BLOCKS[0][i] == tuple(a[abs(axe)-1]*(1 if axe > 0 else -1)
                                     for a in ALPHAS)
    assert permprod(GRAPH, permprod(GRAPH, GRAPH)) == tuple(DIMS)
    assert GRAPH != tuple(DIMS)
    for (j, s), A in N.items():
        assert len(A) == 6 and all(i//8 == k//8 for i, k in A)
        assert [sum(i//8 == b for i, k in A) for b in range(3)] == [2]*3
        assert not matmul(A, A) and not quad_defect(A.keys())
        assert {(GRAPH[i], GRAPH[k]): a for (i, k), a in A.items()} == N[CYCLE[j], s]
    for i, j in product(NODES, repeat=2):
        A, B = N[i, 1], N[j, -1]
        assert matadd(matmul(A, B), matmul(B, A), -1) == {
            (k, k): v[i] for k, v in enumerate(WEIGHTS) if i == j and v[i]}
        assert all(WEIGHTS[W[i][k]] == reflect(v, i) for k, v in enumerate(WEIGHTS))
    assert matrix_fingerprint() == FINGERPRINT
    print("weights 3*8, signed letters 8*6 arrows, graph 3>1>0>3")
    print("sorted table sha256", FINGERPRINT)
    print("signed node brackets 16, integral quadratic forms 3, absolute determinants 2,4")


def tex_table(file):
    text = file.read_text(encoding="utf8")
    coeff = {}
    for row, *pairs in re.findall(r"^\s*(\d)&([+-]\d\d)&([+-]\d\d)&([+-]\d\d)&([+-]\d\d)",
                                  text, re.M):
        for p in pairs:
            key = int(row), int(p[1]), int(p[2])
            assert key not in coeff
            coeff[key] = 1 if p[0] == "+" else -1
    pairrows = re.findall(r"^\s*([310])\s*&(\d\d,\d\d)&(\d\d,\d\d)&(\d\d,\d\d)&(\d\d,\d\d)",
                          text, re.M)
    assert len(pairrows) == 3 and tuple(int(r[0]) for r in pairrows) == LEGS
    for b, row in enumerate(pairrows):
        for i, pairs in enumerate(row[1:]):
            p = list(OM)
            for pair in pairs.split(","):
                u, v = map(int, pair)
                p[u], p[v] = v, u
            assert tuple(8*b+j for j in p) == W[i][8*b:8*b+8]
    return coeff


def tensor_defect(table, A):
    # Direct expansion on every basis triple and every nonconstant degree.
    image = [{col % 8: row % 8 for row, col in A if row//8 == block}
             for block in range(3)]
    defects = {}
    for x in product(OM, repeat=3):
        terms = [0]*4
        for mask in range(1, 8):
            y = tuple(image[b].get(j, -1) if mask & (1 << b) else j
                      for b, j in enumerate(x))
            terms[mask.bit_count()] += table.get(y, 0)
        if any(terms):
            defects[x] = terms
    return defects


def check_tensor(file):
    table = tex_table(file)
    zero = {t for t in product(OM, repeat=3)
            if all(sum(block[v][j] for block, v in zip(BLOCKS, t)) == 0 for j in NODES)}
    assert len(zero) == 32 and zero == set(table)
    # Generate all coefficients from one positive entry and the four
    # simultaneous reflections. Revisiting a triple tests path consistency.
    queue = [(0, 4, 7)]
    constructed = {queue[0]: 1}
    for t in queue:
        for w in W:
            image = tuple(w[8*b+j] % 8 for b, j in enumerate(t))
            if image == t:
                continue
            if image not in constructed:
                assert image in zero
                constructed[image] = -constructed[t]
                queue.append(image)
            assert constructed[image] == -constructed[t]
    assert constructed == table
    assert all(not tensor_defect(table, A) for A in N.values())
    edges = {(j, k) for i, j, k in table}
    assert len(edges) == 32
    nbr = [{k for j, k in edges if j == v} for v in OM]
    assert all(nbr[0] & nbr[v] for v in range(1, 7)) and nbr[1] & nbr[7]
    for side in (1, 2):
        supports = [{x[side] for x in table if x[0] == i} for i in OM]
        assert all(len(s) == 4 for s in supports)
        signature = [frozenset(i for i in OM if v in supports[i]) for v in OM]
        assert len(set(signature)) == 8 and all(len(s) == 4 for s in signature)
        if side == 1:
            assert not any(0 in supports[i] for i in range(4))
            assert set.union(*(supports[i] for i in (7, 1, 2, 3))) == set(OM)
    bad = table.copy()
    bad[0, 4, 7] *= -1
    assert any(tensor_defect(bad, A) for A in N.values())
    smaller = dict(list(N[3, 1].items())[1:])
    assert quad_defect(smaller.keys()) and tensor_defect(table, smaller)
    print("tensor 32 coefficients, 12 reflections, 8*512*3 integral degree checks")
    print("radicals 8+8 distinct signatures, connected pairs 32, single switch excluded")
    print("controls rejected: flipped integral sign, deleted node arrow")
    return table


def shift(a):
    return tuple(sum(a[i]*CARTAN[i][j] for i in NODES) for j in NODES)


def rootreflect(a, i):
    return add(a, SEEDS[i], -shift(a)[i])


def same_signed(A, B):
    return A == B or A == {p: -x for p, x in B.items()}


def make_roots():
    matrices = {a: N[i, 1] for i, a in enumerate(SEEDS)}
    queue = list(matrices)
    for a in queue:
        for i, w in enumerate(SW):
            b = rootreflect(a, i)
            inv = {(k, j): x for (j, k), x in w.items()}
            image = matmul(matmul(w, matrices[a]), inv)
            if b in matrices:
                assert same_signed(matrices[b], image)
            else:
                queue.append(b)
                matrices[b] = image
                assert len(queue) <= 24
    assert len(matrices) == 24
    return matrices


def check_roots(matrices):
    for i in NODES:
        assert same_signed(matrices[neg(SEEDS[i])], N[i, -1])
    for a, M in matrices.items():
        assert min(a) >= 0 or max(a) <= 0
        assert len(M) == 6 and not matmul(M, M)
        assert all(add(WEIGHTS[k], shift(a)) == WEIGHTS[j] and abs(x) == 1
                   for (j, k), x in M.items())
        assert {(GRAPH[i], GRAPH[j]) for i, j in M} == set(matrices[cycle(a)])
        arrow_set = {(AXES[i], AXES[j]) for i, j in M if i < 8}
        displacement = tuple(sum(a[j]*ALPHAS[j][i] for j in NODES) for i in NODES)
        ends = [(i+1)*t for i, t in enumerate(displacement) if t]
        assert len(ends) == 2
        u, v = ends
        assert arrow_set == {(u, -v), (v, -u)}
    counts = Counter()
    for a, b in product(matrices, repeat=2):
        if a == b or a == neg(b):
            continue
        A, B = matrices[a], matrices[b]
        AB, BA = matmul(A, B), matmul(B, A)
        assert not matmul(AB, A) and not matmul(BA, B)
        bracket = matadd(AB, BA, -1)
        c = add(a, b)
        assert same_signed(bracket, matrices.get(c, {}))
        counts[bool(bracket)] += 1
        if b in (cycle(a), cycle(cycle(a))):
            assert not bracket
    assert sum(counts.values()) == 528
    print("ordinary roots 24, conjugation edges 96, projected two-arrow groups 24")
    print("ordinary nonopposite brackets", sum(counts.values()), "nonzero", counts[True])


def tensor_rank(table, perm):
    # B^t M_{perm(i)} = M_i D with 128 scalar unknowns (B,D).
    # Binary coefficients give the same rank over every field of characteristic 2.
    left = {(i, k): j for i, j, k in table}
    right = {(i, j): k for i, j, k in table}
    pivots = {}
    for i, j, k in product(OM, repeat=3):
        row = 0
        if (perm[i], k) in left:
            row ^= 1 << (8*left[perm[i], k]+j)
        if (i, j) in right:
            row ^= 1 << (64+8*right[i, j]+k)
        while row:
            p = row.bit_length()-1
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]
    return len(pivots)


def perm_closure(gens):
    queue = [tuple(DIMS)]
    seen = set(queue)
    for v in queue:
        for g in gens:
            t = permprod(g, v)
            if t not in seen:
                queue.append(t)
                seen.add(t)
                assert len(seen) <= 192
    return seen


def check_weyl(matrices, table):
    roots = tuple(matrices)
    actions = {tuple(DIMS): roots}
    todo = list(actions)
    for p in todo:
        for i, w in enumerate(W):
            q = permprod(w, p)
            images = tuple(rootreflect(a, i) for a in actions[p])
            if q not in actions:
                todo.append(q)
                actions[q] = images
                assert len(todo) <= 192
            assert actions[q] == images
    assert len(actions) == len(set(actions.values())) == 192
    assert tuple(map(neg, roots)) in actions.values()
    fixed = {p for p in actions if permprod(GRAPH, p) == permprod(p, GRAPH)}
    assert len(fixed) == 12 and fixed == perm_closure((RSTAR, SSTAR))
    assert len(perm_closure((permprod(RSTAR, SSTAR),))) == 6
    sizes = []
    for p, images in actions.items():
        inv = {a for a, b in zip(roots, images) if min(a) >= 0 and max(b) <= 0}
        assert bool(inv) == (p != tuple(DIMS))
        if p in fixed:
            assert {cycle(a) for a in inv} == inv
            sizes.append(2**len(inv))  # 2 for a singleton, 8 for a triple
    order = 7*4096*sum(sizes)
    assert order == 211341312
    print("Weyl 192, fixed 12, fixed left-factor sizes", *sorted(sizes))
    print("fixed cell count", sum(sizes), "group order", order)
    even = {p[:8] for p in actions}
    switch = (7, 1, 2, 3, 4, 5, 6, 0)
    odd = {permprod(switch, p) for p in even}
    assert len(even) == len(odd) == 192 and even.isdisjoint(odd)
    assert all(tensor_rank(table, p) == 127 for p in even)
    assert all(tensor_rank(table, p) == 128 for p in odd)
    print("tensor systems rank 127 for 192 even permutations, rank 128 for 192 odd")


def integral_checks(tex=None):
    check_weights()
    table = check_tensor(tex or Path(__file__).with_name("projection-direct.tex"))
    matrices = make_roots()
    check_roots(matrices)
    check_weyl(matrices, table)
    return matrices


if __name__ == "__main__":
    integral_checks()
