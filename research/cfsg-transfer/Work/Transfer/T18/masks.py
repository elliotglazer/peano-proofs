"""Reconstruct and exhaust the binary forms in HSS (4.3), Case 49.

Only S43OddGap7FLData.lean is read, as data. The group action and the
three tests are reconstructed independently of the Lean lookup tables.
"""

import argparse
from hashlib import sha256
from itertools import permutations, product
import json
import os
from pathlib import Path
import re
import subprocess


PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
DATA = "CFSG/Quasithin/EmptyFaithful/Stellmacher/S43OddGap7FLData.lean"
DIGEST = "1104704969bb5d99932a54e6b7d3fb52dbbadd693b811cca38f1d7d7ad3aa41e"

ID = tuple(range(5))
G = tuple(permutations(ID))  # Lexicographic order is FLData.pos.
G4 = (1, 2, 3, 0, 4)
T = (ID, (2, 1, 0, 3, 4), (0, 3, 2, 1, 4), (2, 3, 0, 1, 4))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def mul(s, t):
    return tuple(s[j] for j in t)


def inv(s):
    return tuple(s.index(j) for j in ID)


def act(s, w):
    """Permute the coordinates of a five-bit vector."""
    return sum(((w >> i) & 1) << j for i, j in enumerate(s))


def projection(w):
    return (w ^ (w >> 2)) & 3


D = set(T) | {mul(G4, t) for t in T}


def read_data(repository):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR"):
        env.pop(key, None)
    raw = subprocess.check_output(
        ["git", "--no-lazy-fetch", "--no-replace-objects", "-C",
         str(repository.resolve(strict=True)), "cat-file", "blob", PIN + ":" + DATA],
        env=env,
    )
    check(sha256(raw).hexdigest() == DIGEST, "Unexpected data blob")
    fields = {}
    for paragraph in raw.decode("utf-8").split("\n\n"):
        match = re.match(r"@\[expose\] def (\w+) .*? := (.*)", paragraph, re.S)
        if match:
            fields[match[1]] = match[2].strip()

    def permutation_literal(match):
        f, g = (tuple(json.loads(v)) for v in match.groups())
        check(len(f) == len(g) == 5 and mul(f, g) == mul(g, f) == ID,
              "Inconsistent permutation and inverse")
        return json.dumps(f)

    def perm_list(name):
        return json.loads(re.sub(r"pm !(\[[0-4, ]+\]) !(\[[0-4, ]+\])",
                                 permutation_literal, fields[name]))

    reps = list(map(tuple, perm_list("orbRepL")))
    points = list(map(tuple, perm_list("ptRepL")))
    triples = [tuple(map(tuple, row)) for row in perm_list("witL")]
    check((len(reps), len(points), len(triples)) == (7, 30, 11)
          and all(len(row) == 3 for row in triples), "Unexpected test dimensions")
    check({mul(x, t) for x in points for t in T} == set(G), "Incomplete coset list")
    orbits, vectors = (json.loads(fields[k]) for k in ("prmOrbL", "prmMaskL"))
    check(len(orbits) == len(vectors) == 18 and set(orbits) == set(range(7)),
          "Unexpected parameter list")
    expected = []
    for i in range(18):
        chunks = re.findall(r"0x[0-9a-fA-F]+", fields[f"col{i}"])
        check(bool(chunks), f"Missing column {i}")
        expected.append(sum(int(v, 16) << (256 * j) for j, v in enumerate(chunks)))
    return reps, points, triples, list(zip(orbits, vectors)), expected


def extend(rep, w):
    """Extend f(rep)=w on T rep T and its inverse, or detect a conflict.

    For c(x,y)=x f(x^-1 y), symmetry forces f(rep^-1)=rep^-1 w.
    Left T acts on values, right T fixes them, and f vanishes on D.
    """
    f = dict.fromkeys(D, 0)
    r = inv(rep)
    for u, v in ((rep, w), (r, act(r, w))):
        for a, b in product(T, repeat=2):
            s = mul(mul(a, u), b)
            image = act(a, v)
            if f.setdefault(s, image) != image:
                return None
    return f


