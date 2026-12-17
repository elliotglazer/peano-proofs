"""Small exact checks for the uniform Schanuel manuscript. No proof depends on them."""

from fractions import Fraction
from itertools import product
from math import isqrt


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rank(rows, p=None):
    """Rank of a rectangular matrix over the rationals or a prime field."""
    pivots = {}
    for row in rows:
        row = [x % p if p else Fraction(x) for x in row]
        for i in range(len(row)):
            a = row[i]
            if a == 0:
                continue
            if i not in pivots:
                inv = pow(a, -1, p) if p else 1 / a
                pivots[i] = [(b * inv) % p if p else b * inv for b in row]
                break
            row = [b - a * c for b, c in zip(row, pivots[i])]
            if p:
                row = [x % p for x in row]
    return len(pivots)


def generator_matrix(a, b, scale):
    """Return powers 0 through 4 of X + scale Y in Q[X,Y]/(X^2-a,Y^2-b)."""
    rows = [[1, 0, 0, 0]]
    for _ in range(4):
        u, v, w, z = rows[-1]  # basis 1, X, Y, XY
        rows.append([a * v + scale * b * w, u + scale * b * z,
                     a * z + scale * u, w + scale * v])
    return rows


def test_degree():
    cases = [(2, 3, 1, 4, -10, 1), (2, 2, 1, 3, -8, 0),
             (2, 2, 2, 4, -20, 36)]
    for a, b, c, expected, linear, constant in cases:
        rows = generator_matrix(a, b, c)
        require(rank(rows[:4]) == expected, 'power basis')
        require(all(z + linear * y + constant * x == 0
                    for x, y, z in zip(rows[0], rows[2], rows[4])),
                'annihilating polynomial')
    print('degree examples: ranks 4,3,4; quartic coefficients (-10,1), (-8,0), (-20,36)')


def check_projection(rows, z, correction, B):
    """Real rational examples. Verify correction = A^t(AA^t)^(-1)Az by its two properties."""
    require(len(correction) == len(z) and all(len(r) == len(z) for r in rows), 'shape')
    require(rank(rows) == len(rows), 'row rank')
    require(all(abs(c) <= B for row in rows for c in row), 'row height')
    require(rank(rows + [correction]) == len(rows), 'correction outside row space')
    require(all(sum(c * (x - d) for c, x, d in zip(r, z, correction)) == 0
                for r in rows), 'point outside common kernel')
    require(all(abs(d) * (1 << (4 * B * B)) <= 1 for d in correction), 'radius')


def test_projection():
    B = 3
    t = Fraction(1, 1 << (4 * B * B))
    A = [[1, -1, 0], [0, 1, -1]]
    z = [1 + t, 1 - t, 1]
    w = [t, -t, 0]
    check_projection(A, z, w, B)
    check_projection([], z, [0] * 3, B)
    invalid = [(A + [A[0]], z, w, 'row rank'),
               (A, z, z, 'correction outside row space'),
               (A, z, [0] * 3, 'point outside common kernel'),
               (A, [1 + 2*t, 1 - 2*t, 1], [2*t, -2*t, 0], 'radius'),
               ([[4, -4, 0], A[1]], z, w, 'row height')]
    for rows, point, corr, reason in invalid:
        try:
            check_projection(rows, point, corr, B)
        except ValueError as error:
            require(str(error) == reason, 'unexpected rejection')
        else:
            raise ValueError('accepted ' + reason)
    print('projection: boundary and empty rows pass; 5 invalid certificates rejected')


def multiply(f, g, p):
    """Product in the word ring modulo length three."""
    result = {}
    for a, x in f.items():
        for b, y in g.items():
            if len(a + b) <= 2:
                result[a + b] = (result.get(a + b, 0) + x * y) % p
    return {k: v for k, v in result.items() if v}


def series(p, depth, inverse=False):
    """The coefficients at 1 for the two punctures 0,-1."""
    out = [{'': 1}]
    for n in range(depth):
        acc = {}
        for j in range(n + 1):
            a = (-1)**j
            form = {'X': a, 'Y': a * pow(2, -1-j, p)}
            prev = out[n-j]
            term = multiply(prev, form, p) if inverse else multiply(form, prev, p)
            for w, v in term.items():
                acc[w] = acc.get(w, 0) + v
        scale = (-1 if inverse else 1) * pow(n+1, -1, p)
        out.append({k: v * scale % p for k, v in acc.items() if v % p})
    return out


def test_rigidity():
    # The input and output of D use the seven words of lengths 0,1,2.
    p, depth = 1009, 9
    require(all(p % j for j in range(2, isqrt(p)+1)) and depth < p, 'modulus')
    words = [''.join(t) for i in range(3) for t in product('XY', repeat=i)]
    top = [w for w in words if len(w) == 2]
    g, inv = series(p, depth), series(p, depth, True)
    identity = [int(a == b) for a in words for b in words]
    right_x = [int(a == b + 'X') for a in words for b in words]
    equations, fixed_source = [], []
    # High-degree coefficients in g(u)D(g(u)^(-1)g(v))g(v)^(-1).
    for i in range(depth + 1):
        for j in range(depth + 1):
            rows = {w: [0] * 49 for w in top}
            for a in range(i + 1):
                for b in range(j + 1):
                    inner = multiply(inv[i-a], g[j-b], p)
                    for c, image in enumerate(words):
                        outer = multiply(multiply(g[a], {image: 1}, p), inv[b], p)
                        for t, coeff in outer.items():
                            if t in rows:
                                for d, word in enumerate(words):
                                    rows[t][7*c+d] += coeff * inner.get(word, 0)
            equations.extend(rows.values())
            if j == 0:
                fixed_source.extend(rows.values())

    def passes(matrix, vec):
        return all(sum(x*y for x, y in zip(r, vec)) % p == 0 for r in matrix)

    require(passes(equations, identity), 'identity failed')
    require(passes(fixed_source, right_x), 'one-end control')
    require(not passes(equations, right_x), 'two-end control')
    one, both = rank(fixed_source, p), rank(equations, p)
    require(one < 48 and both == 48, 'rigidity ranks')
    print(f'word test: prime {p}, bidegrees 0..{depth}, one-end rank {one}, '
          f'two-end rank {both} of 49; right X rejected only with both ends')


def main():
    test_degree()
    test_projection()
    test_rigidity()


if __name__ == '__main__':
    main()
