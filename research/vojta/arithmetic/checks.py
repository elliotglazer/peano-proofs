"""Finite examples for the arithmetic section. The manuscript uses none as premises."""

from itertools import product
from math import comb, gcd


def require(condition, description):
    if not condition:
        raise ValueError(description)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matrix_product(a, b, modulus):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) % modulus
             for col in bt] for row in a]


def modular_inverse(a, modulus):
    n = len(a)
    rows = [row + ident for row, ident in zip(a, eye(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if gcd(rows[j][i], modulus) == 1)
        rows[i], rows[j] = rows[j], rows[i]
        scalar = pow(rows[i][i], -1, modulus)
        rows[i] = [(x * scalar) % modulus for x in rows[i]]
        for j in range(n):
            if i != j:
                factor = rows[j][i]
                rows[j] = [(x - factor * y) % modulus
                           for x, y in zip(rows[j], rows[i])]
    require([r[:n] for r in rows] == eye(n), "inverse elimination")
    return [r[n:] for r in rows]


def samples(m, nu, t, u):
    # Rows of [Z^u] R_(t+Z) Phi in the monomial basis.
    return [[comb(d, h) * comb(d - h, u) * (j + t) ** (d - h - u)
             if d >= h + u else 0 for d in range(m * nu)]
            for j in range(m) for h in range(nu)]


def check_shift():
    m, nu, b, ell = 3, 8, 5, 5
    n, modulus = m * nu, ell ** b
    phi = samples(m, nu, 0, 0)
    inverse = modular_inverse(phi, modulus)

    def transport(t, u=0):
        return matrix_product(samples(m, nu, t, u), inverse, modulus)

    require(transport(0) == eye(n), "sample matrix unit")
    for t0, t in [(52, 2), (0, 5)]:
        matrices = [transport(t, u) for u in range(b)]
        require(matrices[0] != transport(t0), "uncorrected shift should fail")
        corrected = [[0] * n for _ in range(n)]
        for u, coefficient in enumerate(matrices):
            c = pow(t0 - t, u, modulus)
            for i, row in enumerate(coefficient):
                h = i % nu
                if h + u < nu:
                    expected = [(comb(h + u, u) * x) % modulus
                                for x in matrices[0][i + u]]
                    require(expected == row, "shifted-order row equality")
            corrected = [[(x + c * y) % modulus for x, y in zip(r, s)]
                         for r, s in zip(corrected, coefficient)]
            if t0 == 0 and u == b - 2:
                require(corrected != eye(n), "missing last term should fail")
        require(corrected == transport(t0), "corrected congruence")

    # The last corrected map is the identity modulo ell**b.
    permutation = eye(n)
    permutation[:3] = permutation[1:3] + permutation[:1]
    inserted = matrix_product(corrected, permutation, modulus)
    require(matrix_product(list(zip(*permutation)), inserted, modulus) == eye(n),
            "matching, repair, inverse matching")
    require(matrix_product(permutation, inserted, modulus) != eye(n),
            "a second forward cycle should fail")
    print("VA-X01  PASS  24 samples mod 3125, two shifts, order rows, inverse offset")
    print("              rejected both raw shifts, omitted order 4 and wrong offset")


def check_copy():
    m, length = 3, 3
    rows = []
    for x, i, j in product(range(1, m + 1), range(1, m + 1), range(1, 2*m + 1)):
        y = j - i
        if 1 <= y <= m and 1 <= j - x <= m:
            cost = x*x + 2*x*i + y*y - 2*x*j
            require(cost == (x-y)**2, "weight identity")
            rows.append((x, i, j, y, cost))
    survived = set()
    false_positives = 0
    for word in product(rows, repeat=length):
        accept = sum(r[4] for r in word) == 0
        exact = all(r[2] == r[0] + r[1] for r in word)
        require(accept == exact, "copy word")
        if accept:
            survived.add(tuple((r[0], r[1]) for r in word))
        if not exact and sum(r[0] - r[3] for r in word) == 0:
            false_positives += 1
    require(len(survived) == m ** (2 * length), "all independent wires")
    require(false_positives > 0, "false positives for signed sum")
    print("VA-X02  PASS  %d eligible words, %d independent surviving addresses" %
          (len(rows) ** length, len(survived)))
    print("              signed sum alone gives %d false positives" % false_positives)


def check_signs():
    # GF(4) as binary coefficients of 1,T with T*T = T+1.
    def mul(x, y):
        a = x if y & 1 else 0
        b = ((x << 1) ^ (7 if x & 2 else 0)) if y & 2 else 0
        return a ^ b

    def sign(u, w, x):
        cube = mul(mul(x, x), x)
        return (-1) ** ((mul(u, x) ^ mul(w, cube)) & 1)

    rows = [[sign(u, w, x) for x in range(4)]
            for u, w in product(range(4), repeat=2)]
    for degree in [2, 4]:
        for indices in product(range(4), repeat=degree):
            moment = sum((-1) ** sum(r[i] == -1 for i in indices) for r in rows)
            expected = 16 if all(indices.count(i) % 2 == 0 for i in range(4)) else 0
            require(moment == expected, "binary sign moment")
    require(all(row[0] == 1 for row in rows), "constant column")
    print("VA-X03  PASS  GF(4), 272 ordered moment tests including constant column")


def check_ranks():
    a, b = (1, 0), (0, 1)
    require(a[0] * b[1] != a[1] * b[0], "stack has rank two")
    det = 1 * 1 - 2 * 2
    require(det != 0 and det % 3 == 0, "canonical lift can raise rank")
    print("VA-X04  PASS  two rank-one maps stack to rank two")
    print("              a rank-one mod 3 matrix has rank-two canonical lift")


def check_lattice():
    a, b = (1, 2), (2, -1)
    norm2 = lambda x: sum(t * t for t in x)
    require(abs(a[0]*b[1] - a[1]*b[0]) == 5, "index")
    require(sum(x*y for x, y in zip(a, b)) == 0, "orthogonality")
    require(norm2(a) == norm2(b) == 5, "dual squared minimum 1/5")
    # For this square lattice Lambda^vee = Lambda/5.
    bound2 = (2 * 2**2)**2 * 5
    bad = tuple(y + 100*x for x, y in zip(a, b))
    require(norm2(a) <= bound2 < norm2(bad), "basis choice matters")
    print("VA-X05  PASS  a reduced rank-two basis works, the shear by 100 fails")


def check_slots():
    # The length-two carry for a translated ordinary increment at base 1.
    for prime in [2, 3, 5, 7]:
        coefficient = -comb(prime, 1) // prime
        require(coefficient % prime != 0, "linear carry")
    print("VA-X06  PASS  a raw translated higher slot has order one for p=2,3,5,7")


if __name__ == "__main__":
    check_shift()
    check_copy()
    check_signs()
    check_ranks()
    check_lattice()
    check_slots()
