#!/usr/bin/env python3
"""Exact diagnostic for the signs of the dg bar-cobar calculation.

Use the free algebra on letters X_i (one degree at a time) and dX_i.
The order of generators is fixed. The code of each atom records its
parity and whether the differential was already applied. A separator
is 0 inside a monomial, 1 between suspended letters of a block, and
2 between successive desuspended blocks.
"""

from collections import defaultdict
from itertools import product


def require(test, reason):
    if not test:
        raise ValueError(reason)


def minus(power):
    return 1 - 2*(power % 2)


def altered(sequence, pos, value):
    return sequence[:pos] + (value,) + sequence[pos+1:]


def add(out, term, value):
    out[term] += value
    if out[term] == 0:
        del out[term]


def differential(x, graded=False, split_sign=True):
    # Values 0 and 1 are d-available even and odd. The corresponding
    # d-images have codes 3 and 2 respectively, with changed parity.
    atoms, gaps = x
    out = defaultdict(int)
    left_blocks = left_letters = inside = 0
    for j, atom in enumerate(atoms):
        outer_sign = minus(left_blocks + left_letters)
        if atom < 2:
            add(out, (altered(atoms, j, 3-atom), gaps), outer_sign*minus(inside))
        inside += atom % 2
        if j == len(gaps) or gaps[j] == 0:
            continue
        if gaps[j] == 1:
            dual = minus(inside-1)
            if not graded:
                add(out, (atoms, altered(gaps, j, 0)), -outer_sign*dual)
            split = outer_sign*dual if split_sign else minus(left_blocks)
            add(out, (atoms, altered(gaps, j, 2)), split)
            left_letters += inside-1
        else:
            left_blocks += left_letters + inside
            left_letters = 0
        inside = 0
    return dict(out)


def project(x):
    atoms, gaps = x
    if 1 in gaps:
        return {}
    return {(atoms, (0,)*len(gaps)): 1}


def homotopy(x):
    atoms, gaps = x
    pos = next((i for i, v in enumerate(gaps) if v), None)
    if pos is None or gaps[pos] != 2:
        return {}
    return {(atoms, altered(gaps, pos, 1)): minus(sum(atoms[:pos+1])-1)}


def extended(op, vector):
    out = defaultdict(int)
    for x, value in vector.items():
        for y, a in op(x).items():
            add(out, y, a*value)
    return dict(out)


def check():
    total = higher = defects = 0
    graded = lambda x: differential(x, graded=True)
    bad = lambda x: differential(x, split_sign=False)
    for length in range(1, 6):
        choices = range(4) if length < 5 else range(2)
        for atoms in product(choices, repeat=length):
            for gaps in product(range(3), repeat=length-1):
                total += 1
                x = (atoms, gaps)
                dx = differential(x)
                require(not extended(differential, dx), "D^2")
                require(extended(project, dx) == extended(differential, project(x)),
                        "augmentation")
                defects += int(bool(extended(bad, bad(x))))
                if not any(gaps):
                    continue
                higher += 1
                combined = defaultdict(int, extended(homotopy, graded(x)))
                for y, a in extended(graded, homotopy(x)).items():
                    add(combined, y, a)
                require(dict(combined) == {x: 1}, "graded contraction")
    require(defects > 0, "omitted splitting sign undetected")
    print(f"dg blocks | D^2 and augmentation on {total} inputs | "
          f"graded contraction on {higher} higher inputs")
    print(f"negative control | {defects} nonzero squares after dropping splitting sign")


if __name__ == "__main__":
    check()

