"""Integer checker for exceptional pairs in the hexagonal colouring.

Run with Python 3.11 or later, standard library only.  No input files.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt


def bits(s):
    """Indices occurring in a bit mask."""
    while s:
        a = s & -s
        yield a.bit_length() - 1
        s -= a


def pairs(vertices):
    return combinations(vertices, 2)


def parts(shape):
    return tuple(tuple(range(sum(shape[:i]), sum(shape[:i+1])))
                 for i in range(len(shape)))


def paths(shape):
    """Neighbourhood masks for the disjoint paths of vertex sizes shape."""
    a = [0] * sum(shape)
    for g in parts(shape):
        for i, j in zip(g, g[1:]):
            a[i] |= 1 << j
            a[j] |= 1 << i
    return tuple(a)


def edges(a):
    return tuple((i, j) for i, j in pairs(range(len(a))) if a[i] >> j & 1)


def automorphisms(shape):
    groups = parts(shape)
    for perm in permutations(groups):
        if tuple(map(len, perm)) == shape:
            for order in product((1, -1), repeat=len(groups)):
                yield tuple(v for g, d in zip(perm, order) for v in g[::d])


def small_graph(a):
    """Two common neighbours at most. No K4."""
    for i, j in pairs(range(len(a))):
        b = a[i] & a[j]
        if b.bit_count() > 2:
            return False
        if a[i] >> j & 1 and b.bit_count() == 2 and a[b.bit_length()-1] & b:
            return False
    return True


def grow(shape):
    """Add one path and all its possible edges to preceding paths.

    Quotient only by permutations preserving the ordered path lengths
    and by independent reversals. Skipping a copy needs no graph oracle.
    """
    bad = paths(shape)
    if len(shape) == 1:
        yield bad
        return
    n = len(bad)
    k = n - shape[-1]
    cross = [(i, j) for i, j in pairs(range(n)) if not bad[i] >> j & 1]
    idx = {(i, j): 1 << t for t, (i, j) in enumerate(cross)}
    maps = tuple(tuple(idx[tuple(sorted((p[i], p[j])))] for i, j in cross)
                 for p in automorphisms(shape))
    seen = set()
    for b in grow(shape[:-1]):
        new = tuple((i, j, idx[i, j]) for i in range(k) for j in range(k, n))
        old = sum(idx[i, j] for i, j in edges(b) if (i, j) in idx)
        for mask in range(1 << len(new)):
            use = [new[t] for t in bits(mask)]
            code = old + sum(t for i, j, t in use)
            if code in seen:
                continue
            a = list(b) + list(bad[k:])
            for i, j, t in use:
                a[i] |= 1 << j
                a[j] |= 1 << i
            if not small_graph(a):
                continue
            selected = tuple(bits(code))
            for m in maps:
                seen.add(sum(m[t] for t in selected))
            yield tuple(a)


def covers(bad):
    full = (1 << len(bad)) - 1
    for u in range(full + 1):
        if all((u >> i & 1) == bool(b & ~u) for i, b in enumerate(bad)):
            yield u


def independent(a, s):
    return all(not a[i] & s for i in bits(s))


def cuts(a, minimal):
    """For each minimal cover, split into two independent sets.

    Each resulting list is the set of possible pairs for a common
    neighbour of any one prescribed old colour.
    """
    out = []
    for u in minimal:
        if independent(a, u):
            return None
        s = u
        while s:
            t = u ^ s
            if s < t and independent(a, s) and independent(a, t):
                out.append(tuple(tuple(sorted((i, j)))
                                 for i in bits(s) for j in bits(t)))
            s = (s - 1) & u
    return out


def colours(a, blocks):
    """All equality patterns of old colours, up to renaming."""
    def search(g, c):
        if g == len(blocks):
            yield c
            return
        for v in range(min(4, max(c, default=-1) + 2)):
            if all(c[j] != v for i in blocks[g] for j in bits(a[i]) if j < len(c)):
                yield from search(g + 1, c + (v,) * len(blocks[g]))
    yield from search(0, ())


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def add(p, q):
    return tuple(x+y for x, y in zip(p, q))


def closure(a):
    """Point expressions modulo all forced parallelogram identities."""
    n = len(a)
    rows = []
    for i, j in pairs(range(n)):
        common = tuple(bits(a[i] & a[j]))
        if len(common) == 2 and i < common[0]:
            row = tuple(F(int(v in (i, j))-int(v in common)) for v in range(n))
            for k, basis in rows:
                if row[k]:
                    row = tuple(x - row[k]*y for x, y in zip(row, basis))
            if any(row):
                k = next(t for t in range(n) if row[t])
                rows.append((k, tuple(x/row[k] for x in row)))
    one = []
    for v in range(n):
        row = tuple(F(i == v) for i in range(n))
        for k, basis in rows:
            if row[k]:
                row = tuple(x - row[k]*y for x, y in zip(row, basis))
        one.append(row)
    if len(set(one)) < n:
        return None
    unit = {sub(one[i], one[j]) for i in range(n) for j in bits(a[i])}
    for i, j in pairs(range(n)):
        if not a[i] >> j & 1 and sub(one[i], one[j]) in unit:
            return None
    return one, unit


def restricted_witnesses(a, c, cut_list, points):
    """Cover each colour requirement by a possible additional witness.

    Suppress requests that admit a completely unknown pair of common
    neighbours. Such a relaxation can only admit extra candidates.
    """
    one, unit = points
    req = set()
    for cut in cut_list:
        known = {c[t] for i, j in cut for t in bits(a[i] & a[j])}
        for d in set(range(4)) - known:
            opt = set()
            for i, j in cut:
                if d in (c[i], c[j]):
                    continue
                m = a[i] & a[j]
                if not m:
                    break
                if m.bit_count() == 1:
                    opt.add((i, j, m.bit_length()-1, d))
            else:
                if not opt:
                    return
                req.add(frozenset(opt))
    pos = {(i, j, k, d): sub(add(one[i], one[j]), one[k])
           for row in req for i, j, k, d in row}
    impossible = set()
    for t, v in pos.items():
        if v in one or any(c[i] == t[3] and sub(v, p) in unit
                           for i, p in enumerate(one)):
            impossible.add(t)
    refuse = defaultdict(set)
    for s, t in pairs(pos):
        if ((s[3] != t[3] and pos[s] == pos[t]) or
                (s[3] == t[3] and sub(pos[s], pos[t]) in unit)):
            refuse[s].add(t)
            refuse[t].add(s)
    def solve(rows, no, chosen):
        if not rows:
            yield tuple(sorted(chosen))
            return
        row = min((r - no for r in rows), key=lambda r: (len(r), sorted(r)))
        for v in sorted(row):
            yield from solve([r for r in rows if v not in r],
                             no | refuse[v], chosen + [v])
            no = no | {v}
    yield from solve(req, impossible, [])


def candidate_list(budget):
    for shape in ((2, 2, 2, 2), (3, 2, 2), (4, 2)):
        bad = paths(shape)
        minimal = tuple(covers(bad))
        for a in grow(shape):
            forced = {(i, j) for i, j in edges(bad) if a[i] & a[j]}
            if len(forced) > budget:
                continue
            cut_list = cuts(a, minimal)
            if cut_list is None:
                continue
            pf = closure(a)
            if pf is None:
                continue
            for c in colours(a, parts(shape)):
                witness = tuple(restricted_witnesses(a, c, cut_list, pf))
                if witness:
                    yield shape, a, c, forced, witness


WIDTH = (836, 845)
S = 4096


def lattice(maximum):
    """Centres whose three coordinate magnitudes are at most maximum."""
    for i, j in product(range(-maximum, maximum+1), repeat=2):
        p = (2*i+j, -i-2*j, j-i)
        if max(map(abs, p)) <= maximum:
            yield p


def label(p):
    return 2*(p[1] % 2) + p[0] % 2


ORIGIN = (0, 0, 0)
TILES = tuple(lattice(4))
NEAR = tuple(p for p in TILES if sum(x*x for x in p) in (6, 18))
FAR = tuple(p for p in TILES if sum(x*x for x in p) == 24)


def placements(a, c, across):
    """Assign a centre to every active point.

    A component with no prescribed tie to earlier components may be
    translated by a period. No witness with a known common neighbour
    involves two different connected components.
    """
    n = len(a)
    p = [None] * n
    def steps(i, j):
        if c[i] != c[j]:
            return NEAR
        if tuple(sorted((i, j))) in across:
            return FAR
        return (ORIGIN,)
    def fits(i, q):
        for j, r in enumerate(p):
            if r is None:
                continue
            if (c[i] == c[j]) != (label(q) == label(r)):
                return False
            if a[i] >> j & 1 and sub(q, r) not in steps(i, j):
                return False
        return True
    def extend():
        if None not in p:
            used = {c[i]: label(p[i]) for i in range(n)}
            for pi in permutations(range(4)):
                if all(pi[i] == l for i, l in used.items()):
                    yield tuple(p), pi
            return
        choice = None
        for i, value in enumerate(p):
            if value is not None:
                continue
            prev = [j for j in bits(a[i]) if p[j] is not None]
            if not prev:
                continue
            j = min(prev, key=lambda v: len(steps(i, v)))
            candidates = tuple(q for d in steps(i, j)
                               if fits(i, (q := add(p[j], d))))
            if not candidates:
                return
            if choice is None or len(candidates) < len(choice[1]):
                choice = i, candidates
        if choice is None:
            i = p.index(None)
            reps = {label(q): q for q in TILES if fits(i, q)}
            choice = i, tuple(reps.values())
        i, candidates = choice
        for q in candidates:
            p[i] = q
            yield from extend()
        p[i] = None
    if across:
        i, j = min(across)
        p[i], p[j] = ORIGIN, (4, -2, -2)
    else:
        p[0] = ORIGIN
    yield from extend()


def scale(p):
    return tuple(x*S for x in p)


def floor_root(numerator, denominator):
    return isqrt(max(0, numerator // denominator))


class Geometry:
    """Enclosures in three coordinates, with independent integer endpoints."""
    def __init__(self, a, width=WIDTH):
        n = len(a)
        num, den = width
        self.top = 12 * (S*den)**2
        self.bottom = num*num
        self.dmax = (2*S*den+num-1)//num
        self.n = n
        self.displacements = tuple(3*k for k in range(n, n+len(edges(a))))
        self.length = 3*(n+len(edges(a)))
        self.equalities = []
        self.delta = {}
        for d, (i, j) in zip(self.displacements, edges(a)):
            self.delta[i, j] = d, 1
            self.delta[j, i] = d, -1
            for h in range(3):
                self.equalities.append(((3*i+h, 1), (3*j+h, -1), (d+h, -1)))
        for i in range(0, self.length, 3):
            self.equalities.append(((i, 1), (i+1, 1), (i+2, 1)))
        for i, j in pairs(range(n)):
            q = tuple(bits(a[i] & a[j]))
            if len(q) == 2 and i < q[0]:
                for h in range(3):
                    self.equalities.append(((3*i+h, 1), (3*j+h, 1),
                                            (3*q[0]+h, -1), (3*q[1]+h, -1)))

    def initial(self, p, oriented):
        l = [S*(x-1) for q in p for x in q] + [-self.dmax] * (3*len(self.displacements))
        h = [S*(x+1) for q in p for x in q] + [ self.dmax] * (3*len(self.displacements))
        if oriented:
            d = self.displacements[0]
            l[d] = S
            h[d+1] = -S
        return l, h

    def obligations(self, p, pi, witness):
        """Each forced point has two expressions as a vertex plus a unit vector."""
        for i, j, k, colour in witness:
            centres = tuple(scale(q) for t in TILES
                            if label((q := add(p[i], t))) == pi[colour])
            yield ((3*i, *self.delta[j, k]), (3*j, *self.delta[i, k])), centres

    def tighten(self, l, h, obligations):
        for _ in range(24):
            previous = l[:], h[:]
            for row in self.equalities:
                total_min = sum(l[i] if b == 1 else -h[i] for i, b in row)
                total_max = sum(h[i] if b == 1 else -l[i] for i, b in row)
                if not total_min <= 0 <= total_max:
                    return False
                for i, b in row:
                    x, y = l[i], h[i]
                    if b == 1:
                        l[i], h[i] = max(x, y-total_max), min(y, x-total_min)
                    else:
                        l[i], h[i] = max(x, y+total_min), min(y, x+total_max)
            for d in self.displacements:
                for r in range(3):
                    i, j, k = d+r, d+(r+1)%3, d+(r+2)%3
                    # If i has coordinate t, the other two are
                    # (-t +/- sqrt(12*S^2/w^2 - 3*t^2))/2.
                    mn = max(l[i], -h[i], 0)
                    mx = max(-l[i], h[i])
                    high = self.top - 3*mn*mn*self.bottom
                    if high < 0:
                        return False
                    low = self.top - 3*mx*mx*self.bottom
                    b0 = floor_root(low, self.bottom)
                    b1 = 1 + floor_root(high, self.bottom)
                    a1, a2 = (-h[i]+b0)//2, (-l[i]+b1+1)//2
                    b1, b2 = (-h[i]-b1)//2, (-l[i]-b0+1)//2
                    plus = a1 <= h[j] and a2 >= l[j] and b1 <= h[k] and b2 >= l[k]
                    minus = a1 <= h[k] and a2 >= l[k] and b1 <= h[j] and b2 >= l[j]
                    if not (plus or minus):
                        return False
                    l[j], h[j] = max(l[j], b1 if minus else a1), min(h[j], a2 if plus else b2)
                    l[k], h[k] = max(l[k], b1 if plus else a1), min(h[k], a2 if minus else b2)
            for expressions, centres in obligations:
                for i, d, b in expressions:
                    # p_i + b*d lies in a hexagon with one of the given centres.
                    possible = []
                    for t in centres:
                        for r in range(3):
                            lo = l[i+r] + (l[d+r] if b == 1 else -h[d+r])
                            hi = h[i+r] + (h[d+r] if b == 1 else -l[d+r])
                            if lo > t[r]+S or hi < t[r]-S:
                                break
                        else:
                            possible.append(t)
                    if not possible:
                        return False
                    for r in range(3):
                        left = min(t[r] for t in possible)-S
                        right = max(t[r] for t in possible)+S
                        j, k = i+r, d+r
                        x, y, u, v = l[j], h[j], l[k], h[k]
                        if b == 1:
                            l[j], h[j] = max(x, left-v), min(y, right-u)
                            l[k], h[k] = max(u, left-y), min(v, right-x)
                        else:
                            l[j], h[j] = max(x, left+u), min(y, right+v)
                            l[k], h[k] = max(u, x-right), min(v, y-left)
                        if l[j] > h[j] or l[k] > h[k]:
                            return False
            if previous == (l, h):
                break
        return True

    def exclude(self, l, h, obligations, stats, depth=0):
        stats['boxes'] += 1
        stats['depth'] = max(stats['depth'], depth)
        if not self.tighten(l, h, obligations):
            return True
        i = max(range(3*self.n, self.length), key=lambda j: h[j]-l[j])
        if h[i]-l[i] <= 1 or depth >= 80:
            return False
        m = (l[i]+h[i]) // 2
        u, v = h[:], l[:]
        u[i] = v[i] = m
        return (self.exclude(l, u, obligations, stats, depth+1) and
                self.exclude(v, h, obligations, stats, depth+1))


def same_cell_check():
    counts = Counter()
    for shape, a, c, forced, witness in candidate_list(0):
        geo = Geometry(a)
        stats = Counter()
        for p, pi in placements(a, c, forced):
            stats['positions'] += 1
            l, h = geo.initial(p, True)
            if not geo.tighten(l, h, ()):
                continue
            for w in witness:
                req = tuple(geo.obligations(p, pi, w))
                if not geo.exclude(l[:], h[:], req, stats):
                    raise ArithmeticError(('unresolved box', a, c, p, pi, w))
        counts['graphs'] += 1
        counts['boxes'] += stats['boxes']
        print('positions/boxes/depth', a, len(witness), stats['positions'],
              stats['boxes'], stats['depth'], flush=True)
    print('same-cell check passed', dict(counts))


if __name__ == '__main__':
    same_cell_check()
