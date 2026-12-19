"""
Finite checks for the E64 and E29 alternatives of the quaternion induction.
Run with Python 3.10+ and NumPy. Optional --source ROOT compares the regenerated
row data to AxiomMath/CFSG a41915e0ff87cecea74bdae2913db9b498a39c90.
--rows emits the regenerated conjugation rows in packed hex for comparison.
"""
from functools import cache
from itertools import combinations, permutations
from operator import itemgetter
import sys

import numpy as np


CONJ = {
    7: [[],[[1,2],[3,6]],[[1,3],[4,5]],[[1,4],[3,5]],[[1,5],[3,4]],[[1,6],[2,3]],[[0,2],[3,4]],[[0,2],[1,5]],[[0,4],[2,3]],[[0,4],[1,6]],[[0,5],[3,6]],[[0,5],[1,2]],[[0,6],[3,5]],[[0,6],[1,4]]],
    8: [[],[[4,5],[6,7]],[[4,6],[5,7]],[[4,7],[5,6]],[[2,3],[6,7]],[[2,3],[4,5]],[[2,5],[3,4]],[[2,7],[3,6]],[[1,2],[5,6]],[[1,2],[4,7]],[[1,4],[3,6]],[[1,4],[2,7]],[[1,6],[3,4]],[[1,6],[2,5]],[[0,1],[6,7]],[[0,1],[4,5]],[[0,1],[2,3]],[[0,3],[5,6]],[[0,3],[4,7]],[[0,3],[1,2]],[[0,5],[3,6]],[[0,5],[2,7]],[[0,5],[1,4]],[[0,7],[3,4]],[[0,7],[2,5]],[[0,7],[1,6]],[[0,1],[2,3],[4,5],[6,7]],[[0,1],[2,3],[4,7],[5,6]]],
}


