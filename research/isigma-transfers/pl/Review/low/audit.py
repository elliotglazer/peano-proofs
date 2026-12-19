"""Independent small exact checks for the recognition and construction in L.tex.

No repository modules or mathematical software are imported. This exercises
finite examples. The general estimates in the review have direct proofs.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import platform


def check(condition, name):
    if not condition:
        raise ValueError(name)


def invalid(name, fn, *args):
    try:
        fn(*args)
    except ValueError as err:
        check(str(err) == name, "unexpected negative control")
        return
    raise ValueError("negative control accepted: " + name)


def vertices(K):
    return sorted(set().union(*K))


def faces(K):
    return {frozenset(a) for f in K for j in range(len(f)+1) for a in combinations(f, j)}


def edges(K):
    return sorted({e for f in K for e in combinations(f, 2)})


def link(K, v):
    return {tuple(x for x in f if x != v) for f in K if v in f}


def connected(V, E):
    seen = {min(V)}
    for _ in V:
        seen.update(x for e in E if seen.intersection(e) for x in e)
    return seen == set(V)


def cycle(E):
    V = vertices(E)
    return (len(V) >= 3 and len(E) == len(V)
            and set(Counter(x for e in E for x in e).values()) == {2}
            and connected(V, E))


def simple(d, K):
    # K is already a nonempty pure complex on the union of its facets.
    V = vertices(K)
    if d == 0:
        return len(V) == 2
    if d == 1:
        return cycle(K)
    E = edges(K)
    return (len(V)-len(E)+len(K) == 2 and connected(V, E)
            and all(cycle(link(K, v)) for v in V))


def admit(d, V, raw):
    check(len(V) == len(set(V)) and all(isinstance(v, int) and v >= 0 for v in V), "vertices")
    K = {tuple(sorted(f)) for f in raw}
    check(K and len(K) == len(raw)
          and all(len(f) == len(set(f)) == d+1 for f in K)
          and vertices(K) == sorted(V), "facets")
    return K


def exchange(d, K, a, b):
    A, B, S = frozenset(a), frozenset(b), faces(K)
    check(A and B and A.isdisjoint(B) and len(A)+len(B) == d+2, "exchange size")
    check(A in S and B not in S, "old simplex")
    lk = {f-A for f in S if A <= f}
    check(lk == faces([B]) - {B}, "link")
    new = {f for f in S if not A <= f}
    new |= {h | g for h in faces([A]) - {A} for g in faces([B])}
    out = {tuple(sorted(f)) for f in new if len(f) == d+1}
    check(out and faces(out) == new, "purity")
    return out


def invariance(d, K, totals):
    # For B of size at least two, the link specifies all its vertices.
    # For singleton B, all fresh labels are equivalent by renaming.
    S = faces(K)
    for A in S - {frozenset()}:
        B = ({max(vertices(K))+1} if len(A) == d+1 else
             {v for v in vertices(K) if v not in A and A | {v} in S})
        if not B or frozenset(B) in S or len(A)+len(B) != d+2:
            continue
        if {f-A for f in S if A <= f} != faces([B]) - {frozenset(B)}:
            continue
        J = exchange(d, K, A, B)
        check(simple(d, J) and exchange(d, J, B, A) == K, "invariance")
        totals["legal"] += 1


def trace(d, K, totals):
    V = vertices(K)
    n = len(V)
    check(simple(d, K), "incidence")
    t = 0

    def step(a, b):
        nonlocal K, t
        old = K
        K = exchange(d, K, a, b)
        check(simple(d, K) and exchange(d, K, b, a) == old, "trace")
        t += 1

    while len(vertices(K)) > d+2:
        v = min(vertices(K), key=lambda x: (len(vertices(link(K, x))), x))
        if d == 2:
            while len(vertices(link(K, v))) >= 4:
                L = link(K, v)
                u = [min(vertices(L))]
                for _ in range(3):
                    u.append(min(y for e in L if u[-1] in e for y in e if y not in u))
                a, b, c, h = u
                if frozenset((a, c)) not in faces(K):
                    step((v, b), (a, c))
                else:
                    step((v, c), (b, h))
        step((v,), vertices(link(K, v)))
    labels = {x: i for i, x in enumerate(vertices(K))}
    target = {tuple(labels[x] for x in f) for f in K}
    check(target == set(combinations(range(d+2), d+1)), "terminal")
    limit = [0, n-3, n-4+max(n-5, 0)+max(n-11, 0)][d]
    check(t <= limit and (d == 2 or t == limit), "exchange count")
    totals["moves"] += t
    return t


def rooted(V, arcs):
    # Select a tree by reverse-order component merging, then choose a centroid.
    name = {x: x for x in V}
    tree = {}
    for tag in sorted(arcs, reverse=True):
        a, b = arcs[tag]
        if name[a] != name[b]:
            u, v = name[a], name[b]
            name = {x: v if y == u else y for x, y in name.items()}
            tree[tag] = (a, b)
    check(len(tree) == len(V)-1, "spanning")
    for base in V:
        paths = {base: [base]}
        parent = {}
        for _ in V:
            for tag, (a, b) in tree.items():
                if (a in paths) == (b in paths):
                    continue
                if b in paths:
                    a, b = b, a
                paths[b] = paths[a] + [b]
                parent[tag] = (a, b)
        pieces = Counter(p[1] for p in paths.values() if len(p) > 1)
        if 2*max(pieces.values(), default=0) <= len(V):
            return base, paths, parent
    raise ValueError("no centroid")


def inverse(rows):
    # Independent rational elimination. Require integrality before returning.
    n = len(rows)
    t = [list(map(Fraction, row)) + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(rows)]
    for i in range(n):
        r = next(j for j in range(i, n) if t[j][i])
        t[i], t[r] = t[r], t[i]
        t[i] = [x / t[i][i] for x in t[i]]
        for j in range(n):
            if j != i and t[j][i]:
                t[j] = [x-t[j][i]*y for x, y in zip(t[j], t[i], strict=True)]
    check(all(x.denominator == 1 for row in t for x in row[n:]), "integral")
    return [[int(x) for x in row[n:]] for row in t]


def times(A, B):
    cols = list(zip(*B, strict=True))
    return [[sum(x*y for x, y in zip(row, col, strict=True)) for col in cols] for row in A]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def signed(bases, inverses, boundaries, n):
    for U, D in zip(bases, inverses, strict=True):
        check(all(abs(x) <= 1 for row in U+D for x in row), "coefficient")
        check(times(U, D) == times(D, U) == eye(len(U)), "products")
    for i, B in enumerate(boundaries):
        offset = 1 if i == 0 else n-1
        C = times(times(inverses[i], B), bases[i+1])
        check(C == [[int(r == j+offset) for j in range(len(B[0]))]
                   for r in range(len(B))], "signed pair")


def inc(s, e):
    return ((-1)**next(i for i, x in enumerate(s) if x not in e)
            if set(e).issubset(s) else 0)

def based(e, paths, D, n, K, totals):
    x, y = e
    base = paths[x][0]
    w = paths[x]+paths[y][::-1]
    N = len(w)-1
    E = set(edges(K))
    edits = 0
    while True:
        for j, (x, y) in enumerate(zip(w, w[1:])):
            a = tuple(sorted((x, y)))
            if a in D:
                _, s = D[a]
                c, = set(s)-set(a)
                check(tuple(sorted((x, c, y))) in K, "triangle edit")
                w.insert(j+1, c)
                edits += 1
                check(edits <= n-2, "centroid triangle count")
                break
        else:
            break
    check(len(w)-1 == N+edits <= 2*n-2, "walk length")
    check(all(tuple(sorted(e)) in E for e in zip(w, w[1:])), "walk")
    turns = 0
    while len(w) > 1:
        j = next(i for i in range(len(w)-2) if w[i] == w[i+2])
        del w[j+1:j+3]
        turns += 1
    check(w == [base] and turns <= n-1 and edits+turns <= 2*n-3, "backtracks")
    totals["loops"] += 1
    totals["edits"] += edits+turns


def certificate(d, K, totals, corrupt=False):
    V = vertices(K)
    n = len(V)
    if d == 0:
        return
    lmoves = sum(trace(d-1, link(K, v), Counter()) for v in V)
    check(lmoves == (3*n-12 if d == 2 else 0), "link exchanges")
    E = edges(K)
    o, paths, tree = rooted(V, {e: e for e in E})
    T = sorted(tree)
    B = [[[inc(e, (x,)) for e in E] for x in V]]
    bases = [[[int(x == o)]+[inc(e, (x,)) for e in T] for x in V]]

    def path(v, e):
        a, b = e
        w = list(zip(paths[v], paths[v][1:]))
        return int((a, b) in w)-int((b, a) in w)

    def P(x, y):
        return [path(y, e)-path(x, e) for e in T]

    def columns(M):
        return [list(c) for c in zip(*M, strict=True)]

    predicted = [columns([[1]+P(o, x) for x in V])]
    if d == 1:
        a, = set(E)-set(T)
        p = dict(zip(T, P(*a), strict=True))
        bases.append([[int(e == t) for t in T]+[int(e == a)-p.get(e, 0)] for e in E])
        predicted.append(columns([P(*e)+[int(e == a)] for e in E]))
    else:
        F = sorted(K)
        rho, _, D = rooted(F, {e: [s for s in F if set(e).issubset(s)]
                               for e in E if e not in T})
        check(len(D) == len(E)-len(T) == len(F)-1, "dual growth")
        rest = [s for s in F if s != rho]
        B.append([[inc(s, e) for s in F] for e in E])

        def propagate(lam, a):
            z = {rho: lam}
            for e, (u, v) in D.items():
                z[v] = inc(v, e)*(int(e == a)-inc(u, e)*z[u])
            return z

        top = propagate(1, None)
        bases.append([[int(e == t) for t in T]+[inc(s, e) for s in rest] for e in E])
        bases.append([[int(s == t) for t in rest]+[top[s]] for s in F])
        predicted.append(columns([P(*e)+[z[s] for s in rest]
                                  for e in E for z in [propagate(0, e)]]))
        predicted.append(columns([[int(s == t)-int(s == rho)*top[t] for t in rest]
                                  +[int(s == rho)] for s in F]))
        for e in D:
            based(e, paths, D, n, K, totals)
    check([inverse(U) for U in bases] == predicted, "predicted inverse")
    signed(bases, predicted, B, n)
    if corrupt:
        predicted[0][0][0] *= -1
        invalid("products", signed, bases, predicted, B, n)
        predicted[0][0][0] *= -1
        for row in bases[0]:
            row[1] *= -1
        predicted[0][1] = [-x for x in predicted[0][1]]
        invalid("signed pair", signed, bases, predicted, B, n)


def examples(d, n):
    # Necessary facet counts for a pure positive instance.
    f = [2, n, 2*n-4][d]
    V = list(range(n))
    possible = list(combinations(V, d+1))
    for raw in combinations(possible, f):
        if d == 2:
            counts = Counter(e for s in raw for e in combinations(s, 2))
            if set(counts.values()) != {2}:
                continue
        K = set(raw)
        if vertices(K) == V and simple(d, K):
            # Relabel far away from the canonical terminal set.
            yield {tuple(sorted(101+13*(n-1-x) for x in s)) for s in K}


def main():
    print(platform.python_implementation(), platform.python_version())
    for d, sizes in [(0, [2]), (1, [3,4,5,6]), (2, [4,5,6])]:
        for n in sizes:
            stats = Counter()
            for K in examples(d, n):
                stats["inputs"] += 1
                invariance(d, K, stats)
                trace(d, K, stats)
                certificate(d, K, stats)
            print("dimension", d, "vertices", n, "counts",
                  [(k, stats[k]) for k in sorted(stats)])
    ico = set()
    for i in range(5):
        j = (i+1) % 5
        ico.update(tuple(sorted(s)) for s in [(i,j,10), (i+5,j+5,11),
                                                (i,j,i+5), (j,j+5,i+5)])
    stats = Counter()
    invariance(2, ico, stats)
    trace(2, ico, stats)
    certificate(2, ico, stats)
    print("icosahedron", [(k, stats[k]) for k in sorted(stats)])

    tetra = set(combinations(range(4), 3))
    certificate(2, tetra, Counter(), corrupt=True)
    invalid("old simplex", exchange, 2, tetra, (0,1), (2,3))
    invalid("facets", admit, 2, list(range(4)), list(tetra)+[(2,0,1)])
    proj = {(0,1,2),(0,1,3),(0,2,4),(0,3,5),(0,4,5),
            (1,2,5),(1,3,4),(1,4,5),(2,3,4),(2,3,5)}
    torus = {tuple(sorted((i, (i+j)%7, (i+3)%7))) for i in range(7) for j in (1, 2)}
    disconnected = torus | set(combinations(range(7,11),3))
    for K in (proj, disconnected):
        check(all(cycle(link(K,v)) for v in vertices(K)), "control links")
        invalid("incidence", trace, 2, K, Counter())
    check(connected(vertices(proj), edges(proj)) and len(edges(proj)) == 15, "Euler control")
    check(len(vertices(disconnected))-len(edges(disconnected))+len(disconnected) == 2
          and not connected(vertices(disconnected),edges(disconnected)), "component control")
    print("rejected inverse error, negative paired sign, old diagonal, duplicate facet, "
          "Euler-one input, disconnected Euler-two input")


if __name__ == "__main__":
    main()
