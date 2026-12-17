"""HJ-32. Reconstruct the handoff packing and verify it on *ordered* arrays.

Python 3.11+, standard library. Use from any directory inside the release.
The candidate generator mirrors the enumeration specified by the handoff.
The verifier uses neither its masks nor its generation order or RNG.
"""
from hashlib import sha1, sha256
from itertools import combinations_with_replacement, permutations, product
from math import comb
from pathlib import Path
import re

src = Path(__file__).resolve().parents[3] / 'research/polynomial-density-hales-jewett'


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def negative(fn, why, *values):
    try:
        fn(*values)
    except ValueError as exc:
        if str(exc) == why:
            return
        raise
    raise ValueError('accepted corrupted ' + why)


def sources():
    rows = re.findall(r'(?m)^.*\]\(([\w.-]+\.md)\) \| .* \| `([\da-f]{40})` \|$',
                      (src/'README.md').read_text(encoding='utf8'))
    check(len(rows) == len(dict(rows)) == 10, 'source list')
    check(set(dict(rows)) == {f.name for f in src.glob('*.md')} - {'README.md'}, 'source directory')
    for fname, expected in rows:
        data = (src/fname).read_bytes()
        check(sha1(b'blob %d\0' % len(data) + data).hexdigest() == expected, 'source ' + fname)
    note = (src/'ordered-square-047-2026-12-17.md').read_bytes().split(b'```js\n')
    js = (src/'replay-ordered-square-047.js').read_bytes()
    check(len(note) == 2 and note[1].split(b'```')[0] == js + b'\n', 'JS extraction')
    print('Ten note blobs agree. JS omits one final newline.', sha256(js).hexdigest())


def generate():
    # Upper-triangular positions in the handoff. List the exterior in descending
    # binary order, then embed those nine coordinates into the full word.
    cells = list(combinations_with_replacement(range(5), 2))
    for a, b, c in permutations(range(5), 3):
        free = [i for i, (u, v) in enumerate(cells) if {u, v} - {a, b, c}]
        base = [0]
        for sites in ({a, b}, {a}, {a, c}, {b}, {c}, {b, c}):
            base.append(base[-1] ^ sum(1 << i for i, (u, v) in enumerate(cells)
                                       if {u, v} <= sites))
        check(len(free) == 9, 'exterior dimension')
        for s in reversed(range(512)):
            ext = sum(((s >> i) & 1) << j for i, j in enumerate(free))
            yield tuple(t + ext for t in base)


def greedy():
    candidates = list(generate())
    check(len(candidates) == 60 * 512, 'candidate count')
    state, mask = 42, (1 << 32) - 1
    best, sizes = [], []
    for _ in range(25):
        for i in reversed(range(1, len(candidates))):
            state ^= (state << 13) & mask
            state ^= state >> 17
            state ^= (state << 5) & mask
            j = state % (i+1)
            candidates[i], candidates[j] = candidates[j], candidates[i]
        trial, used = [], set()
        for cycle in candidates:
            if used.isdisjoint(cycle):
                trial.append(cycle)
                used.update(cycle)
        sizes.append(len(trial))
        if len(trial) > len(best):
            best = trial
    print('Greedy counts', *sizes)
    return best


def ordered(n):
    check(type(n) is int and 0 <= n < 32768, 'vertex')
    # Decode by columns within each upper row, duplicating at its reflection.
    word = [None]*25
    k = 0
    for i in range(5):
        for j in range(i, 5):
            word[5*i+j] = word[5*j+i] = (n >> k) & 1
            k += 1
    return word


def edge(x, y):
    check(len(x) == len(y) == 25 and set(x+y) <= {0, 1}, 'alphabet')
    support = [i for i in range(5) if x[6*i] != y[6*i]]
    check(support, 'empty')
    bit = x[6*support[0]]
    for i, j in product(range(5), repeat=2):
        k = 5*i+j
        if i in support and j in support:
            check((x[k], y[k]) == (bit, 1-bit), 'interior')
        else:
            check(x[k] == y[k], 'exterior')


def verify(cycles):
    seen = set()
    for cycle in cycles:
        check(len(cycle) == 7, 'cycle length')
        for i, a in enumerate(cycle):
            check(a not in seen, 'collision')
            seen.add(a)
            edge(ordered(cycle[i-1]), ordered(a))
    check(len(seen) == 7*1972, 'total')
    print('Verified', len(cycles), 'disjoint odd cycles and', len(seen), 'ordered square flips.')


def density(c, den, bad):
    counts = [comb(5, j)*comb(37, 5-j) for j in range(6)]
    check(den == sum(v << comb(j, 2) for j, v in enumerate(counts))
          and den - bad == sum(counts) == comb(42, 5), 'second moment')
    # Cauchy-Schwarz, three independent pools, and the K2 lift.
    l = 100 * ((32768-c) * den**3 + c * bad**3)
    r = 47 * 65536 * den**3
    check(l < r, 'threshold')
    print('Denominator', den, 'excess', bad, 'strict integer slack', r-l)


if __name__ == '__main__':
    sources()
    pack = greedy()
    verify(pack)
    density(len(pack), 987666, 136998)
    negative(verify, 'collision', pack[:1]*2)
    negative(ordered, 'vertex', 32768)
    x, y = [0]*25, [0]*25
    y[0] = y[1] = y[6] = 1
    negative(edge, 'interior', x, y)
    y[5] = 1
    edge(x, y)
    y[14] = 1
    negative(edge, 'exterior', x, y)
    negative(density, 'second moment', 1972, 987667, 136998)
    negative(density, 'threshold', 1, 987666, 136998)
    print('Rejected duplicate, range, missing orientation, exterior, moment and threshold errors.')
