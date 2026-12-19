"""Independent finite example for T19/08--09. See Hexagon.md.

Run with ordinary Python 3, with assertions enabled. No inputs or imports
from the project. The test is not a recognition algorithm for unknown G.
"""

from collections import Counter
from functools import lru_cache
from itertools import product


if not __debug__:
    raise RuntimeError("Run without -O")


def orbit(seed, moves):
    seen = {seed}
    queue = [seed]
    for x in queue:
        for y in moves(x):
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return queue


# F_8 = F_2[u]/(u^3+u+1), encoded by low-to-high bits, u = 2.
# An 8 by 8 matrix is a tuple of rows. One field entry per byte.
M1 = int.from_bytes([1] * 8, "little")
I = tuple(1 << (8 * i) for i in range(8))


def double(v):
    return ((v << 1) & (6 * M1)) ^ (3 * ((v >> 2) & M1))


@lru_cache(maxsize=32768)
def multiples(v):
    b = double(v)
    c = double(b)
    return (0, v, b, v ^ b, c, v ^ c, b ^ c, v ^ b ^ c)


def gf(a, b):
    return multiples(a)[b]


def sq(a):
    return gf(a, a)


def tr(a):
    return a ^ sq(a) ^ sq(sq(a))


@lru_cache(maxsize=32768)
def entries(v):
    return tuple((i, a) for i, a in enumerate(v.to_bytes(8, "little")) if a)


def mul(x, y):
    scales = tuple(multiples(v) for v in y)
    result = []
    for v in x:
        out = 0
        for j, a in entries(v):
            out ^= scales[j][a]
        result.append(out)
    return tuple(result)


def word(*matrices):
    result = I
    for x in matrices:
        result = mul(result, x)
    return result


def conj(g, x):
    """Conjugate x by an involution g."""
    return mul(mul(g, x), g)


def order(x):
    y = I
    for n in range(1, 33):
        y = mul(y, x)
        if y == I:
            return n
    raise ValueError("Order outside the test range")


def group(gens):
    return set(orbit(I, lambda x: (mul(x, g) for g in gens)))


def collect(*groups):
    output = {I}
    for values in groups:
        following = {mul(x, y) for x in output for y in values}
        assert len(following) == len(output) * len(values)
        output = following
    return output


def involutions(values):
    return {x for x in values if x != I and mul(x, x) == I}


# Rebuild the three eight-weight blocks, in positions carried into one
# another by diagram triality. The signed simple arrows and graph cycle are
# from the 24-weight definition in cfsg-v2.0.0, section 23.
nodes = range(4)
cartan = ((2, 0, -1, 0), (0, 2, -1, 0),
          (-1, -1, 2, -1), (0, 0, -1, 2))
unit = tuple(tuple(int(i == j) for j in nodes) for i in nodes)


def rotate(v):
    return (v[1], v[3], v[2], v[0])


def add(v, c, w):
    return tuple(x + c*y for x, y in zip(v, w))


def shift(a):
    return tuple(sum(a[i]*cartan[i][j] for i in nodes) for j in nodes)


def neighbours(w):
    return (add(w, -w[i], cartan[i]) for i in nodes)


def reflect(a, i):
    return add(a, -shift(a)[i], unit[i])


blocks = [tuple(orbit(unit[3], neighbours))]
for leg in (1, 0):
    block = tuple(map(rotate, blocks[-1]))
    assert set(block) == set(orbit(unit[leg], neighbours))
    blocks.append(block)
assert [len(b) for b in blocks] == [8, 8, 8]
assert len(set().union(*blocks)) == 24
roots = orbit(unit[3], lambda a: (reflect(a, i) for i in nodes))
assert len(roots) == 24


def letter(block, root, t):
    w = shift(root)
    rows = list(I)
    for j, v in enumerate(block):
        target = add(v, 1, w)
        if root in unit:
            assert (target in block) == (v[unit.index(root)] == -1)
        if target in block:
            rows[block.index(target)] ^= t << (8*j)
    return tuple(rows)


