"""Check the M12 inversion data in Case 72 using two local Git blobs.

Run with one argument, the working tree root or bare repository directory.
Requires Python 3.8+ and Git supporting --no-lazy-fetch. No third-party modules.
"""

import argparse
from collections import deque
from itertools import product
import json
import os
import re
import subprocess

PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
MODEL = "CFSG/Sporadic/Mathieu/M12.lean"
DATA = "CFSG/LocalAnalysis/AGLEmbeddingD2/Wilson/MaximalityAmbient/RealThreeM12.lean"
ID = tuple(range(12))
ORDER = 95040


def check(condition, message):
    if not condition:
        raise ValueError(message)


def source(repo, path):
    # Read immutable objects, never the worktree. Deny all transport protocols.
    cmd = ["git", "--no-pager", "--no-lazy-fetch", "--no-replace-objects",
           "-C", repo, "cat-file", "blob", PIN + ":" + path]
    env = dict(os.environ, GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")
    data = subprocess.check_output(cmd, env=env, stdin=subprocess.DEVNULL)
    return data.decode("utf-8").splitlines()


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in ID)


def compose(*elements):
    result = ID
    for element in elements:
        result = mul(result, element)
    return result


def cycles(line):
    # The two generators at MODEL lines 17 and 20-21 have disjoint cycles.
    perm = list(ID)
    seen = set()
    for block in re.findall(r"List\.formPerm (\[[0-9, ]+\])", line):
        points = json.loads(block)
        for i, j in zip(points, points[1:] + points[:1]):
            check(i in ID and i not in seen, "invalid cycle")
            seen.add(i)
            perm[i] = j
    return tuple(perm)


def group_order(a, b):
    known = {ID}
    queue = deque([ID])
    while queue:
        g = queue.popleft()
        for s in (a, b):
            h = mul(g, s)
            if h not in known:
                known.add(h)
                check(len(known) <= ORDER, "group larger than expected")
                queue.append(h)
    return len(known)


def read_words(model, data):
    a = cycles(model[16])
    b = cycles(" ".join(model[19:21]))
    for perm, line in zip((a, inv(a), b, inv(b)), data[80:84]):
        code = int(re.search(r" = ([0-9]+) := by", line).group(1))
        check(sum(v << (4 * i) for i, v in enumerate(perm)) == code,
              "generator encoding mismatch")
    check(group_order(a, b) == ORDER, "wrong generated group order")

    letters = {1: a, -1: inv(a), 2: b, -2: inv(b)}

    def word(w):
        check(type(w) is list and all(type(i) is int and i in letters for i in w),
              "invalid generator word")
        return compose(*(letters[i] for i in w))

    def seed(start, end):
        raw = " ".join(data[start - 1:end]).strip()
        check(raw.startswith("wordM12 "), "expected a seed word")
        return word(json.loads(raw[len("wordM12 "):]))

    t = json.loads(" ".join(data[30:45]))
    check(len(t) == 27, "expected 27 inverter words")
    return seed(19, 19), seed(22, 23), [word(w) for w in t]


def sylow_entries(x, y):
    check(compose(x, x, x) == compose(y, y, y) == ID, "seed cube")
    z = compose(x, y, inv(x), inv(y))
    xp, yp, zp = [(ID, u, mul(u, u)) for u in (x, y, z)]
    table = {(i, j, k): compose(xp[i], yp[j], zp[k])
             for i, j, k in product(range(3), repeat=3)}
    check(len(set(table.values())) == 27 and table[0, 0, 0] == ID,
          "invalid table")
    check(ORDER % 27 == 0 and ORDER % 81 != 0, "wrong 3-part")
    for (i, j, k), g in table.items():
        check(mul(g, x) == table[(i + 1) % 3, j, (k - j) % 3],
              "right multiplication by x")
        check(mul(g, y) == table[i, (j + 1) % 3, k],
              "right multiplication by y")
    return table


def failed_indices(table, inverters):
    failures = []
    for (i, j, k), g in table.items():
        index = 9 * i + 3 * j + k
        t = inverters[index]
        if compose(t, g, inv(t)) != inv(g):
            failures.append(index)
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="local CFSG Git repository")
    args = parser.parse_args()
    x, y, inverters = read_words(source(args.repo, MODEL), source(args.repo, DATA))
    table = sylow_entries(x, y)
    check(not failed_indices(table, inverters), "inversion identity failed")
    print("Group order 95040, distinct Sylow entries 27, right actions 27 + 27")
    print("Inversions 27/27")
    inverters[1] = ID
    check(failed_indices(table, inverters) == [1], "negative control failed")
    print("Negative control 26/27, only index 1 fails")


if __name__ == "__main__":
    main()
