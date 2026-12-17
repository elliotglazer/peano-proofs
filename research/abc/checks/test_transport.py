"""Finite examples for abc §§4-8, including deliberately broken variants.

Run with python3 checks/test_transport.py. No arguments, input files, network
or nonstandard dependencies. Deliberately small cases isolate algebraic
claims and do not meet the large scales of the impossibility theorem.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def require(ok, why):
    if not ok:
        raise ValueError(why)


def cube_signs():
    count, adverse = 0, 0
    for size, modulus in ((4, 7), (8, 11), (16, 19)):
        def mul(a, b):
            z = 0
            while b:
                if b & 1:
                    z ^= a
                a <<= 1
                if a >= size:
                    a ^= modulus
                b >>= 1
            return z

        require(all(len({mul(a, b) for b in range(size)}) == size
                    for a in range(1, size)), "field multiplication")
        rows = [(u, w) for u in range(size) for w in range(size)]
        columns = [[(-1) ** ((mul(u, x) ^ mul(w, mul(x, mul(x, x)))) & 1)
                    for u, w in rows] for x in range(size)]
        for i, j in combinations(range(size), 2):
            require(sum(a * b for a, b in zip(columns[i], columns[j])) == 0,
                    "second moment")
            count += 1
        for i, j, k, h in combinations(range(size), 4):
            require(sum(a * b * c * d for a, b, c, d in
                        zip(columns[i], columns[j], columns[k], columns[h])) == 0,
                    "fourth moment")
            count += 1
        linear = [[(-1) ** (mul(u, x) & 1) for u, w in rows] for x in range(4)]
        if sum(a * b * c * d for a, b, c, d in zip(*linear)) != 0:
            adverse += 1
    require(adverse == 3, "linear-only construction did not fail")
    print("signs", count, "moments, linear-only failures", adverse)


def rank_mod(a, prime):
    """Column-independent row elimination with exact finite-field entries."""
    rows = [[int(v) % prime for v in row] for row in a]
    pivot = 0
    for j in range(len(rows[0]) if rows else 0):
        hit = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
        if hit is None:
            continue
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        inv = pow(rows[pivot][j], -1, prime)
        base = [(v * inv) % prime for v in rows[pivot][j:]]
        for i in range(pivot + 1, len(rows)):
            if rows[i][j]:
                scalar = rows[i][j]
                rows[i][j:] = [(x - scalar * y) % prime
                               for x, y in zip(rows[i][j:], base)]
        pivot += 1
    return pivot


def koszul(r, d, p):
    """Binary forms with r=11 or 12 surviving rows and x_i^2=0."""
    def basis(h):
        return [(mon, ext) for mon in combinations(range(r), d - h)
                for ext in combinations(range(2), h)] if d >= h else []

    def rank(h):
        src, tgt = basis(h), basis(h-1)
        index = {pair: n for n, pair in enumerate(tgt)}
        matrix = [[0] * len(src) for _ in tgt]
        for col, (mon, ext) in enumerate(src):
            for q, column in enumerate(ext):
                rest = ext[:q] + ext[q+1:]
                for i in range(r):
                    if i in mon:
                        continue
                    new = tuple(sorted(mon + (i,)))
                    matrix[index[new, rest]][col] = (-1) ** (q + i * column)
        return rank_mod(matrix, p)

    h1, h2 = rank(1), rank(2)
    return len(basis(1)) - h1 - h2, len(basis(2)) - h2


def koszul_examples():
    for r, d, p in product((11, 12), (1, 2, 3), (5, 7)):
        require(koszul(r, d, p) == (0, 0), "positive Koszul homology")
    bad = [koszul(12, d, p) for d, p in ((1, 2), (3, 3))]
    require(all(a or b for a, b in bad), "small prime controls")
    print("Koszul 12 exact cases, small-prime homology", bad)


def hasse(values, h, x, p):
    return sum(c * comb(j, h) * pow(x, j - h, p)
               for j, c in enumerate(values) if j >= h) % p


def cartier():
    checks, adverse = 0, 0
    for p, s in product((3, 5, 7), (2, 3)):
        P = p ** (s-1)
        v = [(i * i + 2 * i + 1) % p for i in range(4*P+1)]
        for t in range(p):
            a = [0] * (len(v)+P-1)
            for j in range(P):
                c = comb(P-1, j) * pow(-t, P-1-j, p)
                for i, x in enumerate(v):
                    a[i+j] = (a[i+j] + c*x) % p
            w = a[P-1::P]
            require(len(w) == 5 and hasse(w, 0, t, p) == hasse(v, 0, t, p),
                    "value at chosen point")
            adverse += hasse(a[::P], 0, t, p) != hasse(v, 0, t, p)
            for x, h in product(range(p), range(6)):
                require(hasse(w, h, x, p) == hasse(a, h*P+P-1, x, p),
                        "shifted residue extraction")
                checks += 1
    require(adverse > 0, "wrong residue control")
    print("Cartier", checks, "coefficients, wrong-residue failures", adverse)


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def prod(a, b):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col))
             for col in cols] for row in a]


def inverse(a):
    n = len(a)
    rows = [list(r)+e for r, e in zip(a, identity(n))]
    for j in range(n):
        k = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                rows[i] = [x - rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    return [r[n:] for r in rows]


def reduced(rat, modulus):
    return rat.numerator * pow(rat.denominator, -1, modulus) % modulus


def congruent(a, b, modulus):
    return all(reduced(x-y, modulus) == 0
               for r, t in zip(a, b) for x, y in zip(r, t))


class Hermite:
    def __init__(self, m, nu):
        self.m, self.nu, self.n = m, nu, m*nu
        self.sample = [[F(comb(k, h)*j**(k-h) if k >= h else 0)
                        for k in range(self.n)] for j in range(m) for h in range(nu)]
        self.unsample = inverse(self.sample)

    def correction(self, t, coeffs):
        operator = [[F(sum(c*comb(k-h, i)*t**(k-h-i)
                           for i, c in enumerate(coeffs) if i <= k-h)*comb(k, h)
                       if h <= k else 0)
                     for k in range(self.n)] for h in range(self.n)]
        return prod(prod(self.sample, operator), self.unsample)

    def translate(self, t):
        return self.correction(t, [1])


def correction_examples():
    verified, adverse = 0, 0
    for m, nu, ell, b, t, old in ((3, 5, 5, 3, -6, 19),
                                  (4, 6, 7, 4, 8, -41),
                                  (5, 4, 11, 2, -9, 2)):
        model = Hermite(m, nu)
        mod, n = ell**b, model.n
        coeff = [pow(old-t, j, mod) for j in range(b)]
        rt, r0 = model.translate(t), model.translate(old)
        corrected = model.correction(t, coeff)
        require(prod(rt, model.translate(-t)) == identity(n), "inverse shift")
        require(congruent(corrected, r0, mod), "corrected congruence")
        require(prod(inverse(corrected), corrected) == identity(n), "invertibility")
        require(all(factorial(m)**(2*nu) % x.denominator == 0
                    for matrix in (rt, r0, corrected) for row in matrix for x in row),
                "common denominator")
        for node, h in product(range(m), range(nu-b+1)):
            j = node*nu + h
            expected = [sum(c*comb(h+i, i)*rt[j+i][k]
                            for i, c in enumerate(coeff)) for k in range(n)]
            require(corrected[j] == expected, "jet row mixture")
            verified += 1
        adverse += not congruent(rt, r0, mod)
        bad = [pow(old+1-t, j, mod) for j in range(b)]
        adverse += not congruent(model.correction(t, bad), model.translate(old+1), mod)
    require(adverse == 6, "uncorrected or noncongruent controls")
    print("Hermite", verified, "low rows, broken congruences", adverse)


def multiply(x, y):
    """UT_3 coordinates in order (12,23,13)."""
    a, b, c = x
    u, v, w = y
    return (a+u, b+v, c+w+a*v)


def invert(x):
    a, b, c = x
    return (-a, -b, a*b-c)


def repaired_move():
    m, nu, ell, b = 3, 3, 5, 2
    t, u, mod = ell, (1, -1, 2), ell**b
    def shift(j):
        return (0, j, 0)
    box = list(product(range(-2, 3), range(-2, 3), range(-4, 5)))
    layer = list(product(box, range(m), range(nu)))
    points = set(box)
    back = {}
    boundary = []
    wrong = 0
    for j in range(m):
        valid = {}
        for h in box:
            h2 = multiply(multiply(multiply(h, u), shift(j)), invert(u))
            if h2 not in points:
                continue
            valid[h] = h2
            for a in (0, t):
                require(multiply(multiply(h2, u), shift(a)) ==
                        multiply(multiply(h, u), shift(j+a)), "two-sided match")
            wrong += multiply(multiply(h, shift(j)), u) != multiply(multiply(h, u), shift(j))
        missed = [h for h in box if h not in valid]
        unused = sorted(points-set(valid.values()))
        require(len(missed) == len(unused), "injection")
        valid.update(zip(missed, unused))
        for h in box:
            for q in range(nu):
                back[h, j, q] = (valid[h], j, q)
        boundary.extend((h, j, 0) for h in missed)
    require(len(set(back.values())) == len(layer), "completed permutation")
    forward = {x: y for y, x in back.items()}
    model = Hermite(m, nu)
    matrix = model.correction(t, [pow(-t, j, mod) for j in range(b)])
    require(congruent(matrix, identity(m*nu), mod), "repair identity")
    def examine(exit_permutation):
        defects = 0
        for column in layer:
            h, j, q = forward[column]
            result = {}
            for i, row in enumerate(matrix):
                x = reduced(row[j*nu+q], mod)
                if x:
                    result[exit_permutation[h, i//nu, i % nu]] = x
            defects += result != {column: 1}
        return defects
    require(examine(back) == 0, "repair congruence at boundary")
    broken = dict(back)
    left, right = boundary[:2]
    broken[left], broken[right] = broken[right], broken[left]
    require(examine(broken) == 2 and wrong > 0, "repair negative controls")
    print("repair", len(layer), "columns, boundary", len(boundary)*nu,
          "wrong outputs 2, unconjugated mismatches", wrong)


def copying():
    positive, bad = 0, 0
    for size in range(1, 7):
        states = []
        for x, i, j in product(range(1, size+1), range(1, size+1), range(1, 2*size+1)):
            y = j-i
            if not (1 <= y <= size and 1 <= j-x <= size):
                continue
            total = x*x+2*x*i+y*y-2*x*j
            require(total == (x-y)**2, "integer weight")
            states.append((x, y, i, j, total))
        surviving = [(x, i, j-x) for x, y, i, j, r in states if r == 0]
        require(sorted(surviving) == [(x, i, i) for x, i in
                                      product(range(1, size+1), repeat=2)],
                "copied address or wire multiplicity")
        positive += len(surviving)
        for a, b in product(states, repeat=2):
            total = a[-1]+b[-1]
            require((total == 0) == (a[0] == a[1] and b[0] == b[1]),
                    "integer filter on powers")
            bad += total > 0 and total % 2 == 0
    require(bad > 0, "mod-two filter control")
    print("copy", positive, "addresses, false positives modulo 2", bad)


def common_choices():
    p = 5
    rows = [(a, b) for a, b in product(range(p), repeat=2) if a == 1]
    accepted = [{(a, b) for a, b in rows if (a*x+b*y) % p == 0}
                for x, y in ((0, 1), (1, 1))]
    require(all(accepted) and not set.intersection(*accepted), "separate witnesses")
    # Rank one over F_3; determinant -3 on the nonnegative lift.
    array = [[1, 2], [2, 1]]
    require(rank_mod(array, 3) == 1 and rank_mod(array, 5) == 2,
            "rank of residue and lift")
    # Each map has rank one but the stack of their input rows is full rank.
    maps = [[int(x == i) for x in range(5)] for i in range(5)]
    require(all(rank_mod([row], p) == 1 for row in maps)
            and rank_mod(maps, p) == 5, "common kernel control")
    print("choices 2 separate witnesses, 0 common, ranks residue/lift 1/2, single/stack 1/5")


if __name__ == "__main__":
    cube_signs()
    koszul_examples()
    cartier()
    correction_examples()
    repaired_move()
    copying()
    common_choices()
