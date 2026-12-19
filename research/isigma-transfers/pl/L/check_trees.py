"""Small exact checks for the two-tree bases and based loop edits in L.tex.

Python 3 standard library only. This checks named examples, not the theorem.
All tuples of simplex labels are in increasing order.
"""
from itertools import combinations


def require(test, reason):
    if not test:
        raise ValueError(reason)


def negative(reason, test, *args):
    try:
        test(*args)
    except ValueError as error:
        if str(error) == reason:
            return
        raise
    raise RuntimeError("accepted corrupted data")


def fixtures():
    yield "tetrahedron", 3, list(combinations(range(4), 3))
    for n in (3, 4):
        yield "suspension-" + str(n), 3 if n == 3 else 4, [
            (i, (i + 1) % n, p) for i in range(n) for p in (n, n + 1)]
    triangles = []
    for i in range(5):
        a, b = i, (i + 1) % 5
        triangles.extend([(10, a, b), (11, a+5, b+5),
                          (a, b, a+5), (b, a+5, b+5)])
    yield "icosahedron", 5, triangles


def edge(x, y):
    return (min(x, y), max(x, y))


def rooted(edges, root):
    """Edges are keyed by the corresponding primal edge."""
    paths = {root: [root]}
    parents = {}
    for _ in edges:
        for key, (x, y) in edges.items():
            if (x in paths) != (y in paths):
                if y in paths:
                    x, y = y, x
                paths[y] = paths[x] + [y]
                parents[key] = (x, y)
                break
        else:
            break
    return paths, parents


def sign(s, e):
    if not set(e).issubset(s):
        return 0
    return (-1) ** next(i for i, v in enumerate(s) if v not in e)


def transpose(columns):
    return [list(row) for row in zip(*columns, strict=True)]


def matrices(V, E, F, root, rho, paths, T, D):
    def path(x, y):
        def signed(v, e):
            walk = paths[v]
            return sum((1 if a < b else -1) for a, b in zip(walk, walk[1:])
                       if edge(a, b) == e)
        return [signed(y, e) - signed(x, e) for e in T]

    def solve(lam, target):
        a = {rho: lam}
        for e, (p, s) in D.items():
            a[s] = sign(s, e) * (int(e == target) - sign(p, e)*a[p])
        return a

    rest = [s for s in F if s != rho]
    z = solve(1, None)
    U0 = [[int(v == root)] + [int(v == y)-int(v == x) for x, y in T] for v in V]
    I0 = transpose([[1] + path(root, v) for v in V])
    U1 = [[int(e == t) for t in T] + [sign(s, e) for s in rest] for e in E]
    columns = []
    for e in E:
        a = solve(0, e)
        columns.append(path(*e) + [a[s] for s in rest])
    I1 = transpose(columns)
    U2 = [[int(s == t) for t in rest] + [z[s]] for s in F]
    I2 = transpose([[int(s == t)-int(s == rho)*z[t] for t in rest]
                    + [int(s == rho)] for s in F])
    return [(U0, I0), (U1, I1), (U2, I2)]


def product(A, B):
    cols = transpose(B)
    return [[sum(a*b for a, b in zip(row, col, strict=True))
             for col in cols] for row in A]


def check_matrices(V, E, F, data):
    n, m, f = len(V), len(E), len(F)
    for k, (U, I) in zip((n, m, f), data, strict=True):
        for M in (U, I):
            require(len(M) == k and all(len(row) == k for row in M), "shape")
            require(all(x in (-1, 0, 1) for row in M for x in row), "size")
        identity = [[int(i == j) for j in range(k)] for i in range(k)]
        require(product(U, I) == identity == product(I, U), "inverse")
    # Direct oriented boundary formulas, independent of the omission index.
    B1 = [[{a: -1, b: 1}.get(v, 0) for a, b in E] for v in V]
    B2 = [[{(b, c): 1, (a, c): -1, (a, b): 1}.get(e, 0)
           for a, b, c in F] for e in E]
    Q1 = product(data[0][1], product(B1, data[1][0]))
    Q2 = product(data[1][1], product(B2, data[2][0]))
    require(Q1 == [[int(i == j+1) for j in range(m)] for i in range(n)], "pair 1")
    require(Q2 == [[int(i == n-1+j) for j in range(f)] for i in range(m)], "pair 2")


