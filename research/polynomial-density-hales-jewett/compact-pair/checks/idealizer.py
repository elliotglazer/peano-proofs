"""CP-C3. Exact F2 example showing why the idealizer is needed."""
from itertools import product
from diagonal import eye, linear, multiply, rank, transpose

if not __debug__:
    raise SystemExit("requires assertions")


def unit(i, j):
    return [[int((i, j) == (r, c)) for c in range(6)] for r in range(6)]


def adjoint(x):
    b = [eye(6)[j] for j in [5, 3, 4, 1, 2, 0]]
    return multiply(multiply(b, transpose(x), 2), b, 2)


def flatten(x):
    return sum(x, [])


def test():
    # Endpoints 0 and 5 pair, middle 1,2 pair with 3,4.
    a = unit(1, 4)
    n = linear(a, adjoint(a), 2)
    basis = [unit(0, i) for i in range(6)] + [unit(i, 5) for i in range(1, 6)] + [n]
    space = [flatten(x) for x in basis]
    assert rank(space, 2) == len(space)
    assert rank(sum(basis, []), 2) == 6     # intersection of all right kernels

    def contains(x):
        return rank(space+[flatten(x)], 2) == len(space)

    for x, y in product(basis, repeat=2):
        assert contains(multiply(x, y, 2))
    for x in basis:
        assert contains(adjoint(x))
        assert contains(multiply(a, x, 2)) and contains(multiply(x, a, 2))
    assert contains(n) and not contains(a)
    skew = [flatten(linear(x, adjoint(x), 2)) for x in basis]
    assert rank(skew+[flatten(n)], 2) > rank(skew, 2)

    def f(x):
        return (x[1][4]+x[2][3]) % 2

    assert all(f(x) == 0 for x in basis)
    assert all(f(unit(i, j)) == f(adjoint(unit(i, j))) for i, j in product(range(6), repeat=2))
    assert adjoint(a) == unit(2, 3) and f(a) == f(adjoint(a)) == 1
    # Any self-adjoint D has D[1,4] = D[2,3], so f(D)=0.
    sizes = [4, 7, 10, 13]
    ranks = [rank([[int(i != j) for j in range(k)] for i in range(k)], 2) for k in sizes]
    assert ranks == [k-k % 2 for k in sizes]
    print("CP-C3 F2 T dimension", len(basis), "common kernel 0, A idealizes T, A+A* lacks lift from T")
    print("nonliftable trace ranks", *ranks)


if __name__ == "__main__":
    test()

