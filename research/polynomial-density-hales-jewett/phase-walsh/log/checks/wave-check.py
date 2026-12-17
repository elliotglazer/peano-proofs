#!/usr/bin/env python3
"""Exact finite diagnostics for coherent sign laws and the mixed estimate.

Run with ordinary Python 3.9+ and no options. No nonstandard libraries.
This is a set of finite tests only. The inequalities are proved in TeX.
"""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from collections import Counter
from hashlib import sha256
from math import comb

assert __debug__, 'leave assertions enabled'


def cells(n):
    return [(i, i) for i in range(n)] + list(combinations(range(n), 2))


def bit_parity(x):
    return bin(x).count('1') % 2


def support(x):
    return sum(y != 0 for y in x)


def phase5(z):
    return tuple((2 if i == j else 4)*z[i]*z[j] % 5 for i, j in cells(len(z)))


def phase_at_word(z, w):
    return sum(a*((w >> i) & 1) for i, a in enumerate(phase5(z))) % 5


def representative(z):
    return min(z, tuple(-a % 5 for a in z))


def mul5(z, c):
    return tuple(c*a % 5 for a in z)


def reduce5(a):
    # Exact Z[zeta_5] equality modulo 1+X+X^2+X^3+X^4.
    return tuple(v-a[4] for v in a[:4])


def conj5(a):
    return [a[-i] for i in range(5)]


def prod5(a, b):
    return [sum(a[j]*b[i-j] for j in range(5)) for i in range(5)]


def add5(a, b):
    return [x+y for x, y in zip(a, b)]


def shift5(a, j):
    return [a[(i-j) % 5] for i in range(5)]


def random_table(n, seed):
    return [1-2*(sha256(('%d:%d:%d' % (n, seed, i)).encode()).digest()[0] & 1)
            for i in range(1 << len(cells(n)))]


def moments_and_coherence():
    # W_2 has the word bits (x11,x22,x12). Perturb the independent sign law
    # by the parity of the four words whose x12 coordinate vanishes.
    # All one- and two-point probabilities remain unchanged, but I(2) need not.
    n = 2
    affected = range(4)
    m = 8
    diff = {}
    for s in product((1, -1), repeat=m):
        # Probabilities are represented with denominator 500^8.
        plus = s.count(1)
        wt = 151**plus * 349**(m-plus)
        delta = (-1)**sum(s[i] == -1 for i in affected)
        assert wt + delta > 0
        diff[s] = delta
    for sz in range(3):
        for test in combinations(range(m), sz):
            for values in product((1, -1), repeat=sz):
                assert sum(d for s, d in diff.items() if
                           all(s[i] == a for i, a in zip(test, values))) == 0
    # Since these sign laws disagree on a fixed arbitrary restriction from W_3,
    # they do not give jointly coherent table laws.
    parity_gap = sum(d for d in diff.values() if d > 0)
    assert parity_gap == 128
    whole = [0]*5
    for z in sorted({representative(z) for z in product(range(5), repeat=n)} - {(0,0)}):
        ans = [0]*5
        for s, d in diff.items():
            c = [0]*5
            for w, sign in enumerate(s):
                c[-phase_at_word(z, w)] += sign
            m2 = prod5(c, conj5(c))
            ans = add5(ans, [d*x for x in prod5(m2, m2)])
        whole = add5(whole, ans)
        if z == (1, 0):
            assert ans == [256*16, 256*4, 0, 0, 256*4]
    assert reduce5(whole) != (0,)*4
    print('NC1 covariance coherence without full laws: I(2) difference,')
    print('   coefficients on 1,zeta,zeta^2,zeta^3 over 500^8*8^4:', reduce5(whole))
    # Independent-sign coordinate on (x1,x2+edge). Any induced one-site
    # normalization is the identity kernel. Reversal removes first-loop zeros.
    def q(w, v):
        d = w ^ v
        return int(d in (0, 6))
    def swap(y):
        return ((y & 1) << 1) + ((y & 2) >> 1) + (y & 4)
    assert all(q(w,v) == 0 for w in range(8) for v in range(8) if (w ^ v) & 1)
    assert all(q(w,w ^ 2) == q(w,w ^ 1) == 0 for w in range(8))
    assert q(0, 5) == 0 and q(0,swap(5)) == 1
    print('NC2 first-loop dephasing after order averaging rejected: entry 0 -> 1/2')