def verify_basis(reps, parameters):
    covered = D.copy()
    dimensions = []
    for i, r in enumerate(reps):
        orbit = set(extend(r, 0)) - D
        check(orbit and covered.isdisjoint(orbit), f"Overlap at orbit {i}")
        covered.update(orbit)
        allowed = {w for w in range(32)
                   if bin(w).count("1") % 2 == 0 and extend(r, w) is not None}
        span = {0}
        for j, w in parameters:
            if j == i:
                check(w not in span, f"Dependent vector at orbit {i}")
                span |= {u ^ w for u in span}
        check(span == allowed, f"Wrong span at orbit {i}")
        dimensions.append(len(span).bit_length() - 1)
    check(covered == set(G), "Orbit coverage failed")
    check(dimensions == [2, 3, 4, 2, 2, 3, 2], "Dimension check failed")
    return dimensions


def build_column(f, points, triples):
    """Pack the three linear tests of FLVerB and FLVerC, low bits first."""
    def c(a, b):
        return act(a, f.get(mul(inv(a), b), 0))

    value = 0
    for i, a in enumerate(points):
        pair = projection(c(a, ID)) | (projection(c(a, G4)) << 2)
        value |= pair << (4 * i)
    for i, (a, b, d) in enumerate(triples):
        x = c(a, ID) ^ c(b, ID) ^ c(d, ID)
        y = c(a, G4) ^ c(b, G4) ^ c(d, G4)
        q = projection(c(a, b) ^ c(a, d) ^ c(b, d))
        value |= (x | (y << 5) | (q << 10)) << (120 + 12 * i)
    for i, k in enumerate(G):
        pair = 0
        for j, s in enumerate((k, mul(k, G4))):
            pair |= projection(act(inv(k), c(ID, s) ^ c(G4, s))) << (2 * j)
        value |= pair << (252 + 4 * i)
    return value


def admissible(value):
    """All nonzero point pairs must coincide and have distinct nonzero entries."""
    common = 0
    for _ in range(30):
        pair = value & 15
        value >>= 4
        if pair:
            a, b = pair & 3, pair >> 2
            if not a or not b or a == b or (common and pair != common):
                return False
            common = pair
    return True


def counts(columns):
    # Traverse all coefficient choices in Gray order, toggling a single column.
    bins = [0] * 4
    value = 0
    for i in range(1 << len(columns)):
        if i:
            value ^= columns[(i & -i).bit_length() - 1]
        if admissible(value):
            zero = (value >> 252) == 0
            # Each 12-bit triple field contains two 5-bit sums and a 2-bit value.
            witness = any(((value >> offset) & 4095) in (1024, 2048, 3072)
                          for offset in range(120, 252, 12))
            bins[zero + 2 * witness] += 1
    return tuple(bins)  # Neither, zero alone, witness alone, both.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="Local AxiomMath/CFSG Git repository")
    repository = parser.parse_args().repository
    try:
        reps, points, triples, parameters, expected = read_data(repository)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(f"Cannot read pinned data {PIN}:{DATA} ({error})")
    dims = verify_basis(reps, parameters)
    columns = []
    for i, (j, w) in enumerate(parameters):
        col = build_column(extend(reps[j], w), points, triples)
        check(col == expected[i], f"Reconstruction mismatch at column {i}")
        columns.append(col)
    clean = counts(columns)
    check(clean == (0, 66, 128, 46), f"Unexpected enumeration {clean}")
    changed = columns.copy()
    changed[14] ^= 1 << 252
    control = counts(changed)
    check(control == (33, 33, 151, 23), f"Unexpected corruption result {control}")
    print("Orbit dimensions", *dims)
    print(f"Columns matched {len(columns)}/18")
    print(f"Tested {1 << len(columns)} masks, admissible {sum(clean)}")
    print(f"Zero only {clean[1]}, witness only {clean[2]}, both {clean[3]}, failures {clean[0]}")
    print(f"Column 14 bit 252 flipped, failures {control[0]}")


if __name__ == "__main__":
    main()
