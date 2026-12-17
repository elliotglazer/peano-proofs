#!/usr/bin/env python3
"""Finite examples for the two predicates in §1. Python 3.9+, standard library.

K, w and r use the finite-list convention of certificate.md. C and M are
checkers. The example builder below constructs only standard spheres.
"""

from copy import deepcopy
from itertools import combinations


class Rejected(Exception):
    """A failed finite test."""


def require(ok, reason):
    if not ok:
        raise Rejected(reason)


def array(x, length=None):
    require(type(x) is list and (length is None or len(x) == length), "list")
    return x


def label(x):
    require(type(x) is int and x >= 0, "natural")
    return x


def face(x):
    v = frozenset(label(t) for t in array(x))
    require(len(v) == len(x) and v, "simplex")
    return v


def closure(v):
    return {frozenset(t) for i in range(len(v) + 1) for t in combinations(v, i)}


def rim(v):
    return closure(v) - {v}


def vertices(k):
    return sorted(a for s in k if len(s) == 1 for a in s)


def link(k, a):
    return {s - a for s in k if a <= s}


def read_complex(code):
    vs, raw = array(code, 2)
    v = face(vs)
    fs = {face(s) for s in array(raw)}
    require(fs and len(fs) == len(raw) and all(len(s) == 5 for s in fs), "facets")
    require(frozenset().union(*fs) == v, "vertices")
    return {f for s in fs for f in closure(s)}


def step(k, d, entry):
    row = array(entry)
    require(row and label(row[0]) in (0, 1), "step")
    if row[0] == 1:
        _, images = array(row, 2)
        old = vertices(k)
        require(len(face(images)) == len(old), "relabel")
        f = dict(zip(old, images))
        return {frozenset(f[x] for x in s) for s in k}
    _, left, right = array(row, 3)
    a, b = face(left), face(right)
    require(not a & b and len(a | b) == d + 2, "move size")
    require(a in k and b not in k, "status")
    require(link(k, a) == rim(b), "link")
    # This also handles loss of a singleton and addition of a fresh vertex.
    return {s for s in k if not a <= s} | {s | t for s in rim(a) for t in closure(b)}


def check_trace(k, d, r):
    for entry in array(r):
        k = step(k, d, entry)
    require(k == rim(frozenset(range(d + 2))), "destination")


def shortens(k, longer, shorter):
    # All vertices of both lists and all their edges are checked separately.
    drop = len(longer) - len(shorter)
    if drop == 1:
        for i, (x, y) in enumerate(zip(longer, longer[1:])):
            if x == y and shorter == longer[:i] + longer[i+1:]:
                return True
            if i + 2 < len(longer):
                s = frozenset(longer[i:i+3])
                if len(s) == 3 and s in k and shorter == longer[:i+1] + longer[i+2:]:
                    return True
    if drop == 2:
        for i in range(len(longer) - 2):
            x, y, z = longer[i:i+3]
            if x != y and x == z and shorter == longer[:i+1] + longer[i+3:]:
                return True
    return False


def check_paths(k, root, raw_tree, reductions):
    vs = vertices(k)
    edges = {s for s in k if len(s) == 2}
    require(label(root) in vs, "root")
    tree = {face(e) for e in array(raw_tree, len(vs)-1)}
    require(len(tree) == len(vs)-1 and tree <= edges, "tree")
    paths = {root: [root]}
    for _ in vs:
        for e in tree:
            a, b = sorted(e)
            for x, y in ((a, b), (b, a)):
                if x in paths and y not in paths:
                    paths[y] = paths[x] + [y]
    require(len(paths) == len(vs), "connected")
    # Root paths in a connected tree with |V|-1 edges are unique.
    free = sorted(tuple(sorted(e)) for e in edges - tree)
    for (x, y), seq in zip(free, array(reductions, len(free))):
        require(array(seq), "reduction")
        for p in seq:
            require(array(p) and p[0] == root and p[-1] == root, "endpoints")
            require(all(label(x) in paths for x in p), "vertex")
            require(all(frozenset((u, v)) in k for u, v in zip(p, p[1:])), "path")
        require(seq[0] == paths[x] + paths[y][::-1] and seq[-1] == [root], "loop")
        for p, q in zip(seq, seq[1:]):
            require(shortens(k, p, q) or shortens(k, q, p), "elementary change")


def simplices(k):
    return [sorted(tuple(sorted(s)) for s in k if len(s) == j + 1) for j in range(5)]


