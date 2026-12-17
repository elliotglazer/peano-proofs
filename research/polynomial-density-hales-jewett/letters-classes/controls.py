"""Exact finite controls for letters-classes. Stdlib only. Tests run with -O."""
from collections import Counter
from itertools import combinations, product
from math import comb


def verify(condition, label):
    if not condition:
        raise ArithmeticError(label)


def squarings():
    count = 0
    for order in (2, 3, 4, 6):
        for target in range(order):
            for pivots in product([p for p in range(order) if p != target],
                                  repeat=3):
                offsets = [(target-p) % order for p in pivots]
                first = tuple(offsets + [0]*9)
                other = set()
                for trial in range(3):
                    words = set()
                    for path in product((0, 1), repeat=3):
                        relative = [0]*12
                        for j, flip in enumerate(path):
                            relative[j if not flip else 3+3*trial+j] = offsets[j]
                        words.add(tuple(relative))
                    verify(len(words) == 8 and first in words, "path separation")
                    words.remove(first)
                    verify(not (other & words), "distinct alternative trials")
                    other |= words
                    count += 1
    verify((1-2) % 3 != (1+2) % 3, "odd-order subtraction control")
    print("label trials", count)


def physical():
    count = 0
    for ordered in (False, True):
        for u in (1, 2, 3):
            h = 2
            n = h*u+2
            pairs = [(s, t) for s, t in product(range(n), repeat=2)
                     if ordered or s <= t]
            for mask in range(1, 1 << u):
                blocks = {s: (s-1)//h for s in range(1, n-1)}
                active = {s for s, i in blocks.items() if mask & (1 << i)}
                verify(len(active) >= h and len(active) % h == 0, "divisor")
                outside = set()
                for a, b in product(range(2), range(3)):
                    def singleton(i):
                        return (a, b) if mask & (1 << i) else (i % 2, i % 3)
                    def read(s, t):
                        if s not in blocks or t not in blocks:
                            return (s + 2*t + 1) % 3
                        i, j = sorted((blocks[s], blocks[t]))
                        if i == j:
                            return singleton(i)[1]
                        if mask & (1 << i) and mask & (1 << j):
                            return b
                        return (i+2*j+1) % 3
                    y = [singleton(blocks[s])[0] if s in blocks else s % 2
                         for s in range(n)]
                    verify(all(y[s] == a for s in active), "unary cells")
                    verify(all(read(s, t) == b for s in active for t in active),
                           "both square orientations")
                    ext = tuple(y[s] for s in range(n) if s not in active)
                    ext += tuple(read(s, t) for s, t in pairs
                                 if s not in active or t not in active)
                    outside.add(ext)
                    r = len(active)
                    internal = r*r if ordered else r*(r+1)//2
                    verify(len(ext) == n-r+len(pairs)-internal, "exterior count")
                    count += 1
                verify(len(outside) == 1, "common exterior")
    print("physical fillings", count)


def recurrence():
    # Count padded v-lists defining the same successive blocks.
    n, v = 6, 4
    multiplicity = Counter()
    for outer in combinations(range(n), v):
        for sizes in ((1, 1), (1, 2), (2, 1), (2, 2)):
            h = sum(sizes)
            for union in combinations(outer, h):
                multiplicity[sizes, union] += 1
    for (sizes, _), hits in multiplicity.items():
        verify(hits == comb(n-sum(sizes), v-sum(sizes)), "uniform block law")
    # Recenter in an abelian group with nonconstant coefficients and loops.
    n = 3
    group = range(12)
    good = set(group) - {0, 1}
    def site(s, x):
        return (s+2)*x + 3*s
    def edge(s, t, x):
        return (2*s+t+1)*x + s*t
    checks = 0
    for union in combinations(range(n), 2):
        for parts in ((union,), ((union[0],), (union[1],))):
            active = {s: i for i, block in enumerate(parts) for s in block}
            m = len(parts)
            base = []
            for letters in product((0, 1), repeat=m+m*m):
                val = sum(site(s, letters[i]) for s, i in active.items())
                val += sum(edge(s, t, letters[m+i*m+j])
                           for s, i in active.items() for t, j in active.items())
                base.append(val)
            def accepted(z):
                return all((z+x) % len(group) in good for x in base)
            desired = sum(map(accepted, group))
            for ext in product((0, 1), repeat=6):
                data = iter(ext)
                offset = sum(site(s, next(data)) for s in range(n) if s not in active)
                offset += sum(edge(s, t, next(data)) for s, t in product(range(n), repeat=2)
                              if s not in active or t not in active)
                verify(sum(accepted(z+offset) for z in group) == desired, "uniform shift")
                checks += 1
    print("successive block supports", len(multiplicity), "offset tests", checks)


def ghost():
    # C2 labels. Exhaust all real {-1,0,1} coefficient tables on one
    # ordinary site and one active mark.
    cnt = 0
    for c in product((-1, 0, 1), repeat=4):
        def value(x, y):
            return sum(c[2*r+s] * (-1)**(x*r+y*s)
                       for r, s in product((0, 1), repeat=2))
        for u in (0, 1):
            total = 0
            for t in (0, 1):
                partial = sum(value(v, 0)*value(v ^ t, u) for v in (0, 1))
                full = sum(value(v, w)*value(v ^ t, w ^ u)
                           for v, w in product((0, 1), repeat=2))
                power = sum(c[2*r+s]**2 * (-1)**(r*t+s*u)
                            for r, s in product((0, 1), repeat=2))
                verify(full == 4*power, "full C-shift orthogonality")
                total += (2*partial-full)**2
            collisions = 2*sum((c[2*r]*c[2*r+1])**2 for r in (0, 1))
            verify(total <= 2*16*4*collisions, "ghost cross-term bound")
            cnt += 1
    print("ghost cross-term tests", cnt)
    # A noncyclic product of binary groups with fixed rows r_i.
    # A character correction for the full table differs from per-row shifts.
    cols = (1, 2, 3)
    values = set()
    for t in range(4):
        values.add(tuple(bin(r & t).count("1") % 2 for r in cols))
    verify(all((sum(p) % 2 == 0) == (p in values)
               for p in product((0, 1), repeat=3)), "simultaneous characters")
    verify((0, 0, 1) not in values, "one relation violation")
    print("simultaneous C2 character patterns", len(values), "of", 8)


def common_links():
    pts = list(product(range(4), repeat=2))
    def sign(ij, h, a):
        x, y = h
        polar = (x & 1)*(y >> 1) + (y & 1)*(x >> 1)
        return (-1)**(ij*polar + bin((x+4*y) & a).count("1") + (a >> 4))
    for x, y in product(pts, repeat=2):
        laws = [Counter((sign(ij, x, a), sign(ij, y, a)) for a in range(32))
                for ij in (0, 1)]
        verify(laws[0] == laws[1], "two-reading law")
    for ij, a in product((0, 1), range(32)):
        prod = 1
        for h in product((0, 1), (0, 2)):
            prod *= sign(ij, h, a)
        verify(prod == (-1)**ij, "four-corner obstruction")
    print("two-reading laws", len(pts)**2, "four-corner controls", 64)


if __name__ == "__main__":
    squarings()
    physical()
    recurrence()
    ghost()
    common_links()