def fifth():
    for n in (2, 3):
        phases = {}
        classes = sorted({representative(z) for z in product(range(5), repeat=n) if any(z)})
        for z in classes:
            coeff = phase5(z)
            assert coeff not in phases
            phases[coeff] = z
            assert phase5(mul5(z, 2)) == mul5(coeff, -1)
            # F5 phase with k nonzero labels influences all binom(k,2)
            # pairs and all k corresponding loops. Opposite signs cannot fix it.
            assert support(coeff) == comb(support(z)+1, 2)
        for seed in range(5):
            s = random_table(n, seed)
            # c=unnormalized analysis, synthesize t without the same denominator.
            labels = {}
            for z in classes:
                coeff = [0]*5
                for x, sign in enumerate(s):
                    coeff[-phase_at_word(z, x)] += sign
                labels[z] = coeff
            t = [[0]*5 for x in s]
            total = [0]*5
            for z, c in labels.items():
                assert labels[representative(mul5(z, 2))] == conj5(c)
                total = add5(total, prod5(c, conj5(c)))
                for x in range(len(s)):
                    t[x] = add5(t[x], shift5(c, phase_at_word(z,x)))
            assert all(conj5(c) == c for c in t)
            # E s t = B_s after dividing both sides by |W_n|².
            lhs = [sum(t[x][j]*s[x] for x in range(len(s))) for j in range(5)]
            assert lhs == total
            # Constant products in t^2 are precisely [y]=[2z].
            recovered = [0]*5
            for z in classes:
                for y in classes:
                    combined = tuple((a+b) % 5 for a,b in zip(phase5(z), phase5(y)))
                    assert (not any(combined)) == (y == representative(mul5(z, 2)))
                    if not any(combined):
                        recovered = add5(recovered, prod5(labels[z], labels[y]))
            assert total == recovered
        print('F5 real synthesis and constant multiplication passed', n, len(classes), 'orbits')
    # Restriction 4 -> 2. For fixed u choose its sign once, then include
    # every possible d on the omitted sites. Different d change all predicted
    # incident cells even if d and -d generate the same exterior-internal phase.
    n, k = 4, 2
    for u in product(range(5), repeat=k):
        if not any(u):
            continue
        projected = {}
        for d in product(range(5), repeat=n-k):
            coefficients = phase5(u+d)
            projected[d] = tuple(coefficients[l] for l,(i,j) in enumerate(cells(n)) if j >= k)
        for d, e in combinations(projected, 2):
            count = sum(a != b for a,b in zip(projected[d], projected[e]))
            assert count >= support(u)*sum(a != b for a,b in zip(d,e))
    # Check the at-most-two multiplicity after aligning near pairs.
    classes = sorted({representative(z) for z in product(range(5), repeat=n) if any(z)})
    max_mult = 0
    copies = 0
    for positions in combinations(range(n), k):
        multiplicities = Counter()
        for y in classes:
            scaled = [mul5(y, a) for a in (1,2,3,4)]
            for z in classes:
                dist,a = min((sum(x != y1 for x,y1 in zip(z,sy)), a) for a,sy in enumerate(scaled))
                if dist == 1 and any(z[i] for i in positions) and all(z[i] == scaled[a][i] for i in positions):
                    other = representative(scaled[a])
                    assert z != other
                    multiplicities[z, other] += 1
                    copies += int(other != y)
        max_mult = max(max_mult, max(multiplicities.values()))
    assert max_mult == 2 and copies > 0
    print('F5 crossing and orientation passed: n,k', n,k,'max multiplicity',max_mult)
    print('NC3 dropping the scalar factor or assuming injectivity loses terms:', copies)


def fwht(values):
    a = list(values)
    j = 1
    while j < len(a):
        for base in range(0, len(a), 2*j):
            for i in range(base, base+j):
                a[i], a[i+j] = a[i] + a[i+j], a[i] - a[i+j]
        j *= 2
    return a


def quadratic_mask(n, fn):
    values = []
    for i,j in cells(n):
        if i == j:
            values.append(fn(1 << i))
        else:
            values.append(fn(1 << i) ^ fn(1 << j) ^ fn((1 << i) ^ (1 << j)))
    return sum(bit << pos for pos,bit in enumerate(values))


def walsh():
    for n in range(3, 7):
        M = 1 << len(cells(n))
        lines = range(1, 1 << n)
        planes = {frozenset((a, b, a ^ b)) for a,b in combinations(lines, 2)}
        masks = {p:quadratic_mask(n, lambda w:any(bit_parity(a & w) for a in p)) for p in planes}
        assert len(set(masks.values())) == len(planes)
        f = set(masks.values())
        d2 = set()
        d4 = set()
        for p,q in combinations(planes, 2):
            target = masks[p] ^ masks[q]
            assert target and target not in f and target not in lines
            if p & q:
                d2.add(target)
            else:
                assert target not in d4
                d4.add(target)
        assert not (d4 & d2)
        spaces = {}
        for a in lines:
            vc = {0} | {masks[p]^a for p in masks if a in p}
            assert len(vc) == (1 << (n-1)) and a not in vc
            assert all((x^y) in vc for x in vc for y in vc)
            spaces[a] = vc
        assert set.union(*spaces.values()) == d2 | {0}
        assert sum(len(v)-1 for v in spaces.values()) == len(d2)
        print('Walsh mask counts n,F,D2,D4:', n,len(f),len(d2),len(d4))
        if n > 4:
            continue
        for seed in range(24):
            signs = random_table(n, seed)
            hat = fwht(signs)
            assert sum(x*x for x in hat) == M*M
            def projected(indices):
                return fwht(hat[i] if i in indices else 0 for i in range(M))
            h = projected(f)
            H = sum(hat[i]**2 for i in f)
            assert sum(x**3 for x in h) == 0
            hsquare = fwht(x*x for x in h)
            assert hsquare[0] == M*H
            assert all(x == 0 for i,x in enumerate(hsquare) if i and i not in d2|d4)
            assert sum(hsquare[i]**2 for i in d4) <= 2*M*M*H*H
            Z2 = 0
            htotal = 0
            for a, V in spaces.items():
                c = hat[a]
                X = projected(V-{0})
                Y = fwht(hat[i^a] if i in V else 0 for i in range(M))
                assert all(abs(y) <= M - abs(hat[0]+x) for x,y in zip(X,Y))
                htotal += sum((y-c)**2 for y in Y)
                Z2 += sum(x*(y-c)**2 for x,y in zip(X,Y))
            assert htotal == 3*M*H
            assert Z2 == sum(hat[i]*hsquare[i] for i in d2)
        print('  Signed Walsh fibers and Z2: 24 deterministic sign tables passed')


