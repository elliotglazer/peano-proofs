"""Small independent checks for T25. Run python -B -X utf8 checks.py."""
from itertools import combinations, product
from math import comb


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def quadratic():
    # All pairs of a linear F3^2 -> F3^2 map and a scalar quadratic.
    def holds(coeffs, points):
        a, b, c, d, f, g, h = coeffs
        for x, y in points:
            t = f*x*x + g*x*y + h*y*y
            if (a*x + b*y + t*x) % 3 or (c*x + d*y + t*y) % 3:
                return False
        return True

    points = list(product(range(3), repeat=2))
    solutions = [a for a in product(range(3), repeat=7) if holds(a, points)]
    require(solutions == [(0,)*7], "plane identity")
    # Testing only the two basis vectors would admit this nonzero solution.
    bad = (2, 0, 0, 2, 1, 0, 1)
    require(holds(bad, [(1, 0), (0, 1)]) and not holds(bad, points),
            "incomplete quadratic test")
    print("P2 2187 coefficient tuples, one zero solution, basis-only test rejected")


def incidence():
    def hyperplanes(rank):
        lines = [x for x in product(range(3), repeat=rank)
                 if any(x) and next(a for a in x if a) == 1]
        return [{j for j, v in enumerate(lines)
                 if sum(a*b for a, b in zip(x, v)) % 3 == 0}
                for x in lines]

    h = hyperplanes(4)
    triples = list(combinations(h, 3))
    require(len(h) == 40 and len(triples) == comb(40, 3), "operator size")
    require(min(len(x & y) for x, y in combinations(h, 2)) == 4, "pair")
    require(min(len(x & y & z) for x, y, z in triples) == 1, "triple")
    require(any(not (x & y & z) for x, y, z in combinations(hyperplanes(3), 3)),
            "rank-three negative control")
    print("Soluble 40 hyperplanes, 9880 triples, rank-three empty intersection detected")


def orbit_differences():
    # Coordinates in C_9^I with order-3 central vectors identified, so that
    # every unit lift has order 9 whereas any coordinate difference has order 3.
    def act(v, perm):
        out = [0]*len(v)
        for i, j in enumerate(perm):
            out[j] = v[i]
        return tuple(out)

    def trivial(v):
        return all(x % 3 == 0 for x in v) and sum(v) % 9 == 0

    def equal(v, w):
        return trivial(tuple(x-y for x, y in zip(v, w)))

    def check(e, r):
        n = len(e)
        w = tuple(int(i == 0) for i in range(n))
        d = tuple(y-x for x, y in zip(w, act(w, r)))
        v = tuple(x+y+z for x, y, z in zip(d, act(d, e), act(act(d, e), e)))
        require(not trivial(tuple(3*x for x in w)), "central kernel omitted")
        require(trivial(tuple(3*x for x in d)), "difference not killed")
        require(not trivial(v) and trivial(tuple(3*x for x in v)), "norm order")
        require(equal(v, act(v, e)), "norm not fixed")
        require(not equal(v, act(v, r)), "no moving witness")
        return sum(x % 3 != 0 for x in v)

    # Three blocks moved by e. The three conjugates of r flip pairs,
    # with one relation, so the action of e on their group is irreducible.
    a = check((2, 3, 4, 5, 0, 1), (1, 0, 3, 2, 4, 5))
    # E fixes the first point and cycles the rest of a regular four.
    b = check((0, 2, 3, 1), (1, 0, 3, 2))
    require((a, b) == (6, 3), "support")
    try:
        check((0, 1, 2, 3), (1, 0, 3, 2))
    except AssertionError as err:
        require(str(err) == "norm order", "wrong negative control")
    else:
        raise AssertionError("trivial action should lose the witness")
    print("F1-F2 central lifts of order 9, supports 6 and 3, trivial action rejected")


def cyclic_norms(p):
    # In F_p[C_p], truncate the regular module by (e-1)^i for every i.
    # These modules test both terms in P3 with dependent central lines.
    def shifted(v):
        return v[-1:] + v[:-1]

    def diff(v):
        return tuple((y-x) % p for x, y in zip(v, shifted(v)))

    def fixed(module, relations):
        return sum(diff(v) in relations for v in module) // len(relations)

    g = set(product(range(p), repeat=p))
    zero = {(0,)*p}
    sub = g
    bounds = []
    for j in range(p+1):
        require(len(sub) == p**(p-j), "unexpected power of shift")
        count = fixed(sub, zero)*fixed(g, sub)
        require(count <= p*p, "fixed dimension exceeds two")
        bounds.append(count)
        sub = {diff(v) for v in sub}
    require(max(bounds) == p*p, "two-dimensional extreme missing")
    return bounds


def ranks():
    survivors = []
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a in range(1, 21):
            k = p**a
            loss = 5 if (p, a) == (3, 2) else 2*k//p
            if k - loss - 1 <= a:
                survivors.append((p, a))
    require(survivors == [(3, 1)], "permutation criterion")
    require(9-6-1 == 2 and 9-5-1 > 2, "sharp exceptional comparison")
    print("P3 fixed orders p=3", cyclic_norms(3), "p=5", cyclic_norms(5))
    print("P4 140 rank cases, survivors", survivors, "coarse k=9 bound insufficient")


if __name__ == "__main__":
    quadratic()
    incidence()
    orbit_differences()
    ranks()
