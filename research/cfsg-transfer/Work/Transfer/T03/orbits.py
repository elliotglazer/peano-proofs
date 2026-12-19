"""Check the five orbital rows of Analysis.md §3 in exact arithmetic.

Python 3.8+ with the standard library. By default use the constants below.
With --git-dir DIR, also compare all inputs with the two pinned Lean blobs.
This checks numerical identities, not the construction of the orbitals.
"""

import argparse
from fractions import Fraction
from itertools import product
import json
import re
import subprocess


PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
BASE = "CFSG/Monster/B/E6/"
I = range(5)

# StdF4HeckeData.lean 27–36, hMat[j][l][i] as in StdF4Orbital.lean 249.
H = [
    [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0],
     [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]],
    [[0, 1782, 0, 0, 0], [1, 85, 672, 1024, 0], [0, 27, 27, 1728, 0],
     [0, 1, 42, 715, 1024], [0, 0, 0, 891, 891]],
    [[0, 0, 44352, 0, 0], [0, 672, 672, 43008, 0], [1, 27, 2916, 8640, 32768],
     [0, 42, 210, 22596, 21504], [0, 0, 693, 18711, 24948]],
    [[0, 0, 0, 1824768, 0], [0, 1024, 43008, 732160, 1048576],
     [0, 1728, 8640, 929664, 884736], [1, 715, 22596, 824560, 976896],
     [0, 891, 18711, 850014, 955152]],
    [[0, 0, 0, 0, 2097152], [0, 0, 0, 1048576, 1048576],
     [0, 0, 32768, 884736, 1179648], [0, 1024, 21504, 976896, 1097728],
     [1, 891, 24948, 955152, 1116160]],
]

# StdF4Orbital.lean 289, 305–307.
K = [1, 1782, 44352, 1824768, 2097152]
P = [
    [1, -297, 5544, -38016, 32768],
    [1, -37, 84, 464, -512],
    [1, 27, -108, -432, 512],
    [1, 243, 1260, 2592, -4096],
    [1, 1782, 44352, 1824768, 2097152],
]


def pinned_lines(git_dir, name):
    obj = f"{PIN}:{BASE}{name}.lean"
    cmd = ["git", "--no-replace-objects", "--no-lazy-fetch", "--no-optional-locks",
           "--git-dir", git_dir, "-c", "protocol.allow=never", "cat-file", "blob", obj]
    return subprocess.check_output(cmd).decode("utf-8").splitlines()


def compare_literal(lines, start, end, name, expected):
    # Only the fixed integer arrays in these declarations. Never evaluate source.
    header, sep, body = "\n".join(lines[start - 1:end]).partition(":=")
    if not sep or "def " + name + " " not in header:
        raise ValueError(f"missing declaration {name} at line {start}")
    body = body.replace("![", "[")
    if not re.fullmatch(r"[\[\],0-9\s-]+", body) or json.loads(body) != expected:
        raise ValueError(f"{name} differs from the pinned input")


def check_sources(git_dir):
    hecke = pinned_lines(git_dir, "StdF4HeckeData")
    orbital = pinned_lines(git_dir, "StdF4Orbital")
    compare_literal(hecke, 27, 36, "hMat", H)
    compare_literal(orbital, 289, 289, "orbK", K)
    compare_literal(orbital, 305, 307, "orbP", P)


def orbital_checks(h, rows):
    """Yield (row, left orbital, output orbital, left side minus right side)."""
    for r, j, ell in product(I, repeat=3):
        lhs = sum(h[j][ell][i] * rows[r][i] for i in I)
        yield r, j, ell, lhs - P[r][j] * rows[r][ell]


def corruption_control(rows):
    # Each individual coefficient is tested on a fresh alteration of the table.
    # All five columns of row zero are nonzero. Its first failure must be at
    # exactly (j, ell), with a residual equal to the altered column's weight.
    changed = [[row[:] for row in plane] for plane in H]
    count = 0
    for j, ell, i in product(I, repeat=3):
        changed[j][ell][i] += 1
        failure = next((x for x in orbital_checks(changed, rows) if x[-1]), None)
        changed[j][ell][i] -= 1
        if failure != (0, j, ell, rows[0][i]):
            raise ValueError(f"failed corruption control at {(j, ell, i)}")
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git-dir", help="compare with the locally available pinned Git objects")
    args = parser.parse_args()
    if args.git_dir is not None:
        check_sources(args.git_dir)
        print("Matched hMat, orbK, orbP at", PIN)

    if not (len(H) == len(P) == len(K) == 5 and all(k > 0 for k in K)
            and all(len(plane) == 5 for plane in H)
            and all(len(v) == 5 for plane in H for v in plane)
            and all(len(v) == 5 and v[0] == 1 for v in P)):
        raise ValueError("invalid dimensions, valencies or row normalization")

    rows = [[Fraction(row[i], K[i]) for i in I] for row in P]
    count = 0
    for r, j, ell, delta in orbital_checks(H, rows):
        if delta:
            raise ValueError(f"sph_check failed at {(r, j, ell)} with residual {delta}")
        count += 1

    scalars = [sum(P[r][i] * rows[r][i] for i in I) for r in I]
    if scalars != [Fraction(4095, 2), Fraction(7735, 3564), Fraction(585, 308),
                   Fraction(3591, 44), 3968055]:
        raise ValueError(f"unexpected projector scalars {scalars}")

    # The graph interpretation assumes valency 693 and the map to relations
    # 0, 2, 4 in Exact3510Std.lean. Only its numerical consequences are checked.
    a, b = rows[0][2], rows[0][4]
    if (a - b, 1 - b) != (Fraction(7, 64), Fraction(63, 64)):
        raise ValueError("unexpected shift on the sum-zero subspace")
    a, b = rows[1][2], rows[1][4]
    if b >= 0:
        raise ValueError("the second row gives no upper bound")
    bound = -((1 - b) + (a - b) * 693) / b
    if bound != 10166:
        raise ValueError(f"unexpected vertex bound {bound}")

    rejected = corruption_control(rows)
    print("Orbital identities verified", count)
    print("Projector scalars", *scalars)
    print("Graph shift 9 and vertex bound", bound)
    print("Single-entry corruptions detected", rejected)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"orbital check failed: {exc}") from exc
