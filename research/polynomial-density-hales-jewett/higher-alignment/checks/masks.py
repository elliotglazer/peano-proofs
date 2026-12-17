"""HA-03. Integer tests for the two uses of Boolean masks.

Each matrix below is a list of coefficient columns. No random sampler is used.
The printed error in the density ratio is an exact upper rounding in millionths.
"""
from itertools import combinations, product


def add(basis, row, p):
    x = list(row)
    for j in range(len(x)):
        t = x[j]
        if not t:
            continue
        if j not in basis:
            inverse = pow(t, p - 2, p)
            basis[j] = tuple(v * inverse % p for v in x)
            return True
        x = [(u - t * v) % p for u, v in zip(x, basis[j])]
    return False


def span(matrix, p):
    basis = {}
    for v in matrix:
        add(basis, v, p)
    return basis


def dot(x, y, p):
    return sum(a * b for a, b in zip(x, y)) % p


def rref_lists(p, n, k):
    for piv in combinations(range(n), k):
        slots = [(i, j) for i in range(k)
                 for j in range(piv[i] + 1, n) if j not in piv]
        for choice in product(range(p), repeat=len(slots)):
            a = [[int(j == piv[i]) for j in range(n)] for i in range(k)]
            for (i, j), t in zip(slots, choice):
                a[i][j] = t
            yield a


def zero_masks(p, n, L):
    return [x for x in product(range(2), repeat=n)
            if not any(dot(x, y, p) for y in L)]


def dimension_tests(p, n):
    count = 0
    for k in range(n + 1):
        expected_num = expected_den = 1
        for i in range(k):
            expected_num *= p**n - p**i
            expected_den *= p**k - p**i
        spaces = {}
        for L in rref_lists(p, n, k):
            h = zero_masks(p, n, L)
            d = n - len(span(h, p))
            assert k <= d <= (p - 1) * k
            if (p - 1) * p**k < n:
                assert len(h) >= 2**(n - (p - 1) * p**k)
            spaces[d] = spaces.get(d, 0) + 1
        s = sum(spaces.values())
        assert s * expected_den == expected_num
        count += s
        print('codim', p, n, k, sorted(spaces.items()))
    print('all', p, count)


def repeated(p):
    # A sparse one-column prefix and two dense columns. Their first two
    # entries interfere with the prefix. The outside has two repeated
    # independent types and one extra type.
    a = 4 * p
    n = 2 * a + 3
    L = [[1, 1] + [0] * (n - 2),
         [1, 0] + [1] * a + [0] * a + [1],
         [0, 1] + [0] * a + [1] * a + [2 % p]]
    prefix = zero_masks(p, 2, [[1, 1]])
    first = n - 2 + len(span(prefix, p))
    vecs = []
    for z in prefix:
        for j in range(1, n):
            v = list(z) + [0] * (n - 2)
            if j > 1:
                v[j] = 1
            for r in (1, 2):
                need = -dot(v, L[r], p) % p
                for c in range(2 + a * (r-1), 2 + a * r):
                    if need > 0 and not v[c]:
                        v[c] = 1
                        need -= 1
                assert not need
            assert not any(dot(v, y, p) for y in L)
            vecs.append(v)
    # Filling either of two equal coordinates in a zero-sum block
    # also realizes their difference in the span.
    for r in (1, 2):
        base = 2 + (r-1) * a
        for skip in range(p + 1):
            v = [0] * n
            for j in range(p + 1):
                v[base + j] = int(j != skip)
            assert not any(dot(v, y, p) for y in L)
            vecs.append(v)
    got = len(span(vecs, p))
    assert got == first - 2
    print('repeated', p, n, first, got)


def law(p, n, alpha, masks):
    # Distribution of H alpha for iid columns from masks, without normalization.
    l = len(alpha[0])
    a = {(0,) * (n * l): 1}
    steps = {}
    for row in alpha:
        if row not in steps:
            steps[row] = [tuple(i * j % p for i in mask for j in row)
                          for mask in masks]
        b = {}
        for s, w in a.items():
            for t in steps[row]:
                y = tuple((i + j) % p for i, j in zip(s, t))
                b[y] = b.get(y, 0) + w
        a = b
    assert sum(a.values()) == len(masks)**len(alpha)
    return a


def ratio(p, n, l, repeats):
    masks = zero_masks(p, n, [[1] * n])
    basis = span(masks, p)
    d = n - len(basis)
    for r in repeats:
        alpha = list(product(range(p), repeat=l)) * r
        m = len(alpha)
        uncond = law(p, n, alpha, list(product(range(2), repeat=n)))
        cond = law(p, n, alpha, masks)
        assert len(uncond) == p**(n*l)
        error = 0
        for x, mass in uncond.items():
            target = p**(d*l) if not any(
                add(basis.copy(), x[j::l], p) for j in range(l)) else 0
            h = cond.get(x, 0) * 2**(m*n)
            k = mass * len(masks)**m
            if target == 0:
                assert h == 0
            error = max(error, (abs(h - target*k)*1000000 + k - 1)//k)
        print('error', p, n, l, m, d, error)
    assert error <= 1000


if __name__ == '__main__':
    for p in (2, 3, 5):
        dimension_tests(p, 4)
        repeated(p)
    for p in (3, 5):
        # Failure on replacing the Boolean annihilator by the usual one.
        L = [[1, 1]]
        y = [1, p - 1]
        assert dot(L[0], y, p) == 0
        assert add(span(zero_masks(p, 2, L), p), y, p)
        print('missed', p, y)
    ratio(2, 3, 2, (1, 2))
    ratio(3, 2, 1, (2, 8, 24))
    ratio(3, 4, 1, (2, 8, 24))
    ratio(3, 3, 2, (2, 4, 10))
    ratio(5, 4, 1, (4, 10, 24))