def check(d):
    assert d in (7, 8)
    n = 28 if d == 7 else 56
    index = 1344 if d == 7 else 10752
    points = tuple(range(d))
    if d == 7:
        blocks = {tuple(sorted((i, (i+1)%7, (i+3)%7))) for i in points}
        support = (2, 4, 5, 6)
        partners = [2]
        ycycles = [[0, 1, 3], [4, 5, 6]]
    else:
        blocks = {b for b in combinations(points, 4) if b[0]^b[1]^b[2]^b[3] == 0}
        support = (0, 2, 4, 6)
        partners = [2, 26, 27]
        ycycles = [[2, 4, 6], [3, 5, 7]]

    def sign_ok(p):
        return sum(x > y for x, y in combinations(p, 2)) % 2 == 0

    def stabilizes(p):
        return all(tuple(sorted(p[i] for i in b)) in blocks for b in blocks)

    def perm(cycles):
        p = list(points)
        for cycle in cycles:
            for i, j in zip(cycle, cycle[1:] + cycle[:1]):
                assert p[i] == i
                p[i] = j
        p = tuple(p)
        assert sign_ok(p) and stabilizes(p)
        return p

    autos = [p for p in permutations(points) if sign_ok(p) and stabilizes(p)]
    assert len(autos) == index // 8
    masks = [v for v in range(1 << d) if v.bit_count() % 2 == 0 and (d == 7 or v % 2 == 0)]
    assert len(masks) == 64
    order = len(autos)*len(masks)
    assert order == 8*index

    def normalize(v):
        return v ^ 255 if d == 8 and v & 1 else v

    @cache
    def moved(p, v):
        return sum(1 << p[i] for i in points if v >> i & 1)

    @cache
    def composed(p, q):
        return itemgetter(*q)(p)

    def mul(x, y):
        v, p = x
        w, q = y
        return normalize(v ^ moved(p, w)), composed(p, q)

    one = (0, points)

    def inverse(x):
        v, p = x
        q = tuple(p.index(i) for i in points)
        return normalize(moved(q, v)), q

    def conjugate(x, y):
        return mul(mul(x, y), inverse(x))

    a, b, c, e = support
    base = [(normalize((1 << a) ^ (1 << c)), perm([[a, b], [c, e]])),
            (normalize((1 << a) ^ (1 << e)), perm([[a, c], [b, e]]))]
    gs = [conjugate((0, perm(cs)), x) for cs in CONJ[d] for x in base]
    assert len(gs) == n
    words = [j * [1] + i * [0] for j in range(2) for i in range(4)]
    members = []
    main = {}
    rels = []
    for i in range(0, n, 2):
        x, y = gs[i:i+2]
        assert mul(x, x) == mul(y, y) != one
        assert mul(mul(x, x), mul(x, x)) == one and conjugate(y, x) == inverse(x)
        local = [one, x, mul(x, x), inverse(x)]
        local += [mul(y, g) for g in local]
        assert len(set(local)) == 8
        members.append(local)
        for j in (1, 3, 4, 5, 6, 7):
            assert local[j] not in main
            main[local[j]] = (i//2, j)
        t = 2*i
        rels += [[t]*4, [t, t, t+3, t+3], [t+2, t, t+3, t]]

    for p in partners:
        assert members[0][2] == members[p][2]
        rels.append([0, 0, 4*p+1, 4*p+1])
    y = (0, perm(ycycles))
    assert mul(mul(y,y),y) == one
    for i in [0]+partners:
        codes = (4,7) if i in (0,26) else (7,1)
        for j in range(2):
            assert conjugate(y, gs[2*i+j]) == members[i][codes[j]]

    raw = []
    for i, x in enumerate(gs):
        for b, g in enumerate(gs):
            k, j = main[conjugate(x, g)]
            if b & 1:
                assert raw[-1] // 8 == k
            raw.append(k*8+j)
            rels.append([2*i, 2*b, 2*i+1] + [4*k+2*t+1 for t in reversed(words[j])])
    # Optional comparison to the two lists of integer tuples at the pinned source.
    if "--source" in sys.argv:
        from pathlib import Path
        import re
        from json import loads

        src = Path(sys.argv[sys.argv.index("--source")+1])
        leaf = "Holder255/E64Data.lean" if d == 7 else "Holder272/E29Data.lean"
        data = (src / "Certificates/Data" / leaf).read_text(encoding="utf-8")
        ref = loads(data.split("Conj : List (List (List Nat)) := ")[1].splitlines()[0])
        assert ref == CONJ[d]
        tuples = re.findall(r"^  \(([0-9]+), ([0-9]+), ([0-9]+), ([0-9]+), (\[[01, ]*\])\)", data, re.M)
        assert len(tuples) == n*n
        for t, (u,b,j,k,w) in enumerate(tuples):
            assert int(u)*n+int(b)*2+int(j) == t
            assert raw[t] == 8*int(k)+words.index(loads(w))
    if "--rows" in sys.argv:
        print(d, bytes(raw).hex())
        return
    print("dimension", d, "even stabilizer", len(autos), "model", order, "relators", len(rels), flush=True)

    # The permutation model merely proposes a table. Certify it independently below.
    letters = [x for g in gs for x in (g, inverse(g))]
    dest = np.empty((2*n, index), dtype=np.int32)
    reps = []
    row_of = {}
    tree = []
    def add(x):
        i = len(reps)
        reps.append(x)
        for h in members[0]:
            assert mul(h, x) not in row_of
            row_of[mul(h, x)] = i
        return i
    add(one)
    for i, x in enumerate(reps):
        for c in range(0, 2*n, 2):
            z = mul(x, letters[c])
            j = row_of.get(z)
            if j is None:
                j = add(z)
                tree.append((i,c,j))
            dest[c,i] = j
            dest[c+1,j] = i
    assert len(reps) == index and len(row_of) == order
    # Number an inverse edge by the same number as its positive mate.
    rows = np.arange(index, dtype=np.int32)
    edges = np.empty_like(dest)
    for c in range(0, 2*n, 2):
        assert np.array_equal(dest[c+1,dest[c]], rows)
        edges[c] = rows + (c//2)*index
        edges[c+1] = edges[c,dest[c+1]]
    known = np.zeros(index*n, dtype=np.bool_)
    for i,c,j in tree:
        known[edges[c,i]] = True
    for c in (0,2):
        assert dest[c,0] == 0
        known[edges[c,0]] = True

    def force(w):
        r = rows
        count = np.zeros(index, dtype=np.int8)
        candidate = np.zeros(index, dtype=np.int32)
        for c in w:
            e = edges[c,r]
            unseen = ~known[e]
            count += unseen
            np.copyto(candidate,e,where=unseen)
            r = dest[c,r]
        assert np.array_equal(r, rows)
        known[candidate[count == 1]] = True

    print("tree + base", known.sum(), "of", known.size, flush=True)
    for _ in range(2):
        old = known.sum()
        for w in rels:
            force(w)
        print("closure", known.sum(), flush=True)
        if known.all() or known.sum() == old:
            break
    assert known.all()

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    check(7)
    check(8)