for block in blocks:
    for i in nodes:
        pos = letter(block, unit[i], 1)
        neg = letter(block, tuple(-x for x in unit[i]), 1)
        sw = word(pos, neg, pos)
        assert mul(sw, sw) == I
        for root in roots:
            assert conj(sw, letter(block, root, 1)) == letter(block, reflect(root, i), 1)


def folded(block, root, t, power=sq):
    x = letter(block, root, t)
    if rotate(root) == root:
        assert t in (0, 1)
        return x
    return word(x, letter(block, rotate(root), power(t)),
                letter(block, rotate(rotate(root)), power(power(t))))


def frobenius(x):
    return tuple(sum(sq(a) << (8*j) for j, a in entries(v)) for v in x)


def fixed(triple):
    return all(frobenius(triple[i]) == triple[(i+1) % 3] for i in range(3))


reps = (unit[3], unit[2], (0, 0, 1, 1), (1, 0, 1, 1),
        (1, 1, 1, 1), (1, 1, 2, 1))
assert set(reps) <= set(roots)
for a in reps:
    for t in range(2 if rotate(a) == a else 8):
        assert fixed([folded(w, a, t) for w in blocks])
assert not fixed([folded(w, reps[0], 2, lambda x: sq(sq(x))) for w in blocks])


def families(w):
    return tuple(tuple(folded(w, a, t) for t in range(2 if rotate(a) == a else 8))
                 for a in reps)


def reflected(w, i):
    a = unit[i]
    p = folded(w, a, 1)
    m = folded(w, tuple(-x for x in a), 1)
    return word(p, m, p)


for block in blocks:
    A, B, C, D, E, L = families(block)
    b, e, z = B[1], E[1], L[1]
    r, s = reflected(block, 3), reflected(block, 2)
    assert (order(r), order(s), order(mul(r, s))) == (2, 2, 6)
    assert conj(r, b) == e and conj(r, z) == z and conj(s, z) == e
    assert {conj(r, x) for x in C} == set(D)
    assert {conj(s, x) for x in C} == set(A)
    assert all(conj(s, x) == x for x in D)
    assert word(b, e, b, e) == z
    EL = collect(E, L)
    for a, d in product(range(8), repeat=2):
        t = tr(gf(a, sq(sq(d))))
        assert word(A[a], D[d], A[a], D[d]) == E[t]
        assert word(C[a], D[d], C[a], D[d]) == L[t]
        v = gf(a, sq(sq(d))) ^ gf(sq(sq(a)), d)
        assert word(D[v], A[a], C[d], A[a], C[d]) in EL
    assert word(A[1], D[1], A[1], D[1]) != mul(e, z)

print("Weights 3 x 8, roots 24, twists, reflections and both trace pairings pass")

# Now use only the block through the third node.
A, B, C, D, E, L = families(blocks[0])
b, e, z = B[1], E[1], L[1]
r, s = reflected(blocks[0], 3), reflected(blocks[0], 2)
K = set()
for a in range(1, 8):
    inv = next(h for h in range(1, 8) if gf(a, h) == 1)
    K.add(word(A[a], r, A[inv], r, A[a], r))
assert len(K) == 7
assert all(word(k, r, k, r) == I and conj(s, k) == k for k in K)
J = group([A[1], A[2], A[4], r])
P = group([b, s, min(K - {I})])
Q = collect(B, C, D, E, L)
S = collect(A, C, D, E, L)
T = collect(A, Q)
V = collect(E, L)
W = S & Q
X = {conj(s, x) for x in W}
core = W & X
assert (len(J), len(P), len(Q), len(S), len(T)) == (504, 42, 512, 2048, 4096)
assert (len(W), len(X), len(core)) == (256, 256, 32)
assert core == collect(D, V)
assert S == collect(A, W)
assert set(A) <= X
assert K <= J and P & S == {I} and Q & J == {I}
k = min(K - {I})
# Check directly that the products used below are subgroups with unique
# coordinates, by testing generators for closure and normalization.
qgens = [b, e, z] + [Y[i] for Y in (C, D) for i in (1, 2, 4)]
sgens = [e, z] + [Y[i] for Y in (A, C, D) for i in (1, 2, 4)]
assert group(qgens) == Q and group(sgens) == S
for g in (r, A[1], A[2], A[4]):
    assert all(conj(g, x) in Q for x in qgens)
