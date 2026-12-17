#!/usr/bin/env python3
"""Exact low-order tests of the connected tree prescription.

Bit i names the i-th internal edge. Rooted trees are unordered trees at a
root, and edge order is the depth-first order for one sorted representation.
A tube is encoded by the mask of its edges. A face is the family of its
proper tubes. The top support is implicit. Finite evidence only.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product


def need(condition, why):
    if not condition:
        raise ValueError(why)


def count_bits(n):
    return bin(n).count('1')


def sign(n):
    return 1 - 2*(n % 2)


def bits(mask):
    while mask:
        a = mask & -mask
        yield a
        mask -= a


def proper(mask):
    a = mask
    while a > 1:
        a = (a-1) & mask
        if a:
            yield a


@cache
def rooted(n):
    """Unlabeled rooted trees on n+1 vertices by adding the last branch."""
    if not n:
        return ((),)
    return tuple(sorted({tuple(sorted(t + (u,)))
                         for k in range(n)
                         for t in rooted(n-1-k) for u in rooted(k)}))


def line_graph(tree):
    endpoints = []

    def traverse(t, vertex):
        for branch in t:
            target = len(endpoints)+1
            endpoints.append({vertex, target})
            traverse(branch, target)

    traverse(tree, 0)
    return {1 << j: sum((1 << i) for i, e in enumerate(endpoints)
                         if i != j and (e & edge))
            for j, edge in enumerate(endpoints)}


def neighbors(mask, graph):
    result = 0
    for edge in bits(mask):
        result |= graph[edge]
    return result & ~mask


def connected(mask, graph):
    seen = mask & -mask
    while True:
        new = neighbors(seen, graph) & mask
        if not new:
            return seen == mask
        seen |= new


def compatible(s, t, graph):
    if s & t:
        return s & t in (s, t)
    return not (neighbors(s, graph) & t)


def key(mask):
    return -count_bits(mask), mask


def all_faces(tubes, graph):
    """Enumerate the cliques of the independently defined compatibility graph."""
    def visit(face, candidates):
        yield face
        for i, t in enumerate(candidates):
            following = [u for u in candidates[i+1:] if compatible(t, u, graph)]
            yield from visit(face + (t,), following)

    return tuple(visit((), sorted(tubes, key=key)))


def subdivision(top, tubes):
    vertices = frozenset(bits(top))
    facets = {vertices - {v} for v in vertices}
    for t in sorted(tubes, key=key):
        if count_bits(t) == 1:
            continue
        face = frozenset(bits(t))
        star = {f for f in facets if face <= f}
        need(star, "missing face in stellar subdivision")
        facets -= star
        for f in star:
            facets.update((f-{v}) | {t} for v in face)
    return facets


def columns(top, faces, graph, error=False):
    """Expand one x_R at a time in a product.

    The order is large supports first, ties by edge mask. The movement of
    the new factor to canonical position has its own graded interchange.
    """
    result = {}
    for face in faces:
        sequence = (top,) + face
        # Descending sizes allow attaching each old tube to its nearest parent.
        children = {r: [] for r in sequence}
        for i, t in enumerate(sequence[1:], 1):
            p = next(r for r in reversed(sequence[:i]) if r & t == t)
            children[p].append(t)
        residual = {r: r - sum(children[r]) for r in sequence}
        degree = {r: 1 - count_bits(residual[r]) for r in sequence}
        need(all(residual.values()), "empty node")
        need(sum(degree.values()) == 1+len(face)-count_bits(top), "wrong degree")
        col = {}
        for i, r in enumerate(sequence):
            rest = residual[r]
            if count_bits(rest) < 2:
                continue
            at = {t: neighbors(t, graph) & rest for t in children[r]}
            # Two surviving edges touch if they already did, or if they meet
            # at a new vertex obtained by contracting a child.
            quotient = {a: graph[a] & rest for a in bits(rest)}
            for linked in at.values():
                for a in bits(linked):
                    quotient[a] |= linked ^ a
            for a in proper(rest):
                if not connected(a, quotient):
                    continue
                b = rest ^ a
                new = a + sum(t for t, reach in at.items() if a & reach)
                inv = sum(count_bits((b & (bit-1))) for bit in bits(a))
                power = count_bits(b)-1+inv + sum(degree[t] for t in sequence[:i])
                if not error:
                    passes = sum(degree[t] for t in sequence[i+1:]
                                 if key(t) < key(new))
                    power += (1-count_bits(a)) * passes
                target = tuple(sorted(face+(new,), key=key))
                need(target not in col, "duplicate product")
                col[target] = sign(power)
        result[face] = col
    return result


def d2(col):
    fail = 0
    for middle in col.values():
        sums = defaultdict(int)
        for v, a in middle.items():
            for w, b in col[v].items():
                sums[w] += a*b
        fail += sum(c != 0 for c in sums.values())
    return fail


def rank_mod_two(cols, rows):
    pivots = {}
    index = {x: i for i, x in enumerate(rows)}
    for col in cols:
        value = sum(1 << index[x] for x in col)
        while value:
            lead = value.bit_length()-1
            if lead in pivots:
                value ^= pivots[lead]
            else:
                pivots[lead] = value
                break
    return len(pivots)


def trees():
    count = cells = entries = wrong = 0
    for n in range(1, 7):
        top = (1 << n)-1
        for tree in rooted(n):
            graph = line_graph(tree)
            need(connected(top, graph), "line graph not connected")
            tubes = [a for a in proper(top) if connected(a, graph)]
            faces = all_faces(tubes, graph)
            f0 = {frozenset(t) for t in faces if len(t) == n-1}
            need(f0 == subdivision(top, tubes), "stellar facets disagree")
            col = columns(top, faces, graph)
            for t in faces:
                if len(t) == n-2:
                    need(sum(col[t].values()) == 0, "augmentation not a chain map")
                for j in range(len(t)):
                    need(t in col[t[:j] + t[j+1:]], "missing incidence")
            need(d2(col) == 0, "signed square")
            wrong += d2(columns(top, faces, graph, error=True))
            levels = {i: [t for t in faces if len(t) == i] for i in range(n)}
            prev = 0
            for i in range(n):
                r = rank_mod_two((col[t] for t in levels[i]), levels.get(i+1, ()))
                need(len(levels[i])-prev-r == (i == n-1), "cohomology test")
                prev = r
            count += 1
            cells += len(faces)
            entries += sum(len(c) for c in col.values())
    need(wrong, "missing interchange control")
    print(f"through 6 edges | {count} rooted trees | {cells} faces | {entries} entries")
    print("stellar facets, signed incidence, square, augmentation and mod-2 ranks agree")
    print(f"without graded interchange in reordering products | {wrong} nonzero square entries")


def shuffles():
    # For each letter index an integer in 0..2 specifies its factor. The
    # output order inside each factor is fixed. A binary mask supplies the
    # parities of the suspended letters. The inversion count is relative to
    # the unshuffled grouped order.
    total = wrong = 0
    for m in range(7):
        for slots in product(range(3), repeat=m):
            inv = [(a, b) for a, b in combinations(range(m), 2)
                   if slots[a] > slots[b]]
            for mask in range(1 << m):
                active = [(a, b) for a, b in inv if ((mask>>a) & (mask>>b) & 1)]
                original = sign(len(active))
                for cut in range(m+1):
                    inside = sum((b < cut) or (a >= cut) for a, b in active)
                    crossing = sum(1 for s in range(3) for t in range(s)
                                   if (sum(1 for j in range(cut)
                                           if slots[j] == s and mask & (1 << j))
                                       * sum(1 for j in range(cut, m)
                                             if slots[j] == t and mask & (1 << j))) % 2)
                    need(sign(inside+crossing) == original, "cut sign")
                    wrong += sign(inside) != original
                    total += 1
    need(wrong, "prefix-suffix sign control")
    print(f"3 stationary slots through 6 letters | {total} signed cuts agree")
    print(f"without prefix-suffix sign | {wrong} failures")


def diagonal():
    # 2 denotes I. The boundary is d(I tensor I)=dI tensor I-I tensor dI.
    delta = Counter({(0, 2): 1, (2, 1): 1})
    delta.subtract({(a, b): 1 for b, a in list(delta)})
    minus_boundary = Counter({(1, 2): -1, (0, 2): 1, (2, 1): 1, (2, 0): -1})
    need(delta == minus_boundary and any(delta.values()), "permutation control")
    print("ordered diagonal minus interchange equals -d(I tensor I), nonzero")


if __name__ == "__main__":
    diagonal()
    trees()
    shuffles()

