"""Independent finite tests for the logical line and the pool transfer.
Python 3.9+, standard library. Numerical controls only.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def verify(test):
    if not test:
        raise RuntimeError('failed check')


def key(i, j, ordered):
    return (i, j) if ordered or i <= j else (j, i)


def cells(n, ordered):
    return tuple((i, j) for i, j in product(range(n), repeat=2) if ordered or i <= j)


def letters(sites, pair_cells, d):
    for unary in product(range(d), repeat=sites):
        for bits in product(range(2), repeat=len(pair_cells)):
            yield unary, dict(zip(pair_cells, bits))


def scale(n, ordered):
    return n*n if ordered else n*(n+1)//2


def orientations(i, j, ordered):
    return ((i, j), (j, i)) if ordered else ((j, i),)


def pack(y, x, pools, ordered):
    result = []
    earlier = []
    for pool in pools:
        for i in pool:
            result.append(y[i])
            for j in earlier:
                result.extend(x[a] for a in orientations(i, j, ordered))
        for i in pool:
            for j in pool:
                if ordered or i <= j:
                    result.append(x[i, j])
        earlier.extend(pool)
    return tuple(result)


def packing_test(d, ordered):
    n = 3
    tested = 0
    for cut1, cut2 in product(range(2), repeat=2):
        ends = [0] + [i+1 for i, cut in enumerate((cut1, cut2)) if cut] + [n]
        pools = [tuple(range(i, j)) for i, j in zip(ends, ends[1:])]
        image_size = 1
        for e, pool in zip(ends, pools):
            expanded = d*2**(e * (1 + ordered))
            image_size *= expanded**len(pool) * 2**scale(len(pool), ordered)
        encoded = {pack(y, x, pools, ordered) for y, x in letters(n, cells(n, ordered), d)}
        verify(len(encoded) == image_size == d**n*2**scale(n, ordered))
        tested += len(encoded)
    return tested


def physical_test(d, ordered):
    """Every union of slots of three disjoint physical size-two blocks.
    Two extra sites and a fixed nonsymmetric exterior exercise mixed cells.
    """
    n = 8
    slots = ((0, 2), (3, 4), (5, 7))
    slot = {i: a for a, b in enumerate(slots) for i in b}
    pair_keys = cells(n, ordered)
    site_exterior = tuple((i+1) % d for i in range(n))
    square_exterior = {p: (p[0] + p[1]//2) % 2 for p in pair_keys}
    checked = 0
    for r in (1, 2, 3):
        for ids in combinations(range(3), r):
            active = {i for a in ids for i in slots[a]}
            verify(len(active) == 2*r and len(active) % 2 == 0)
            common = None
            for a, c in product(range(d), range(2)):
                logical_y = [(a if j in ids else j % d) for j in range(3)]
                logical_c = [(c if j in ids else (j+1) % 2) for j in range(3)]
                logical_p = {(i, j): c if i in ids and j in ids else (i+j) % 2
                             for i, j in combinations(range(3), 2)}
                y = list(site_exterior)
                x = dict(square_exterior)
                for i, label in slot.items():
                    y[i] = logical_y[label]
                for i, j in x:
                    if i in slot and j in slot:
                        s, t = slot[i], slot[j]
                        x[i, j] = logical_c[s] if s == t else logical_p[key(s, t, False)]
                verify(all(y[i] == a for i in active))
                verify(all(x[key(i, j, ordered)] == c for i, j in product(active, repeat=2)))
                fixed = (tuple(y[i] for i in range(n) if i not in active),
                         tuple(x[i, j] for i, j in x if not {i, j} <= active))
                if common is None:
                    common = fixed
                verify(fixed == common)
                checked += 1
    return checked


def pools_test(d, ordered):
    """Earlier inactive, later inactive, extra sites, and three successive blocks.
    K=2, M=3. The template uses both directed bits independently when ordered.
    """
    n, m = 14, 3
    pools = (range(4), range(4, 8), range(8, 12))
    blocks = ((0, 1, 3), (4, 6, 7), (9, 10, 11))
    pi = {i: a for a, block in enumerate(blocks) for i in block}
    verify(all(len(b) >= 2 and len(b) % 3 == 0 for b in blocks))
    verify(all(max(x) < min(y) for x, y in zip(blocks, blocks[1:])))
    pair_keys = cells(n, ordered)
    exterior_y = tuple(i % d for i in range(n))
    exterior_x = {p: (p[0]//2 + p[1]) % 2 for p in pair_keys}
    common = None
    checked = 0
    for a, c in letters(m, cells(m, ordered), d):
        y, x = list(exterior_y), dict(exterior_x)
        earlier = []
        for r, pool in enumerate(pools):
            # The whole vector is one unary letter, repeated on the block.
            extra = tuple((0,)*len(orientations(0, 0, ordered)) if j not in pi else
                          ((c[r, pi[j]], c[pi[j], r]) if ordered else (c[pi[j], r],))
                          for j in earlier)
            for i in blocks[r]:
                y[i] = a[r]
                for j, bits in zip(earlier, extra):
                    for target, z in zip(orientations(i, j, ordered), bits):
                        x[target] = z
                for j in blocks[r]:
                    x[key(i, j, ordered)] = c[r, r]
            earlier.extend(pool)
        verify(all(y[i] == a[r] for i, r in pi.items()))
        for i, j in product(pi, repeat=2):
            verify(x[key(i, j, ordered)] == c[key(pi[i], pi[j], ordered)])
        fixed = (tuple(y[i] for i in range(n) if i not in pi),
                 tuple(x[i, j] for i, j in x if i not in pi or j not in pi))
        if common is None:
            common = fixed
        verify(fixed == common)
        checked += 1
    verify(checked == d**m*2**scale(m, ordered))
    return checked


def classes_test():
    """Two logical sites, four original letters, auxiliary Z/2 offsets."""
    letters = tuple(product(range(4), range(2)))
    checked = 0
    for full in range(16):
        def cl(i):
            return 2 if (full >> i) & 1 else i % 2
        # Alternate auxiliary labels. For any full original letter both
        # endpoints may be switched even if their auxiliary components differ.
        for pattern in product(range(3), repeat=4):
            if 1 not in pattern or 2 not in pattern:
                continue
            for offsets in product(range(2), repeat=4):
                projection = {}
                for (a, t), (b, u) in product(letters, repeat=2):
                    lifted = tuple([(0, 0), (a, t^h), (b, u^h)][p]
                                   for p, h in zip(pattern, offsets))
                    word = tuple(cl(i) for i, _ in lifted)
                    source = (cl(a), cl(b))
                    verify(projection.setdefault(word, source) == source)
                    if a == b and cl(a) == 2:
                        for i, j in combinations(range(4), 2):
                            if {pattern[i], pattern[j]} == {1, 2}:
                                verify(lifted[i][0] == lifted[j][0] == a)
                                verify(cl(lifted[i][0]) == 2)
                    checked += 1
    return checked


def eliminate(rows):
    """Project weak inequalities a.x<=b off the first coordinate."""
    positive = [(a, b) for a, b in rows if a[0] > 0]
    negative = [(a, b) for a, b in rows if a[0] < 0]
    output = {(a[1:], b) for a, b in rows if not a[0]}
    for a, b in positive:
        for c, d in negative:
            output.add((tuple(a[0]*y-c[0]*x for x, y in zip(a[1:], c[1:])),
                        a[0]*d-c[0]*b))
    return output


def gap_test():
    # u=1, |D|=1, one logical line, chart support 00, 01, 10.
    # Variables p00,p01,p10,a,t.
    rows = {((-1, 0, 0, 0, 0), 0), ((0, -1, 0, 0, 0), 0),
            ((0, 0, -1, 0, 0), 0), ((1, 1, 1, 0, 0), 1),
            ((-1, -1, -1, 0, 0), -1), ((0, 0, 0, -5, 0), -3),
            ((0, 0, 0, 1, 0), 1), ((0, 0, 0, 0, -1), 0),
            ((0, 0, 0, 0, 1), 1)}
    for sign in (-1, 1):
        rows.add(((0, sign, 0, -sign, -1), 0))
        rows.add(((0, 0, sign, -sign, -1), 0))
    for _ in range(4):
        rows = eliminate(rows)
    lower = max(F(b, a) for (a,), b in rows if a < 0)
    upper = min(F(b, a) for (a,), b in rows if a > 0)
    verify(all(b >= 0 for (a,), b in rows if not a))
    verify((lower, upper) == (F(1, 10), F(1)))
    v, pi = 201, F(1, 2)
    verify(v*pi*lower**2 > 1 >= (v-1)*pi*lower**2)
    # A family on the v loops, ignoring all other cells.
    threshold = 99
    weight = lambda s: sum(comb(v, i) for i in range(s, v+1))
    total = weight(threshold)
    verify(5*total >= 3*2**v)
    verify(5*weight(threshold+1) < 3*2**v)
    error = max(abs(F(sum(comb(v-1, i) for i in range(threshold-c, v)), 2**(v-1))
                    - F(total, 2**v)) for c in (0, 1))
    verify(error**2*v*pi <= 1 and error < lower)
    return lower, upper, v


def bessel_test(d):
    q = 2*d
    checked = 0
    for mask in range(2**(q*q)):
        rows = [0]*q
        columns = [0]*q
        for i, j in product(range(q), repeat=2):
            b = (mask >> (q*i+j)) & 1
            rows[i] += b
            columns[j] += b
        total = sum(rows)
        # Centered sums after multiplication by q^2.
        bessel = sum((q*c-total)**2 for c in rows+columns)
        verify(bessel <= q*total*(q*q-total))
        if max(rows+columns) < q:
            verify(total <= q*(q-1))
        checked += 1
    return checked


def negative():
    # Opposite orientations tied would miss half the two-block ordered data.
    verify(sum(x == y for x, y in product(range(2), repeat=2)) == 2 < 4)
    # If the earlier site 1 is inactive, using the earlier pool's bit there
    # would change the mixed exterior edge for the two c_10 choices.
    def wrong(c10):
        return {(2, 0): c10, (2, 1): c10}
    verify(wrong(0)[2, 1] != wrong(1)[2, 1])
    # Nine copies of the same site, f=indicator(loop=0). Error 1/2.
    verify(9*F(1, 2)*F(1, 2)**2 > 1)
    print("controls", "mixed", "directed", "repeated-list")


if __name__ == '__main__':
    for ordered in (False, True):
        print("ordered" if ordered else "symmetric",
              "packed", sum(packing_test(d, ordered) for d in (1, 2, 3)),
              "slot fillings", sum(physical_test(d, ordered) for d in (1, 2, 3)),
              "templates", sum(pools_test(d, ordered) for d in (1, 2, 3)))
    print("class pullbacks", classes_test())
    print("gap, upper, list count", *gap_test())
    print("Bessel", sum(bessel_test(d) for d in (1, 2)))
    negative()