for g in (s, b):
    assert all(conj(g, x) in S for x in sgens)
kinv = word(*([k]*6))
assert all(word(k, x, kinv) in S for x in sgens)
assert order(k) == 7 and frobenius(k) == mul(k, k)
assert {x for x in S if mul(k, x) == mul(x, k)} == V
print("Q 512, S 2048, T 4096, E 32, C_S(K) 4, J 504, K x S3 42")

# Compute the orbit of z, and then the lines by conjugating V.
generators = [A[1], A[2], A[4], b, r, s]
points = orbit(z, lambda p: (conj(g, p) for g in generators))
longs = set(points)
n = len(points)
assert n == 819
num = {p: i for i, p in enumerate(points)}


def action(g):
    image = [num[conj(g, p)] for p in points]
    assert len(set(image)) == n
    return image


def act(h, path):
    return tuple(h[x] for x in path)


def on_line(h, line):
    return tuple(sorted(act(h, line)))


moves = [action(g) for g in generators]
base = tuple(sorted(num[p] for p in (V - {I})))
lines = orbit(base, lambda l: (on_line(h, l) for h in moves))
assert len(lines) == 2457
line_id = {l: n+i for i, l in enumerate(lines)}
graph = [[] for _ in range(n + len(lines))]
through = {}
for line in lines:
    i = line_id[line]
    for p in line:
        graph[i].append(p)
        graph[p].append(i)
        for q in line:
            if p != q:
                assert (p, q) not in through
                through[p, q] = i
    p, q, u = line
    assert mul(points[p], points[q]) == points[u]
assert [len(x) for x in graph] == [9]*n + [3]*len(lines)


def breadth(root):
    dist = [-1]*len(graph)
    ways = [0]*len(graph)
    dist[root] = 0
    ways[root] = 1
    queue = [root]
    for v in queue:
        for w in graph[v]:
            if dist[w] == -1:
                dist[w] = dist[v]+1
                queue.append(w)
            if dist[w] == dist[v]+1:
                ways[w] += ways[v]
    assert len(queue) == len(graph) and max(dist) == 6
    assert all(c == (len(graph[i]) if dist[i] == 6 else 1)
               for i, c in enumerate(ways))
    return dist


dz, dv = breadth(0), breadth(n)
point_layers = [dz.count(i) for i in range(7)]
line_layers = [dv.count(i) for i in range(7)]
assert point_layers == [1, 9, 18, 144, 288, 2304, 512]
assert line_layers == [1, 3, 24, 48, 384, 768, 2048]
assert all(order(mul(z, y)) == {0: 1, 2: 2, 4: 4, 6: 3}[dz[i]]
           for i, y in enumerate(points))

# Visit every ordered path of three point steps starting at z. Record the
# first line at each destination independently of the shortest-path counts.
first = Counter()
for (zero, j), h in through.items():
    if zero:
        continue
    for h2 in graph[j]:
        if h2 == h:
            continue
        for l in graph[h2]:
            if l == j:
                continue
            assert word(z, points[l], z, points[l]) == points[j]
            for h3 in graph[l]:
                if h3 == h2:
                    continue
                for d in graph[h3]:
                    if d != l:
                        assert dz[d] == 6
                        first[h, d] += 1
assert len(first) == 4608 and set(first.values()) == {1}
print("Incidence layers from z", point_layers)
print("Incidence layers from V", line_layers)
print("4608 paths, each ordered (first line, opposite point) once")

