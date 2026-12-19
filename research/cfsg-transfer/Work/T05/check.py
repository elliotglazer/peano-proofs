"""Supplementary checks of the finite-field identities in strong-closure.tex.

The paper proves the identities for every required field. This program
uses prime-basis enumeration to check the delicate small instances.
Run with Python 3.10 or later. No external data or packages are used.
"""

from functools import reduce
from itertools import product
from operator import xor
from sys import argv


def require(value, message):
    if not value:
        raise ValueError(message)


class Field:
    """Binary field elements in the polynomial basis, low coefficient first."""

    def __init__(self, degree, modulus):
        self.n = degree
        self.q = 1 << degree
        self.elements = range(self.q)
        self.nonzero = range(1, self.q)
        self.basis = tuple(1 << i for i in range(degree))

        def mul(x, y):
            result = 0
            while y:
                if y & 1:
                    result ^= x
                x <<= 1
                if x & self.q:
                    x ^= modulus
                y >>= 1
            return result

        self.table = [[mul(x, y) for y in self.elements] for x in self.elements]
        self.powers = [[1] for x in self.elements]
        for x in self.elements:
            for j in range(2 * self.q):
                self.powers[x].append(self(x, self.powers[x][-1]))
            if x:
                require(sorted(self.table[x]) == list(self.elements), "field division")
        self.trace = [reduce(xor, (self.power(x, k) for k in self.basis))
                      for x in self.elements]
        require(set(self.trace) == {0, 1}, "absolute trace")

    def __call__(self, x, y):
        return self.table[x][y]

    def power(self, x, e):
        return self.powers[x][e] if e >= 0 else self.powers[x][e % (self.q - 1)]


def pairings(fault):
    """Section 2.5. Enumerate all 512 binary forms before applying weights."""
    f = Field(3, 0b1011)
    basis_pairs = list(product(f.basis, repeat=2))

    def form(mask, x, v):
        return sum((mask >> i) & 1 for i, (a, b) in enumerate(basis_pairs)
                   if x & a and v & b) & 1

    def invariant(mask):
        return all(form(mask, x, v) == form(mask, f(2, x), f(f.power(2, 5), v))
                   for x, v in basis_pairs)

    def bracket(u, w):
        return f(u, f.power(w, 4)) ^ f(w, f.power(u, 4))

    def jacobi(mask):
        return all(not (form(mask, x, bracket(u, w))
                        ^ form(mask, u, bracket(w, x))
                        ^ form(mask, w, bracket(x, u)))
                   for x, u, w in product(f.elements, repeat=3))

    def from_trace(c):
        return sum(f.trace[f(c, f(f.power(x, 2), v))] << i
                   for i, (x, v) in enumerate(basis_pairs))

    fixed = {b for b in range(512) if invariant(b)}
    allowed = {b for b in fixed if jacobi(b)}
    predicted = {from_trace(c) for c in f.elements if f.trace[c] == 0}
    if fault == "jacobi":
        predicted.add(from_trace(1))
    require(len(fixed) == 8 and fixed == {from_trace(c) for c in f.elements},
            "torus weights")
    require(len(allowed) == 4 and allowed == predicted, "trace-zero pairing")
    require(from_trace(1) in fixed - allowed, "nonzero trace control")
    print("2.5    512 binary forms, 8 torus invariant, 4 satisfy Jacobi")


def add(u, v):
    return tuple(x ^ y for x, y in zip(u, v, strict=True))


def planes(fault):
    """Sections 8.4 and 8.5. Directly test the quadratic form on 64 vectors."""
    f = Field(2, 0b111)
    vectors = list(product(f.elements, f.elements, range(2), range(2)))
    y, z = (0, 0, 1, 0), (0, 0, 0, 1)

    def square(v):
        d, e, a, b = v
        return f(1 ^ a, d) ^ f(1 ^ b, e) ^ f.power(f(d, e), 2)

    def polar(v, w):
        return square(add(v, w)) ^ square(v) ^ square(w)

    axes, spaces = {}, {}
    for t in f.nonzero:
        scalar = f.power(t, -1)
        radical = {v for v in vectors
                   if all(not f.trace[f(scalar, polar(v, w))] for w in vectors)}
        first, second = (0, t, 1, 0), (t, 0, 0, 1)
        axes[t] = (first, second)
        spaces[t] = {(0, 0, 0, 0), first, second, add(first, second)}
        require(spaces[t] == radical, "unitary trace radical")
    require(len({reduce(add, trip) for trip in product(*spaces.values())}) == 64,
            "sum of three planes")
    require(reduce(add, (pair[0] for pair in axes.values())) == y, "first axis sum")
    require(reduce(add, (pair[1] for pair in axes.values())) == z, "second axis sum")

    def shear(v, c, flip):
        d, e, a, b = v if not flip else (v[1], v[0], v[3], v[2])
        r = f(c, f.power(d, -1)) if d else 0
        a ^= f.power(r, 2) ^ r
        e ^= f.power(f(c, d), 2)
        if fault != "shear":
            e ^= f(b, c)
        return (d, e, a, b) if not flip else (e, d, b, a)

    operators = {}
    for c, flip in product(f.nonzero, range(2)):
        op = {v: shear(v, c, flip) for v in vectors}
        require(all(op[op[v]] == v and square(v) == square(op[v]) for v in vectors),
                "unitary shear isometry")
        require(all(op[add(v, w)] == add(op[v], op[w])
                    for v, w in product(vectors, repeat=2)), "linearity of shears")
        for t, pair in axes.items():
            first, second = pair[flip], pair[1 - flip]
            expected = second if c == t else add(first, second)
            require(op[first] == first and op[second] == expected,
                    "unitary shear support")
        operators[c, flip] = op

    cycles = {}
    for t in f.nonzero:
        c, d = sorted(set(f.nonzero) - {t})
        u, v = operators[c, 0], operators[d, 1]
        cycle = {w: u[v[u[v[w]]]] for w in vectors}
        require(all(cycle[cycle[cycle[w]]] == w for w in vectors), "cycle order")
        require(all((cycle[w] != w) == (s == t) for s, pair in axes.items()
                    for w in pair), "cycle support")
        cycles[t] = cycle
    products = set()
    for exponents in product(range(3), repeat=3):
        images = list(vectors)
        for t, exponent in enumerate(exponents, 1):
            for _ in range(exponent):
                images = [cycles[t][w] for w in images]
        products.add(tuple(images))
    require(len(products) == 27, "independent cycles")
    print("8.4-5  64 vectors, 3 radical planes, 6 shears, 27 products of cycles")


