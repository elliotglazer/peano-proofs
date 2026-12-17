"""HJ-LW4. Exact rational checks of the correlated-list variance change.

No Gaussian simulation or numerical linear algebra. Entries and all elimination
steps are fractions. Detect a wrong total variance, a missing row/column
covariance, missing noise and the unjustified square of an uncapped ratio.
"""
from fractions import Fraction as F
from math import prod


def require(ok):
    if not ok:
        raise ValueError("failed covariance test")


def matrix(n, entry):
    return [[F(entry(i, j)) for j in range(n)] for i in range(n)]


def pos_inverse(R):
    """Return determinant and inverse if the symmetric matrix is positive."""
    n = len(R)
    require(R == list(map(list, zip(*R))))
    C = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(R)]
    determinant = F(1)
    for k in range(n):
        v = C[k][k]
        if v <= 0:
            return None
        determinant *= v
        C[k] = [x/v for x in C[k]]
        for i in range(n):
            if i != k:
                c = C[i][k]
                C[i] = [x-c*y for x, y in zip(C[i], C[k])]
    return determinant, [row[n:] for row in C]


def block_sum(R, A, B):
    return [[sum(R[2*i+r][2*j+s] for i in A for j in B)
             for s in range(2)] for r in range(2)]


def change(S, p, gamma, theta):
    S = matrix(2, lambda i, j: S[i][j])
    D = matrix(2, lambda i, j: S[i][j]+gamma*(i == j))
    _, Di = pos_inverse(D)
    a = [p-(p-1)*theta] + [theta]*(p-1)

    def entry(i, j):
        l, r = divmod(i, 2)
        k, s = divmod(j, 2)
        if l == k:
            return D[r][s]/p
        if l//p != k//p:
            return S[r][s]/p**2
        return 0

    Q = matrix(4*p, entry)
    detQ, P = pos_inverse(Q)
    rows = range(p)
    columns = range(p, 2*p)
    require(block_sum(Q, rows, rows) == D)
    require(block_sum(Q, rows, columns) == S)
    wrong_cross = 0
    for i in rows:
        for j in columns:
            for r in range(2):
                for s in range(2):
                    # Cov(R_i-T_1/p,C_j-T_2/p), including the noise.
                    z = Q[2*i+r][2*j+s]
                    t1 = block_sum(Q, [i], columns)[r][s]
                    t2 = block_sum(Q, rows, [j])[r][s]
                    require(z-t1/p-t2/p+S[r][s]/p**2 == 0)
                    wrong_cross += (-t1/p-t2/p+S[r][s]/p**2 != 0)
    one = matrix(2*p, entry)
    det1, P1 = pos_inverse(one)

    def subtract(R, factors, mult):
        def entry(i, j):
            l, r = divmod(i, 2)
            k, s = divmod(j, 2)
            delta = mult*p*(1-1/factors[l % p])*Di[r][s] if k == l else 0
            return R[i][j]-delta
        return matrix(len(R), entry)

    # One list with the intended weight preserves the total covariance.
    d1, V1 = pos_inverse(subtract(P1, a, 1))
    require(det1*d1 == prod(a)**(-2) and block_sum(V1, rows, rows) == D)
    wrong = [a[0]+theta]+a[1:]
    _, Vwrong = pos_inverse(subtract(P1, wrong, 1))
    require(block_sum(Vwrong, rows, rows) != D)
    # Multiplying the two actual list densities gives total mass one.
    d2, V2 = pos_inverse(subtract(P, a, 1))
    require(detQ*d2 == prod(a)**(-4))
    require(block_sum(V2, rows, rows) == D)
    require(block_sum(V2, rows, columns) == S)
    # Squaring one uncapped weight need not have finite integral.
    fails_single = pos_inverse(subtract(P1, a, 2)) is None
    require(fails_single == (a[0] >= 2))
    return wrong_cross, fails_single


def main():
    cases = (
        [[0, 0], [0, 0]],
        [[4, 2], [2, 1]],
        [[2, 1], [1, 3]],
        [[3, -2], [-2, 5]],
        [[2, 0], [0, 2]]
    )
    tests = bad_cross = fails_square = 0
    for S in cases:
        for p in (2, 3, 4, 5):
            for gamma in (F(1, 8), F(1, 13)):
                for theta in (F(1, 5), F(1, 2), F(3, 4)):
                    cross, failed = change(S, p, gamma, theta)
                    tests += 1
                    bad_cross += cross
                    fails_square += failed
    fails_missing_noise = sum(pos_inverse(matrix(2, lambda i, j: S[i][j])) is None
                              for S in cases)
    require(bad_cross > 0 and 0 < fails_square < tests and fails_missing_noise == 2)
    print("HJ-LW4 exact correlated-list changes", tests)
    print("negative controls misnormalized variances", tests,
          "missing cross terms", bad_cross, "nonpositive single-square precision",
          fails_square, "singular before noise", fails_missing_noise)


if __name__ == "__main__":
    main()
