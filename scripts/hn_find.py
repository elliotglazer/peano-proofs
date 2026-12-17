"""Search an exact finite sample for an induced (k+1)-chromatic subgraph.

Discovery returns a proper colouring or a vertex-choice tree. The independent
certificate reader in hn_unit expands and validates the entire final tree.
"""

from functools import reduce
from math import gcd, isqrt
from operator import xor

import hn_unit
from hn_programs import require
from hn_reflection import add_squared, classes


def ball(d, radius2, q, roots=(), cap=5000):
    """Coefficient vectors whose mean squared numerator norm is <= radius2."""
    hn_unit.integer(q)
    hn_unit.integer(radius2, 0)
    hn_unit.integer(cap)
    if d == 2:
        require(len(roots) <= 14, "radicand count")
        basis = sorted(classes(roots))
        weights = [r for r in basis for _ in range(2)]
    else:
        require(not roots, "radicands are only used in the plane")
        weights = [1]*d + ([2]*d if d < 5 else [])
    points = []

    def recurse(j, left, row):
        if j < len(weights):
            a = isqrt(left//weights[j])
            for v in range(-a, a+1):
                recurse(j+1, left-weights[j]*v*v, row+[v])
            return
        require(len(points) < cap, "sample vertex limit")
        if d == 2:
            terms = [[r, row[2*i], row[2*i+1]] for i, r in enumerate(basis)
                     if row[2*i] or row[2*i+1]]
            points.append({"terms": terms, "levels": []})
        else:
            if d >= 5:
                row += [0]*d
            factor = gcd(q, *row)
            points.append([q//factor]+[v//factor for v in row])

    recurse(0, radius2, [])
    if d == 2:
        return {"radicands": list(roots), "denominator": q, "points": points}
    if d < 5:
        # Order by the irrational components first to break ties in the search.
        points.sort(key=lambda v: tuple((q//v[0])*t for t in v[d+1:]+v[1:d+1]))
    return points


def bits(n):
    while n:
        first = n & -n
        yield first.bit_length()-1
        n -= first


def decide(graph, palette, subset, budget):
    tree = []
    choices = [subset]*palette
    assignment = [-1]*len(graph)

    def visit(left, used):
        if not left:
            return assignment.copy()
        require(budget[0] > 0, "colour search node limit")
        budget[0] -= 1
        # Exact bit sets for the number of available names at each vertex.
        counts = [left]+[0]*palette
        for i in range(palette):
            for j in range(i, -1, -1):
                counts[j+1] |= counts[j] & choices[i]
                counts[j] &= ~choices[i]
        candidates = next(v for v in counts if v)
        x = max(bits(candidates), key=lambda j: (graph[j] & left).bit_count())
        tree.append(x)
        for a in range(min(palette, used+1)):
            if choices[a] & (1 << x):
                assignment[x] = a
                old = choices[a]
                choices[a] &= ~graph[x]
                trial = visit(left ^ (1 << x), max(used, a+1))
                if trial is not None:
                    return trial
                choices[a] = old
                assignment[x] = -1
        return None

    return visit(subset, 0), tree


def extract(n, edges, k, nodes):
    """Minimize a noncolourable sample by vertex deletion."""
    budget = [hn_unit.integer(nodes)]
    if k >= n:
        return {"sample_k_colouring": list(range(n)), "calls": 0}
    graph = [0]*n
    for i, j in edges:
        graph[i] |= 1 << j
        graph[j] |= 1 << i
    all_vertices = (1 << n)-1
    colouring, tree = decide(graph, k, all_vertices, budget)
    if colouring is not None:
        hn_unit.labels(colouring, n, k)
        require(all(colouring[i] != colouring[j] for i, j in edges), "bad search answer")
        return {"sample_k_colouring": colouring, "calls": nodes-budget[0]}

    # A failed branch refers only to vertices present in its tree.
    keep = sum(1 << v for v in set(tree))
    for v in sorted(bits(keep), key=lambda x: (graph[x].bit_count(), x)):
        if not (keep >> v) & 1:
            continue
        smaller = keep ^ (1 << v)
        colouring, trace = decide(graph, k, smaller, budget)
        if colouring is None:
            keep = sum(1 << x for x in set(trace))
            tree = trace
    vs = list(bits(keep))
    index = {v: i for i, v in enumerate(vs)}
    pairs = [(index[i], index[j]) for i, j in edges if i in index and j in index]
    tree = [index[i] for i in tree]
    proper, _ = decide(graph, k+1, keep, budget)
    require(proper is not None, "failed upper colouring")
    proper = hn_unit.labels([proper[i] for i in vs], len(vs), k+1)
    require(all(proper[i] != proper[j] for i, j in pairs), "invalid upper bound")
    hn_unit.lower(len(vs), k, pairs, [1]*len(pairs), 1, tree)
    return {"vertices_in_sample": vs, "chromatic_number": k+1, "edges": pairs,
            "proper": proper, "tree": tree, "calls": nodes-budget[0]}


def walk(d, q, steps, roots=(), cap=3000, trials=2_000_000, hamming=None):
    """All points at graph distance at most steps in a lattice of denominator q.

    The sum of weighted coefficient squares in a numerator is the average
    of its squared norm over the embeddings. For a unit step it must equal q^2.
    """
    hn_unit.integer(q)
    hn_unit.integer(steps, 0)
    hn_unit.integer(cap)
    hn_unit.integer(trials)
    if d == 2:
        require(len(roots) <= 14, "radicand count")
        basis = sorted(classes(roots))
    else:
        require(not roots, "radicands are only used in the plane")
        basis = [1, 2] if d < 5 else [1]
    weights = [r for r in basis for _ in range(d)]
    zero = (0,)*len(weights)
    directions = []

    def visit(left, suffix):
        nonlocal trials
        trials -= 1
        require(trials >= 0, "direction work limit")
        j = len(weights)-1-len(suffix)
        if j < 0:
            if left == 0:
                if d == 2:
                    coeff = {}
                    for i in range(2):
                        add_squared(coeff, {a: t for a, t in zip(basis, suffix[i::2]) if t})
                    if any(v for key, v in coeff.items() if key != 1):
                        return
                elif d < 5 and any(suffix[d:]):
                    if sum(x*y for x, y in zip(suffix[:d], suffix[d:])):
                        return
                directions.append(suffix)
            return
        k = isqrt(left//weights[j])
        for v in range(-k, k+1):
            visit(left-weights[j]*v*v, (v,)+suffix)

    visit(q*q, ())
    indices = {zero: 0}
    queue = [zero]
    pairs = []
    end = 1
    for depth in range(steps+1):
        start, end = (0 if depth == 0 else end), len(queue)
        if start == end:
            break
        for i in range(start, end):
            for delta in directions:
                p = tuple(x+y for x, y in zip(queue[i], delta))
                if p not in indices and depth < steps:
                    require(len(queue) < cap, "walk vertex limit")
                    indices[p] = len(queue)
                    queue.append(p)
                j = indices.get(p)
                if j is not None and j < i:
                    pairs.append((j, i))
    if hamming is not None:
        require(d >= 5 and d & (d-1) == 0 and 0 <= hn_unit.integer(hamming, 0) <= d,
                "Hamming section needs rational dimension 2^m and at most d signs")
        # Extended binary Hamming code on the unreduced numerator. Retain
        # the induced graph, including pairs joining two boundary points.
        keep = [i for i, v in enumerate(queue) if all(x <= 0 for x in v[:hamming])
                and sum(v) % 2 == 0
                and reduce(xor, (j for j, a in enumerate(v) if a % 2), 0) == 0]
        rank = {i: j for j, i in enumerate(keep)}
        queue = [queue[i] for i in keep]
        pairs = [(rank[i], rank[j]) for i, j in pairs if i in rank and j in rank]
    points = []
    for v in queue:
        if d == 2:
            terms = [[r, v[2*j], v[2*j+1]] for j, r in enumerate(basis)
                     if v[2*j] or v[2*j+1]]
            points.append({"terms": terms, "levels": []})
        else:
            factor = gcd(q, *v)
            row = [q//factor]+[t//factor for t in v]
            points.append(row+[0]*d if d >= 5 else row)
    if d == 2:
        points = {"radicands": list(roots), "denominator": q, "points": points}
    return points, {"vertices": len(queue), "edges": sorted(pairs), "directions": len(directions)}
