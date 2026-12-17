"""HR-K1. Finite checks of the probabilistic history argument.

Use integers and rational arithmetic. The finite experiment in masks() has
a specified persistent subspace and a finite analogue of the diffuse part.
The actual finite law is purely atomic. No finite-field computation here
certifies disappearance of an atom at infinity.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def charge(v, a, p):
    return sum(x * bit for x, bit in zip(v, a)) % p


def masks(p, n):
    a = (1, 0, *([0] * (n - 2)))
    b = (0, 1, *([0] * (n - 2)))
    # K is the line of constant vectors. L spans K and a uniform
    # nonconstant vector v. Each L has equally many such generators.
    outside = [v for v in product(range(p), repeat=n) if len(set(v)) > 1]
    q = F(p * (p - 1), p**n - p)
    def experiment(z, c):
        same = sum(c) % p == sum(z) % p
        contributions = 0
        if same:
            for v in outside:
                if charge(v, c, p) == charge(v, z, p):
                    contributions += p * p
        direct = F(contributions, len(outside))
        pred = (1-q) * p * same + q * p**n * (z == c)
        assert direct == pred
        return direct
    values = list(product(range(2), repeat=n))
    aa = [experiment(a,c) for c in values]
    bb = [experiment(b,c) for c in values]
    error = sum((x-y)**2 for x, y in zip(aa, bb)) / 2**n
    assert error == 2 * q**2 * p**(2*n) / 2**n
    target = sum(aa) / 2**n
    assert target == ((1-q) * p * sum(sum(c)%p==1 for c in values)
                      + q*p**n) / 2**n
    # Omitting the |L| multiplier gives the wrong limiting normalization.
    assert target / p**2 < F(1,2)
    return target, error


def dimension(s):
    assert len(s) and len(s) & (len(s)-1) == 0
    return len(s).bit_length()-1


def join(s,t):
    return frozenset(a ^ b for a in s for b in t)


def spaces(n):
    out = {frozenset({0})}
    for a in range(1, 1 << n):
        out |= {join(s, {0, a}) for s in out}
    return sorted(out, key=lambda s: (len(s), tuple(sorted(s))))


def rank(n):
    z = spaces(n)
    def prefix(s, i):
        return {a & ((1 << i) - 1) for a in s}
    jumps = upper = tested = 0
    for w,l in product(z, repeat=2):
        u = join(w, l)
        actual = dimension(u)-dimension(l)
        path = [dimension(prefix(u, i))-dimension(prefix(l, i)) for i in range(n+1)]
        assert path == sorted(path) and path[-1] == actual
        assert all(0 <= b-a <= 1 for a,b in zip(path,path[1:]))
        jumps += sum(path[i] > path[i-1] for i in range(1, len(path)))
        # Freezing a denominator at an earlier prefix gives a stronger test.
        upper += sum(dimension(u)-dimension(prefix(l, i)) > actual for i in range(n))
        tested += 1
    assert jumps and upper
    print('F2 dimensions',n,'subspace pairs',tested,'strict steps',jumps,'strict majorants',upper)


def threshold(n):
    def agree(s,mask):
        return all(bin(x & mask).count('1')%2==0 for x in s)
    z = spaces(n)
    small = [s for s in z if len(s)==2]
    large = [s for s in z if len(s)==4]
    paths = [(u,v) for u in small for v in large if u<=v]
    matched = bad = cases = 0
    for selected in combinations(paths,3):
        for values in [(1,1,1),(1,2,4),(3,4,2)]:
            law = dict(zip(selected,values))
            parents = Counter()
            for (u,v),m in law.items():
                parents[u] += m
            total = sum(values)
            for cutoff in range(1, total+1):
                target = {k for k,m in law.items() if m>=cutoff}
                conditions = [u for u,m in parents.items() if m>=cutoff]
                for mask in range(1<<n):
                    if not all(agree(u,mask) for u in conditions):
                        continue
                    cases += 1
                    keep = {k:m for k,m in law.items() if agree(k[0],mask)}
                    assert {k for k,m in keep.items() if m>=cutoff} == target
                    if sum(keep.values()) < total:
                        matched += 1
                    # Normalization here can create spurious children.
                    wrong = {k for k,m in keep.items() if m*total>=cutoff*sum(keep.values())}
                    if wrong != target:
                        bad += 1
    assert matched and bad
    print('F2 threshold',n,'cases',cases,'restricted',matched,'normalization errors',bad)


def main():
    for p, last in [(2,9),(3,6),(5,5)]:
        records = [masks(p,n) for n in range(3,last+1)]
        assert records[0][1] > records[-1][1] > 0
        print('p',p,'windows',len(records),'last mean and error',*records[-1])
    rank(4)
    threshold(3)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    main()
