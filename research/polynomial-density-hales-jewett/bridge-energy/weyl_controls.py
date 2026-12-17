"""Deterministic exact diagnostics for HE-23. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
from obstruction import ONE, om, plus, scale, times


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % 3 for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def diagonal_contraction():
    # T is the diagonal of three equal signs over F_3. Each slot has j=2.
    words = list(product(range(3), repeat=2))
    coeff = [{x: (i*i+3*i*l+l*l+5) % 13 - 6 for l, x in enumerate(words)}
             for i in (1, 2, 3)]
    # Sum over T^perp/T via the invariant coordinate b-a.
    cosets = dict.fromkeys(words, 0)
    for a, b in product(words, repeat=2):
        c = neg(add(a, b))
        cosets[add(b, neg(a))] += coeff[0][a]*coeff[1][b]*coeff[2][c]
    lhs = sum(t*t for t in cosets.values())
    rhs = (0, 0)
    for r, t in product(words, repeat=2):
        term = ONE
        for slot in coeff:
            trace = (0, 0)
            for a in words:
                trace = plus(trace, scale(slot[a]*slot[add(a, r)], om(dot(a, t))))
            term = times(term, trace)
        rhs = plus(rhs, term)
    assert lhs > 0 and rhs == (len(words)*lhs, 0)
    assert rhs != (len(words)**2*lhs, 0)
    print("W8, F3 three-slot diagonal. Coset sum", lhs,
          "raw double Weyl sum", rhs[0], "normalizer", len(words))


def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**i*x*determinant(
        [row[:i]+row[i+1:] for row in matrix[1:]])
               for i, x in enumerate(matrix[0]))


def psd(matrix):
    for size in range(1, len(matrix)+1):
        for idx in combinations(range(len(matrix)), size):
            if determinant([[matrix[i][j] for i in idx] for j in idx]) < 0:
                return False
    return True


idx = range(4)


def matrix(fn):
    return [[fn(i, j) for j in idx] for i in idx]


def sub(a, b):
    return matrix(lambda i, j: a[i][j]-b[i][j])


def outer(x):
    return matrix(lambda i, j: x[i]*x[j])


def fourth(a):
    total = square = 0
    for r, t in product(idx, repeat=2):
        tr = sum(a[i ^ r][i] * (-1)**bin(i & t).count("1") for i in idx)
        total += tr**4
        square += tr**2
    assert square == 4 * sum(x*x for row in a for x in row)
    return Fraction(total, 4)


def partial_trace():
    # Two tail letters. At tail t the right singular test selects column t.
    controls = failures = 0
    for l in range(12):
        vectors = [[[((i+3)**2+(j+3)*l+(t+3)*i*(j+1)) % 11-5
                     for i in idx] for j in range(2)] for t in range(2)]
        rho = [matrix(lambda i, j: sum(v[i]*v[j] for v in cols))
               for cols in vectors]
        average = matrix(lambda i, j: Fraction(rho[0][i][j]+rho[1][i][j], 2))
        u = [Fraction(vectors[0][0][i]+vectors[1][1][i], 2) for i in idx]
        contracted = outer(u)
        assert psd(sub(average, contracted))
        assert fourth(contracted) <= fourth(average)
        assert fourth(average) <= Fraction(fourth(rho[0])+fourth(rho[1]), 2)
        if not psd(sub(rho[0], contracted)):
            failures += 1
        controls += 1
    assert failures > 0
    print("W4-W5, F2 length two. PSD and fourth-sum comparisons", controls,
          "failures after replacing the tail average by tail zero", failures)


def loop_character():
    # q(a) in eighths, a in Z/4. The last linear term makes q nonhomogeneous.
    q = lambda a: (a*a+2*a) % 8
    assert q(1) != q(-1)
    count = 0
    for word in product(range(4), repeat=4):
        full = sum(q(a) for a in word) + 2*sum(a*b for a, b in combinations(word, 2))
        assert full % 8 == q(sum(word))
        count += 1
    print("W17, nonhomogeneous Z/4. Loop and pair terms checked", count)


if __name__ == "__main__":
    diagonal_contraction()
    partial_trace()
    loop_character()
