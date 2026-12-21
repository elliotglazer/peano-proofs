"""Additional exact tests for placements with one inter-cell bad edge."""
from collections import Counter
from itertools import combinations
from math import isqrt
import sys

from verify import (Geometry, S, TILES, add, automorphisms, bits, candidate_list,
                    covers, cuts, edges, label, paths, placements, scale, sub)


WIDTH = (1591, 1609)


def remaining_requirements(a, c, cut_list, selected):
    """Keep the cut requirements relaxed in restricted_witnesses."""
    known_witness = {(i, j): d for i, j, k, d in selected}
    rows = set()
    for cut in cut_list:
        known = {c[k] for i, j in cut for k in bits(a[i] & a[j])}
        known.update(known_witness.get(t) for t in cut)
        for d in set(range(4)) - known:
            options = set()
            for i, j in cut:
                if d in (c[i], c[j]) or (i, j) in known_witness:
                    continue
                common = a[i] & a[j]
                if common.bit_count() < 2:
                    options.add((i, j, common.bit_length()-1, d))
            rows.add(frozenset(options))
    keep = []
    for row in sorted(rows, key=lambda r: (len(r), sorted(r))):
        if not any(z <= row for z in keep):
            keep.append(row)
    return tuple(tuple(sorted(row)) for row in keep)


def tests_at(p, pi):
    return tuple(tuple(tuple(scale(q) for t in TILES
                             if label((q := add(r, t))) == pi[colour])
                       for colour in range(4)) for r in p)


