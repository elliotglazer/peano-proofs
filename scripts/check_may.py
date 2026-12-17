"""Exact finite checks for May rows and the first Smith--Toda obstruction.

No external packages or inputs. The paper proves the uniform assertions.
The regressions below include the three sets of examples in the Dec. 14 notes.
"""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isqrt


def check(actual, expected, what):
    if actual != expected:
        raise ValueError(f"{what}: got {actual}, expected {expected}")


def rejects(test):
    try:
        test()
    except ValueError:
        return
    raise AssertionError("false certificate accepted")


def u(p, n):
    return (p ** n - 1) // (p - 1)


@cache
def edges(n):
    return tuple(combinations(range(n + 1), 2))


def inversions(pi):
    return tuple((i, j) for i, j in edges(len(pi) - 1) if pi[i] > pi[j])


def defects(n, wedge):
    """Root coordinates and cut coverages, including cut zero."""
    r = [0] * (n + 1)
    for a, b in wedge:
        r[a] += 1
        r[b] -= 1
    h = []
    z = 0
    for v in r[:-1]:
        z += v
        h.append(z)
    return r, h


def laplacian(n, masks):
    # Replacing ac by ab,bc removes one earlier edge before inserting bc.
    bit = {edge: 1 << i for i, edge in enumerate(edges(n))}
    moves = []
    for a, b, c in combinations(range(n + 1), 3):
        x, y, z = bit[a, b], bit[a, c], bit[b, c]
        moves.append((x | y | z, y, (x - 1) ^ (y - 1) ^ (z - 1)))

    @cache
    def step(mask):
        split, merge = [], []
        for triple, long, parity in moves:
            part = triple & mask
            if part == long:
                source = mask
                pairs = split
            elif part == triple ^ long:
                source = mask ^ triple
                pairs = merge
            else:
                continue
            sign = 1 if (source & parity).bit_count() % 2 else -1
            pairs.append((mask ^ triple, sign))
        return split, merge

    for mask in masks:
        w = tuple(edge for edge, flag in bit.items() if flag & mask)
        r, h = defects(n, w)
        t = sum(h) - sum(x * x for x in r) // 2
        pi = [i + x for i, x in enumerate(r)]
        check(t == 0, sorted(pi) == list(range(n + 1)) and inversions(pi) == w,
              "zero Laplacian")
        a = defaultdict(int)
        a[mask] -= t
        d2 = defaultdict(int)
        for direction, row in enumerate(step(mask)):
            for y, sign in row:
                for z, sign2 in step(y)[1 - direction]:
                    a[z] += sign * sign2
                if not direction:
                    for z, sign2 in step(y)[0]:
                        d2[z] += sign * sign2
        check(any(a.values()) or any(d2.values()), False, "exterior identities")
    step.cache_clear()


def check_laplacians():
    for n in range(1, 6):
        laplacian(n, range(1 << len(edges(n))))
    for n in range(6, 9):
        size = 1 << len(edges(n))
        laplacian(n, [int(sha256(f"{n}-{i}".encode()).hexdigest(), 16) % size
                      for i in range(80)])
    print("Integral Laplacian and d^2: all 33866 wedges for N=1..5 and 240 controls for N=6..8")


