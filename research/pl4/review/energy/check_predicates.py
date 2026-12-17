#!/usr/bin/env python3
"""Diagnostics for the finite predicates in the PL article, Python 3.9+."""

from copy import deepcopy
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import runpy
import sys


PIN = "22803b5b1f65fd30db2b95d358e28a6cbbe35687a8c4e5752be3edf706f2ab80"


def demand(cond, where):
    if not cond:
        raise ValueError(where)


def subsets(s):
    for k in range(len(s) + 1):
        for t in combinations(sorted(s), k):
            yield frozenset(t)


def faces(facets):
    return set().union(*(set(subsets(s)) for s in facets))


def check_moves(ns, d):
    """Compare step to the incident-facet description in every small case."""
    old = frozenset(range(d + 2))
    facets = [old - {v} for v in sorted(old)]
    all_names = old | {d + 2}
    tests = yes = 0
    for indices in subsets(old):
        if not indices:
            continue
        fs = {facets[v] for v in indices}
        k = faces(fs)
        for omitted in sorted(all_names):
            both = all_names - {omitted}
            for a in subsets(both):
                b = both - a
                if not a or not b:
                    continue
                tests += 1
                left = {both - {v} for v in b}
                legal = ({s for s in fs if a <= s} == left
                         and not any(b <= s for s in fs))
                try:
                    out = ns["step"](k, d, [0, sorted(a), sorted(b)])
                except ns["Rejected"]:
                    demand(not legal, ("lost step", fs, a, b))
                    continue
                demand(legal, ("admitted step", fs, a, b))
                target = (fs - left) | {both - {u} for u in a}
                demand(out == faces(target), ("result", fs, a, b))
                back = ns["step"](out, d, [0, sorted(b), sorted(a)])
                demand(back == k, ("reverse", fs, a, b))
                yes += 1
    print("Moves", d, "tested", tests, "accepted and reversed", yes)


def expansions(p, filled):
    """List longer paths using only insertions."""
    for i, v in enumerate(p):
        yield p[:i] + [v] + p[i:]
        for w in (0, 1, 2):
            if w != v:
                yield p[:i] + [v, w] + p[i:]
        if filled and i + 1 < len(p) and p[i + 1] != v:
            w = 3 - v - p[i + 1]
            yield p[:i + 1] + [w] + p[i + 1:]


def check_paths(ns):
    loops = [[0]] + [[0, *p, 0] for r in range(6) for p in product(range(3), repeat=r)]
    for filled in (False, True):
        k = {s for s in subsets({0, 1, 2}) if filled or len(s) < 3}
        yes = 0
        for p in loops:
            larger = set(map(tuple, expansions(p, filled)))
            for q in loops:
                ok = ns["shortens"](k, q, p)
                demand(ok == (tuple(q) in larger), ("path", p, q, filled))
                yes += int(ok)
        print("Paths filled", filled, "tested", len(loops)**2, "accepted", yes)


def check_reversal(ns, n):
    """Transport the witnesses through a strictly decreasing label map."""
    old, (links, root, tree, reductions, bases), back = ns["standard"](n)
    order = sorted(old[0])
    f = {i: 2**130 - 37*i for i in order}
    code = [[f[i] for i in order], [[f[v] for v in a] for a in reversed(old[1])]]
    moves = [[1, list(reversed(order))]] + back
    demand(ns["M"](code, moves), "reversed labels in dimension four")

    fs = faces([frozenset(a) for a in old[1]])
    graph = {s for s in fs if len(s) == 2}
    traces = []
    for i in reversed(order):
        neighbors = [j for j in reversed(order) if frozenset({i, j}) in graph and j != i]
        traces.append([[1, neighbors]] + links[order.index(i)])
    newtree = [[f[v] for v in e] for e in tree]
    free = sorted(tuple(sorted(e)) for e in graph - set(map(frozenset, tree)))
    paths = {}
    for e, sequence in zip(free, reductions):
        i, j = e
        paths[(f[j], f[i])] = [[f[v] for v in reversed(p)] for p in sequence]
    sorted_paths = [paths[e] for e in sorted(paths)]

    mats = []
    unsigned = []
    for j, pair in enumerate(bases):
        simplices = sorted(tuple(sorted(s)) for s in fs if len(s) == j+1)
        idx = sorted(range(len(simplices)),
                     key=lambda i: sorted(f[v] for v in simplices[i]))
        unsigned.append([[[v[i] for i in idx] for v in a] for a in pair])
        sign = (-1)**(j*(j+1)//2)
        mats.append([[[sign*x for x in v] for v in a] for a in unsigned[-1]])

    witness = [traces, f[root], newtree, sorted_paths, mats]
    demand(ns["C"](code, witness), "reversed oriented witness")
    wrong = deepcopy(witness)
    wrong[-1] = unsigned
    try:
        ns["check_candidate"](code, wrong)
    except ns["Rejected"] as exc:
        demand(str(exc) == "coefficient", ("unexpected rejection", str(exc)))
    else:
        raise ValueError("missing orientation signs")
    print("Reversal", n, "subdivisions accepted. Missing signs rejected at coefficient.")


def main(path):
    demand(sha256(path.read_bytes()).hexdigest() == PIN, "checker version")
    ns = runpy.run_path(str(path))
    for d in (3, 4):
        check_moves(ns, d)
    check_paths(ns)
    for n in (0, 1, 3):
        check_reversal(ns, n)


if __name__ == "__main__":
    main(Path(sys.argv[1]))

