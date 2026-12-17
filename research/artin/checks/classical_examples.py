"""Small exact examples for character induction and the Artin disk test.

Run with Python 3 and assertions enabled. These illustrations are not used
as premises of the paper proofs.
"""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd


def mul(x, y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def power(x, k):
    return tuple(range(len(x))) if not k else mul(x, power(x, k - 1))


def conjugate(x, g):
    return mul(mul(inv(x), g), x)


def generated(one, generators):
    subgroup = {one}
    pending = [one]
    while pending:
        g = pending.pop()
        for h in generators:
            x = mul(g, h)
            if x not in subgroup:
                subgroup.add(x)
                pending.append(x)
    return frozenset(subgroup)


def cosets(group, subgroup):
    unseen = set(group)
    representatives = []
    while unseen:
        x = min(unseen)
        representatives.append(x)
        unseen -= {mul(x, h) for h in subgroup}
    return representatives


def sylow_lift(normalizer, cyclic, p):
    target = len(cyclic)
    while (len(normalizer) // target) % p == 0:
        target *= p
    H = cyclic
    while len(H) < target:
        one = min(H)
        for g in sorted(normalizer - H):
            J = generated(one, H | {g})
            if target % len(J) == 0:
                H = J
                break
        else:
            raise AssertionError("missing p-step")
    return H


def permutation_tests(group):
    one = min(group)
    primes = [p for p in range(2, len(group) + 1)
              if all(p % j for j in range(2, p))]
    checked = 0
    for g in group:
        counts = []
        for p in primes:
            n = next(j for j in range(1, len(group) + 1)
                     if power(g, j) == one)
            q = 1
            while n % (q * p) == 0:
                q *= p
            C = generated(one, [power(g, q)])
            N = frozenset(x for x in group
                          if conjugate(x, power(g, q)) in C)
            H = sylow_lift(N, C, p)
            fixed = [x for x in cosets(group, H) if conjugate(x, g) in H]
            assert all(x in N for x in fixed)
            assert len(fixed) % p == (len(N) // len(H)) % p != 0
            counts.append(len(fixed))
            checked += 1
        assert gcd(*counts) == 1
    return checked


def character_test(group, data):
    def inner(row, col):
        _, H, f = row
        _, J, t = col
        left = set(group)
        count = 0
        while left:
            x = min(left)
            left -= {mul(mul(h, x), j) for h in H for j in J}
            if all(f[b] == t[conjugate(x, b)] for b in H
                   if conjugate(x, b) in J):
                count += 1
        return count
    deg = sum(a * (len(group) // len(H)) for a, H, _ in data)
    triv = sum(a for a, H, f in data if not any(f.values()))
    norm = sum(x[0] * y[0] * inner(x, y) for x in data for y in data)
    return deg > 0 and triv == 0 and norm == 1


def phase_list(G, H, t, Delta, inertia, frob):
    """List pairs (residue degree, phase modulo |G|) for the orbit rule."""
    out = []
    left = set(G)
    while left:
        x = min(left)
        orbit = {mul(mul(g, x), h) for g in Delta for h in H}
        left -= orbit
        lower = {mul(mul(g, x), h) for g in inertia for h in H}
        length = len(orbit) // len(lower)
        if any(t[h] for h in H if conjugate(inv(x), h) in inertia):
            continue
        returns = {conjugate(x, mul(b, power(frob, length))) for b in inertia} & H
        assert returns and len({t[h] for h in returns}) == 1
        out.append((length, t[min(returns)]))
    return sorted(out)


def s3_examples():
    G = set(permutations(range(3)))
    one, r, s = min(G), (1, 2, 0), (1, 0, 2)
    C3, C2 = generated(one, [r]), generated(one, [s])
    full = {x: 0 for x in G}
    third = {power(r, j): 2*j for j in range(3)}
    az = [(1, C3, third)]
    alt = [(1, C2, full), (-1, G, full)]
    assert character_test(G, az) and character_test(G, alt)
    assert not character_test(G, [(-1, C3, third)])   # negative degree
    assert not character_test(G, [(1, G, full)])      # trivial constituent
    assert not character_test(G, az + alt)            # norm squared four
    assert phase_list(G, C3, third, G, C3, s) == []
    assert phase_list(G, C3, third, C2, C2, one) == [(1, 0)]
    assert phase_list(G, C3, third, C3, {one}, r) == [(1, 2), (1, 4)]
    assert phase_list(G, C2, full, G, C3, s) == [(1, 0)]
    print("S3 two accepted character tables, three rejected, four local lists checked")


def dominance(k, coefs, r, E):
    return (0 <= k < len(coefs) and
            abs(coefs[k])*r**k > E + sum(abs(x)*r**j for j, x in enumerate(coefs) if j != k))


def scalar_examples():
    r = Q(1, 16)
    assert dominance(0, [1, 2], r, r)
    assert dominance(2, [0, 0, 1, 1], r, r**3)
    assert not dominance(1, [-r, 1], r, 0)  # root on the boundary
    assert not dominance(2, [0, 0, 1], r, r**2)  # equality gives no margin
    assert not dominance(-1, [1], r, 0)
    assert Q(2 + 35 * 48, 4) + 35*17 <= 1024
    assert (1 + Q(9, 4)*3 + 3*Q(9, 4)**2 * 1024) <= 2**15
    assert Q(1, 2)*2**16 == 2**15
    assert 1 + 2*Q(3, 2) < 5
    print("Two accepted and three rejected dominance tests, scalar bounds checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for name, group in [
        ("S3", set(permutations(range(3)))),
        ("S4", set(permutations(range(4)))),
        ("A5", {x for x in permutations(range(5))
                if not sum(i > j for k, i in enumerate(x) for j in x[k+1:]) % 2}),
    ]:
        print(name, permutation_tests(group), "element-prime pairs checked")
    s3_examples()
    scalar_examples()
