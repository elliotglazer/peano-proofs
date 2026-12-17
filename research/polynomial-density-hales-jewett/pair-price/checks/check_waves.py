"""Small exact diagnostics for the wave calculations. Python 3.9+.
All uses of complex numbers are on small Gaussian integers (dyadic exact).
"""
from fractions import Fraction
from itertools import combinations, permutations, product


def require(ok):
    if not ok:
        raise ArithmeticError("wave diagnostic failed")


def alternating():
    # Three rows and two columns. Each matrix entry uses 2 rho, so the
    # common denominator of traces in this test is 2^6.
    letters = (0, 1, -1, 1j, -1j)
    perms = list(permutations(range(3)))
    signs = [(-1)**sum(p[i] > p[j] for i, j in combinations(range(3), 2))
             for p in perms]

    def entry(z, i, j):
        return 1 if i == j else z if i == 0 else z.conjugate()

    def cycle(row, perm):
        total = 0
        for bits in product(range(2), repeat=3):
            x = 1
            for i in range(3):
                x *= entry(row[i], bits[i], bits[perm[i]])
            total += x
        return total

    traces = {}
    for row in product(letters, repeat=3):
        traces[row] = [cycle(row, p) for p in perms]
        require(traces[row][0] == 8)
        for p, trace in zip(perms[1:], traces[row][1:]):
            i = next(i for i in range(3) if p[i] != i)
            z, w = row[i], row[p[i]]
            require((trace.conjugate()*trace).real <=
                    32 * (1 + (z.conjugate()*w).real))
    positive = zero = duplicate = 0
    for a, b in product(traces, repeat=2):
        s = sum(c*u*v for c, u, v in zip(signs, traces[a], traces[b]))
        require(s.imag == 0 and s.real >= 0)
        positive += int(s.real > 0)
        zero += int(s.real == 0)
        if all(a+b) and len(set(zip(a, b))) < 3:
            require(s == 0)
            duplicate += 1
    # Equal impure rows need not have zero alternating trace.
    t = traces[(0, 0, 0)]
    require(sum(c*u*u for c, u in zip(signs, t)) == 24)
    print(f"px:alternate {positive+zero} traces, {zero} zero, "
          f"{duplicate} duplicated pure row tests, impure control 24/64")


def pins():
    # d = 2. Two pins for each index. For d=3 also check isometry
    # against both rank-one nondegenerate pairings.
    for d in (2, 3):
        k = 2
        names = [i for i in range(d) for _ in range(k)]
        edges = list(combinations(range(len(names)), 2))

        def labels(a, e, scale):
            return tuple(Fraction((scale*a[i]*a[j]) % e, e)
                         for i, j in edges)

        marker = labels(names, d, 1)
        tested = accepted = 0
        for e in range(1, d+1):
            for scale in ((1, 2) if e == 3 else (1,)):
                for a in product(range(e), repeat=k*d):
                    candidate = labels(a, e, scale)
                    match = candidate == marker
                    if d == 2:
                        # Explicit product detector at ±1, denominator 2^6.
                        p = 1
                        for z, target in zip(candidate, marker):
                            p *= 2 if z == target else 0
                        require(p == (64 if match else 0))
                    if match:
                        accepted += 1
                        require(e == d and scale == 1)
                        require(all(a[i] == a[i+1] for i in range(0, len(a), k)))
                        require(a[0] == 0 and len(set(a)) == d)
                    tested += 1
        require(accepted == d-1)
        print(f"px:pins d={d}, {tested} pin assignments, {accepted} accepted")


def completion():
    # Pairing values in eighths. H=Z/8 x Z/2, A=<4> x Z/2.
    # E=2 Z/8 x 0, R=<4> x 0. Completing E takes G=Z/8.
    # A nontrivial character of R needs an extension of order four.
    H = list(product(range(8), range(2)))
    A = list(product((0, 4), range(2)))

    def b(x, y):
        return (x[0]*y[0] + 4*x[1]*y[1]) % 8

    def perp(U):
        return {x for x in H if all(b(x, y) == 0 for y in U)}
    E = perp(A)
    R = E & perp(E)
    require(E == {(0, 0), (2, 0), (4, 0), (6, 0)})
    require(R == {(0, 0), (4, 0)})
    images = [j for j in range(8) if (4*j) % 8 == 0 and (2*j) % 8 == 4]
    require(images == [2, 6])
    require(all((2*j) % 8 != 0 for j in images))
    require(len(E)*len(R) == 8 < len(H))

    def rep(x):
        return (x[0] % 2, x[1])
    for x in H:
        u = rep(x)[0]
        require(all(b(rep(x), v) == (u*v[0]) % 8 for v in E))

    positive = negative = 0
    for x, y in product(H, repeat=2):
        rx, ry = rep(x), rep(y)
        correction = rx[0]*ry[0] - b(rx, ry)
        require((b(x, y)+correction) % 8 == x[0]*y[0] % 8)
        positive += 1
        negative += (b(x, y) != x[0]*y[0] % 8)
    print(f"px:complete {positive} corrected block pairings, "
          f"{negative} mismatches without correction, order-two lift impossible")


if __name__ == "__main__":
    alternating()
    pins()
    completion()

