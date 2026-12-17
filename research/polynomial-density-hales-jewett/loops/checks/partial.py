"""HJ-LA4. Test a nonsplit partial bilinear form against the binary updates.

Standard library only. The ring scalar is taken modulo 4 on E, 32 on W.
The eligible chart at X=0 uses two disjoint blocks of size 32.
"""
from itertools import product
from random import Random

rng = Random(20261217)
n, m, order = 64, 2, 32


def require(condition):
    if not condition:
        raise ValueError("failed partial-form identity")


def add(x, y, c=1):
    return tuple((a+c*b) % 4 for a, b in zip(x, y))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % 4


def basis(j, c=1):
    return tuple(c if i == j else 0 for i in range(n))


def pairings(x):
    return tuple(sum(x[i:i+order]) % 4 for i in range(0, n, order))


def lift(v):
    return tuple(v[i//order] for i in range(n))


def update(D, w):
    return tuple(dot(row, w) for row in D)


def congruent(x, y):
    # Equality in E^n / T, where T = <(2,...,2)>.
    return set(add(x, y, -1)) in ({0}, {2})


def random_vector():
    return tuple(rng.randrange(4) for _ in range(n))


def zero_margins(x):
    y = list(x)
    for j, v in enumerate(pairings(x)):
        y[order*j] = (y[order*j]-v) % 4
    return tuple(y)


# Adjust one entry in every block pair to force J^t M J = 0.
M = [list(random_vector()) for _ in range(n)]
for i, j in product(range(m), repeat=2):
    v = sum(M[p][q] for p in range(order*i, order*(i+1))
            for q in range(order*j, order*(j+1)))
    M[order*i][order*j] = (M[order*i][order*j]-v) % 4


def A(s):
    require(sum(s) % 2 == 0)
    return tuple((dot(row, s) + sum(s)//2) % 4 for row in M)


def table(B, x, y):
    return dot(x, B(y)), dot(y, B(x))


def representative(j):
    # Three times e_0 represents the common odd class modulo W_0.
    return add(basis(j), basis(0, 3), -1)


def main():
    J = [lift((1, 0)), lift((0, 1))]
    u = [representative(i) for i in range(n)]
    rstar = zero_margins(random_vector())
    require(order == 2*16)
    for k in range(m):
        # The corresponding calculation in W is modulo 32.
        for i in range(n):
            require((sum((j == i)-3*(i == 0)
                         for j in range(k*order, (k+1)*order))-J[k][i]) % 32 == 0)
    require(all(pairings(A(x)) == (0, 0) for x in J))
    require(pairings(rstar) == (0, 0))
    # Any extension to W would have a(2e_0,2e_0)=4a(e_0,e_0)=0.
    require(table(A, basis(0, 2), basis(0, 2)) == (2, 2))
    bad_extension = sum(dot(x, A(x)) != dot(x, tuple(dot(row, x) for row in M))
                        for x in u)
    require(bad_extension == n)
    probes = u+[basis(0, 2)]+[zero_margins(random_vector()) for _ in range(16)]
    for x in probes:
        for y in probes[:6]:
            require(congruent(A(add(x, y)), add(A(x), A(y))))
    # L and R need not agree. Include both copies in each table entry.
    B = [A(x) for x in u]
    L = [tuple(dot(x, A(y)) for y in J) for x in u]
    R = [pairings(v) for v in B]
    require(L != R)
    wrong_sign = 0
    missing_loop = 0
    transpose = 0
    affine_cases = 0
    for a, b, c in product((0, 1), repeat=3):
        D = ((a, b), (b, c))

        def shear(s):
            return lift(update(D, pairings(A(s))))

        def after(s):
            return A(add(s, shear(s)))

        # Check the new graph in the coordinates s'=s-J D J^t r.
        for s in probes:
            old = A(s)
            sp = add(s, shear(s), -1)
            require(congruent(after(sp), old))
            require(congruent(after(s), add(old, A(shear(s)))))
            require(pairings(A(shear(s))) == (0, 0))
            wrong_sign += not congruent(A(add(sp, shear(sp), -1)), old)
        diag = (a, c)  # beta = 1, from q(x,y) = (xy+x)/4 on H=(Z/4)^2.
        rnew = add(rstar, A(lift(diag)))
        require(pairings(rnew) == (0, 0))
        # Affine coset ((rstar, 0)+U) where U={(A(s)+T,s):s in P}.
        # Old solutions at y=0 must suffice. Check the converse for
        # all possible new marks J^t r and all coordinates in each T-coset.
        for y in [(0,)*n, basis(0)]:
            found = []
            for mark in product(range(4), repeat=m):
                s = add(y, lift(add(update(D, mark), diag)))
                if sum(s) % 2:
                    continue
                for k in (0, 2):
                    r = add(rstar, add(A(s), (k,)*n))
                    if pairings(r) == mark:
                        found.append(r)
            affine_cases += 1
            require(set(found) == ({rnew, add(rnew, (2,)*n)}
                                   if y == (0,)*n else set()))
        C = [after(x) for x in u]
        for i, x in enumerate(u):
            require(dot(x, rnew) == (dot(x, rstar)+dot(L[i], diag)) % 4)
            missing_loop += (dot(x, rnew) != dot(x, rstar))
            for j, y in enumerate(u):
                # F(C_i,C_j)=(L_i D R_j,L_j D R_i).
                f = dot(L[i], update(D, R[j]))
                g = dot(L[j], update(D, R[i]))
                require(dot(x, C[j]) == (dot(x, B[j])+f) % 4)
                require(dot(y, C[i]) == (dot(y, B[i])+g) % 4)
                transpose += (f != g)
                # First component of G has polar f+g, second additive.
                v = dot(add(L[i], L[j]), update(D, add(R[i], R[j])))
                require((v-f-g-dot(L[i], update(D, R[i]))
                         -dot(L[j], update(D, R[j]))) % 4 == 0)
    require(wrong_sign and missing_loop and transpose)
    print("HJ-LA4 chart edits 8 ordered pair updates", 8*n*n,
          "affine cases", affine_cases)
    print("negative controls dropped nonsplit part", bad_extension,
          "wrong shear sign", wrong_sign, "omitted beta", missing_loop,
          "transposed increment", transpose)


if __name__ == "__main__":
    main()
