"""PB-07. Exact controls on getting the common kernel and site law.
The examples include nonconstant support and deliberately deficient span.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial, prod


def compositions(n, b, stem=()):
    if b == 1:
        yield stem + (n,)
    else:
        for j in range(n+1):
            yield from compositions(n-j, b-1, stem+(j,))


def permutations(c):
    return factorial(sum(c)) // prod(factorial(i) for i in c)


def tv(n, w):
    u = F(1, len(w))
    return sum(abs(prod(v**k for v, k in zip(w, c)) - u**n)*permutations(c)
               for c in compositions(n, len(w))) / 2


def distributions():
    count = pairs = 0
    worst = F()
    for c in compositions(8, 4):
        w = tuple(F(j, 8) for j in c)
        if sum(bool(v) for v in w[1:]) < 2:
            continue
        count += 1
        factors = [F(1)]
        for a in range(1, 4):
            factors.append(sum(w[i]*(-1)**(bin(a & i).count('1')) for i in range(4)))
        u = F(1,4)
        delta = 2 * sum((v-u)**2 for v in w)
        assert 2*sum(v*v for v in w)-1 == delta-F(1,2)
        masses = [F(1), F(0), F(0), F(0)]
        for n in range(1, 8):
            pairs += 1
            masses = [sum(masses[i ^ j]*w[j] for j in range(4))
                      for i in range(4)]
            assert masses[0] == sum(b**n for b in factors)*u
            dist = tv(n, w)
            assert 2*u*dist**2 <= n*delta
            if delta:
                worst = max(worst, 2*u*dist**2/(n*delta))
    print("binary dimension 2 spanning site laws", count,
          "power tests", pairs, "largest squared TV ratio", worst)
    for h_inv in [8,16,32,64,128]:
        h = F(1,h_inv)
        w = (u+h, u-h/3, u-h/3, u-h/3)
        one = 2*w[0]-1
        two = 2*sum(v*v for v in w)-1
        assert (one+F(1,2))**2 == F(3,2)*(two+F(1,2))
    print("one-site squared deviation / two-site excess = 3/2 at five scales")


def rank_span(S):
    U = {0}
    for a in S:
        U |= {x ^ a for x in U}
    return len(U)


@lru_cache(None)
def sign(labels):
    # XOR all OR exponents over faces to recover the unique coefficient.
    exponent = 0
    for select in product((False, True), repeat=len(labels)):
        val = 0
        for b, a in zip(select, labels):
            if b:
                val ^= a
        exponent ^= bool(val)
    return (-1)**exponent


def label_recovery(d):
    systems = instances = 0
    all_labels = range(2**d)
    for bits in product((False, True), repeat=2**d):
        S = tuple(v for v, take in zip(all_labels,bits) if take)
        if rank_span(S) != len(all_labels):
            continue
        systems += 1
        # With d+2 copies of each label, even when all entries of the
        # current face and one additional candidate are excluded, there
        # is still a point realizing every label.
        rows = {a: tuple(sign((a,b)) for b in S) for a in S}
        assert len(set(rows.values())) == len(S)
        for r in range(1,d+1):
            for face in combinations_with_replacement(S,r):
                for i, a in enumerate(face):
                    copy = next(b for b in S if rows[b] == rows[a])
                    variant = face[:i]+(copy,)+face[i+1:]
                    assert sign(face) == sign(variant)
                    instances += 1
        assert all(sign(face) == 1 for face in combinations_with_replacement(S,d+1))
    print("degree", d, "spanning supports", systems, "recoveries", instances)


def controls():
    # Ordered outcomes (I={i}), w pair signs alone need not recover singleton.
    S = (0,1)
    assert rank_span(S) == 2
    assert sign((0,)) != sign((1,))
    assert all(sign((0,a)) == sign((1,a)) for a in S)
    print("proper span destroys singleton reconstruction")
    # Full span on two labels gives persistent parity dependence at fixed sizes.
    w = (F(0), F(1,2), F(1,2), F(0))
    masses = [F(1), F(0), F(0), F(0)]
    for n in range(1, 65):
        masses = [sum(masses[i^j]*w[j] for j in range(4)) for i in range(4)]
        assert 2*masses[0]-1 == -(n % 2)
    print("full span, nonuniform labels, odd/even correlations = -1, 0")


if __name__ == "__main__":
    distributions()
    for dim in [2,3]:
        label_recovery(dim)
    controls()
