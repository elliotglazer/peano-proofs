"""Small finite tests for Saturated, Mutual, Orthogonal and Blocks. Python 3.10+."""
from itertools import combinations, product
from math import gcd, prod


def support(x):
    while x:
        yield x & 3
        x >>= 2


def q(x):
    return sum(bool(a) for a in support(x)) % 2


def polar(x, y):
    return q(x) ^ q(y) ^ q(x ^ y)


def sym(a, x):
    return x ^ (polar(a, x) * a)


def rot(p, x):
    a, b, c = p
    return sym(b, sym(c, x))


def orbit_sizes():
    ones = [x for x in range(64) if q(x)]
    planes = {(x, y, x ^ y) for x in ones for y in ones if x < y < x ^ y and q(x ^ y)}
    axes = [(1, 2, 3), (4, 8, 12), (16, 32, 48)]
    assert len(planes) == 120
    for extra, expect in [((21, 42, 63), 12), ((1, 22, 23), 120)]:
        assert extra in planes
        rotations = [[rot(p, x) for x in range(64)] for p in axes + [extra]]
        pool, seen = list(axes), set(axes)
        while pool:
            p = pool.pop()
            for g in rotations:
                new = tuple(sorted(g[t] for t in p))
                assert new in planes
                if new not in seen:
                    seen.add(new)
                    pool.append(new)
        assert len(seen) == expect
    print("Three-coordinate closure reaches 12 unitary or 120 orthogonal planes")


def trimming():
    for n in (2, 4, 6):
        v = sum(1 << (2 * i) for i in range(1, n + 1))
        a, c = 1, 2
        for i, j in combinations(range(1, n + 1), 2):
            for s, t in product((2, 3), repeat=2):
                d = (s << (2 * i)) ^ (t << (2 * j))
                u = v ^ d
                assert not q(v) and not q(u) and not polar(v, u)
                assert sym(a ^ v, sym(a ^ u, a)) == a
                assert sym(a ^ v, sym(a ^ u, c)) == (c ^ d)
        d = n + 1
        diag = sum(1 << (2 * i) for i in range(d))
        for indices in combinations(range(d), 3):
            triple = sum(1 << (2 * i) for i in indices)
            b = diag ^ (3 * triple)
            assert rot((diag, 2 * diag, 3 * diag), b) == 3 * triple
    # The first two coordinates use field conjugation in this diagonal.
    p = (21, 42, 63)
    vectors = [rot(p, x) for x in (21, 47, 58)]
    assert [len({0} | {x >> (2 * i) & 3 for x in vectors}) for i in range(3)] == [2, 2, 4]
    print("Mixed and diagonal support trimming through seven axes")


def insert(pivots, row):
    while row:
        i = row.bit_length() - 1
        if i not in pivots:
            pivots[i] = row
            break
        row ^= pivots[i]


def wedge(x, y, n):
    return sum(((((x >> i) & (y >> j)) ^ ((x >> j) & (y >> i))) & 1) << shift
               for shift, (i, j) in enumerate(combinations(range(n), 2)))


def symplectic(x, y):
    return (((x & 0x55555555 & (y >> 1)) ^ (y & 0x55555555 & (x >> 1))).bit_count() & 1)


def wedge_dimensions():
    for n in (4, 6, 8, 10, 12):
        pivots = {}
        e = [1 << i for i in range(n)]
        for a, b in combinations(e, 2):
            if not symplectic(a, b):
                insert(pivots, wedge(a, b, n))
        for i, j in combinations(range(0, n, 2), 2):
            a, b = e[i] ^ e[j], e[i + 1] ^ e[j + 1]
            assert not symplectic(a, b)
            insert(pivots, wedge(a, b, n))
        expected = n * (n - 1) // 2 - 1
        assert len(pivots) == expected and expected >= n + 1
        assert (expected == n + 1) == (n == 4)
    # All alternating shears on a four-space, including the zero matrix.
    planes = {wedge(a, b, 4) for a in range(1, 16) for b in range(1, a)}
    assert len(planes) == 35
    def rank(s):
        rows = [0] * 4
        for bit, (i, j) in enumerate(combinations(range(4), 2)):
            if s >> bit & 1:
                rows[i] ^= 1 << j
                rows[j] ^= 1 << i
        piv = {}
        for row in rows:
            insert(piv, row)
        return len(piv)
    assert {a for a in range(64) if rank(a) == 2} == planes
    assert all(rank(a) == 4 for a in set(range(1, 64)) - planes)
    size = 31 + 8 * len(planes)
    assert size == 311 and gcd(size, prod(2**i - 1 for i in range(1, 12))) == 1
    print("Alternating ranks, symplectic wedge span through dimension 12 and orbit 311")


def index_two_forms():
    # Every hyperplane of a nonsingular binary alternating form of rank >=4.
    for n in (4, 6, 8):
        for h in range(1, 1 << n):
            i = h.bit_length() - 1
            basis = [(1 << j) ^ (((h >> j) & 1) << i) for j in range(n) if j != i]
            pivots = {}
            for a in basis:
                row = sum(symplectic(a, b) << t for t, b in enumerate(basis))
                insert(pivots, row)
            assert len(pivots) == n - 2
    print("Commutator hyperplanes of alternating ranks 4, 6 and 8")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    orbit_sizes()
    trimming()
    wedge_dimensions()
    index_two_forms()
