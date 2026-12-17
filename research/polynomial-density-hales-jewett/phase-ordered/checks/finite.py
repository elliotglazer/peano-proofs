"""Exact small controls for the orbit-component construction. Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt


def check(test, msg):
    if not test:
        raise ArithmeticError(msg)


def wt(x):
    return bin(x).count('1')


def rank2(columns):
    basis = {}
    for x in columns:
        while x:
            h = x.bit_length()
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
    return len(basis)


def group(d, action):
    ids = tuple(range(d))
    if action == 'ord':
        return [ids]
    if action == 'swap':
        return [ids, (1, 0) + ids[2:]]
    if action == 'cyc':
        return [ids[i:] + ids[:i] for i in range(d)]
    if action == 'sym':
        return list(permutations(ids))
    raise ValueError(action)


def orbit_counts(d, action):
    # Direct enumeration, then fixed-count check using cycles of each permutation.
    G = group(d, action)
    out = [0]
    for s in range(1, d+1):
        seen = set()
        for w in product(range(s), repeat=d):
            if len(set(w)) == s:
                seen.add(min(tuple(w[i] for i in g) for g in G))
        burnside = 0
        for g in G:
            done = set()
            cycles = 0
            for z in range(d):
                if z in done:
                    continue
                cycles += 1
                while z not in done:
                    done.add(z)
                    z = g[z]
            burnside += sum((-1)**(s-i)*comb(s, i)*i**cycles
                            for i in range(s+1))
        check(burnside == len(G)*len(seen), 'orbit count')
        out.append(len(seen))
    check(out[1] == 1 and out[2] >= d-1 and out[d]*len(G) == factorial(d),
          'orbit counts at a singleton, a pair, or the top differ')
    return out


def support_subset(S, B):
    return S & B == S


def supports(n, d):
    return [S for S in range(1, 1 << n) if wt(S) <= d]


def star(n, s):
    # distinguished site 0, so odd bit masks use it
    faces = [F0 for F0 in range(0, 1 << n, 2) if wt(F0) == s-1]
    cols = {S: sum(1 << j for j, f in enumerate(faces) if support_subset(f, S))
            for S in range(1, 1 << n) if wt(S) == s}
    bad = 0
    for i in range(n):
        active = [v for S, v in cols.items() if S & (1 << i)]
        check(len(active) == rank2(active) == comb(n-1, s-1), 'star is not a basis')
        # Negative control, delete one column while retaining all target coordinates.
        bad += rank2(active[1:]) < len(faces)
    return cols, bad


def incidence():
    totals = Counter()
    for d in range(2, 6):
        for action in ['ord', 'sym', 'cyc', 'swap']:
            k = orbit_counts(d, action)
            totals['profiles'] += 1
            for n in range(d, 9):
                width = 0
                columns = {}
                for s in range(2, d+1):
                    cols, bad = star(n, s)
                    totals['deleted-column'] += bad
                    for j in range(1, k[s]):
                        columns.update({(S, j): a << width for S, a in cols.items()})
                        width += comb(n-1, s-1)
                T = sum((k[s]-1)*comb(n-1, s-1) for s in range(1, d+1))
                check(width == T, 'total width')
                for B in range((1 << n)-1):
                    b = wt(B)
                    active = [v for (S, j), v in columns.items()
                              if not support_subset(S, B)]
                    expected = sum((k[s]-1)*(comb(n, s)-comb(b, s)) for s in range(1, d+1))
                    check(rank2(active) == T and len(active) == expected, 'rank or T_b')
                    totals['proper-interiors'] += 1
                check((T == 0) == (d == 2 and k[2] == 1), 'wrong exceptional type')
    print('incidence', sorted(totals.items()))


def components(n, d, action):
    k = orbit_counts(d, action)
    ss = supports(n, d)
    size = 0
    mask = {}
    for S in ss:
        m = k[wt(S)]
        mask[S] = ((1 << m)-1) << size
        size += m
    check(size <= 16, 'small enumeration only')
    cube = range(1 << size)
    toggle = [sum(mask[S] for S in ss if support_subset(S, B)) for B in range(1 << n)]
    upper = {S: sum(mask[A] for A in ss if support_subset(S, A)) for S in ss}

    parent = list(cube)

    def base(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    records = []
    for x in cube:
        up = 0
        for S in ss:
            if x & mask[S] not in (0, mask[S]):
                up |= upper[S]
        records.append((up, up & x))
    edges = bad = 0
    for x in cube:
        for B, D in enumerate(toggle[1:], 1):
            y = x ^ D
            same = records[x] == records[y]
            check(same == (records[x][0] & D == 0), 'unrestricted toggle test')
            bad += not same
            if not x & D:
                check(same, 'legal edge separated')
                parent[base(x)] = base(y)
                edges += 1
    roots = set(map(base, cube))
    check(len(roots) == len(set(records)), 'more than one connected component per record')
    check((bad == 0) == (len(roots) == 1), 'negative control did not discriminate')

    # Test every interior assignment on every proper support, including the empty one.
    tests = unequal = 0
    theta_star_den = 2**sum((k[s]-1)*comb(d-1, s-1) for s in range(2, d+1))
    for B, D in enumerate(toggle[:-1]):
        b = wt(B)
        l_b = size-wt(D)
        T_b = sum((k[s]-1)*(comb(n, s)-comb(b, s)) for s in range(1, d+1))
        exterior = [S for S in ss if not support_subset(S, B)]
        top = [S for S in exterior if wt(S) == d]
        D_b = len(top)
        counts = Counter((x & D, records[x]) for x in cube)
        moments = {}
        for (z, (up, _)), mass in counts.items():
            free = sum(not mask[S] & up for S in exterior)
            check(mass == 1 << free and free <= l_b-T_b, 'component mass')
            if z == 0 and up == 0:
                check(free == l_b-T_b, 'zero-component extremal mass')
            Y = sum(not mask[S] & up for S in top)
            y = moments.setdefault(z, [0, 0, 0, set()])
            y[0] += mass
            y[1] += mass*Y
            y[2] += mass*Y*Y
            y[3].add(mass)
        check(len(moments) == 1 << wt(D), 'missing interior prescription')
        for mass, sy, sy2, sizes in moments.values():
            check(mass == 1 << l_b, 'exterior size')
            tests += 1
            unequal += len(sizes) > 1
            check(sy*theta_star_den <= D_b*mass, 'free top support mean')
            var = sy2*mass - sy*sy
            check(var <= D_b*comb(d, 2)*comb(n-2, d-2)*mass**2, 'variance')
            check(var*(n-1) <= D_b**2*comb(d, 2)*(d-1)*mass**2, 'uniform variance')
    print('components', n, d, action, 'bits', size, 'records', len(roots),
          'edges', edges, 'changed toggles', bad, 'interiors', tests, 'unequal', unequal)


def masks(n, d):
    full = (1 << n)-1
    total, forced = 0, 0
    freq = [0]*(full+1)
    forced_freq = [0]*(full+1)
    # Matrices listed as ordered independent rows, no use of orbit counting here.
    for rows in permutations(range(1, full+1), d):
        if rank2(rows) < d:
            continue
        K = [B for B in range(full+1) if all(wt(x&B) % 2 == 0 for x in rows)]
        check(len(K) == (1 << (n-d)), 'kernel order')
        check(any((1 << i) not in K for i in range(n)), 'no singleton for balance')
        total += 1
        for v in K:
            freq[v] += 1
        if full not in K:
            forced += 1
            for v in K:
                forced_freq[v] += 1
    a = (1 << (n-d))-1
    check(total == prod_int((1 << n)-(1 << i) for i in range(d)), 'independent row count')
    check(forced > 0 and forced_freq[full] == 0, 'full edge control')
    check(all(c*full == total*a for c in freq[1:]), 'uniform law')
    check(all(c*(full-1) == forced*a for c in forced_freq[1:full]), 'forced law')
    if a:
        check(any(c*full != forced*a for c in forced_freq[1:full]), 'wrong denominator unnoticed')
    print('masks', n, d, 'lists', total, 'forced', forced,
          'probabilities', F(a, full), F(a, full-1))


def prod_int(items):
    r = 1
    for x in items:
        r *= x
    return r


def prescription():
    # Uniform product of 11 fair bits. Failure at just the all-zero assignment.
    L, h = 11, 2
    p = F(1, 2**L)
    q = F(1, 2)*F(1, 2*(L+1))**h
    check(p < q, 'small example not covered')
    odd = [x for x in range(1 << L) if wt(x) % 2]
    tests = 0
    for k in (1, 2):
        for J in combinations(range(L), k):
            restriction = sum(1 << j for j in J)
            counts = Counter(x & restriction for x in odd)
            check(len(counts) == 2**k and len(set(counts.values())) == 1, 'not preserved')
            tests += 1
    check(F(1 << (L-1), (1 << L)-1) != F(1, 2), 'conditioning should change marginal')
    # Erasing the all-zero pattern on a whole two-coordinate cylinder forces bias.
    bad = [x for x in range(1 << L) if x & 3]
    check(not any((x & 3) == 0 for x in bad) and F(1,4) > q, 'infeasible event')
    print('prescription', 'failure', p, 'threshold', q, 'marginals', tests,
          'conditioning', F(1 << (L-1), (1 << L)-1))


def budget():
    counts = 0
    for u in range(192, 1025):
        check(1 << u >= ((1 << 20)*u**3)**4, 'base inequality')
        check(2*u**12 > (u+1)**12, 'successive ratios')
        xl = isqrt(isqrt(1 << (3*u))) // 2**18
        h = isqrt(1 << u)
        check(xl > 1 + h*(u**2+u**3+2), 'prescription gap')
        check(xl > 3+u+3*u**3, 'union gap')
        check((1 << 17)*xl >= (1 << 22)*u*(u**3+1), 'degree one')
        counts += 1
    check((1 << 32) < ((1 << 20)*32**3)**4, 'too small u must fail elementary bound')
    # H_2(p/q) < a/b as an integer comparison.
    def gap(p, q, a, b):
        return q**(q*b) < (1 << (q*a))*p**(p*b)*(q-p)**((q-p)*b)
    check(gap(1, 5, 3, 4) and not gap(1, 4, 3, 4), 'entropy threshold')
    check(gap(1, 4, 7, 8), 'ambient entropy')
    print('budget', counts, 'values, exact entropy controls yes')


if __name__ == '__main__':
    incidence()
    for args in [(3,2,'ord'),(4,2,'ord'),(4,2,'sym'),(3,3,'sym'),(3,3,'cyc')]:
        components(*args)
    for args in [(2,2),(3,2),(3,3),(4,3),(5,2),(5,3)]:
        masks(*args)
    prescription()
    budget()
