"""Replay Chapter 22's integer-labelled right cosets for M11. Python 3.10+.
The program tests a supplied certificate. It does not search for a proof.
The two tuples in RELATORS are compiled from the Tau Ceti data.
Copyright (c) 2026 The Tau Ceti contributors. Apache 2.0. See LICENSE.
"""

from collections import deque
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import sys

RELATORS = ((2, 0, 3, 1, 3, 1, 2, 0, 3, 0), (2, 1, 1, 1, 2, 1, 2, 2, 2))
IMAGES = ((3, 4, 9, 8, 7, 0, 5, 10, 1, 6, 2), (7, 5, 8, 6, 3, 4, 9, 2, 1, 10, 0))
ONE = tuple(range(11))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compose(p, q):
    return tuple(p[i] for i in q)


def cycles(*parts):
    result = list(ONE)
    for part in parts:
        for i, j in zip(part, part[1:] + part[:1]):
            result[i] = j
    return tuple(result)


def native():
    # The right Cayley graph for the two fixed permutations.
    x = cycles((1, 9), (3, 10), (4, 6), (7, 8))
    y = cycles((0, 3, 2, 7), (1, 4, 5, 8))
    group = {ONE}
    todo = deque([ONE])
    while todo:
        g = todo.popleft()
        for p in (x, y):
            v = compose(g, p)
            if v not in group:
                group.add(v)
                todo.append(v)
    require(len(group) == 7920, "native order")
    return group


def rotations():
    words = []
    for w in RELATORS:
        for s in (w, tuple(c ^ 1 for c in reversed(w))):
            words.extend(s[k:] + s[:k] for k in range(len(s)))
    return words


class Proof:
    # rep[i]=(r,d) means u_i = b^d u_r, with r always live.
    # A cell (i,c)->(j,e) means u_i c = b^e u_j in the word congruence.
    # Cell targets need not be live. Folding the target adds its offset.
    def __init__(self):
        self.rep = [(0, 0)]
        self.word = [()]
        self.cell = {0: {}}
        self.merges = self.scans = self.writes = 0
        self.add(0, 2, 0, 1)

    def edge(self, i, c):
        require(i in self.cell and c in self.cell[i], "missing step")
        j, e = self.cell[i][c]
        y, d = self.rep[j]
        return y, e + d

    def add(self, i, c, j, e):
        todo = [(i, c, j, e), (j, c ^ 1, i, -e)]
        while todo:
            s, a, t, m = todo.pop()
            x, v = self.rep[s]
            y, w = self.rep[t]
            k = m + w - v
            if a not in self.cell[x]:
                self.cell[x][a] = (y, k)
                self.writes += 1
                continue
            z, r = self.edge(x, a)
            # b^k u_y = b^r u_z. Ignore redundant constraints.
            if y == z:
                continue
            lost, kept, shift = (y, z, r-k) if y > z else (z, y, k-r)
            self.merges += 1
            for n, (root, d) in enumerate(self.rep):
                if root == lost:
                    self.rep[n] = (kept, d + shift)
            for label, (end, power) in sorted(self.cell.pop(lost).items()):
                todo.append((lost, label, end, power))

    def run(self, data):
        shifts = rotations()
        records = data.decode("ascii").splitlines()
        require(len(records) == 2624, "event count")
        for line in records:
            i, code = map(int, line.split())
            require(0 <= i < len(self.word), "unknown input row")
            require(-4 <= code < len(shifts), "bad command")
            if code < 0:
                c, j = -1-code, len(self.word)
                self.word.append(self.word[i] + (c,))
                self.rep.append((j, 0))
                self.cell[j] = {}
                self.add(i, c, j, 0)
            else:
                self.scans += 1
                x = self.rep[i][0]
                v = shifts[code]
                y, s = self.walk(x, v[:-1])
                self.add(y, v[-1], x, -s)

    def walk(self, x, w):
        s = 0
        for c in w:
            x, d = self.edge(x, c)
            s += d
        return x, s

    def conclude(self):
        require(len(self.cell) == 720 and 0 in self.cell, "incomplete table")
        require(39 in self.cell, "missing return row")
        require(self.walk(39, RELATORS[0]) == (39, 11), "power return")
        g = nonzero = maximum = 0
        for x in self.cell:
            for c in range(4):
                y, u = self.edge(x, c)
                z, v = self.edge(y, c ^ 1)
                require(z == x and (u + v) % 11 == 0, "inverse test")
                maximum = max(maximum, abs(u))
            for w in RELATORS:
                y, k = self.walk(x, w)
                require(y == x and k % 11 == 0, "relator return")
                nonzero += (k != 0)
                g = gcd(g, k)
        require(g == 11, "return gcd")
        return nonzero, maximum


