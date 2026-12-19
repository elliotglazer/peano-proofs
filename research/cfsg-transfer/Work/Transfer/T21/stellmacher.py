"""Finite checks for the two four-letter assertions in Stellmacher.md.

All states denote right cosets of <a,b,c> in the given finite group.
Only proven equalities are merged. A cap is a failure condition.
Run using Python 3 without optimization.
"""

from collections import Counter
from itertools import permutations

A, B, C, D = [(i,) for i in range(1, 5)]


def inv(word):
    return tuple(-x for x in reversed(word))


def conj(word, by):
    return inv(by) + word + by


def alternatives(p, q):
    return (
        (p + q,),
        (p + inv(q),),
        (p + q + inv(p) + inv(q),),
        ((p + q) * 2,),
        ((p + inv(q)) * 2,),
        ((p + q) * 5, (p + q + p + inv(q)) * 2,
         (p + inv(q)) * 5, (p + inv(q) + p + q) * 2),
    )


def evaluate(word, generators):
    identity = tuple(range(len(generators[0])))
    out = identity
    for letter in word:
        p = generators[abs(letter) - 1]
        if letter < 0:
            p = tuple(p.index(i) for i in identity)
        out = tuple(out[p[i]] for i in identity)
    return out


def check_pairs():
    # Every nonidentity element of order three in A5 is a 3-cycle.
    identity = tuple(range(5))
    cycles = [g for g in permutations(identity) if g != identity
              and evaluate(A * 3, (g,)) == identity]
    assert len(cycles) == 20
    summary = Counter()
    for x in cycles:
        for y in cycles:
            ranks = [i for i, rels in enumerate(alternatives(A, B))
                     if all(evaluate(w, (x, y)) == identity for w in rels)]
            assert ranks
            summary[ranks[0]] += 1
    assert sum(summary.values()) == 400
    print("A5 ordered pairs", sorted(summary.items()))


def force_loop(relations, cap=30000):
    """Verify that right multiplication by d fixes the base coset."""
    parent = [0]
    edges = [{}]

    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def merge(u, v):
        pending = [(u, v)]
        while pending:
            i, j = pending.pop()
            i, j = sorted((find(i), find(j)))
            if i == j:
                continue
            parent[j] = i
            for letter, nxt in edges[j].items():
                if letter in edges[i]:
                    pending.append((edges[i][letter], nxt))
                else:
                    edges[i][letter] = nxt
            edges[j].clear()

    def step(i, letter):
        i = find(i)
        if letter not in edges[i]:
            k = len(parent)
            if k >= cap:
                raise ValueError("unverified at row cap")
            edges[i][letter] = k
            parent.append(k)
            edges.append({-letter: i})
        return find(edges[i][letter])

    for letter in range(1, 4):
        edges[0][letter] = edges[0][-letter] = 0
    delta = step(0, 4)
    i = 0
    while i < len(parent) and find(delta) != 0:
        if find(i) == i:
            for word in relations:
                j = i
                for letter in word:
                    j = step(j, letter)
                merge(i, j)
        i += 1
    if find(delta) != 0:
        raise ValueError("no proof of membership")
    return len(parent)


def verify(kind):
    base = (A * 3, B * 3, C * 3, D * 3, (A+B) * 2, (A+C) * 2,
            (B+C) * 2, (A+D) * 2)
    if kind == "star":
        base += ((B+D) * 2,)
        allowed = [C]
    else:
        allowed = [B, C, conj(B, A), conj(C, A), conj(B, inv(A)), conj(C, inv(A))]
    sizes = []
    successes = set()

    def split(p, q, rels, branches):
        for i, extra in enumerate(alternatives(p, q)):
            extended = rels + extra
            if q == D and p in allowed and i == 3:
                assert (p + D) * 2 in extended
                successes.add(p)
            elif i in branches:
                branches[i](extended)
            else:
                sizes.append(force_loop(extended))

    if kind == "star":
        def final(rels):
            split(A, conj(D, inv(C)), rels, {})

        def penultimate(rels):
            split(A, conj(D, inv(B)), rels, {5: final})

        split(C, D, base, {4: penultimate, 5: penultimate})
    else:
        def with_negative_a(rels):
            split(conj(B, inv(A)), D, rels, {})

        def with_c(rels):
            split(conj(C, A), D, rels, {5: with_negative_a})

        def with_b(rels):
            split(conj(B, A), D, rels, {4: with_c, 5: with_c})

        def after_b(rels):
            split(C, D, rels, {4: with_b, 5: with_b})

        split(B, D, base, {4: after_b, 5: after_b})

    assert successes.issubset(allowed)
    print(kind, "membership leaves", len(sizes), "largest table", max(sizes),
          "total rows", sum(sizes), "distinct successful comparisons", len(successes))


def negative_controls():
    # An unforced d and an exhausted budget must both be rejected.
    for rels, cap in [((D * 3,), 2), ((D * 2,), 3)]:
        try:
            force_loop(rels, cap)
        except ValueError:
            continue
        raise AssertionError("false positive")
    assert evaluate((A + B) * 2, ((1, 2, 0), (0, 1, 2))) != (0, 1, 2)
    print("negative controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    check_pairs()
    verify("star")
    verify("extend")
    negative_controls()
