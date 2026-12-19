"""Finite checks for T02. Python 3.10+ and the standard library only.

The calculations illustrate the hypotheses. The TeX proof is independent
of the calculations. All inputs are defined below.
"""
from collections import Counter
from itertools import product
from math import gcd


def check(condition, name):
    if not condition:
        raise ValueError(name)


def reject(test, reason):
    try:
        test()
    except ValueError as exc:
        check(str(exc) == reason, "unexpected rejection")
        return
    raise ValueError("accepted invalid input " + reason)


def cubic(p):
    """Base-p digits in F_p[t] modulo t^3 - t - 1, p = 2 or 3."""
    check(p in (2, 3), "prime")
    check(all((x**3-x-1) % p for x in range(p)), "modulus")
    elements = range(p**3)
    digits = [(i % p, i // p % p, i // (p*p)) for i in elements]

    def label(x, y, z):
        return x % p + p * (y % p) + p*p * (z % p)

    def multiply(u, v):
        a, b, c = digits[u]
        d, e, f = digits[v]
        # t^3 = t+1 and t^4 = t^2+t
        g = b*f+c*e
        h = c*f
        return label(a*d+g, a*e+b*d+g+h, a*f+b*e+c*d+h)

    add = [[label(*(a+b for a, b in zip(u, v))) for v in digits]
           for u in digits]
    mul = [[multiply(u, v) for v in elements] for u in elements]
    check(all(len(set(mul[u])) == p**3 for u in elements if u), "field")
    return add, mul


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def generated(identity, generators):
    known = {identity}
    queue = [identity]
    while queue:
        a = queue.pop()
        for b in generators:
            u = compose(a, b)
            if u not in known:
                known.add(u)
                queue.append(u)
    return known


def order(a):
    u = tuple(range(len(a)))
    for k in range(1, 100):
        u = compose(u, a)
        if u == tuple(range(len(a))):
            return k
    raise ValueError("order bound")


def fixed_quotient():
    """The second row of t02:small, also its affine subgroup."""
    add, mul = cubic(2)
    identity = tuple(range(9))
    translation = tuple(add[1]) + (8,)
    scalar = tuple(mul[2]) + (8,)
    inversion = (8,) + tuple(mul[u].index(1) for u in range(1, 8)) + (0,)
    frob = tuple(mul[u][u] for u in range(8)) + (8,)
    k = generated(identity, (translation, scalar, inversion))
    affine = generated(identity, (translation, scalar, frob))
    d = generated(identity, (translation, scalar, inversion, frob))
    check((len(affine), len(k), len(d)) == (168, 504, 1512), "groups")
    field_label = {}
    power = identity
    for j in range(3):
        for m in k:
            field_label[compose(m, power)] = j
        power = compose(power, frob)
    check(power == identity and set(field_label) == d, "field cosets")
    orders = {m: order(m) for m in d}

    def centralizer(g, h):
        return {a for a in g if compose(a, h) == compose(h, a)}

    for g, count, c in [(affine, 7, 6), (d, 63, 18)]:
        check(sum(orders[a] == 2 for a in g) == count, "involutions")
        check(len(centralizer(g, translation)) == 24, "involution centralizer")
        check(len(centralizer(g, frob)) == c, "field centralizer")

    nine = {a for a in k if orders[a] == 9}
    seven = {a for a in k if orders[a] == 7}
    check(nine and seven, "two tori")
    outer = [a for a in d-k if orders[a] == 3]
    check(len(outer) == 168, "outer order-three count")

    def inspect(c):
        check(not c.intersection(nine | seven), "incorrect fixed torus")
        check(len(c) == 18, "outer centralizer")

    for a in outer:
        inspect(centralizer(d, a))
    reject(lambda: inspect(centralizer(d, frob) | nine), "incorrect fixed torus")
    print("fixed quotients 168/7/6 1512/63/18")
    print("outer elements of order three", len(outer), "each centralizer 18")
    return field_label


def twisted_lifts():
    """Check noncoprime order-three descent in the q=27 law of T01."""
    a, m = cubic(3)
    f = range(27)
    neg = [a[x].index(0) for x in f]
    cube = [m[x][m[x][x]] for x in f]
    twist = [cube[cube[x]] for x in f]
    kernel = {x for x in f if a[x][a[cube[x]][twist[x]]] == 0}
    image = {a[cube[x]][neg[x]] for x in f}
    check(kernel == image and len(kernel) == 9 and {0, 1, 2} <= kernel,
          "additive trace")
    b = [[a[m[twist[z]][w]][neg[m[z][twist[w]]]] for w in f] for z in f]
    k = [[a[a[m[m[z][z]][twist[w]]][m[m[twist[z]][z]][w]]]
           [neg[m[twist[z]][m[w][w]]]] for w in f] for z in f]

    def cocycle(c):
        for z, w, t in product(f, repeat=3):
            check(a[b[z][w]][b[a[z][w]][t]] == a[b[w][t]][b[z][a[w][t]]],
                  "second axis")
            check(a[c[z][w]][c[a[z][w]][t]] ==
                  a[a[c[w][t]][c[z][a[w][t]]]][m[z][b[w][t]]],
                  "central axis")

    cocycle(k)
    bad = [row.copy() for row in k]
    bad[1][1] = a[bad[1][1]][1]
    reject(lambda: cocycle(bad), "central axis")

    def mul(left, right):
        x, y, z = left
        r, s, t = right
        return (a[a[x][r]][a[m[z][s]][k[z][t]]],
                a[a[y][s]][b[z][t]], a[z][t])

    def beta(u):
        return tuple(cube[t] for t in u)

    one = (0, 0, 0)
    lifts = set()
    coboundaries = set()
    fixed, killed, fixed_killed = 0, 0, 0
    for u in product(f, repeat=3):
        x, y, z = u
        inv = (a[neg[x]][m[z][y]], neg[y], neg[z])
        check(mul(inv, u) == mul(u, inv) == one, "inverse")
        v = beta(u)
        check(beta(beta(v)) == u, "field order")
        if mul(mul(u, v), beta(v)) == one:
            lifts.add(u)
        coboundaries.add(mul(inv, v))
        w = mul(mul(u, u), u)
        check(w == (m[twist[z]][m[z][z]], 0, 0), "cube")
        fixed += u == v
        killed += w == one
        fixed_killed += u == v and w == one
    check((fixed, killed, fixed_killed) == (27, 729, 9), "fixed counts")
    check(lifts == coboundaries and len(lifts) == 729, "twisted lifts")
    print("q=27 additive kernel=image", len(kernel), "fixed", fixed,
          "fixed killed", fixed_killed, "twisted lifts", len(lifts))


def orbit(group, q, ell, phase):
    """Transport e_infinity to e_0 with monomial phase of a group element."""
    points = range(q + 1)
    entries = {}
    for g in group:
        key = g[0], g[q]
        val = (phase(g, 0) - phase(g, q)) % ell
        check(entries.setdefault(key, val) == val, "pair transport")
    check(len(entries) == q * (q+1), "pair coverage")

    def compare(a):
        check(all((x + a[j, i]) % ell == 0 for (i, j), x in a.items()),
              "reversal")
        coefficients = set()
        for i, j in a:
            count = Counter((a[i, t] + a[t, j] - a[i, j]) % ell
                            for t in points if t not in (i, j))
            # Eliminate the last power by 1 + z + ... + z^(ell-1) = 0.
            coefficients.add(tuple(count[d] - count[ell-1]
                                   for d in range(ell-1)))
        check(len(coefficients) == 1, "orbital square")
        return coefficients.pop()

    changed = entries.copy()
    changed[0, q] = (changed[0, q] + 1) % ell
    reject(lambda: compare(changed), "reversal")
    return compare(entries)


def orbit_examples(field_label):
    # The field quotient on the nine points extends to the full group.
    def twist(i):
        return i % 3 if i != 8 else 0

    check(orbit(field_label, 8, 3, lambda g, i: field_label[g]) == (7, 0),
          "field coefficient")
    check(orbit(field_label, 8, 3,
                lambda g, i: field_label[g] + twist(i) - twist(g[i])) == (7, 0),
          "changed basis")

    # The sign quotient in PSL_2(5) has prime two, outside the proposition.
    identity = tuple(range(6))
    trans = (1, 2, 3, 4, 0, 5)
    s = (5, 4, 2, 3, 1, 0)
    reps = [s]
    for i in range(4):
        reps.append(compose(trans, reps[-1]))
    reps.append(identity)
    invs = [inverse(r) for r in reps]
    g5 = generated(identity, (s, trans))
    check(len(g5) == 60, "six points")

    def sign(g, i):
        a = compose(invs[g[i]], compose(g, reps[i]))
        multiplier = (a[1] - a[0]) % 5
        check(a[5] == 5 and multiplier in (1, 4), "affine sign")
        return int(multiplier == 4)

    check(orbit(g5, 5, 2, sign) == (0,), "sign coefficient")
    print("orbital square coefficients 7 (two bases) and 0 (prime two)")


def multiplicities():
    def allowed(f, j, ell):
        q = 3**f
        n = (q-1)//2
        h = q*q-q+1
        check(f % ell == h % ell == 0 and ell > 3, "field prime")
        check((q**3 + 1) % (1 + 3**j) == 0, "degree sum")
        c2 = 3**(3*f-j) * (3**j-1)**2
        check(c2 % (n*n) == 0, "free orbits")
        check((c2-4) % ell == 0, "residue")
        return True

    cases = 0
    for f in range(3, 102, 2):
        q = 3**f
        d = gcd(f, q*q-q+1)
        for ell in range(5, d+1, 2):
            if d % ell or any(ell % v == 0 for v in range(2, ell)):
                continue
            retained = []
            for j in range(1, 3*f + 1):
                try:
                    allowed(f, j, ell)
                except ValueError as error:
                    check(str(error) in {"degree sum", "free orbits", "residue"},
                          "unexpected arithmetic failure")
                else:
                    retained.append(j)
            check(retained == [3*f], "surviving multiplicity")
            cases += 1
    check(cases > 0, "empty arithmetic test")
    reject(lambda: allowed(7, 7, 7), "residue")
    reject(lambda: allowed(7, 14, 7), "degree sum")
    reject(lambda: allowed(7, 3, 7), "free orbits")
    print("odd f from 3 through 101, tested field-prime pairs", cases)


if __name__ == "__main__":
    labels = fixed_quotient()
    twisted_lifts()
    orbit_examples(labels)
    multiplicities()
    print("T02 checks passed, including invalid inputs")