def low_sources():
    cases = triples = 0
    for p in range(3, 98, 2):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        if p <= 23:
            carry = [[(((i+j)**p - i**p - j**p) // p) % p for j in range(p)]
                     for i in range(p)]
            for x, y, z in product(range(p), repeat=3):
                a = carry[y][z] - carry[(x+y) % p][z]
                b = carry[x][(y+z) % p] - carry[x][y]
                check((a+b) % p, 0, "carry cocycle")
                triples += 1
        for n in range(3, 13):
            weights = {(a, b): p**a * u(p, b-a) for a, b in edges(n+1)}
            counts = Counter(weights[i]+weights[j] for i, j in combinations(weights, 2))
            counts.update(v*p for v in weights.values())
            for m in range(p+1):
                target = {1: 1, p-1: 1, p: n}.get(m, 0)
                check(counts[m*u(p, n)+1], target, "length two")
                cases += 1
    check((cases, triples), (10820, 27962), "low sample sizes")
    print(f"Low sources: {cases} rows and {triples} evaluations of the carry identity")


@cache
def polynomials(profile, m):
    """Count multisets of m nonempty intervals with the given cut coverage."""
    if m < 0 or any(x < 0 or x > m for x in profile) or sum(profile) < m:
        return 0
    if sum(max(0, y-x) for x, y in zip((0,) + profile, profile)) > m:
        return 0
    if not profile or m == 0:
        return 1
    if len(profile) <= 2:
        return 1
    if len(profile) == 3:
        # g intervals cover all three, with r-2g intervals of length two.
        # The latter split in r-2g+1 ways, less the two endpoint overflows.
        # No split can overflow both as the middle coverage is at most m.
        x, y, z = profile
        r = x+y+z-m
        lo = max(0, r-y)
        hi = min(x, y, z, r//2)
        if lo > hi:
            return 0

        def overflow(cap):
            count = max(0, min(hi+1, r-cap) - lo)
            return count*(r-cap-lo) - count*(count-1)//2

        return (hi-lo+1)*(r+1-lo-hi) - overflow(x) - overflow(z)
    # Distribute intervals beginning at the first position. Beyond it their
    # coverages form a weakly decreasing sequence, with no ordering choices.
    if profile[-1] > profile[0]:
        profile = profile[::-1]
    left = m - profile[0]

    def distribute(i, prev, rest):
        if i == len(profile):
            return polynomials(rest, left)
        need = profile[i]
        return sum(distribute(i+1, keep, rest + (need-keep,))
                   for keep in range(max(0, need-left), min(prev, need)+1))

    return distribute(1, profile[0], ())


def profiles(p, h, m):
    """Solve the carry equations for digits (h[0],1,...,1), after adjusting h."""
    def visit(i, prev, b):
        if i == len(h):
            if prev == 0:
                yield b
            return
        hi = 0 if i+1 == len(h) else (h[i] + prev + m - 1) // p
        if i+2 == len(h):
            hi = min(hi, 1 - h[-1])
        for c in range(hi + 1):
            need = 1 + p*c - prev - h[i]
            if 0 <= need <= m:
                yield from visit(i+1, c, b+(need,))
    yield from visit(1, 0, ())


def height_five(p, k, e, seed=False):
    n, s, z = 5, k*(2*p-2)+e, k+1
    total = 0
    for suffix in permutations(i for i in range(n+1) if i != z):
        if seed and suffix[0] != (4 if k == 2 else 3):
            continue
        w = inversions((z,) + suffix)
        m, rem = divmod(s-len(w), 2)
        if rem or m < 0:
            continue
        h = defects(n, w)[1]
        for b in profiles(p, h, m):
            if not seed:
                total += polynomials(b, m)
            elif (k, e) == (2, 1):
                total += polynomials((b[0], b[1]-1, *b[2:]), m-1)
            elif (k, e) == (3, 2):
                total += polynomials((b[0]-p, *b[1:]), m-p)
            else:
                raise ValueError("undefined replacement")
    return total


LATER = {
    7:  ((69, 87, 96),    (238, 241, 260),    8),
    11: ((221, 255, 272), (842, 845, 880),    36),
    13: ((333, 375, 396), (1288, 1291, 1334), 59),
    17: ((629, 687, 716), (2468, 2471, 2530), 123),
}


def check_later():
    for p, (second, third, seeds) in LATER.items():
        rows = tuple(tuple(height_five(p, k, e) for e in range(3))
                     for k in range(1, 4))
        check(rows, ((0, 1, 3), second, third), "later rows")
        check(height_five(p, 2, 1, True), seeds, "replacement source")
        check(height_five(p, 3, 2, True), seeds, "replacement image")
        print(f"p={p}: May E2 rows {rows}, replacement labels {seeds} on each side")


@cache
def e1_coverages(n, first):
    """Count exterior wedges by (number of letters, vector of cut coverages)."""
    dist = Counter()
    for ends in combinations(range(1, n+1), first):
        dist[first, tuple(sum(b>d for b in ends) for d in range(n))] += 1
    for a, b in combinations(range(1, n+1), 2):
        extra = Counter()
        for (t, h), multiplicity in dist.items():
            extra[t+1, tuple(x+(a <= d < b) for d, x in enumerate(h))] += multiplicity
        dist.update(extra)
    return dist


def e1_row(p, n, s, w):
    digits = tuple(w // p**d % p for d in range(n))
    if p <= n or not 0 < w < p**n or min(digits[1:]) < 1:
        raise ValueError("unexpected digit range")
    total = 0
    for (t, h), mult in e1_coverages(n, digits[0]).items():
        m, rem = divmod(s-t, 2)
        if rem or m < 0:
            continue
        adjusted = (h[0],) + tuple(x+1-y for x, y in zip(h[1:], digits[1:]))
        for b in profiles(p, adjusted, m):
            total += mult * polynomials(b, m)
    return total


def stem(p, w, s, lo):
    # q*w-s fixed. If k more units of weight are used, the degree is s+k*q.
    # No generator starting at digit 4 or reaching beyond it fits this stem.
    q = 2*p-2
    if not 0 <= q*w-s < q*p**4-2:
        raise ValueError("stem outside the four-digit range")
    # t exterior factors, t<=10, and m=(s+k*q-t)/2 polynomial factors.
    # w+k >= t + p*m.
    hi = (2*w - p*s + 10*(p-2)) // (p*q - 2)
    counts = {}
    for k in range(lo, hi+1):
        n = 4 if w+k >= p**3 else 3
        if (w+k) % p <= n:
            c = e1_row(p, n, s+k*q, w+k)
            if c:
                counts[k] = c
    return counts


def check_early():
    for p in (7, 11, 13, 17, 19, 31, 53, 101):
        w = 2*p**2+4*p+1
        check(stem(p, u(p, 4), 1, 1), {1: 2, 2: 2, p-1: 3, p: 2}, "stem one")
        check(stem(p, w, 5, 0), {0: 2}, "theta stem")
        check(stem(p, w, 6, 1), {}, "theta target")
        check(stem(p, w+1, 6, 0), {0: 4}, "alpha theta")
    print("May E1: 32 fixed-stem regressions")
    for p, b, c in ((7, 866, 651), (11, 2678, 2287), (13, 3968, 3489),
                    (17, 7316, 6661), (31, 27098, 25827)):
        q, w = 2*p-2, u(p, 5)
        rows = [e1_row(p, 5, q, w+1)]
        rows.extend(e1_row(p, 5, k*q+1, w+k) for k in range(1, 4))
        check(rows, [0, 5, b, c], "height five May E1")
        print(f"p={p}: May E1 rows {rows}")


def affine_polynomials(n, start, last, r, deficit):
    """Write counts as a*p+b using one primary interval [start,last+1).

    A non-primary interval contributes a 1 on its symmetric difference
    with the primary. These deficits are independent of p.
    """
    primary = (start, last+1)
    terms = []
    for a, b in combinations(range(1, n+1), 2):
        if (a, b) == primary:
            continue
        pos = tuple(i-1 for i in range(1, n)
                    if (a <= i < b) != (start <= i <= last))
        if all(deficit[i] for i in pos):
            terms.append((a, b, pos))

    def solve(i, rem, total, factors):
        if not any(rem):
            yield tuple(sorted(factors + (primary + (1, -r-total),)))
            return
        for j in range(i, len(terms)):
            a, b, diff = terms[j]
            if all(rem[d] for d in diff):
                left = list(rem)
                for count in range(1, min(rem[d] for d in diff)+1):
                    for d in diff:
                        left[d] -= 1
                    yield from solve(j+1, left, total+count, factors+((a, b, 0, count),))
    yield from solve(0, deficit, 0, ())


def possible_wedges(n, z, last, inversion_only):
    # No edge may cross cut last+1. A permutation also splits there.
    stop = last + 2
    if inversion_only:
        for pre in permutations(i for i in range(stop) if i != z):
            for post in permutations(range(stop, n+1)):
                yield inversions((z,) + pre + post)
    else:
        allowed = [e for e in edges(n) if e[0] and (e[1] < stop or e[0] >= stop)]
        for corners in combinations(range(1, stop), z):
            left = tuple((0, i) for i in corners)
            for k in range(len(allowed)+1):
                for tail in combinations(allowed, k):
                    yield left + tail


def symbolic(n, z, inversion_only):
    """Uniform row families for p>n, n >= 5, e=-2,-1,0 (z=1 only e=-1)."""
    rows = defaultdict(list)
    for b in range(1, n-1):
        for wedge in possible_wedges(n, z, b, inversion_only):
            t = len(wedge)
            h = defects(n, wedge)[1]
            # At the first high digit B_a<=m forces H_a>=r+1>=2.
            a = next((d for d in range(1, b+1) if h[d] >= 2), None)
            if a is None:
                continue
            for e in ((-1,) if z == 1 else (-2, -1, 0)):
                r, odd = divmod(t-e, 2)
                if odd:
                    continue
                deficit = tuple(h[d]-r-(d == a) if a <= d <= b
                                else 1-(d == b+1)-h[d] for d in range(1, n))
                if min(deficit) < 0:
                    continue
                for poly in affine_polynomials(n, a, b, r, deficit):
                    rows[e].append((wedge, poly))
    return rows


def expected_f(n):
    pi = (2, n-1, 1, *range(3, n-1), 0, n)
    return inversions(pi), ((1, n-1, 1, 1-n),)


def expected_targets(n):
    b = n-2
    w, poly = expected_f(n-1)
    first = w+((n-1, n),), poly
    common = expected_f(n)[1]
    second = (inversions((2, b+1, 0, *range(3, b+1), 1, n)),
              common + ((2, b+1, 0, 1),))
    third = (inversions((2, b, 1, *range(3, b), b+1, 0, n)),
             ((1, b, 0, 1),) + common)
    return sorted([first, second, third])


def filtration(item):
    w, poly = item
    nu = [0, 0, sum(i == 0 for i, j in w)]
    may = [0, 0, sum(2*(j-i)-1 for i, j in w)]
    for a, b, r, s in poly:
        m = 2*(b-a)-1
        may[0] += r*m
        may[1] += s*m
        if a == 1:
            nu[0] += r
            nu[1] += s
    return tuple(nu), tuple(may)


def check_inversions():
    for n in range(5, 10):
        check(symbolic(n, 1, True)[-1], [], f"N={n} z=1")
        rows = symbolic(n, 2, True)
        check(rows[-2], [], f"N={n} empty")
        check(rows[-1], [expected_f(n)], f"N={n} middle")
        check(sorted(rows[0]), expected_targets(n), f"N={n} upper")
        nu, may = filtration(rows[-1][0])
        check(nu, (1, 1-n, 2), "middle zero digit")
        for target in rows[0]:
            nu1, may1 = filtration(target)
            if nu1 == nu:
                delta = tuple(a-b for a, b in zip(may1, may))
                check(delta, (0, 2*n-7, 7-2*n), "equal zero digit")
            else:
                check(nu1, (1, 2-n, 2), "increased zero digit")
    print("May E2 symbolic families N=5..9 for p>N: 0 at z=1, (0,1,3) at z=2")


def split(w):
    """Signed first differential on the exterior factor."""
    column = {}
    for index, (a, b) in enumerate(w):
        for c in range(a+1, b):
            order = ((a, c), (c, b)) + w[:index] + w[index+1:]
            if len(set(order)) == len(order):
                key = tuple(sorted(order))
                column[key] = column.get(key, 0) + (-1)**(index + len(inversions(order)))
    return {k: v for k, v in column.items() if v}


def determinant(rows):
    if not rows:
        return 1
    return sum(x * (-1)**k * determinant([r[:k]+r[k+1:] for r in rows[1:]])
               for k, x in enumerate(rows[0]) if x)


def minor_sizes(items):
    groups = defaultdict(list)
    for w, poly in items:
        groups[poly].append(split(w))
    sizes = {1}
    for cols in groups.values():
        keys = sorted(set().union(*cols))
        block = [[c.get(row, 0) for c in cols] for row in keys]
        values = {abs(determinant(sub)) for sub in combinations(block, len(cols))}
        values.discard(0)
        sizes = {a*b for a in sizes for b in values}
    return sizes


def check_minors():
    small = symbolic(5, 2, False)
    middle = symbolic(6, 1, False)
    large = symbolic(6, 2, False)
    for rows in (small, middle, large):
        for row in rows.values():
            check(len(row), len(set(row)), "distinct symbolic labels")
            for _, poly in row:
                check(sum(a for i, j, a, b in poly), 1, "single primary")
                for _, _, a, b in poly:
                    # At p>=7 the primary count is >=2 and the others 1.
                    # Distinct formal polynomials stay distinct at every such p.
                    check(7+b >= 2 if a else b == 1, True, "uniform multiplicity")
    check([len(small[e]) for e in (-2, -1, 0)], [0, 5, 25], "five-letter rows")
    check(len(middle[-1]), 7, "six-letter z=1")
    check([len(large[e]) for e in (-2, -1, 0)], [0, 12, 87], "six-letter rows")
    for n, rows, size in ((5, small, 3), (6, large, 4)):
        f = expected_f(n)
        check([x for x in rows[-1] if filtration(x)[0] == (1, 1-n, 2)],
              [f], "unique low source")
        check(split(f[0]), {}, "middle cycle")
        others = [x for x in rows[-1] if x != f]
        check(size in minor_sizes(others), True, "high columns minor")
    check(1 in minor_sizes(middle[-1]), True, "unit minor")
    check(Counter(filtration(x)[0][:2] for x in small[0]),
          {(1, -1): 1, (1, -2): 9, (1, -3): 11, (1, -4): 3, (0, 0): 1},
          "upper zero-digit profile")
    check(filtration(expected_f(5)), ((1, -4, 2), (5, -20, 23)), "middle filtration")
    tied = [filtration(x)[1] for x in small[0] if filtration(x)[0] == (1, -4, 2)]
    check(sorted(tied), [(5, -19, 22), (5, -19, 22), (5, -17, 20)], "tied charges")
    low, = [x for x in small[0] if filtration(x)[0] == (0, 0, 2)]
    check(low, (((0, 1), (0, 4), (2, 3), (2, 4)), ((2, 4, 1, -2),)), "low label")
    check(list(split(low[0]).values()), [-1], "low differential")
    print("May E1 symbolic rows p>=7: (0,5,25), 7, (0,12,87), absolute minors 3,1,4")


def endpoint():
    p = 7
    table = Counter()
    for z in [1, 2]:
        for suffix in permutations(i for i in range(p+1) if i != z):
            w = inversions((z,) + suffix)
            h = defects(p, w)[1]
            for e in ((-1,) if z == 1 else (-2, -1, 0)):
                m, odd = divmod(2*p+e-len(w), 2)
                if not odd and m >= 0:
                    for b in profiles(p, h, m):
                        table[z, e] += polynomials(b, m)
    check(table, {(1, -1): 1, (2, -2): 1, (2, -1): 1, (2, 0): 3}, "p=N endpoint")
    print("All permutation rows at N=p=7: 1 at z=1, (1,1,3) at z=2")


def check_controls():
    # Direct enumeration tests the compressed interval counts independently.
    for d in range(1, 5):
        for m in range(5):
            brute = Counter()
            for spans in combinations_with_replacement(edges(d), m):
                brute[tuple(defects(d, spans)[1])] += 1
            for t in product(range(m+1), repeat=d):
                check(polynomials(t, m), brute[t], "compression")
    # Deliberately inconsistent fixtures for the three types of output.
    rejects(lambda: check(height_five(11, 2, 1), 256, "inflated dimension"))
    w, poly = expected_f(5)
    rejects(lambda: check(symbolic(5, 2, True)[-1], [(w[:-1], poly)], "missing edge"))
    rejects(lambda: check(stem(7, u(7, 4), 1, 1), {1: 2, 2: 2, 6: 3}, "omitted stem"))
    rejects(lambda: check(split(((0, 2),)), {((0, 1), (1, 2)): -1}, "wrong sign"))
    rejects(lambda: check(1 in minor_sizes([(w, poly)]), True, "false full rank"))
    print("Small direct interval tests passed, 5 false certificates rejected")


if __name__ == "__main__":
    check_laplacians()
    low_sources()
    check_inversions()
    check_minors()
    endpoint()
    check_early()
    check_later()
    check_controls()
