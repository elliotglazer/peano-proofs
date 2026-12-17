"""Exact finite controls for TG-EL08. No external libraries or randomness."""
from itertools import product
from collections import defaultdict, Counter

def dot(a, b):
    return sum(i*j for i, j in zip(a, b))

def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            p = x.bit_length()
            if p not in pivots:
                pivots[p] = x
                break
            x ^= pivots[p]
    return len(pivots)

def space(points, R):
    m = len(points)
    copies = sorted(product(range(1, R + 1), repeat=m))
    checks = defaultdict(dict)
    for j, v in enumerate(copies):
        for k in range(m):
            u = tuple(x + int(a == k) for a, x in enumerate(v))
            checks[u][k] = j
    def coord(v):
        return tuple(sum(a*p[i] for a, p in zip(v, points)) for i in (0,1))
    ext = []
    rows = []
    gamma = 0
    M = len(copies)
    for x, used in sorted(checks.items()):
        assert len(set(used.values())) == len(used)
        row = sum(1 << j for j in used.values())
        for i in range(m):
            if i not in used:
                row ^= 1 << (M + len(ext))
                ext.append(coord(x))
        rows.append(row)
        gamma += m - 1 - len(used)
    d = M + len(ext)
    assert len(checks) == rank(rows)
    dim = d - len(rows)
    aug = [1 << (M + i) for i in range(len(ext))]
    assert rank(rows + aug) == d
    assert gamma == (m - 1) * len(checks) - m*M
    assert R*(gamma+M) <= m*m*M
    # Dimensions by adjoining coordinate forms modulo all check rows.
    total = 0
    for v in product(range(-5,6), repeat=2):
        if v == (0,0) or len(set(dot(p,v) for p in points)) != m:
            continue
        lo, hi = min(dot(p,v) for p in points), max(dot(p,v) for p in points)
        translated = [dot(coord(x),v) for x in copies]
        cuts = set(dot(coord(x),v) for x in checks)
        measures = [dot(p,v) for p in ext]
        for c in cuts:
            count = sum(int(lo + x <= c < hi + x) for x in translated)
            l = rank(rows + [a for a,b in zip(aug,measures) if b <= c]) - len(rows)
            r = rank(rows + [a for a,b in zip(aug,measures) if b > c]) - len(rows)
            assert l + r - dim == count
            total += 1
    print("labels %d radius %d copies %d checks %d dim %d gamma %d cuts %d"
          % (m, R, M, len(checks), dim, gamma, total))
    return total

def phase():
    # I has size two, R=2. The two low bits meet in the sole interior check.
    # All six higher bits each get a separate output.
    columns = 256
    wrong = [3] + [1<<j for j in range(2,8)]
    def signmean(z, masks):
        return int(all(bin(z & i).count("1") % 2 == 0 for i in masks))
    gram = Counter()
    for flip in range(columns):
        buckets = defaultdict(list)
        for x in range(columns):
            y = x ^ flip
            if (y & 3) in (0,3):
                buckets[y >> 2].append(x)
        for bucket in buckets.values():
            for i in bucket:
                for j in bucket:
                    gram[i,j] += 1
    correct = [1<<i for i in range(8)]
    wrong_extra = 0
    for i, j in product(range(columns), repeat=2):
        assert gram[i,j]*signmean(i ^ j, correct) == (128 if i == j else 0)
        if i != j and gram[i,j]*signmean(i ^ j, wrong):
            wrong_extra += 1
    assert wrong_extra == 256
    assert gram[0,3]*signmean(3, wrong) == 128
    print("phase rows %d, diagonal 128/256, tied-sign off-diagonal entries %d"
          % (columns, wrong_extra))

if __name__ == "__main__":
    tests = [([(0,0)],2), ([(0,0),(1,0)],2), ([(1,0),(2,0),(3,0)],3),
             ([(0,0),(1,0),(0,1),(1,1)],2)]
    print("total cuts", sum(space(a,b) for a,b in tests))
    phase()
