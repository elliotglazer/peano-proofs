"""Fixed G2(3) commutant calculation for T03, over the prime field.
The matrices use CFSG/Blueprint/Chevalley.lean 32, 52–57 and 82–121.
Python 3.8+ with the standard library only. No input files or side effects.
"""
from math import comb


CARTAN = ((2, -1), (-3, 2))
BASIS = ((1, 0), (0, 1))


def translate(v, i, k):
    return tuple(v[j] + k * (j == i) for j in range(2))


def iterate_roots():
    roots = set(BASIS)
    for _ in range(13):
        more = {translate(v, i, -sum(r * a for r, a in zip(row, v)))
                for i, row in enumerate(CARTAN) for v in roots}
        if more <= roots:
            assert len(roots) == 12
            return sorted(roots)
        roots |= more
    raise ArithmeticError("Reflection list did not close")


ROOTS = iterate_roots()
LABELS = [0, 1] + ROOTS
N = len(LABELS)


def depth(v, i, direction):
    return max(direction * (w[i] - v[i]) for w in ROOTS if w[1-i] == v[1-i])


def root_matrix(i, sign):
    """x_i(1) for positive sign and y_i(1) for negative sign."""
    a = [[0] * N for _ in LABELS]
    r = translate((0, 0), i, sign)
    for j, label in enumerate(LABELS):
        a[j][j] = 1
        if isinstance(label, int):
            a[LABELS.index(r)][j] = abs(CARTAN[label][i]) % 3
        elif label == translate((0, 0), i, -sign):
            a[i][j] = a[LABELS.index(r)][j] = 1
        elif label != r:
            for k in range(1, depth(label, i, sign) + 1):
                w = translate(label, i, k * sign)
                if w in ROOTS:
                    a[LABELS.index(w)][j] = comb(depth(label, i, -sign) + k, k) % 3
    return a


def equations(a):
    for i in range(N):
        for j in range(N):
            row = [0] * (N * N)
            for k in range(N):
                row[N*i + k] += a[k][j]
                row[N*k + j] -= a[i][k]
            assert sum(row[::N+1]) % 3 == 0
            yield [x % 3 for x in row]


def replay():
    pivots = {}
    for i in range(2):
        for sign in (1, -1):
            for row in equations(root_matrix(i, sign)):
                for j in range(N * N):
                    if row[j] == 0:
                        continue
                    if j in pivots:
                        row = [(x - row[j] * y) % 3 for x, y in zip(row, pivots[j])]
                    else:
                        pivots[j] = [(row[j] * x) % 3 for x in row]
                        assert pivots[j][j] == 1
                        break
            print(i, sign, len(pivots))
    assert len(pivots) == 195
    print("roots", len(ROOTS), "equations", 4*N*N, "nullity", N*N-len(pivots))


if __name__ == "__main__":
    replay()
