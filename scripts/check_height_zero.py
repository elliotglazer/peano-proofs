#!/usr/bin/env python3
"""Replay two height-zero cellular Bockstein fixtures over F_3.

No third-party dependencies. Run with no arguments to check, or provide
--export DIR to write JSON with facets, the bottom cocycle and top cycle.
No higher Milnor operations or uniform Smith–Toda existence are tested.
"""
from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json

P = 3


def orientations(vertices):
    sign = (-1) ** sum(a > b for i, a in enumerate(vertices)
                       for b in vertices[i + 1:])
    return tuple(sorted(vertices)), sign


def faces(facets):
    return [sorted({x for t in facets for x in combinations(t, size)})
            for size in range(1, 1 + max(map(len, facets)))]


def boundary(simplex):
    return ((simplex[:i] + simplex[i + 1:], (-1)**i)
            for i in range(len(simplex)))


def push_boundary(chain):
    out = defaultdict(int)
    for simplex, coefficient in chain.items():
        for face, sign in boundary(simplex):
            out[face] += sign * coefficient
    return {f: a for f, a in out.items() if a}


def rank_mod3(columns, rows):
    """Rank of the ordinary boundary matrix by sparse column operations."""
    indices = {face: j for j, face in enumerate(rows)}
    basis = {}
    for simplex in columns:
        v = {indices[f]: s % P for f, s in boundary(simplex)}
        while v:
            pivot = max(v)
            value = v[pivot]
            if pivot not in basis:
                basis[pivot] = {j: (a * value) % P for j, a in v.items()}
                break
            for j, a in basis[pivot].items():
                b = (v.get(j, 0) - value * a) % P
                if b:
                    v[j] = b
                else:
                    v.pop(j, None)
    return len(basis)


def suspension(facets, cocycle, chain, vertex):
    plus, minus = (vertex,), (vertex + 1,)
    return (
        [face + cone for face in facets for cone in (plus, minus)],
        {face + plus: value for face, value in cocycle.items()},
        {face + cone: value * sign for face, value in chain.items()
         for cone, sign in ((plus, 1), (minus, -1))},
    )


def fixture(k):
    n = 4 * k
    apex = 4 + n
    facets, chain = [], {}
    potential = {4: 0, apex: 0}

    def target_cochain(x, y):
        return 1 if (x, y) == (0, 1) else -1 if (x, y) == (1, 0) else 0

    for i in range(n):
        j = (i + 1) % n
        a, aa, b, bb = 4 + i, 4 + j, i % 4, j % 4
        candidate = (potential[a] + target_cochain(b, bb)) % P
        if aa in potential:
            assert potential[aa] == candidate
        else:
            potential[aa] = candidate
        for t, weight in (((a, aa, bb), 1), ((a, b, bb), -1),
                          ((apex, a, aa), -1)):
            face, sign = orientations(t)
            assert face not in chain
            facets.append(face)
            chain[face] = weight * sign
    f0 = faces(facets)
    cocycle = {}
    for x, y in f0[1]:
        assert x < y
        if y == apex:
            value = -potential[x]
        else:
            value = target_cochain(x % 4, y % 4)
        if value % P:
            cocycle[(x, y)] = value % P
    target_cycle = {(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 3): -1}
    assert push_boundary(chain) == {f: -k * a for f, a in target_cycle.items()}
    assert sum(cocycle.get(f, 0) * a for f, a in target_cycle.items()) == 1
    for t in f0[2]:
        assert sum(cocycle.get(f, 0) * a for f, a in boundary(t)) % P == 0

    for j in range(3):
        facets, cocycle, chain = suspension(facets, cocycle, chain,
                                             apex + 1 + 2 * j)
    fs = faces(facets)
    counts = list(map(len, fs))
    ranks = [0] + [rank_mod3(fs[q], fs[q-1]) for q in range(1, 6)] + [0]
    betti = [nq - ranks[q] - ranks[q + 1] for q, nq in enumerate(counts)]
    betti[0] -= 1
    delta = {t: sum(cocycle.get(f, 0) * a for f, a in boundary(t))
             for t in fs[5]}
    assert all(a % P == 0 for a in delta.values())
    assert all(a % P == 0 for a in push_boundary(chain).values())
    assert any(a % P for a in chain.values())
    pairing = sum((delta[t] // P) * a for t, a in chain.items()) % P
    assert betti == [0, 0, 0, 0, 1, 1]
    assert pairing == (-k // P) % P
    return {
        "p": P, "height": 0, "bottom_degree": 4, "winding": k,
        "f_vector": counts, "reduced_betti": betti,
        "bockstein_pairing": pairing, "accepts": pairing != 0,
        "facets": sorted(facets),
        "bottom_cocycle": [[f, a] for f, a in sorted(cocycle.items())],
        "top_cycle": [[f, a % P] for f, a in sorted(chain.items())],
    }


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--export", type=Path)
    args = p.parse_args()
    cases = (fixture(3), fixture(9))
    assert [f["accepts"] for f in cases] == [True, False]
    for f in cases:
        print(f'winding {f["winding"]}: f={f["f_vector"]}, '
              f'reduced betti={f["reduced_betti"]}, '
              f'Bockstein={f["bockstein_pairing"]}, accepts={f["accepts"]}')
        if args.export:
            args.export.mkdir(parents=True, exist_ok=True)
            path = args.export / f'winding-{f["winding"]}-mod-3.json'
            path.write_text(json.dumps(f, separators=(",", ":")) + "\n",
                            encoding="utf-8")


if __name__ == "__main__":
    main()
