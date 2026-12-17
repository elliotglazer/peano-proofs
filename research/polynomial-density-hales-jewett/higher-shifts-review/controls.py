"""Finite diagnostics for §§66-67. Python 3 standard library, no proof use."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product


def subspaces(d):
    family = {frozenset({0})}
    for x in range(1, 1 << d):
        family |= {adjoin(U, x) for U in family}
    return sorted(family, key=lambda s: (len(s), sorted(s)))


def adjoin(U, x):
    return U | frozenset(u ^ x for u in U)


def join(U, V):
    return frozenset(x ^ y for x in U for y in V)


def pivot_checks():
    for p in (2, 3, 5):
        def joint(repeats):
            # Three charges, with independent pivot columns.
            vals = {sum(a) % p for a in product(range(2), repeat=repeats)}
            return set(product(vals, repeat=3))
        assert len(joint(p - 1)) == p ** 3
        assert len(joint(p - 2)) == (p - 1) ** 3
    print('T1 pivot counts for 2,3,5:', '8/1 27/8 125/64')


def prefix_checks():
    # All bounded pairs in F_2^3; test monotonicity along every inclusion.
    def project(U, mask):
        return frozenset(x & mask for x in U)
    examples = negative = 0
    spaces = subspaces(3)
    for U in spaces:
        for W in spaces:
            D = join(U, W)
            q = [len(project(D, m)) // len(project(U, m)) for m in range(8)]
            assert q[-1] == len(W)//len(W & U)
            for i in range(8):
                for j in range(8):
                    if i & j == i:
                        assert q[i] <= q[j]
                        examples += 1
            if q[1] == 1 and q[-1] > 1:
                negative += 1
    assert examples == 6912 and negative > 0
    print('T2 nested prefix tests:', examples, 'false containment at first bit:', negative)


def tree_checks():
    # Compute all possible ordinary tree sums and all reachable stopped nodes.
    # Each family is a positive support of a finite conditional count law.
    ambient = subspaces(3)
    zero = ambient[0]
    count = 0
    missed = 0
    example = None
    for length in range(1, 4):
        for family in combinations(ambient[1:], length):
            @lru_cache(None)
            def possibilities(D):
                draws = [W for W in family if D & W == zero]
                if not draws:
                    return {D}, {D}
                sums = set()
                stops = set()
                for W in draws:
                    combined = {join(D, W)}
                    for x in sorted(W - zero):
                        child_sums, child_stops = possibilities(adjoin(D, x))
                        stops |= child_stops
                        combined = {join(A, B) for A in combined for B in child_sums}
                    sums |= combined
                return sums, stops
            sums, stops = possibilities(zero)
            common = frozenset.intersection(*sums)
            assert all(common & W != zero for W in family)
            size = min(map(len, stops))
            for stop in stops:
                if len(stop) == size:
                    assert stop <= common
                elif not stop <= common:
                    missed += 1
                    if example is None:
                        example = (list(map(sorted, family)), sorted(stop), sorted(common))
            count += 1
    assert count == 575 and missed > 0
    print('T3 families:', count, 'nonminimal terminal spaces missed:', missed)
    print('T3 example (family, terminal, common):', example)


def averages():
    # u=e0; v_z=e1+z, z on the remaining r coordinates; b=e1.
    # The true finite law is atomic. The small overlap is an error term.
    def dot(a,b):
        return bin(a & b).count('1') % 2
    answers = []
    for r in range(8):
        N = 1 << r
        sums = [0,0,0]
        for c in range(4*N):
            def quantity(a):
                return F(4 * sum(dot(c ^ a, 1) == dot(c ^ a, 2 + 4*z) == 0
                                 for z in range(N)), N)
            y, z = quantity(0), quantity(2)
            sums[0] += y
            sums[1] += (y-z)**2
            sums[2] += y/4
        m, d, wrong = [s/(4*N) for s in sums]
        assert m == 1 and wrong == F(1,4) and d == F(8,N)
        answers.append(str(d))
    print('T4 mask errors:', ', '.join(answers), 'unweighted mean:', wrong)


def weights():
    threshold = F(3,8)
    masses = [F(1,2), F(1,3), F(1,6)]
    retained = masses[:2]
    assert sum(masses) == 1
    original = [i for i,w in enumerate(masses) if w >= threshold]
    actual = [i for i,w in enumerate(retained) if w >= threshold]
    normalized = [i for i,w in enumerate(retained) if w/sum(retained) >= threshold]
    assert original == actual == [0] and normalized == [0,1]
    print('T5 heavy chains:', original, 'after restriction:', actual,
          'after normalization:', normalized)


def boxes():
    def parity_box(z):
        return (-1)**sum(z)
    alls = list(product(range(2),repeat=4))
    pairs = [(a^c, a^d, b^c, b^d) for a,b,c,d in alls]
    for i,j in combinations(range(4), 2):
        assert all(sum(x[i]==u and x[j]==v for x in pairs) == 4
                   for u,v in product(range(2),repeat=2))
    assert sum(map(parity_box, alls)) == 0
    assert sum(map(parity_box, pairs)) == len(pairs)
    print('T6 box bias independent/pairwise independent: 0/1')


def rare():
    # A positive diagonal operator, and a vector in its low spectral band.
    # A nearly orthogonal projection on <(1, n)> does not commute.
    n = 99
    eta = F(1,100)
    mass = F(1,1+n*n)
    post = (eta+n*n)/(1+n*n)
    assert mass < F(1,1000) and post > F(99,100)
    print('T7 noncommuting rare projection, mass and new mean:', mass, post)


if __name__ == '__main__':
    pivot_checks()
    prefix_checks()
    tree_checks()
    averages()
    weights()
    boxes()
    rare()
