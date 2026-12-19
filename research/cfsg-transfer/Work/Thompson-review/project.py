"""Check each recorded assertion against a concrete action on binary subspaces.

Use the whole small calculation and the first 209 labels in large mode.
Only a consistency check on these runs is claimed here.
"""

from collections import Counter
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
from subprocess import check_output

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def need(x, reason):
    if not x:
        raise ValueError(reason)


raw = (ROOT / "B7/data/ThImages.txt").read_bytes()
need(sha256(raw).hexdigest() ==
     "cbcb459ea21d52abf86b66273669944dfc70d24445816f9d219de9f137e977cd", "matrix digest")
rows = [int(line[::-1], 16) for line in raw.splitlines()]
need(len(rows) == 1984, "matrix dimensions")
letters = "abcdestu"
lookup = {}
for j, l in enumerate(letters):
    blocks = []
    for i in range(248*j, 248*(j+1), 8):
        window = [0]*256
        for k in range(1, 256):
            hi = k.bit_length()-1
            window[k] = window[k ^ (1 << hi)] ^ rows[i+hi]
        blocks.append(window)
    lookup[l] = blocks


def act(x, a):
    y = 0
    for j, b in enumerate(x.to_bytes(31, "little")):
        y ^= a[j][b]
    return y


def canonical(vectors):
    basis = {}
    for x in vectors:
        while x and x.bit_length() in basis:
            x ^= basis[x.bit_length()]
        if x:
            basis[x.bit_length()] = x
    # Give each leading column a unique one.
    keys = sorted(basis)
    for i, k in enumerate(keys):
        y = basis[k]
        bit = 1 << (k-1)
        for j in keys[i+1:]:
            if basis[j] & bit:
                basis[j] ^= y
    return tuple(basis[k] for k in keys)


v = 169720319809010288949091017432519311611331200254331707931486496194912723188
H = (v,)
while True:
    next_rows = canonical(list(H)+[act(x, lookup[l]) for x in H for l in "abcdest"])
    if next_rows == H:
        break
    H = next_rows
need(len(H) == 52, "H span")
need(all(act(v, lookup[l]) == v for l in "abcdet"), "H0 fixed row")
trace = json.loads(check_output(["node", str(HERE / "events.mjs")]))
words = trace["wd"]
offset = {s: j for j, s in enumerate(words)}
need(len(offset) == 504 and words[0] == "", "offsets")


def test(mode, start, expected):
    known = [None, start]

    @cache
    def coord(n):
        r, w = divmod(n, 512)
        need(1 <= r < len(known) and w < 504, "label range")
        if not w:
            return known[r]
        name = words[w]
        a = lookup[name[-1]]
        base = coord(512*r+offset[name[:-1]])
        return tuple(act(x, a) for x in base)

    @cache
    def value(n, q):
        vs = coord(n)
        if q != -1:
            a = lookup["deu"[q]]
            vs = (act(x, a) for x in vs)
        z = canonical(vs)
        need(len(z) == len(start), "rank")
        return z

    counts = Counter()
    wrong = 0
    for op, x, q, y in trace[mode]:
        need(q in (-1, 0, 1, 2), "external step")
        if op == "fresh":
            need(y == 512*len(known), "creation order")
            known.append(value(x, q))
        else:
            need(value(x, q) == value(y, -1), op)
        if op == "input" and q == 2 and value(y, 2) != value(x, -1):
            wrong += 1
        counts[op] += 1
    need(len(known)-1 == expected, "trace length")
    need(mode != "T" or wrong > 0, "mutant undetected")
    print(mode, "dimension", len(start), "labels", expected, sorted(counts.items()))
    print(mode, "instances refuting an uncorrected reverse u step", wrong)
    coord.cache_clear()
    value.cache_clear()


test("H", (v,), 158)
test("T", H, 209)