def radical_tests(fault):
    """Section 9.5. Enumerate the 15 nonzero binary subspaces of F_8."""
    f = Field(3, 0b1011)
    theta, phi = 4, 2
    power = f.power

    def g(z):
        return power(z, theta) ^ power(z, phi)

    def square(v, delta):
        x, d, z = v
        return power(x, 1 + theta) ^ power(f(d, x), phi) ^ f(d, delta ^ z)

    def polar(v, w):
        return square(add(v, w), 0) ^ square(v, 0) ^ square(w, 0)

    count = signed = 0
    subspaces = []
    for mask in range(3, 256, 2):
        w = tuple(z for z in f.elements if mask & (1 << z))
        if all(x ^ y in w for x, y in product(w, repeat=2)):
            subspaces.append(w)
    require(len(subspaces) == 15, "number of subspaces")
    for w in subspaces:
        w0 = [z for z in w if all(not f.trace[f(g(z), u)] for u in w)]
        vectors = list(product(f.elements, f.elements, w))
        probes = ([(b, 0, 0) for b in f.basis] + [(0, b, 0) for b in f.basis]
                  + [(0, 0, z) for z in w])
        for lam in f.nonzero:
            actual = {v for v in vectors
                      if all(not f.trace[f(lam, polar(v, u))] for u in probes)}
            a = power(lam, 1 - theta) if fault != "radical" else lam
            predicted = {(f(a, z), f(power(a, 1 + theta), g(z)), z) for z in w0}
            require(actual == predicted, "Suzuki trace radical")
            count += 1
            for delta, v in product(f.elements, actual):
                z = v[-1]
                require(f(lam, square(v, delta)) ==
                        (f(power(z, phi), power(z, 4)) ^ f(delta, g(z))),
                        "normalized radical square")
        for delta in f.elements:
            values = [square(v, delta) for v in vectors]
            sums = {sum(1 - 2 * f.trace[f(lam, x)] for x in values)
                    for lam in f.nonzero}
            require(len(sums) == 1, "constancy of signs")
            total = sums.pop()
            require(total * total in {0, len(vectors) * len(w0)}, "size of signs")
            require(len(vectors) + 7 * total == 8 * values.count(0), "zero count")
            signed += 1
    print(f"9.5    15 subspaces, {count} radicals, {signed} sign and zero counts")


def degrees(fault):
    """Section 6.5. Verify polynomial identities of degree at most seven."""
    for n in range(2, 10):
        q = 1 << n
        unitary = q**4 * (q**3 - q**2 + 1)
        if fault == "degree":
            unitary = q**4 * (q**2 - q + 1)
        for k, row in enumerate((q**3, q**3 * (q**2 - q + 1), unitary), 1):
            points = q**k + 1
            d = points * (1 + (q - 1) * (points - 1))
            require(d - 1 == row, "fixed-set degree")
            require(d - points == q**k * points * (q - 1), "complementary degree")
        p = q
        require((p**3 + 1) * (p + 1 + (p - 1) * p**3) ==
                (p + 1) * (1 + p**4 * (p**2 - 2*p + 2)), "moving label degree")
    print("6.4-5  7 degree identities at 8 distinct arguments")


def weights():
    """Check the exponent calculations over a range of odd field degrees."""
    for n in range(3, 64, 2):
        q, m = 2 ** n, (n + 1) // 2
        theta = 2 ** m
        torus = q - 1
        digits = {1 << i for i in range(n)}
        pairs = list(product(range(n), repeat=2))
        mixed = {(j, h) for j, h in pairs
                 if ((1 << j) + (1 + theta) * (1 << h)) % torus == 1 + theta}
        require(mixed == {(m - 1, m - 1)}, "mixed weight")
        alternating = {(j, h) for j, h in pairs if j < h
                       and ((1 + theta) * ((1 << j) + (1 << h))) % torus in digits}
        require(bool(alternating) == (n == 3), "alternating weight")
        invariant = {(j, h) for j, h in pairs
                     if ((1 << j) + (1 + theta) * (1 << h)) % torus == 0}
        require(len(invariant) == (3 if n == 3 else 0), "central weight")
        s = q * q
        require(q * (q - 1) * s * (s + 1) % (s + q - 1), "incidence denominator")
    print("2.5/9  31 odd field degrees from 3 through 63, weights and multiplicities")


if __name__ == "__main__":
    if argv[1:] and argv[1:] not in (["jacobi"], ["degree"], ["shear"], ["radical"]):
        raise SystemExit("usage: python check.py [jacobi|degree|shear|radical]")
    fault = argv[1] if len(argv) == 2 else None
    try:
        pairings(fault)
        degrees(fault)
        planes(fault)
        radical_tests(fault)
        weights()
    except ValueError as error:
        raise SystemExit(f"REJECTED: {error}")
    require(fault is None, "fault was not detected")
    print("PASS")
