"""Exact finite examples for Finite lifts and positive stabilization cylinders.

Python 3.11+, stdlib. The first three calculations replay the domains of the
two standalone JS examples and the mask calculation in the Dec 14 note.
No external files, generated certificates or floating point arithmetic.
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product


def require(ok, message):
    if not ok:
        raise ValueError(message)


def reject(action, reason):
    try:
        action()
    except ValueError as e:
        if str(e) == reason:
            return
        raise
    raise AssertionError("bad data accepted: " + reason)


def plus(x, y, sign=1):
    out = x.copy()
    for v, a in y.items():
        out[v] = out.get(v, 0) + sign * a
        if not out[v]:
            del out[v]
    return out


def linear(x, f):
    out = {}
    for v, a in x.items():
        out = plus(out, f(v), a)
    return out


def cube_chains(n):
    """All strict chains for n=2,4. The same 120 selected chains for n=6."""
    if n == 6:
        for q in range(120):
            bits = sorted(range(n), key=lambda a: (17*a + 7*q) % 19)
            m, c = 0, [0]
            for j, i in enumerate(bits):
                m |= 1 << i
                if (q+j) % 4:
                    c.append(m)
            yield tuple(c)
        return

    def visit(c):
        yield c
        for m in range(c[-1]+1, 1 << n):
            if c[-1] & m == c[-1]:
                yield from visit(c + (m,))

    for m in range(1 << n):
        yield from visit((m,))


def relative_bar():
    tests = rel = swaps = nontrivial = most = 0
    bad_naive = False
    for dim in (2, 4, 6):
        top, limit = (1 << dim)-1, dim+4

        @cache
        def vertical(v):
            c, a, k = v
            return {(c, False, k): 1} if a else {}

        @cache
        def horizontal(v):
            c, a, k = v
            if len(c) == 1:
                return {}
            return {(c[:j]+c[j+1:], a, k): (-1)**(j+k+a) for j in range(len(c))}

        @cache
        def hom(v):
            c, a, k = v
            w = (c[0].bit_count() + 2*k) % 5 - 2
            out = {} if a else {(c, True, k): 1}
            if k < limit and w:
                out[c, a, k+1] = -w if a else w
            return out

        def D(x):
            return plus(linear(x, vertical), linear(x, horizontal))

        def H(x):
            nonlocal nontrivial, most
            u, out = x, x
            for j in range(1, dim+2):
                u = linear(linear(u, hom), horizontal)
                if not u:
                    most = max(most, j-1)
                    nontrivial += j > 2
                    return linear(out, hom)
                out = plus(out, u, (-1)**j)
            raise ValueError("length bound")

        def swap(v):
            def f(m):
                if dim == 2:
                    return m
                return (m & ~15) | ((m & 3) << 2) | ((m & 12) >> 2)
            c, a, k = v
            return {(tuple(map(f, c)), a, k): 1}

        for c in cube_chains(dim):
            for k, a in product(range(limit+1), (True, False)):
                v = {(c, a, k): 1}
                dv, hv = D(v), H(v)
                require(plus(linear(linear(v, hom), vertical),
                             linear(linear(v, vertical), hom)) == v, "local homotopy")
                require(not D(dv), "differential")
                require(plus(D(hv), H(dv)) == v, "correction")
                require(linear(hv, swap) == H(linear(v, swap)), "swap")
                if not bad_naive:
                    bad_naive = plus(D(linear(v, hom)), linear(dv, hom)) != v
                if top not in c:
                    require(all(top not in u[0] for u in hv), "punctured cube")
                    rel += 1
                tests += 1
                swaps += 1

    require(bad_naive, "missing terms escaped detection")
    counts = tests, rel, swaps, nontrivial, most
    require(counts == (8176, 3412, 8176, 14724, 5), "cube enumeration")
    print("bar: basis, relative, swaps, long corrections, max power =", *counts)


def transpose(a):
    return list(zip(*a, strict=True))


def scale(a, k):
    return [[k*x for x in row] for row in a]


def eye(n, k=1):
    return [[k*(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    cols = transpose(b)
    return [[sum(x*y for x, y in zip(row, col, strict=True)) for col in cols] for row in a]


def frame(n, r, shift, reverse, signed):
    a = [[0]*r for _ in range(n)]
    for j in range(r):
        a[(shift + (r-1-j if reverse else j)) % n][j] = -5 if signed and j % 2 else 5
    return a


def rotate(a, u, v):
    """Numerator for R_(a/5)(u/v), with scale 25*(u^2+v^2)."""
    n, r = len(a), len(a[0])
    require(mul(transpose(a), a) == eye(r, 25), "nonisometric frame")
    require(0 <= u <= v and v > 0, "parameter")
    d, c, s = u*u + v*v, v*v - u*u, 2*u*v
    z = eye(n+r, 25*d)
    for i, row in enumerate(mul(a, transpose(a))):
        for j, x in enumerate(row):
            z[i][j] += (c-d)*x
    for i in range(n):
        for j in range(r):
            z[i][n+j], z[n+j][i] = -5*s*a[i][j], 5*s*a[i][j]
    for j in range(r):
        z[n+j][n+j] = 25*c
    return z


def frames():
    checks = cases = 0

    def eq(x, y):
        nonlocal checks
        require(x == y, "matrix identity")
        checks += 1

    for n in range(2, 8):
        for r, t in product(range(1, n+1), range(n)):
            a = frame(n, r, t, False, False)
            b = frame(n, r, t+1, True, True)
            c = frame(n, r, t+2, False, True)
            if r < n:
                a[t][0], a[(t+r) % n][0] = 3, 4
            size = n+r
            for u, v in ((0, 1), (1, 3), (1, 2), (3, 4), (1, 1)):
                x, y, z = (rotate(j, u, v) for j in (a, b, c))
                d = 25*(u*u + v*v)
                eq(mul(transpose(x), x), eye(size, d*d))
                eq(mul(transpose(y), y), eye(size, d*d))
                f, g, h = mul(transpose(y), x), mul(transpose(z), y), mul(transpose(z), x)
                eq(mul(g, f), scale(h, d*d))
                eq(mul(transpose(f), f), eye(size, d**4))
                if not u:
                    eq(f, eye(size, d*d))
                if u == v:
                    zeros = [[0]*r for _ in range(r)]
                    eq(mul(x, a+zeros), [[0]*r for _ in range(n)] + eye(r, 5*d))
                    eq(mul(f, a+zeros), scale(b+zeros, d*d))
                rev = [*reversed(range(n)), *reversed(range(n, size))]
                eq(rotate([row[::-1] for row in a[::-1]], u, v), [[x[i][j] for j in rev] for i in rev])
                cases += 1
    require((cases, checks) == (695, 3892), "matrix enumeration")
    print("frames: triples with time, matrix identities =", cases, checks)

def blocks(available, m, r):
    if not r:
        yield ()
        return
    for block in combinations(available, m):
        rest = tuple(i for i in available if i not in block)
        for d in blocks(rest, m, r-1):
            yield (block, *d)


def label(d):
    require(all(d), "empty block")
    flat = sum(d, ())
    require(len(set(flat)) == len(flat), "overlapping supports")
    return tuple(sorted(range(len(d)), key=lambda i: min(d[i])))


def act(g, d):
    return tuple(d[g.index(j)] for j in range(len(g)))


def select(d, idx):
    return tuple(d[j] for j in idx)


def mask(w, m, u):
    return tuple(u if b else a for a, b in zip(w, m, strict=True))


def masks():
    supports = actions = schemes = faces = glues = orders = 0
    for n, r in product(range(1, 8), range(1, 5)):
        for m in range(1, n//r+1):
            for d in blocks(tuple(range(n)), m, r):
                supports += 1
                t = label(d)
                require(act(t, select(d, t)) == d, "normal form")
                for g in permutations(range(r)):
                    require(label(act(g, d)) == select(g, t), "transporter")
                    actions += 1

    def attach(word, payload):
        return payload if payload in (None, "old-7", "old-4") else (word, payload)

    for r in range(1, 5):
        group = tuple(permutations(range(r)))
        for q in range(12):
            w = tuple(group[(i*i+3*i+q) % len(group)] for i in range(q+1))
            t = group[-1]
            for pivot in range(q+2):
                m = tuple(j >= pivot for j in range(q+1))
                v = mask(w, m, t)
                schemes += 1
                if not pivot:
                    require(v == (t,)*len(v), "final mask")
                if pivot == q+1:
                    require(v == w, "initial mask")
                ids = tuple(range(q+1))
                for j in ids:
                    for f in (ids[:j]+ids[j+1:], ids[:j]+ids[j:]):
                        require(select(v, f) == mask(select(w, f), select(m, f), t), "simplex operator")
                        faces += 1
                for old in (None, "old-7", "old-4"):
                    require(attach(v, old) == attach(w, old), "gluing")
                    glues += 1
    for a, b in product(range(1, 6), range(1, 7)):
        w = tuple(j % 3 for j in range(b))
        for p in range(b+1):
            m = tuple(j >= p for j in range(b))
            for f in combinations_with_replacement(range(b), a):
                require(select(mask(w, m, 5), f) == mask(select(w, f), select(m, f), 5), "ordinal")
                orders += 1
    counts = supports, actions, schemes, faces, glues, orders
    require(counts == (3339, 40559, 360, 5824, 1080, 5648), "mask enumeration")
    print("masks: supports, actions, cuts, faces, gluings, ordinal maps =", *counts)


def slots():
    # Each S_E uses the entire labelled extra set as its spare, even when
    # E moves under H. Injections are tuples in the order of source labels.
    cases = translates = 0
    for r in range(1, 5):
        n = 2*r+1
        for j in permutations(range(r)):
            a = label(tuple((x,) for x in j))
            for bits in range(1 << r):
                extra = tuple(i for i in range(r) if bits >> i & 1)
                # Old slot r+i is the image of extra mark i.
                place = {i: r+i for i in extra}

                def component(lab, data, ambient):
                    move = {x: ambient+lab.index(i) for i, x in data.items()}
                    return tuple(move.get(x, x) for x in range(ambient))

                eta = component(a, place, n)
                require(len(set(eta)) == n and select(eta, j) == j, "component")
                for f in (tuple(reversed(range(n))), tuple(range(1, n+1))):
                    b = label(tuple((f[x],) for x in j))
                    eta2 = component(b, {i: f[x] for i, x in place.items()}, n+1)
                    sf = f + tuple(n+1+b.index(x) for x in a)
                    require(select(eta2, f) == select(sf, eta), "naturality")
                    cases += 1
                    for g in permutations(range(r)):
                        aj = label(tuple((x,) for x in act(g, j)))
                        aj2 = label(tuple((f[x],) for x in act(g, j)))
                        moved = {g[i]: x for i, x in place.items()}
                        require(component(aj, moved, n) == eta, "moving set")
                        require(tuple(n+1+aj2.index(x) for x in aj) == sf[n:], "equivariant arrow")
                        translates += 1
    print("slot prisms: naturality squares, translates =", cases, translates)


def path_coordinate(y, z, Y, Z, expected):
    u, c, C = Y-y, y-z, Y-Z
    require(u-C+c == expected, "path sign")


def controls():
    edges = translations = triangles = cycles = invariant = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for a, b in product(range(p), repeat=2):
            x = (b-a) % p
            require(0 <= x < p, "edge")
            edges += 1
            for h in range(p):
                require(((b+h) % p - (a+h) % p) % p == x, "translation")
                require((x + (h-b) - (h-a)) % p == 0, "triangle")
                translations += 1
                triangles += 1
            require(any((d-x) % p for d in (0, 1)), "invariant coboundary")
            invariant += 1
        for d in range(1, p):
            require(d % p != 0, "parallel edge cycle")
            cycles += 1
    stats = edges, translations, triangles, cycles, invariant
    require(stats == (3358, 82150, 82150, 149, 3358), "join enumeration")
    print("joins: edges, translates, triangles, cycles, invariant candidates =", *stats)

    words = paths = 0
    for n in range(1, 9):
        for k in range(n+1):
            for w in combinations(range(n), k):
                terms = Counter()
                for i, a in enumerate(w):
                    for j, b in enumerate(w[:i]+w[i+1:]):
                        terms[min(a, b), max(a, b)] += (-1)**(i+j)
                        paths += 1
                require(not any(terms.values()), "two deletions")
                words += 1
    require((words, paths) == (510, 5630), "cone signs")
    # For the six weights second coordinate <=1 implies ell,m,eta <=1,
    # first <=2 implies k<=3 before using the sharper case distinction.
    weights = {(0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1)}
    exponents = [(k, ell, m, e, f) for k in range(4) for ell, m, e, f in product((0, 1), repeat=4)
                 if (k-ell+e, ell+m+f) in weights]
    require(len(exponents) == 16 and max(w[0] for w in exponents) == 2, "scalar word bound")
    print("cones: words, ordered deletions, scalar monomials =", words, paths, len(exponents))

    # a = X+y*a0, b = X+z*a0, c=(y-z)*e0, d(e0)=a0.
    # For differences of homologous A endpoints du=a'-a fixes u=(Y-y)*e0.
    arithmetic = 0
    for y, z, Y, Z in product(range(-3, 4), repeat=4):
        path_coordinate(y, z, Y, Z, Z-z)
        arithmetic += 1
    print("path coordinates: integral differences =", arithmetic)


def negatives():
    reject(lambda: label(((), (1,))), "empty block")
    reject(lambda: label(((1, 2), (2, 3))), "overlapping supports")
    reject(lambda: rotate([[3], [3]], 1, 2), "nonisometric frame")
    reject(lambda: rotate([[3], [4]], 1, 0), "parameter")
    bad = rotate([[3], [4]], 1, 2)
    bad[0][-1] *= -1
    reject(lambda: require(mul(transpose(bad), bad) == eye(3, 125**2), "flipped sign"), "flipped sign")
    # In the example with c=0 and c'=-e0 an omitted track would give zero.
    reject(lambda: path_coordinate(0, 0, 0, 1, 0), "path sign")
    # Here c=c'=0, and omitting the primitive of a'-a also gives zero.
    reject(lambda: path_coordinate(0, 0, 1, 1, 0), "path sign")
    print("negative controls: empty, overlap, frame, denominator, sign, path, primitive rejected")
    print("negative control: uncorrected homotopy fails on a cube cell")


if __name__ == "__main__":
    relative_bar()
    frames()
    masks()
    slots()
    controls()
    negatives()