def apply_boundary(v, upper, lower):
    idx = {s: i for i, s in enumerate(lower)}
    z = [0] * len(lower)
    for c, s in zip(v, upper):
        for i in range(len(s)):
            z[idx[s[:i] + s[i+1:]]] += c if i % 2 == 0 else -c
    return z


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def matrices(rows, n):
    return all(type(a) is int for v in array(rows, n) for a in array(v, n))


def check_basis(k, bases):
    fs = simplices(k)
    for level, obj in zip(fs, array(bases, 5)):
        columns, inverse_rows = array(obj, 2)
        n = len(level)
        require(matrices(columns, n) and matrices(inverse_rows, n), "integer matrix")
        for x, y in ((inverse_rows, columns), (zip(*columns), list(zip(*inverse_rows)))):
            for i, v in enumerate(x):
                for j, w in enumerate(y):
                    require(dot(v, w) == int(i == j), "inverse")
    used = set()
    for j in range(1, 5):
        for i, v in enumerate(bases[j][0]):
            dv = apply_boundary(v, fs[j], fs[j-1])
            for t, row in enumerate(bases[j-1][1]):
                c = dot(row, dv)
                if c:
                    require(c == 1, "coefficient")
                    pair = {(j, i), (j-1, t)}
                    require(not used & pair, "disjoint")
                    used.update(pair)
    free = [sum((j, i) not in used for i in range(len(level))) for j, level in enumerate(fs)]
    require(free == [1, 0, 0, 0, 1], "homology")


def check_candidate(code, w):
    k = read_complex(code)
    traces, root, edges, paths, bases = array(w, 5)
    vs = vertices(k)
    for v, moves in zip(vs, array(traces, len(vs))):
        check_trace(link(k, frozenset((v,))), 3, moves)
    check_paths(k, root, edges, paths)
    check_basis(k, bases)


def C(code, w):
    try:
        check_candidate(code, w)
        return True
    except Rejected:
        return False


def M(code, r):
    try:
        check_trace(read_complex(code), 4, r)
        return True
    except Rejected:
        return False


# Diagnostic fixtures. No generation step below is used in C or M.

def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def plus(x, c, y):
    return [a + c*b for a, b in zip(x, y)]


def examples_basis(k):
    # Unit pivots suffice on the following examples. This is not a
    # general diagonalization algorithm. C rechecks the result directly.
    fs = simplices(k)
    bases = [[identity(len(t)), identity(len(t))] for t in fs]
    for j in range(1, 5):
        cols, rows = bases[j]
        prev, dual = bases[j-1]
        matrix = [[dot(w, apply_boundary(v, fs[j], fs[j-1])) for w in dual] for v in cols]
        taken = set()
        while True:
            pivot = next(((b, a) for b, vec in enumerate(matrix) if b not in taken
                          for a, val in enumerate(vec) if abs(val) == 1), None)
            if pivot is None:
                break
            b, a = pivot
            taken.add(b)
            p = matrix[b][a]
            # Replace basis column a downstairs by the boundary of column b.
            prev[a] = apply_boundary(cols[b], fs[j], fs[j-1])
            dual[a] = [p*x for x in dual[a]]
            for i, x in enumerate(matrix[b]):
                if i != a:
                    dual[i] = plus(dual[i], -x, dual[a])
            for h in range(len(cols)):
                if h != b:
                    q = p*matrix[h][a]
                    cols[h] = plus(cols[h], -q, cols[b])
                    rows[b] = plus(rows[b], q, rows[h])
                    matrix[h] = plus(matrix[h], -q, matrix[b])
            matrix[b] = [int(i == a) for i in range(len(prev))]
    return bases


def standard(how_many):
    """Start with the boundary of a 5-simplex. Subdivide facets containing 1."""
    k = rim(frozenset(range(6)))
    inv = []
    for v in range(6, 6 + how_many):
        s = max(sorted(t) for t in k if 1 in t and len(t) == 5)
        k = step(k, 4, [0, s, [v]])
        inv.insert(0, [0, [v], s])
    vs = vertices(k)
    links = []
    for x in vs:
        lk = link(k, frozenset((x,)))
        row = []
        for _, new, old in inv:
            if x in new:
                break
            if x in old:
                a = [0, new, [y for y in old if y != x]]
                lk = step(lk, 3, a)
                row.append(a)
        if vertices(lk) != list(range(5)):
            row.append([1, list(range(5))])
        links.append(row)
    root = 1
    tree = [[root, y] for y in vs if y != root]
    free = sorted(tuple(sorted(e)) for e in k if len(e) == 2 and root not in e)
    reductions = [[[root, x, y, root], [root, x, root], [root]] for x, y in free]
    w = [links, root, tree, reductions, examples_basis(k)]
    return [vs, [list(f) for f in simplices(k)[4]]], w, inv


