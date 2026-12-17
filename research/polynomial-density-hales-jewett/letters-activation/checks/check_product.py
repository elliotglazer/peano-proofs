"""R36 finite diagnostics for a masked wave and erasing common marked letters.

The parent group is Z/4 with B(a,b)=ab/4. Its Lagrangian C=2Z/4 and
the quotient E are each represented by one bit. Site 0 is hidden. Sites
1 and 2 are marked. Their mutual pair has an unavailable color. Integer
pairs encode Gaussian integers. Counts use exact arithmetic throughout.
"""
from collections import Counter
from itertools import product

Z4 = list(product(range(4), repeat=3))
F2 = list(product(range(2), repeat=3))
I = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def check(condition):
    if not condition:
        raise ArithmeticError("averaged product diagnostic failed")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def plus(a, b, modulus=2):
    return tuple((x + y) % modulus for x, y in zip(a, b))


def lift(a):
    return tuple(2 * x for x in a)


def times(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def conjugate(z):
    return z[0], -z[1]


def scale(z, a):
    return z[0] * a, z[1] * a


def add(terms):
    x = y = 0
    for a, b in terms:
        x += a
        y += b
    return x, y


def squared(z):
    return sum(v * v for v in z)


def sign(d):
    return (-1) ** (d % 2)


def two_colors():
    def phase(X, a):
        return a[0] * (a[1] * X[0] + a[2] * X[1])

    def shear(X, r):
        return ((X[0] * r[1] + X[1] * r[2]) % 2,
                X[0] * r[0], X[1] * r[0])

    def coefficients(case):
        # In case 2, the mark label over r0 is unique, so averaging
        # over site 0 alone is exact. Case 3 is a sparse pure label.
        for a in Z4:
            x, y, z = a
            if case == 2 and ((x - y) % 2 or (x + z + 1) % 2):
                yield 0, 0
            elif case == 3:
                yield (1, 0) if a == (1, 3, 1) else (0, 0)
            else:
                yield ((dot(a, (1, 4, 7)) + 3 + case * y * z) % 9 - 3,
                       (x * z + 2 * y + 3 + case * x) % 5 - 2)

    def value(g, h, t):
        return times(conjugate(g[h]), g[plus(h, lift(t), 4)])

    exact = nonzero_cross = omit_shear = tail_bounds = 0
    for case in range(4):
        c = dict(zip(Z4, coefficients(case)))
        f = {(r, y): squared(add(
            scale(c[plus(r, lift(u), 4)], sign(dot(y, u)))
            for u in F2)) for r in F2 for y in F2}
        # Numerators for the label (r,z) of the hyperbolic wave.
        coeff = {(r, z): sum(f[r, y] * sign(dot(y, z)) for y in F2)
                 for r in F2 for z in F2}
        check(sum(f.values()) == 8 * sum(map(squared, c.values())))
        for X in product(range(2), repeat=2):
            g = {h: add(times(c[a], I[(phase(X, a) + dot(a, h)) % 4])
                        for a in Z4) for h in Z4}
            for h in Z4:
                y = tuple(x % 2 for x in h)
                m = {r: f[r, plus(y, shear(X, r))] for r in F2}
                check(sum(m.values()) * 8 == sum(
                    squared(g[plus(h, lift(v), 4)]) for v in F2))
                limit = 16 * sum(m[a] * m[b] for a in F2 for b in F2
                                 if a[0] == b[0] and a != b)
                for t1, t2 in product(range(2), repeat=2):
                    sum_cross4 = 0
                    for threshold in (1, 100, 1000):
                        tail = 0
                        for t0 in range(2):
                            t = t0, t1, t2
                            tail += sum(m[a] * sign(dot(a, t))
                                        for a in F2 if m[a] < threshold) ** 2
                        check(tail <= 2 * 4 * threshold * sum(m.values()))
                        tail_bounds += 1
                    for t0 in range(2):
                        t = t0, t1, t2
                        W = sum(m[a] * sign(dot(a, t)) for a in F2)
                        direct = add(value(g, plus(h, lift(v), 4), t) for v in F2)
                        check(direct == (W * 8, 0))
                        err = add([(-2 * W, 0), value(g, h, t),
                                   value(g, plus(h, (2, 0, 0), 4), t)])
                        sum_cross4 += squared(err)
                        nonzero_cross += err != (0, 0)
                        correct = sum(coef * sign(dot(r, t) + dot(y, z)
                                                  + dot(shear(X, r), z))
                                      for (r, z), coef in coeff.items())
                        check(correct == 8 * W)
                        omit_shear += 8 * W != sum(
                            coef * sign(dot(r, t) + dot(y, z))
                            for (r, z), coef in coeff.items())
                        exact += 1
                    check(sum_cross4 <= 8 * limit)
                    if case >= 2:
                        check(limit == 0)
    check(omit_shear and nonzero_cross)
    print("px:product", exact, "three-site masked contractions,", tail_bounds,
          "tail bounds")
    print("px:productlimit", nonzero_cross, "nonzero cross terms,",
          omit_shear, "wrong unshifted frequencies")


def erased():
    # Three readings and two hidden bits, one marked bit at 1.
    # A column s is consistent exactly when it preserves every row relation.
    vec = list(product(range(2), repeat=2))
    passed = disagreed = pair_failures = 0
    for rows in product(vec, repeat=3):
        base = Counter(tuple(dot(a, t) % 2 for a in rows) for t in vec)
        for s in F2:
            shifted = Counter(tuple((dot(a, t) + b) % 2
                                    for a, b in zip(rows, s)) for t in vec)
            test = all(not dot(omega, s) % 2 for omega in F2
                       if not dot(omega, [a[0] for a in rows]) % 2
                       and not dot(omega, [a[1] for a in rows]) % 2)
            check(test == (base == shifted))
            passed += test
            disagreed += not test
            if not test:
                def pairs(d, i):
                    out = Counter()
                    for k, v in d.items():
                        out[k[:i] + k[i + 1:]] += v
                    return out
                pair_failures += all(pairs(base, i) == pairs(shifted, i)
                                     for i in range(3))
    check(passed and disagreed and pair_failures)
    # Joint deletion of both *old* readings at t=1 need not hold for a
    # generic C-phase model. With a single character, t=1 negates the
    # second reading but leaves the first one fixed.
    unshifted = {(sign(x), sign(x)) for x in (0, 1)}
    switched = {(sign(x), sign(x + 1)) for x in (0, 1)}
    check(unshifted.isdisjoint(switched))
    print("px:wdelete", passed, "simultaneous erasures,", disagreed,
          "rejected,", pair_failures, "passing all two-row tests")
    print("The t=1 joint old-reading phase test differs from t=0.")


if __name__ == "__main__":
    two_colors()
    erased()