# Check the entire orbit of apartments under positive generators.
R, H = moves[-2:]
ap = [0]
for _ in range(5):
    ap.append(R[H[ap[-1]]])
ap = tuple(ap)
assert len(set(ap)) == 6
assert through[ap[0], ap[-1]] == n
assert all(R[ap[i]] == ap[-i] and H[ap[i]] == ap[-i-1] for i in range(6))
assert all(mul(points[i], k) == mul(k, points[i]) for i in ap)
assert dz[ap[3]] == 6
opposite = points[ap[3]]
assert {g for g in Q if mul(g, opposite) == mul(opposite, g)} == {I}
bad = mul(z, r)
assert order(bad) == 2 and conj(bad, opposite) != opposite
positive = [A[i] for i in (1, 2, 4)] + [b, e, z]
positive.extend(Y[i] for Y in (C, D) for i in (1, 2, 4))
assert group(positive) == T
tmoves = [action(g) for g in positive]
apartments = orbit(ap, lambda path: (act(f, path) for f in tmoves))
assert len(apartments) == 4096
extensions = set()
for p in apartments:
    assert p[0] == 0 and through[p[0], p[-1]] == n
    assert len({through[p[i-1], p[i]] for i in range(6)}) == 6
    extensions.add((p[-1], p[-2], p[-3], through[p[-3], p[-4]]))
assert len(extensions) == 4096
print("4096 apartments, 4096 distinct seven-edge extensions, opposite Q kernel 1")

# Involutions in C from Q and the cosets of the involutions of J.
def commute(x, y):
    return mul(x, y) == mul(y, x)


qiq, jij = involutions(Q), involutions(J)
assert len(jij) == 63 and len(qiq) == 1 + 18 + 252
outside = set()
for j in jij:
    invs = involutions(mul(q, j) for q in Q)
    assert len(invs) == 32
    assert sum(commute(j, q) for q in Q) == 16
    outside.update(invs)
assert len(outside) == 2016 and not outside & longs
xlist = qiq & longs
ylist = qiq - longs
assert len(xlist) == 19 and len(ylist) == 252
t = D[1]
assert t in core - V and t in ylist
assert sum(mul(t, j) in (mul(j, t), word(j, t, z)) for j in J) == 4
assert {mul(q, z) for q in xlist - {z}} == xlist - {z}


def pairs(xs, ys, w):
    result = Counter()
    for x in xs:
        for y in ys:
            g = mul(x, y)
            m = order(g)
            assert m % 2 == 0
            if word(*([g] * (m//2))) == w:
                result[m] += 1
    return dict(sorted(result.items()))


zq = pairs(xlist, ylist, z)
zo = pairs(xlist, outside, z)
assert zq == {4: 2016} and zo == {8: 32256}
az = sum(zq.values()) + sum(zo.values())
print("Involutions in C 1+18+252+2016, z counts by product order", zq, zo)

# Count inside M from its normal forms; no assumption on full C_G(t).
# Directly test commutation of t with each of the 86016 products.
morder = len(S) * len(P)
assert morder == 86016
central = {g for g in (mul(u, v) for u in S for v in P) if commute(g, t)}
assert len(central) == 3072
assert sum(commute(t, g) for g in S) == 512
assert sum(commute(t, g) for g in T) == 1024
invs = involutions(central)
xl = invs & longs
yl = invs - longs
assert len(xl) == 27 and xl & V == V - {I}
t0, t1 = pairs(xl & V, yl, t), pairs(xl - V, yl, t)
assert t0 == {2: 3} and t1 == {2: 24, 6: 384}
at = sum(t0.values()) + sum(t1.values())
index, rem = divmod(az * len(central) + at * len(Q) * len(J), len(Q) * len(J))
assert rem == 0
assert (az, at, index) == (34272, 411, n)
print("C_M(t) 3072, long involutions 27, t counts by product order", t0, t1)
print("a(z), a(t), predicted index, order", az, at, index, n * len(Q) * len(J))
print("Rejected reversed twist, altered trace target and opposite-moving lift")