def standard_stars():
    count = 0
    for d in (3, 4):
        for size in range(1, d + 2):
            a = frozenset(range(size))
            b = frozenset(range(size, d+2))
            v = frozenset((d+2,))
            k = {s | t for s in rim(a | v) for t in rim(b)}
            dst = {s | t for s in rim(a) for t in rim(b | v)}
            require(step(k, d, [0, sorted(a), sorted(b)]) == dst, "forward star")
            require(step(dst, d, [0, sorted(b), sorted(a)]) == k, "reverse star")
            count += 2
    print("All cardinality choices in dimensions 3 and 4 in both directions", count)


def negative(tag, f, expected):
    try:
        f()
    except Rejected as exc:
        require(str(exc) == expected, "unexpected failure in " + tag)
        print("Rejected", tag, "at", expected)
    else:
        raise AssertionError("undetected " + tag)


def main():
    standard_stars()
    for n in (0, 1, 3):
        k, w, r = standard(n)
        require(C(k, w) and M(k, r), "standard example")
        print("Standard", n, "subdivisions", [len(t) for t in simplices(read_complex(k))],
              "links", len(w[0]), "loops", len(w[3]), "moves", len(r))
    # Label and length do not affect the predicate. Test an inserted relabeling,
    # a move immediately undone and a reduction with both inverse operations.
    k, w, r = standard(1)
    p, q, a = w[3][0]
    b = [p[0], *p]
    q1 = [q[0], q[1], q[0], *q[1:]]
    w[3][0] = [p, b, p, q, p, q, q1, q, a]
    big = [2**120 + 37*x for x in k[0]]
    alt = [[1, big], [1, k[0]], *r, [0, r[0][2], r[0][1]], *r]
    require(C(k, w) and M(k, alt), "inverse examples")
    print("Large labels, inverse path changes and inverse move pair accepted")

    def bad(data):
        check_candidate(k, data)

    def trace(entries):
        check_trace(read_complex(k), 4, entries)

    negative("duplicate facet", lambda: read_complex([k[0], k[1] + k[1][:1]]), "facets")
    negative("unused label", lambda: read_complex([k[0]+[20], k[1]]), "vertices")
    negative("partial relabeling", lambda: trace([[1, [0, 1, 2]]]), "relabel")
    negative("old vertex called fresh", lambda: trace([[0, [1, 2, 3, 4, 6], [0]]]), "status")
    negative("wrong singleton link", lambda: trace([[0, [2], [0, 1, 3, 4, 6]]]), "link")
    negative("unreduced end", lambda: trace([]), "destination")
    q = deepcopy(w)
    q[0][1] = []
    negative("missing link moves", lambda: bad(q), "destination")
    q = deepcopy(w)
    q[2][-1] = [0, 2]
    negative("cycle and isolated vertex", lambda: bad(q), "connected")
    q = deepcopy(w)
    q[3][0] = [q[3][0][0], [1]]
    negative("loop skipped", lambda: bad(q), "elementary change")
    q = deepcopy(w)
    q[4][0][1][0][0] += 1
    negative("damaged inverse", lambda: bad(q), "inverse")
    q = deepcopy(w)
    for idx in (0, 1):
        q[4][1][idx] = [[-x for x in row] for row in q[4][1][idx]]
    negative("inverse intact but wrong signs", lambda: bad(q), "coefficient")
    q = deepcopy(w)
    cols, rows = q[4][1]
    cols[1] = plus(cols[1], 1, cols[0])
    rows[0] = plus(rows[0], -1, rows[1])
    negative("unit coefficients but shared vector", lambda: bad(q), "disjoint")
    q = deepcopy(w)
    for x in q[4][1]:
        x[0][0] = False
    negative("Boolean matrix entry", lambda: bad(q), "integer matrix")
    for malformed in (None, 0, [True], "0", [[], []], [[0], [[1, 2, 3, 4, 5]]]):
        require(not C(malformed, w) and not M(malformed, r), "malformed K")
        require(not C(k, malformed) and not M(k, malformed), "malformed witness")
    print("All malformed lists rejected. No 4D obstruction tested.")


if __name__ == "__main__":
    main()

