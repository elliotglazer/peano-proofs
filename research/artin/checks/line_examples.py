"""Exact finite checks of selected identities for the interval and line sections."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import floor


def flag_examples():
    # Inputs a,b and c,d. Select min(a,b) and max(c,d), then their max.
    # In final coordinates (c,a,a+c+d,a+b), earlier to later.
    rows = ((0, 1, 1, 1), (0, 0, 0, 1), (1, 0, 1, 0), (0, 0, 1, 0))
    count = 0
    for q in product(range(4), repeat=4):
        a, b, c, d = q
        expected = (min(c, d), min(a, b, max(c, d)),
                    max(min(a, b), c, d), max(a, b))
        basis = {}
        orders = [0] * 4
        # Previous pivots have sufficient order to clear this row.
        for i in sorted(range(4), key=lambda i: -q[i]):
            if q[i] == 0:
                break
            row = list(rows[i])
            while True:
                pivot = max(j for j in range(4) if row[j])
                v = row[pivot]
                if pivot not in basis:
                    # Every operation within every positive level is unimodular.
                    assert abs(v) == 1
                    basis[pivot] = [x * v for x in row]
                    orders[pivot] = q[i]
                    break
                row = [x - v*y for x, y in zip(row, basis[pivot])]
        assert tuple(orders) == expected
        count += 1
    print("flag order tuples", count)


def carry_examples():
    checked = 0
    for p in (17, 29, 43):
        for A, B in ((Q(1), Q(8, 7)), (Q(7, 5), Q(3))):
            U, V = 1 / (p*B), 1 / (p*A) - 1 / (p*B)

            def D(u, j):
                theta = Q((p-j) % p, p)
                return floor((U+V)*u+theta)-floor(U*u+theta)-floor(V*u)

            for j in (1, p-1):
                jumps = {Q(0), (p-1)*A}
                for k in range(4):
                    jumps.update(((j+k*p)*A, (j+k*p)*B, (k+1)/V))
                for u, v in zip(sorted(jumps), sorted(jumps)[1:]):
                    for t in (u, (u+v)/2):
                        assert D(t, j) in (0, 1)
                        if t < (p-1)*A:
                            assert D(t, j) == int(j == 1 and A <= t < B)
                        checked += 1
            assert D(A, p-1) == 0  # reversing the specified shift loses the mark
            # The unshifted carry at slope 1/(2A) marks both labels.
            assert floor(A/A) - 2*floor(A/(2*A)) == 1
    print("carry endpoint and interior tests", checked)
    checked = 0
    for Z in (2, 4, 8, 16, 32):
        for w, J in product(range(Z+1), range(1, 17)):
            a = [Z - j*(Z-w)//J for j in range(J+1)]
            delta = [a[j]-a[j+1] for j in range(J)]
            assert sum(delta) == Z-w
            assert J*J*sum(v*v for v in delta) <= J*(Z+J)**2
            assert sum(x*y for x, y in zip(a[1:], delta)) <= Z*Z
            for j, s, t in product(range(J), range(2), range(2)):
                if s <= t:
                    pair = sorted((a[j]*s, a[j+1]*t))
                    assert pair == [a[j+1]*s, a[j+1]*t+delta[j]*s]
            checked += 1
    print("integer descent parameters", checked)


def cells():
    m = 7
    retained = [tuple(x[j+1]*(1-x[j]) for j in range(m))
                for x in product((0, 1), repeat=m+1)]
    for i, j in product(range(m), repeat=2):
        p = Q(sum(x[i]*x[j] for x in retained), len(retained))
        assert p == (Q(1, 4) if i == j else 0 if abs(i-j) == 1 else Q(1, 16))
    # Points on midpoint grids, lengths in units of one cell.
    checked = 0
    for steps in (3, 4, 7):
        for j, k in product(range(m), repeat=2):
            if abs(j-k) > 1:
                continue
            for v, w in product(range(steps), repeat=2):
                x, y = j + Q(2*v+1, 2*steps), k + Q(2*w+1, 2*steps)
                assert abs(x-y) + 1 < 3
                checked += 1
    print("cell bit patterns", len(retained), "shared-bit grid pairs", checked)


def conj(z):
    return z[0], -z[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def csum(zs):
    x, y = 0, 0
    for u, v in zs:
        x, y = x+u, y+v
    return x, y


def residue_examples():
    fourth = ((1, 0), (0, 1), (-1, 0), (0, -1))
    G = tuple(product(range(4), permutations(range(3))))
    e = (0, (0, 1, 2))

    def times(x, y):
        return (x[0]+y[0]) % 4, tuple(x[1][j] for j in y[1])

    inv = {x: next(y for y in G if times(x, y) == e) for x in G}
    orbit = {x: {times(times(y, x), inv[y]) for y in G} for x in G}
    for x in G:
        powers = {a: e for a in orbit[x]}
        for _ in range(len(G)):
            powers = {a: times(a, y) for a, y in powers.items()}
            images = list(powers.values())
            assert set(images) == orbit[powers[x]]
            assert len({images.count(a) for a in images}) == 1
    print("uniform power pushforwards", len(G)**2)

    def psi(x):
        trace = sum(i == j for i, j in enumerate(x[1])) - 1
        return mul(fourth[x[0]], (trace, 0))

    # Synthetic order +1 at psi. Use theta = -|G| r.
    theta = {x: conj(psi(x)) for x in G}
    assert all(theta[inv[x]] == conj(theta[x]) for x in G)
    assert csum(theta.values()) == (0, 0)
    a = {c: csum(mul(psi(times(c, g)), conj(psi(g))) for g in G) for c in G}
    # A character used as a single function costs a degree denominator.
    assert csum(mul(theta[c], a[c]) for c in G) == (len(G)**2//2, 0)

    def entry(x, i, j):
        # Three times the permutation action projected to the sum-zero plane,
        # twisted by a character of C4.
        return mul(fourth[x[0]], (3*int(i == x[1][j])-1, 0))

    for c in G:
        traced = csum(mul(entry(times(c, g), i, j), conj(entry(g, i, j)))
                      for g, i, j in product(G, range(3), range(3)))
        assert traced == mul((9*len(G), 0), psi(c))
    assert csum(mul(theta[c], psi(c)) for c in G) == (len(G), 0)
    assert csum(mul(theta[c], conj(psi(c))) for c in G) == (0, 0)
    print("normalized order at psi, conjugate", 1, 0)
    for g, h in product(G, repeat=2):
        z, w = psi(g), psi(h)
        total = sum((2+mul(t,z)[0])*(2+mul(t,w)[0]) for t in fourth)
        assert total == 16+2*mul(z,conj(w))[0]
    print("four-phase identities", len(G)**2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    flag_examples()
    carry_examples()
    cells()
    residue_examples()