def exterior():
    """The disjoint-group calculation on event indicators of full tables."""
    n = 3
    for ordered in (True, False):
        coordinates = list(product(range(n), repeat=2)) if ordered else cells(n)
        samples = 0
        family = [sha256(('exterior%d' % i).encode()).digest()[0] % 3 == 0
                  for i in range(1 << len(coordinates))]
        for order in permutations(range(n)):
            # Keep i=1, extend to j=2 by one of two ordered groups.
            i, a, b = order
            old = 1 << coordinates.index((i, i))
            def added(j):
                used = {i, j}
                orbit = [k for k,(p,q) in enumerate(coordinates)
                         if p in used and q in used and j in (p,q)]
                return orbit
            first, second = added(a), added(b)
            assert len(first) == len(second) == (3 if ordered else 2)
            assert not set(first).intersection(second)
            factor = 1 << len(first)
            words = [x for x in range(1 << len(coordinates)) if not x & old]
            full = [(int(family[w]),int(family[w | old])) for w in words]
            for repeated in product(range(2), repeat=2):
                def hits(w, group):
                    return all((w >> k) & 1 == repeated[int(coordinates[k][0] == coordinates[k][1])]
                               for k in group)
                events = [int(hits(w,first))+int(hits(w,second)) for w in words]
                assert sum(x == 2 for x in events)*factor*factor == len(words)
                for pattern in product(range(2), repeat=2):
                    wt = sum((factor*h-2) for h, y in zip(events, full) if y == pattern)
                    assert F(wt, 2*len(words))**2 <= F(factor-1,2)
                    samples += 1
        print('Physical common exterior', 'ordered' if ordered else 'symmetric',
              samples, 'whole-table tests passed')
    # Pair membership in a physical family requiring x_01=0 at a singleton 0.
    # Common exterior probability 1/2, independent resampling probability 1/4.
    keep = F(151,250)
    shared = F(1,2)*keep**2
    assert shared != F(1,4)*keep**2 and shared != F(1,2)*keep
    print('NC5 common vs independent exteriors or shared thinning separated:', shared)


def constants():
    a = F(151,500)
    m = 2*a-1
    u = -m
    v = 1-m*m
    c = F(3,40)
    fee = c*c/(F('0.854')-3*c)
    j = 2*c*c/F('0.604')
    assert fee == F(45,5032) and j == F(45,2416)
    assert 4*c+4*fee < F('0.354')
    assert c*c*max(4/F('0.577')-4/F('0.604'),2/F('0.554')-2/F('0.604')) < F('.002')
    assert c-j > F('0.056') and F('1.354')-3*fee > F('1.32')
    assert c+3*fee*(1+m)+c*(1-m) < F('0.197')
    assert F('0.197')**2 < F('0.056')*F('1.32')
    def gap(r):
        return (F('.146')*r + 2*c*(1-r)*(2*u-(1+u)*r)
                - 3*fee*(1+m)**2*(1-r) - j*v*(1-r)**2)
    b0 = gap(0)
    b1 = (gap(1)-gap(-1))/2
    b2 = gap(1)-b1-b0
    assert (b0,b1,b2) == (F(11738097,125800000), -F(1108633,7862500), F(38739,200000))
    lo = b0-b1*b1/(4*b2)
    assert lo == F(207359929624511,3065347339800000) > F('.0676')
    count = a*a + a*(1-a)*(F('.0676')-F('.5'))
    assert count == F('.0000558096') > F(1,20000)
    print('Weighted minimum and endpoint floor:', lo, count, 'slack:', count-F(1,20000))
    # The displayed weakened value .0676 does not reach .30.
    assert F('0.3')**2 + F('.21')*(F('.0676')-F('.5')) < 0
    print('NC4 using .0676 at density .30 fails')


if __name__ == '__main__':
    moments_and_coherence()
    fifth()
    walsh()
    exterior()
    constants()
    print('All exact diagnostics passed')