def verify(data, images=IMAGES):
    proof = Proof()
    proof.run(data)
    nonzero, maximum = proof.conclude()
    model = native()
    require(len(images) == 2 and all(p in model for p in images), "image outside model")
    signed = [h for p in images for h in (p, tuple(p.index(i) for i in ONE))]

    def evaluate(w):
        g = ONE
        for c in w:
            g = compose(g, signed[c])
        return g

    require(all(evaluate(r) == ONE for r in RELATORS), "relator evaluation")
    values = [evaluate(w) for w in proof.word]
    powers = [evaluate((2,) * k) for k in range(11)]
    require(compose(powers[10], images[1]) == ONE, "image power")
    for i, (root, offset) in enumerate(proof.rep):
        require(values[i] == compose(powers[offset % 11], values[root]), "row equality")

    labels = {(k, x): compose(powers[k], values[x])
              for k in range(11) for x in proof.cell}
    require(set(labels.values()) == model and len(labels) == len(model), "bijection")
    require(labels[0, 0] == ONE and not proof.word[0], "identity")
    count = 0
    for (k, x), p in labels.items():
        for c, gen in enumerate(signed):
            y, e = proof.edge(x, c)
            require(compose(p, gen) == labels[(k + e) % 11, y], "signed transition")
            count += 1
    return dict(certificate_sha256=sha256(data).hexdigest(), rows=len(proof.word),
                scans=proof.scans, merges=proof.merges, writes=proof.writes,
                live=len(proof.cell), max_abs_weight=maximum, nonzero_loops=nonzero,
                return_row=39, return_word=proof.word[39], return_weight=11,
                longest_representative=10 + max(len(proof.word[x]) for x in proof.cell),
                native_order=len(model), signed_transitions=count)


def negative_tests(data):
    lines = data.splitlines()

    def change(i, s):
        out = list(lines)
        out[i] = s
        return b"\n".join(out) + b"\n"

    # The last incorrect assignment satisfies both relators.
    cases = [
        ("truncated", b"\n".join(lines[:-1]), IMAGES),
        ("unallocated row", change(0, b"2 -1"), IMAGES),
        ("nonexistent rotation", change(8, b"3 38"), IMAGES),
        ("premature scan", change(0, b"0 0"), IMAGES),
        ("wrong cyclic shift", change(8, b"3 34"), IMAGES),
        ("last step replaced", change(-1, b"0 -1"), IMAGES),
        ("generators exchanged", data, IMAGES[::-1]),
        ("trivial homomorphism", data, (ONE, ONE)),
    ]
    for description, candidate, images in cases:
        try:
            verify(candidate, images)
        except ValueError as error:
            print(f"rejected {description} ({error})")
        else:
            raise RuntimeError("accepted invalid test " + description)


if __name__ == "__main__":
    source = Path(__file__).with_name("cosets.txt").read_bytes()
    print(json.dumps(verify(source), sort_keys=True, indent=2))
    if sys.argv[1:] == ["--negative"]:
        negative_tests(source)
    elif sys.argv[1:]:
        raise SystemExit("usage: python check.py [--negative]")
