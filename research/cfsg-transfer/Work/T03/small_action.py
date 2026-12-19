"""Additional exact check of the two product identities at q=27.

Use only the group law, the initial values and the two coordinate recurrences.
Test the vector identity on every admissible pair, for every possible b.
"""
from local_checks import Cubic, check


def main():
    k = Cubic(3)
    add, mul, sub = k.plus, k.times, k.sub
    field = range(27)
    units = range(1, 27)
    powers = [[k.power(x, n) for n in range(27)] for x in field]

    def neg(x):
        return mul(2, x)

    def inv(x):
        check(x != 0, "divide by zero")
        return powers[x][25]

    def product(a, b):
        x, y, z = a
        u, v, w = b
        first = add(x, u, mul(z, v), mul(z, z, powers[w][9]),
                    mul(powers[z][10], w), mul(2, powers[z][9], w, w))
        second = add(y, v, mul(powers[z][9], w), mul(2, z, powers[w][9]))
        return first, second, add(z, w)

    def scalar(r, a):
        return tuple(mul(powers[r][e], v) for e, v in zip((11, 10, 1), a))

    def Q(x, a):
        num = sub(powers[x][a], powers[sub(x, 1)][a])
        den = sub(powers[sub(mul(x, x), 1)][a], powers[x][a])
        return mul(num, inv(den))

    def zeta(x):
        return mul(add(x, 1), inv(sub(x, 1)))

    def phi(a):
        x, y, z = a
        return neg(z), sub(neg(y), powers[z][10]), add(x, mul(y, z))

    tests = [x for x in field if x not in (0, 1, 2)]
    pairs = []
    for z in units:
        if z == 2:
            continue
        y, = [y for y in units if sub(powers[y][11], powers[z][11]) == 1]
        pairs.append((y, z, sub(powers[z][10], powers[y][10])))

    solutions = []
    first_at_zero = {}
    for b in field:
        eta = (b, 0, 1)
        eta2 = product(eta, eta)
        check(product(eta2, eta) == (1, 0, 0), "cube")
        check(eta2 == (sub(1, b), 0, 2), "square")
        F = {1: eta2, 2: (1, 2, 0), 0: product((neg(b), 0, 2), (0, 2, 0))}

        # F(-x) -> F(-zeta(x)) -> F(1/x) by the two recurrences.
        def step(x, a):
            d = sub(x, 1)
            r = scalar(powers[d][8], product((0, neg(inv(d)), 0), a))
            return product(eta2, scalar(2, r))

        for x in tests:
            def returns(a):
                return step(neg(inv(x)), step(x, a))
            g = Q(neg(x), 8)
            v, = [v for v in field if returns((0, v, g))[1:] == (v, g)]
            u, = [u for u in field if returns((u, v, g)) == (u, v, g)]
            F[neg(x)] = (u, v, g)

        for x in field:
            check(F[x][2] == Q(x, 8), "third coordinate")
            if b == 0:
                first_at_zero[x] = F[x][0]
                denom = add(1, powers[x][10])
                check(phi(F[x]) == tuple(mul(t, inv(denom)) for t in
                      (add(1, x), powers[x][9], 2)), "explicit formula")
            check(F[x][0] == add(first_at_zero[x], mul(b, Q(x, 10))), "first coordinate")
            if x != 1:
                d = sub(x, 1)
                check(F[x] == product(eta2, scalar(2, F[zeta(x)])), "left recurrence")
                v = scalar(inv(powers[d][8]), F[neg(zeta(x))])
                check(F[neg(x)] == product((0, inv(d), 0), v), "right recurrence")

        bad = sum(scalar(y, F[neg(u)]) != product(eta2, scalar(z, F[u]))
                  for y, z, u in pairs)
        if bad == 0:
            solutions.append(b)
        else:
            check(bad == 18, "unexpected obstruction count")

    print("q=27, parameters", len(field), "nonzero pairs", len(pairs))
    print("b satisfying the vector identity", solutions)
    check(solutions == [0], "vector identity did not force b=0")
    print("18 failed pairs for each of 26 nonzero b")
    print("explicit formula OK on all 27 arguments")


if __name__ == "__main__":
    main()
