"""Finite checks for M22 and the specified central word. See Edition.md."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")

# CFSG/Sporadic/Recognition/M22MultiplierInputs, on points 0 through 21.
I = tuple(range(22))
A = (12,7,15,11,4,21,16,1,9,8,13,3,0,10,14,2,6,17,18,19,20,5)
B = (21,17,20,12,11,10,14,13,8,7,6,4,1,19,5,15,18,3,16,9,0,2)
Bi = (20,12,21,17,11,14,10,9,8,19,5,4,3,7,6,15,18,1,16,13,2,0)


def mul(x, y):
    return tuple(x[j] for j in y)


def inv(x):
    return tuple(x.index(j) for j in I)


def conj(x, y):
    return mul(mul(x, y), inv(x))


def word(a, b, w):
    letters = {1:a, -1:inv(a), 2:b, -2:inv(b)}
    t = I
    for j in w:
        t = mul(t, letters[j])
    return t


def comm(u, v):
    return u + v + [-i for i in reversed(u)] + [-i for i in reversed(v)]


R = [[1,1,1,1,2,-1,2,-1,2], [1,1,2,-1,-2,1,2,2,-1,-2],
     [2]*11, [1]*5, [1,-2]*3, [1,2,2]*5]
cx = comm([-2,-1,2], [-1]) + comm([1,2], [1,1,-2])
wu, wv = [1,-2,-2], [-1,-1,-2,-1,2]
cy = comm(wu, wv)
wx = [1,2,2,1,2,1,-2,1,2,2,1,2,1,2,1,-2,1,2,1,-2,1,-2]
wy = [1,2,1,-2,1,2,1,2,1,2,2,1,2,1,-2,1,-2,1]
ra = [1,2,2,1,1,-2,-2,-1,-2,-2,1,2,2,1,2,-1]
rb = [2,2,1,-2,-2,1,1,2,2,2,1,-2,1,2]

assert inv(A) == A and inv(B) == Bi
x0, y0 = word(A, B, wx), word(A, B, wy)
assert all(word(x0, y0, r) == I for r in R)
assert word(x0, y0, cx) == x0 and word(x0, y0, cy) == y0
assert word(x0, y0, ra) == A and word(x0, y0, rb) == B
assert word(x0, y0, [-1] + R[0][1:]) != I
U, V = word(x0, y0, wu), word(x0, y0, wv)
print("Ten word tests passed. Reversed first letter rejected.")


def coset_bound():
    """Close the six relators on right cosets of <y>. Indices -1,-2 use slots 4,3."""
    parent, edges = [], []

    def new():
        i = len(parent)
        assert i < 175000
        parent.append(i)
        edges.append([None]*5)
        return i

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def equate(i, j):
        todo = [(i, j)]
        for a, b in todo:
            a, b = root(a), root(b)
            if a == b:
                continue
            if a > b:
                a, b = b, a
            parent[b] = a
            for k in (-2, -1, 1, 2):
                if edges[b][k] is None:
                    continue
                if edges[a][k] is None:
                    edges[a][k] = edges[b][k]
                else:
                    todo.append((edges[a][k], edges[b][k]))

    def put(a, k, b):
        assert edges[a][k] is None and edges[b][-k] is None
        edges[a][k] = b
        edges[b][-k] = a

    new()
    put(0, 2, 0)
    i = 0
    while i < len(parent):
        if parent[i] == i:
            for r in R:
                a = b = root(i)
                l, h = 0, len(r)
                while l < h and edges[a][r[l]] is not None:
                    a = root(edges[a][r[l]])
                    l += 1
                while h > l and edges[b][-r[h-1]] is not None:
                    h -= 1
                    b = root(edges[b][-r[h]])
                if h == l:
                    equate(a, b)
                else:
                    for k in r[l:h-1]:
                        w = new()
                        put(a, k, w)
                        a = w
                    k = r[h-1]
                    if edges[b][-k] is not None:
                        equate(a, edges[b][-k])
                    else:
                        put(a, k, b)
        i += 1
    live = [i for i, j in enumerate(parent) if i == j]
    for a in live:
        for k in (-2, -1, 1, 2):
            assert root(edges[root(edges[a][k])][-k]) == a
        for r in R:
            b = a
            for k in r:
                b = root(edges[b][k])
            assert b == a
    print("Right cosets allocated, surviving:", len(parent), len(live))
    assert (len(parent), len(live)) == (174254, 40320)


def orbit(o, generators, action, bound):
    """Transporters from o and generators of the stabilizer of o."""
    queue, T, D = [o], {o:I}, set()
    for a in queue:
        for g in generators:
            b = action(g, a)
            u = mul(g, T[a])
            if b not in T:
                T[b] = u
                queue.append(b)
                assert len(queue) <= bound
            else:
                D.add(mul(inv(T[b]), u))
    return T, sorted(D)


def flag(g, a):
    return tuple(sorted(tuple(sorted((g[i], g[j]))) for i, j in a))


coset_bound()
base = ((0,1),(2,9))
T, P = orbit(base, [A,B], flag, 3465)
assert len(T) == 3465 and len(P) == 128
assert all(flag(g, base) == base for g in P)
assert all(mul(g, h) in P for g in P for h in P)
print("Flag orbit, stabilizer, group:", len(T), len(P), len(T)*len(P))


# Grow index-two steps in P. W gives descending square-free normal words.
G, W = [], {I:()}
while len(W) < len(P):
    g = next(x for x in P if x not in W and mul(x, x) in W
             and all(conj(x, h) in W for h in W))
    k = len(G)
    G.append(g)
    W.update({mul(g, h):(k,) + w for h, w in W.items()})
assert len(G) == 7 and sorted(W) == P
idx = {(i,j):i+j*(j+1)//2 for j in range(7) for i in range(j+1)}
rules = {(i,j):W[mul(G[i], G[j])] for i, j in idx}


def collect(w):
    """Record one central coordinate per replacement."""
    a = [0]*28
    for _ in range(100):
        for k, (i, j) in enumerate(zip(w, w[1:])):
            if i <= j:
                a[idx[i,j]] += 1
                w = w[:k] + rules[i,j] + w[k+2:]
                break
        else:
            return w, tuple(a)
    raise ValueError("collection bound")


C = {}
for x, y in product(P, repeat=2):
    w, c = collect(W[x] + W[y])
    assert w == W[mul(x, y)]
    C[x,y] = c
steps = max(map(sum, C.values()))
assoc = {tuple(a+b-c-d for a, b, c, d in zip(
            C[x,y], C[mul(x,y),z], C[y,z], C[x,mul(y,z)]))
         for x, y, z in product(P, P, G)}
print("Coordinates, maximum replacements, associativity rows:", len(idx), steps, len(assoc))
assert (len(idx), steps, len(assoc)) == (28, 35, 4422)

# P-orbits on the flags X/P. Store d -> t^-1 d t for each intersection.
seen, intersections = set(), []
for point, t in T.items():
    if point in seen:
        continue
    seen.update(flag(h, point) for h in P)
    D = {h:conj(inv(t), h) for h in P if flag(h, point) == point}
    assert all(d in W for d in D.values())
    if t != I and len(D) > 1:
        intersections.append(D)
sizes = [len(d) for d in intersections]
counts = [sizes.count(2**k) for k in range(1, 7)]
assert len(seen) == len(T) and len(sizes) == 42 and counts == [11,13,6,7,3,2]
print("Nontrivial proper intersection counts by size 2 to 64:", *counts)


def twist(d):
    """Coefficients of db + f^t - f, with b(1) = 0."""
    pos = {v:i for i, v in enumerate(x for x in d if x != I)}
    for x, y in product(d, repeat=2):
        r = [0]*len(pos)
        for v, sign in ((x, 1), (y, 1), (mul(x, y), -1)):
            if v != I:
                r[pos[v]] += sign
        yield tuple(r) + tuple(a-b for a, b in zip(C[d[x],d[y]], C[x,y]))


def change():
    """Rows for the effect of changing the seven generator lifts."""
    for (i, j), w in rules.items():
        yield tuple((k == i) + (k == j) - w.count(k) for k in range(7))


def project(rows, n, q):
    """Eliminate first n columns over Z/q, returning residual rows and fibre size."""
    assert q > 1 and q & (q-1) == 0
    rows = {tuple(a % q for a in r) for r in rows if any(a % q for a in r)}
    fibre = 1
    for i in range(n):
        active = [r for r in rows if r[i]]
        if not active:
            fibre *= q
            continue
        rows.difference_update(active)
        r = min(active, key=lambda r:(r[i] & -r[i], r))
        d = r[i] & -r[i]
        fibre *= d
        unit = pow(r[i]//d, -1, q)
        w = [(a*unit) % q for a in r]
        # Pivot d divides every entry in this column.
        for s in active:
            c = s[i]//d
            row = tuple((a-c*b) % q for a, b in zip(s, w))
            if any(row):
                rows.add(row)
        # Retain the divisibility condition on the remaining columns.
        row = tuple((a*(q//d)) % q for a in w)
        if any(row):
            rows.add(row)
    return {row[n:] for row in rows}, fibre


assert project([(2,1)], 1, 8) == ({(4,)}, 2)

def mark(arrow_u, arrow_v, coeff):
    """Evaluate the 11th power of the commutator through induced arrows."""
    arrows = {1:arrow_u, 2:arrow_v}
    for k in (1, 2):
        arrows[-k] = {j:(i, inv(g)) for i, (j, g) in arrows[k].items()}
    assert all(m.keys() == arrow_u.keys() for m in arrows.values())
    z = [0]*len(coeff[I,I])
    done = set()
    for i in arrow_u:
        if i in done:
            continue
        t, h = i, I
        for _ in range(11):
            assert t not in done
            done.add(t)
            for k in (-2, -1, 2, 1):
                t, g = arrows[k][t]
                if k < 0:
                    for r, a in enumerate(coeff[g,inv(g)]):
                        z[r] -= a
                for r, a in enumerate(coeff[g,h]):
                    z[r] += a
                h = mul(g, h)
        assert t == i and h == I
    assert done == arrow_u.keys()
    # The 11 starting positions on a cycle give conjugate central products.
    return tuple(11*a for a in z)


def lift2(u):
    arrows = {}
    for x, g in T.items():
        y = flag(u, x)
        arrows[x] = y, mul(inv(T[y]), mul(u, g))
    return arrows


lam = mark(lift2(U), lift2(V), C)
print("2-part word coefficients:", *lam)
print("q, cocycles, change kernel, surviving vectors, classes, word image:")


def compute(q):
    rows = set(assoc)
    z = project(rows, 28, q)[1]
    h = project(change(), 7, q)[1]
    for d in intersections:
        rows.update(project(twist(d), len(d)-1, q)[0])
    total = project(rows, 28, q)[1]
    kernel = project(rows | {lam}, 28, q)[1]
    assert total*h % q**7 == total % kernel == 0
    if q == 2:
        # The square of the proposed generator must fail the mod-2 test.
        assert project(rows | {tuple(2*a for a in lam)}, 28, q)[1] == total
        assert kernel < total
    result = (q, z, h, total, total*h//q**7, total//kernel)
    print(*result)
    return result


assert compute(2) == (2, 1024, 8, 32, 2, 2)
assert compute(128) == (128, 2**53, 8, 2**48, 4, 4)
print("Squared word rejected modulo 2.")

# Elementary abelian 3-group in a point stabilizer. Split X/Q into
# 22 point transporters times representatives of X_0/Q.
F, L = orbit(0, [A,B], lambda g, i:g[i], 22)
assert len(F) == 22


def prodset(a, b):
    return sorted({mul(g, h) for g in a for h in b})


E = prodset(prodset(L, L), L)
order3 = [x for x in E if x != I and mul(x, mul(x, x)) == I]
a3, b3 = next((x, y) for x in order3 for y in order3
              if x < y and x != inv(y) and mul(x, y) == mul(y, x))
coords = {mul(x,y):(i,j) for i, x in enumerate((I, a3, inv(a3)))
          for j, y in enumerate((I, b3, inv(b3)))}
Q = tuple(sorted(coords))
assert len(Q) == 9 and [i for i in I if all(g[i] == i for g in Q)] == [0]
c3 = {(x,y):((i*l-j*k) % 3,) for x, (i,j) in coords.items()
      for y, (k,l) in coords.items()}
L0 = sorted(orbit(I, L, mul, 20160)[0])
assert len(L0) == 20160
reps, split = [], {}
for x in L0:
    if x not in split:
        reps.append(x)
        for y in Q:
            split[mul(x, y)] = x, y
assert len(reps) == 2240 and len(split) == len(L0)


def lift3(u):
    arrows = {}
    for i, g in F.items():
        w = mul(inv(F[u[i]]), mul(u, g))
        for x in reps:
            y, h = split[mul(w, x)]
            arrows[i,x] = (u[i], y), h
    return arrows


residue = mark(lift3(U), lift3(V), c3)[0] % 3
print("Point stabilizer, 3-group, cosets, word modulo 3:", len(L0), len(Q),
      len(F)*len(reps), residue)
assert residue == 1
print("All checks passed.")