class Mixed(Geometry):
    def __init__(self, a, width=WIDTH):
        super().__init__(a, width)
        self.triangles = [
            (self.delta[i, j], self.delta[j, k], self.delta[k, i])
            for i, j, k in combinations(range(len(a)), 3)
            if a[i] >> j & 1 and (a[i] & a[j]) >> k & 1]
        # Equal oriented vectors on the opposite sides of a rhombus.
        for i, j in combinations(range(len(a)), 2):
            z = tuple(bits(a[i] & a[j]))
            if len(z) == 2 and i < z[0]:
                for x, y in (z, z[::-1]):
                    e, b = self.delta[i, x]
                    f, d = self.delta[y, j]
                    for r in range(3):
                        self.equalities.append(((e+r, b), (f+r, -d)))

    def tighten(self, l, h, obligations):
        for _ in range(4):
            if not super().tighten(l, h, obligations):
                return False
            changed = False
            for tri in self.triangles:
                # The three oriented sides turn in steps of +120 or -120 degrees.
                positions = []
                for step in (-1, 1):
                    assign = {}
                    for axis in range(3):
                        indices = [(i+(axis+step*t)%3, s) for t, (i, s) in enumerate(tri)]
                        lo = max(l[k] if b == 1 else -h[k] for k, b in indices)
                        hi = min(h[k] if b == 1 else -l[k] for k, b in indices)
                        if lo > hi:
                            break
                        for k, b in indices:
                            assign[k] = (lo, hi) if b == 1 else (-hi, -lo)
                    else:
                        positions.append(assign)
                if not positions:
                    return False
                for k in positions[0]:
                    lo = min(t[k][0] for t in positions)
                    hi = max(t[k][1] for t in positions)
                    if (lo, hi) != (l[k], h[k]):
                        l[k], h[k] = lo, hi
                        changed = True
            if not changed:
                break
        return True

    def possible(self, t, l, h):
        i, j, k, colour = t
        sites = self.cells[i][colour]
        u, v = 3*i, 3*j
        sites = [q for q in sites
                 if all(max(l[u+r], l[v+r])-self.dmax-S <= q[r] <=
                        min(h[u+r], h[v+r])+self.dmax+S for r in range(3))]
        if not sites:
            return False
        if k >= 0:
            # One known common point. The only other is its reflection.
            for r, z in ((u, j), (v, i)):
                e, s = self.delta[z, k]
                lower = [l[r+y]+(l[e+y] if s == 1 else -h[e+y]) for y in range(3)]
                upper = [h[r+y]+(h[e+y] if s == 1 else -l[e+y]) for y in range(3)]
                sites = [q for q in sites if all(lower[y]-S <= q[y] <= upper[y]+S
                                                  for y in range(3))]
                if not sites:
                    return False
            return True
        if (i, j) in self.delta:
            # In cubic coordinates rotation by +/-60 negates and cycles.
            e, sign = self.delta[i, j]
            for a, b in ((1, 2), (2, 1)):
                for q in sites:
                    for y in range(3):
                        x, z = u+(y+b)%3, v+(y+a)%3
                        if not -h[x]-h[z]-S <= q[y] <= -l[x]-l[z]+S:
                            break
                        r, t = e+(y+a)%3, e+(y+b)%3
                        # q = p_i + cyclic_a(p_i-p_j)
                        #   = p_j - cyclic_b(p_i-p_j).
                        lo = max(l[u+y]+(l[r] if sign == 1 else -h[r]),
                                 l[v+y]-(h[t] if sign == 1 else -l[t]))
                        hi = min(h[u+y]+(h[r] if sign == 1 else -l[r]),
                                 h[v+y]-(l[t] if sign == 1 else -h[t]))
                        if lo > hi or not lo-S <= q[y] <= hi+S:
                            break
                    else:
                        return True
            return False
        # Other pairs. Enclose the two intersections of the unit circles.
        a = [l[u+y]-h[v+y] for y in range(3)]
        b = [h[u+y]-l[v+y] for y in range(3)]
        low = sum(max(0, x, -y)**2 for x, y in zip(a, b))
        high = sum(max(-x, y)**2 for x, y in zip(a, b))
        if low*self.bottom > 2*self.top:
            return False
        if low == 0:
            return True
        small = isqrt(max(0, (2*self.top-high*self.bottom)*S*S // (3*high*self.bottom)))
        large = 1+isqrt((2*self.top-low*self.bottom)*S*S // (3*low*self.bottom))
        for s in (1, 2):
            d = [(a[(y+s)%3]-b[(y+3-s)%3], b[(y+s)%3]-a[(y+3-s)%3])
                 for y in range(3)]
            left = [(l[u+y]+l[v+y]-2*S)*S+min(z[0]*small, z[0]*large)
                    for y, z in enumerate(d)]
            right = [(h[u+y]+h[v+y]+2*S)*S+max(z[1]*small, z[1]*large)
                     for y, z in enumerate(d)]
            for q in sites:
                if all(left[y] <= 2*q[y]*S <= right[y] for y in range(3)):
                    return True
        return False

    def cut_check(self, l, h):
        cache = {}
        for row in self.rows:
            for t in row:
                if t not in cache:
                    cache[t] = self.possible(t, l, h)
                if cache[t]:
                    break
            else:
                return False
        return True

    def exclude(self, l, h, obligations, stats, depth=0):
        stats['boxes'] += 1
        stats['depth'] = max(stats['depth'], depth)
        if not self.tighten(l, h, obligations) or not self.cut_check(l, h):
            return True
        i = max(range(3*self.n, self.length), key=lambda j: h[j]-l[j])
        if h[i]-l[i] <= 1 or depth >= 110:
            self.fail = (l, h)
            return False
        m = (l[i]+h[i]) // 2
        u, v = h[:], l[:]
        u[i] = v[i] = m
        return (self.exclude(l, u, obligations, stats, depth+1) and
                self.exclude(v, h, obligations, stats, depth+1))


def representatives(shape, a, c, forced, budget=1):
    aa = edges(a)
    colours = tuple((i, j) for i, j in combinations(range(len(a)), 2) if c[i] == c[j])
    def image(seq, p):
        return tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in seq))
    group = [p for p in automorphisms(shape) if image(aa, p) == aa and
             image(colours, p) == colours]
    for n in range(len(forced), budget+1):
        for b in combinations(edges(paths(shape)), n):
            if forced.issubset(b) and all(image(b, p) >= b for p in group):
                yield b


def run(selections=(), budget=1, width=WIDTH):
    total = Counter()
    for index, (shape, a, c, forced, W) in enumerate(candidate_list(budget)):
        if selections and index not in selections:
            continue
        g = Mixed(a, width)
        rows = cuts(a, tuple(covers(paths(shape))))
        reachable = 1
        for _ in a:
            for i in bits(reachable):
                reachable |= a[i]
        if reachable != (1 << len(a))-1:
            rows = []
        needs = [remaining_requirements(a, c, rows, w) for w in W]
        for b in representatives(shape, a, c, forced, budget):
            stats = Counter()
            for p, pi in placements(a, c, set(b)):
                stats['positions'] += 1
                l, h = g.initial(p, not b)
                if not g.tighten(l, h, ()):
                    continue
                g.cells = tests_at(p, pi)
                for w, rest in zip(W, needs):
                    req = tuple(g.obligations(p, pi, w))
                    g.rows = rest
                    if not g.exclude(l[:], h[:], req, stats):
                        raise ArithmeticError(('unresolved box', index, a, c, b, p, pi, w))
            total['cases'] += 1
            total['positions'] += stats['positions']
            total['boxes'] += stats['boxes']
            total['depth'] = max(total['depth'], stats['depth'])
            print(index, b, len(W), stats['positions'], stats['boxes'], stats['depth'], flush=True)
    print('mixed check passed', dict(total))


if __name__ == '__main__':
    run(tuple(map(int, sys.argv[1:])))
