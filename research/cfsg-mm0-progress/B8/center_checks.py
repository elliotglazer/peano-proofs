"""Spot checks for the calculations in HigherCenter and CenterFour, no imports needed."""

def bit(x):
    return x.bit_count() & 1


def polar(v, w, m):
    mask = (1 << m) - 1
    return bit(((v & mask) & (w >> m)) ^ ((w & mask) & (v >> m)))


def root_kernel(m):
    # A vector is (coefficient of v, residual vector, coefficient of its dual).
    pairs = [(a, s) for a in range(1 << (2 * m - 2)) for s in range(2)]
    def transform(param, w):
        a, s = param
        x, b, y = w
        return x ^ polar(a, b, m - 1) ^ (s & y), b ^ (a * y), y
    def pairing(w, t):
        x, b, y = w
        z, c, u = t
        return (x & u) ^ (z & y) ^ polar(b, c, m - 1)
    basis = [(1, 0, 0), (0, 0, 1)] + [(0, 1 << j, 0) for j in range(2 * m - 2)]
    for p in pairs:
        assert all(transform(p, transform(p, w)) == w for w in basis)
        assert all(pairing(transform(p, w), transform(p, t)) == pairing(w, t)
                   for w in basis for t in basis)
    assert len({tuple(transform(p, w) for w in basis) for p in pairs}) == 2 ** (2 * m - 1)
    for p in pairs:
        for q in pairs:
            r = p[0] ^ q[0], p[1] ^ q[1] ^ polar(p[0], q[0], m - 1)
            assert all(transform(p, transform(q, w)) == transform(r, w) for w in basis)


def prod(v, w):
    # C4 central product with four dihedral factors of order eight.
    a, b, s = v
    x, y, t = w
    return a ^ x, b ^ y, (s + t + 2 * bit(b & x)) % 4


def inv(v):
    a, b, s = v
    return a, b, (-s - 2 * bit(a & b)) % 4


def shear_cases():
    # Test all nonsingular symmetric 4 by 4 matrices, with both possible types.
    entries = [(i, j) for i in range(4) for j in range(i, 4)]
    distribution = {16: 0, 32: 0}
    vectors = [(a, b, t) for a in range(16) for b in range(16) for t in range(4)]
    identity, z = (0, 0, 0), (0, 0, 2)
    assert all(prod(v, inv(v)) == identity == prod(inv(v), v) for v in vectors)
    for mask in range(1024):
        rows = [0] * 4
        for k, (i, j) in enumerate(entries):
            if (mask >> k) & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        S = [sum(bit(b & row) << i for i, row in enumerate(rows)) for b in range(16)]
        if len(set(S)) != 16:
            continue
        rho = [sum((1 if i == j else 2) * ((rows[i] >> j) & (b >> j) & (b >> i) & 1)
                   for i, j in entries) % 4 for b in range(16)]
        assert all((rho[b] + rho[c] + 2 * bit(b & S[c]) - rho[b ^ c]) % 4 == 0
                   for b in range(16) for c in range(16))
        def act(v):
            a, b, t = v
            return a ^ S[b], b, (rho[b] - t) % 4
        assert all(act(act(v)) == v for v in vectors)
        assert act((0, 0, 1)) == (0, 0, 3)
        fixed = {v for v in vectors if v == act(v)}
        assert len(fixed) == 32 and all(prod(v, v) == identity for v in fixed)
        diffs = {prod(inv(v), act(v)) for v in vectors}
        assert len(diffs) == 32
        assert {v for v in diffs if prod(v, v) == identity} == diffs & fixed
        assert all(prod(v, v) in (identity, z) for v in diffs)
        assert all(prod(v, u) == prod(u, v) for v in diffs for u in fixed)
        sub = diffs & fixed
        assert all(prod(v, w) in sub for v in sub for w in sub)
        ell = [bit(b & S[b]) for b in range(16)]
        assert all(ell[i ^ j] == ell[i] ^ ell[j] for i in range(16) for j in range(16))
        assert len(sub) == (16 if any(ell) else 32)
        distribution[len(sub)] += 1
    return distribution


if __name__ == '__main__':
    for k in range(3, 11):
        units = {s * pow(5, j, 2 ** k) % (2 ** k)
                 for s in (1, -1) for j in range(2 ** (k - 2))}
        assert units == set(range(1, 2 ** k, 2))
    for m in range(1, 5):
        root_kernel(m)
    data = shear_cases()
    print("Symplectic kernels verified through dimension eight.")
    print("Nonsingular symmetric shears by size of the involution subgroup", data)
    assert data == {16: 420, 32: 28}
    assert (2 ** (4 + 1) + 2) > (4 * 4 + 2)
    assert (4 + 1) - 3 == 2
    assert (3 + 1) - 3 < 2
