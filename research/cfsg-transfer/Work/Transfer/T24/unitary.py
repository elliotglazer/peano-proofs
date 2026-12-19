"""Check the five unitary generators in Case 29 using Python 3 and local Git."""

import argparse
import itertools
import os
import re
import subprocess
from collections import deque


PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
SOURCE = "CFSG/LargeExtraspecial/S12InspPSUGen.lean"
VECTORS = list(itertools.product(range(4), repeat=4))
BASIS = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_tables(repository):
    """Read only the point and predecessor data from the pinned Git blob."""
    data = subprocess.check_output(
        ["git", "--no-lazy-fetch", "--no-replace-objects", "-C", repository,
         "cat-file", "blob", PIN + ":" + SOURCE],
        env=dict(os.environ, GIT_ALLOW_PROTOCOL="", GIT_OPTIONAL_LOCKS="0"),
    )
    lines = data.decode("utf-8").splitlines()
    points = re.findall(r"\bpt ([0-3]) ([0-3]) ([0-3]) ([0-3])\b",
                        "\n".join(lines[32:39]))
    parents = re.findall(r"\((\d+), (\d+)\)", "\n".join(lines[40:46]))
    return ([tuple(map(int, row)) for row in points],
            [tuple(map(int, row)) for row in parents])


def mul(a, b):
    """Represent bits as c0 + c1*w, reducing modulo w^2 + w + 1."""
    p = (b if a & 1 else 0) ^ (b << 1 if a & 2 else 0)
    return p ^ 7 if p & 4 else p


def hermitian(a, x):
    value = 0
    for u, v in zip(a, x):
        value ^= mul(mul(u, u), v)
    return value


def transvection(a, x):
    h = hermitian(a, x)
    return tuple(v ^ mul(h, u) for u, v in zip(a, x))


def normalize(x):
    c = next((v for v in x if v), 0)
    check(c != 0, "cannot normalize the zero vector")
    y = tuple(mul(mul(c, c), v) for v in x)
    check(tuple(mul(c, v) for v in y) == x, "normalization lost the original vector")
    return y


def check_points(points, parents):
    check(len(points) == len(parents) == 45, "unexpected data lengths")
    normalized = {v: normalize(v) for v in VECTORS if any(v)}
    isotropic = [v for v in normalized if hermitian(v, v) == 0]
    check(len(isotropic) == 135, "wrong number of nonzero isotropic vectors")
    check(len(set(points)) == 45 and set(points) == {normalized[v] for v in isotropic},
          "the point list does not cover the isotropic lines exactly once")
    check(all(hermitian(u, v) == 0 for u in points[:3] for v in points[:3]),
          "the first three points are not pairwise perpendicular")
    for k in range(5, 45):
        i, j = parents[k]
        check(0 <= i < k and 0 <= j < k, f"invalid predecessors at point {k}")
        check(normalize(transvection(points[i], points[j])) == points[k],
              f"wrong transvection at point {k}")


def unitary_order():
    """Each ordered orthonormal basis is the column list of one isometry."""
    unit = [v for v in VECTORS if hermitian(v, v) == 1]
    perp = {v: {w for w in unit if hermitian(v, w) == 0} for v in unit}
    total = 0
    for a in unit:
        for b in perp[a]:
            choices = perp[a] & perp[b]
            for c in choices:
                total += len(choices & perp[c])
    return total


def closure(seeds):
    """Multiply on the left by applying a generator to every column."""
    actions = []
    for a in seeds:
        t = {x: transvection(a, x) for x in VECTORS}
        check(any(t[x] != x for x in BASIS) and all(t[t[x]] == x for x in VECTORS),
              "not an involution")
        check(all(hermitian(t[x], t[y]) == hermitian(x, y)
                  for x in BASIS for y in BASIS), "not an isometry")
        actions.append(t)
    seen = {BASIS}
    queue = deque([BASIS])
    while queue:
        matrix = queue.popleft()
        for t in actions:
            image = tuple(t[column] for column in matrix)
            if image not in seen:
                seen.add(image)
                queue.append(image)
    return seen


def negative_tests(points, parents):
    for bad_points, bad_parents in [
        (points[:-1] + [points[0]], parents),
        (points, parents[:5] + [(5, 0)] + parents[6:]),
        (points, parents[:5] + [(0, 1)] + parents[6:]),
    ]:
        try:
            check_points(bad_points, bad_parents)
        except ValueError:
            continue
        raise ValueError("accepted corrupted point or predecessor data")
    return len(closure(points[:4]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="local AxiomMath/CFSG repository, bare or ordinary")
    args = parser.parse_args()
    try:
        points, parents = read_tables(args.repository)
        check_points(points, parents)
        group = closure(points[:5])
        check(all(tuple(transvection(a, v) for v in BASIS) in group for a in points),
              "a point transvection is missing from the generated group")
        # Diagonal matrices realize all three nonzero determinants. The
        # generators have determinant one since they square to the identity.
        order = unitary_order()
        check(order == 77760 and 3 * len(group) == order, "generation failed")
        smaller = negative_tests(points, parents)
        check(smaller == 48, "unexpected order after deleting the fifth generator")
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        parser.exit(1, f"verification failed: {error}\n")
    print("135 nonzero isotropic vectors, 45 lines, 40 predecessor checks")
    print(f"U(4,2) order {order}, generated SU(4,2) order {len(group)}")
    print(f"3 corrupted inputs rejected, first four generators give order {smaller}")


if __name__ == "__main__":
    main()