def reduce_loop(e, paths, D):
    x, y = e
    w = paths[x] + paths[y][::-1]
    states = [w]
    for f, (_, s) in D.items():
        for j in range(len(w)-1):
            if edge(w[j], w[j+1]) == f:
                v, = set(s).difference(f)
                w = w[:j+1] + [v] + w[j+1:]
                states.append(w)
                break
    for _ in range(len(w)//2):
        i = max(range(len(w)), key=lambda j: len(paths[w[j]]))
        w = w[:i] + w[i+2:]
        states.append(w)
    return states


def check_edits(e, paths, E, F, states):
    x, y = e
    require(states[0] == paths[x] + paths[y][::-1], "start")
    root = paths[x][0]
    require(states[-1] == [root], "end")
    expansions = deletions = 0
    for w in states:
        require(w[0] == root == w[-1], "root")
        require(all(edge(a, b) in E for a, b in zip(w, w[1:])), "path")
    for u, v in zip(states, states[1:]):
        if len(v) == len(u)+1 and not deletions:
            require(any(u == v[:j]+v[j+1:] and tuple(sorted(v[j-1:j+2])) in F
                        for j in range(1, len(v)-1)), "triangle")
            expansions += 1
        elif len(v) == len(u)-2:
            require(any(u[j-1] == u[j+1] and v == u[:j]+u[j+2:]
                        for j in range(1, len(u)-1)), "spur")
            deletions += 1
        else:
            raise ValueError("edit")
    require(expansions <= len(F)-1, "triangle count")
    require(deletions <= len(paths)+len(F)//2-1, "spur count")


def run():
    for name, degree, triangles in fixtures():
        contexts = loops = edits = 0
        for label in (lambda x: x, lambda x: 10000+(7*x+3) % 29):
            F = sorted(tuple(sorted(map(label, s))) for s in triangles)
            E = sorted({e for s in F for e in combinations(s, 2)})
            V = sorted({v for e in E for v in e})
            require(min(sum(v in e for e in E) for v in V) == degree, "degree")
            for root in V:
                paths, tree = rooted({e: e for e in E}, root)
                T = list(tree)
                links = {e: [s for s in F if set(e).issubset(s)] for e in E if e not in T}
                for rho in F:
                    _, D = rooted(links, rho)
                    require(len(T) == len(V)-1 and len(D) == len(links) == len(F)-1,
                            "trees")
                    data = matrices(V, E, F, root, rho, paths, T, D)
                    check_matrices(V, E, F, data)
                    contexts += 1
                    for e in D:
                        states = reduce_loop(e, paths, D)
                        check_edits(e, paths, E, F, states)
                        loops += 1
                        edits += len(states)-1
        print(f"{name} min={degree} root-pairs={contexts} loops={loops} edits={edits}")
    # Alter the last valid data. The paired sign error retains
    # two genuine inverse products, but changes one differential to -1.
    data[0][1][0][0] *= -1
    negative("inverse", check_matrices, V, E, F, data)
    data[0][1][0][0] *= -1
    for row in data[0][0]:
        row[1] *= -1
    data[0][1][1] = [-x for x in data[0][1][1]]
    negative("pair 1", check_matrices, V, E, F, data)
    negative("end", check_edits, e, paths, E, F, states[:-1])
    negative("edit", check_edits, e, paths, E, F, states[:1]+states[2:])
    print("rejected inverse sign, paired sign, truncated loop, skipped edit")


if __name__ == "__main__":
    run()
