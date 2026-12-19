"""Finite cross-checks for T07. No input files, no nonstandard packages."""

from itertools import product
from math import factorial
from heapq import heappop, heappush


def require(found, target, name):
    if found != target:
        raise ValueError((name, found, target))


def rejects(test, name):
    try:
        test()
    except ValueError:
        return
    raise RuntimeError("mutation survived " + name)


def binary_bound(c):
    return max(
        1 + e * e // 4 + b * e + b * (b - 1) // 2 + int(b > 0)
        for b in range(min(c, 8 - c) + 1)
        for e in (8 - c - b,)
        if e % 2 == 0
    )


def lattice():
    bound = [binary_bound(c) for c in range(4, 9)]
    require(bound, [8, 5, 3, 2, 1], "pointwise Weyl order bounds")
    for a in range(4, 7):
        for c in range(min(a, 5), 9):
            lo = 12 - a + max(5 - c, 0)
            require(lo > binary_bound(c), True, "six quaternion exclusion")
    require([c for c in range(4, 9) if binary_bound(c) >= 8], [4], "four split")
    w = 240 * 126 * 2**5 * factorial(6)
    order = w
    powers = []
    for prime in (2, 3, 5, 7):
        v = 0
        while order % prime == 0:
            v += 1
            order //= prime
        powers.append(v)
    require((powers, order), ([14, 5, 2, 1], 1), "W(E8)")
    rejects(lambda: require(bound[0], 7, "c=4 tightened"), "c=4")
    print("W(E8)", w, "exponents", powers, "fixed-space bounds", bound)


EDGES = ((0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7))
EXPECTED = {
    6: (36, (1, 2, 2, 3, 2, 1), 1, {0: "D5", 1: "A1+A5", 2: "A1+A5",
                                      4: "A1+A5", 5: "D5"}),
    7: (63, (2, 2, 3, 4, 3, 2, 1), 0, {0: "A1+D6", 1: "A7", 5: "A1+D6",
                                         6: "E6"}),
    8: (120, (2, 3, 4, 6, 5, 4, 3, 2), 7, {0: "D8", 7: "A1+E7"}),
}


def dot(u, v):
    return (2 * sum(a * b for a, b in zip(u, v)) -
            sum(u[i] * v[j] + u[j] * v[i] for i, j in EDGES if j < len(u)))


def add(u, k, v):
    return tuple(a + k * b for a, b in zip(u, v))


def negative(u):
    return tuple(-a for a in u)


def roots(base):
    seen = set(base)
    todo = list(base)
    while todo:
        x = todo.pop()
        require(dot(x, x), 2, "root length")
        for y in base:
            z = add(x, -dot(x, y), y)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def diagram(base):
    graph = {}
    for v in base:
        vals = {w: dot(v, w) for w in base if w != v}
        require(set(vals.values()) <= {-1, 0}, True, "simple pairings")
        graph[v] = {w for w, val in vals.items() if val == -1}
    labels = []
    unused = set(base)
    while unused:
        todo = [min(unused)]
        comp = set(todo)
        while todo:
            x = todo.pop()
            todo.extend(graph[x] - comp)
            comp.update(graph[x])
        unused -= comp
        n = len(comp)
        require(sum(len(graph[v]) for v in comp), 2 * (n - 1), "tree")
        fork = [v for v in comp if len(graph[v]) >= 3]
        if not fork:
            family = "A"
        else:
            require(len(fork), 1, "one fork")
            center = fork[0]
            lengths = []
            for v in graph[center]:
                prev, steps = center, 1
                while graph[v] - {prev}:
                    prev, v = v, min(graph[v] - {prev})
                    steps += 1
                lengths.append(steps)
            arms = sorted(lengths)
            if arms == [1, 1, n - 3]:
                family = "D"
            else:
                require(arms, [1, 2, n - 4], "E arms")
                family = "E"
        labels.append(family + str(n))
    return "+".join(sorted(labels))


def root_tests():
    for n, (count, expected, node, labels) in EXPECTED.items():
        base = [tuple(int(i == j) for i in range(n)) for j in range(n)]
        absolute = roots(base)
        positive = {x for x in absolute if min(x) >= 0}
        require(positive | {negative(x) for x in positive}, absolute, "signs")
        require(len(positive), count, "positive count")
        highest = {x for x in positive if not any(add(x, 1, a) in positive for a in base)}
        require(highest, {expected}, "unique highest")
        theta = next(iter(highest))
        require([i for i, a in enumerate(base) if dot(a, theta) == 1], [node],
                "affine node")
        for x in positive - set(base):
            require(any(add(x, -1, a) in positive for a in base), True, "lowering")
        actual = {}
        for i, k in enumerate(theta):
            if k > 2:
                continue
            sub = [v for j, v in enumerate(base) if j != i]
            if k == 2:
                sub.append(negative(theta))
            fixed = {x for x in absolute if x[i] % 2 == 0}
            require(roots(sub), fixed, "even subsystem")
            actual[i] = diagram(sub)
            if k == 2:
                rejects(lambda: require(roots(sub[:-1]), fixed, "missing node"), "affine")
        require(actual, labels, "subsystem diagram")
        rejects(lambda: require(theta, add(theta, -1, base[node]), "wrong theta"), "theta")
        print("E" + str(n), count, "theta", theta, "subsystems", actual)


def multiply(P, Q):
    result = [0] * (len(P) + len(Q) - 1)
    for i, p in enumerate(P):
        for j, q in enumerate(Q):
            result[i + j] += p * q
    return result


def order_polynomial(degrees):
    values = [1]
    for degree in degrees:
        values = multiply(values, [1] * degree)
    return values


def cell_tests():
    degrees = {6: (2, 5, 6, 8, 9, 12), 7: (2, 6, 8, 10, 12, 14, 18),
               8: (2, 8, 12, 14, 18, 20, 24, 30)}
    P, sizes = [1], []
    for n in range(1, 9):
        basis = [tuple(int(i == j) for i in range(n)) for j in range(n)]
        cartan = [tuple(dot(a, b) for b in basis) for a in basis]
        start = basis[-1]
        distance = {start: 0}
        todo = [start]
        for v in todo:
            for i, row in enumerate(cartan):
                u = add(v, -v[i], row)
                if u not in distance:
                    distance[u] = distance[v] + 1
                    todo.append(u)
        layer = [0] * (max(distance.values()) + 1)
        for x in distance.values():
            layer[x] += 1
        sizes.append(len(distance))
        P = multiply(P, layer)
        if n in degrees:
            D = degrees[n]
            require(P, order_polynomial(D), "Weyl polynomial")
            rejects(lambda: require(P, order_polynomial((3, D[1] - 1) + D[2:]),
                                    "preserved degree, altered factors"), "degrees")
            print("E" + str(n), "Weyl polynomial degree", len(P) - 1, "sum", sum(P))
    print("parabolic indices", sizes)


def weighted_cells(cartan, steps):
    n = len(cartan)
    identity = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    distance = {identity: 0}
    pending = [(0, identity)]
    while pending:
        d, w = heappop(pending)
        if distance[w] != d:
            continue
        for step in steps:
            v = w
            for i in step:
                v = tuple(add(row, -row[i], cartan[i]) for row in v)
            length = d + len(step)
            if v not in distance or length < distance[v]:
                distance[v] = length
                heappush(pending, (length, v))
    count = [0] * (max(distance.values()) + 1)
    for d in distance.values():
        count[d] += 1
    return count


def factor(degree, sign=1):
    return [-sign] + [0] * (degree - 1) + [1]


def factors(*degrees):
    P = [1]
    for d in degrees:
        P = multiply(P, factor(abs(d), 1 if d > 0 else -1))
    return P


def folded_cells():
    basis = [tuple(int(i == j) for j in range(6)) for i in range(6)]
    E6 = [tuple(dot(a, b) for b in basis) for a in basis]
    F4 = ((2, -1, 0, 0), (-1, 2, -2, 0), (0, -1, 2, -1), (0, 0, -1, 2))
    B4 = ((2, -1, 0, 0), (-1, 2, -1, 0), (0, -1, 2, -2), (0, 0, -1, 2))
    D4 = ((2, 0, -1, 0), (0, 2, -1, 0), (-1, -1, 2, -1), (0, 0, -1, 2))
    split = ((0,), (1,), (2,), (3,))
    triality = multiply(factors(2, 6), [1, 0, 0, 0, 1, 0, 0, 0, 1])
    data = (
        ("2E6", E6, ((0, 5), (2, 4), (3,), (1,)), (2, 2, 1, 1),
         factors(2, -5, 6, 8, -9, 12)),
        ("F4", F4, split, (1,) * 4, factors(2, 6, 8, 12)),
        ("B4", B4, split, (1,) * 4, factors(2, 4, 6, 8)),
        ("3D4", D4, ((0, 1, 3), (2,)), (3, 1), triality),
    )
    for name, cartan, steps, torus, target in data:
        P = weighted_cells(cartan, steps)
        require(multiply(factors(*torus), P), target, name)
        if name == "B4":
            stab = weighted_cells(cartan, ((0,), (2,), (3,)))
            require(multiply(stab, multiply([1, 0, 1, 0, 1], [1] * 8)), P, "B4 centers")
        if name == "2E6":
            rejects(lambda: require(multiply(factors(*torus), P), factors(2, 5, 6, 8, 9, 12),
                                    "missing fold"), "twisted signs")
        print(name, "cell degree", len(P) - 1, "sum", sum(P))


# Quaternion units are (-1)^s i^a j^b encoded by bits (s,a,b).
def qmul(x, y):
    s, a, b = x >> 2, x >> 1 & 1, x & 1
    t, c, d = y >> 2, y >> 1 & 1, y & 1
    return ((s ^ t ^ (a & c) ^ (b & d) ^ (b & c)) << 2) | ((a ^ c) << 1) | (b ^ d)


def exchange():
    identity = tuple(range(16))

    def compose(x, y):
        return tuple(x[j] for j in y)

    def inverse(x):
        return tuple(x.index(i) for i in identity)

    def mul(*args):
        value = identity
        for x in args:
            value = compose(value, x)
        return value

    def first(v):
        return tuple(qmul(v, i) if i < 8 else i for i in identity)

    def conj(x, u):
        return mul(inverse(u), x, u)

    s = tuple(i ^ 8 for i in identity)
    x, y = first(2), first(1)
    sx, sy, sxy = (conj(s, u) for u in (x, y, mul(x, y)))
    z = mul(inverse(x), inverse(y), x, y)
    require(z, first(4), "quaternion commutator")
    letters = [s, sx, sy, sxy, z]
    for letter in letters:
        require((letter != identity, mul(letter, letter)), (True, identity), "involution")
    relator = [sx, s, sy, s, s, sxy, z]
    require(mul(*relator), identity, "odd relation")
    # The two consecutive s can be deleted, but deleting only one fails.
    rejects(lambda: require(mul(*(relator[:3] + relator[4:])), identity, "deletion"),
            "one letter deleted")
    rejects(lambda: require(mul(sx, s, sy, s, s, conj(s, mul(y, x)), z), identity, "yx"),
            "reversed quaternion product")
    seen = {identity}
    queue = [identity]
    while queue:
        elt = queue.pop()
        for generator in letters:
            v = compose(elt, generator)
            if v not in seen:
                seen.add(v)
                queue.append(v)
    require(len(seen) & (len(seen) - 1), 0, "2-group")
    print("exchange", len(letters), "involutions", len(relator), "letters", len(seen),
          "elements in the generated group")


# Symplectic and unitary line radicals in the Witt basis of Lower L5.
def form_test(p, unitary):
    nonsquare = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    one, zero = (1, 0), (0, 0)

    def plus(*args):
        return tuple(sum(col) % p for col in zip(*args))

    def times(x, y):
        a, b = x
        c, d = y
        return ((a * c + b * d * nonsquare) % p, (a * d + b * c) % p)

    def scale(t, x):
        return (t * x[0] % p, t * x[1] % p)

    def star(x):
        return (x[0], -x[1] % p)

    def matrix_mul(x, y):
        return [[plus(*(times(a, b) for a, b in zip(row, col)))
                 for col in zip(*y)] for row in x]

    eps = 1 if unitary else -1
    H = [[one]] if unitary else [[zero, one], [scale(-1, one), zero]]
    dim = len(H)
    space = list(product(range(p), repeat=2))
    vectors = [[v] if unitary else [(v[0], 0), (v[1], 0)] for v in space]
    J = [[zero] * (dim + 2) for _ in range(dim + 2)]
    J[0][-1], J[-1][0] = one, scale(eps, one)
    for i in range(dim):
        J[1 + i][1:-1] = H[i]

    def mat(v, sign):
        r = matrix_mul([[star(x) for x in v]], H)[0]
        z = scale(-eps * pow(2, -1, p), plus(*(times(a, b) for a, b in zip(r, v))))
        M = [[one if i == j else zero for j in range(dim + 2)] for i in range(dim + 2)]
        M[0][1:-1] = [scale(sign, a) for a in r]
        for i, a in enumerate(v):
            M[1 + i][-1] = a
        M[0][-1] = z
        adjoint = [[star(t) for t in col] for col in zip(*M)]
        require(matrix_mul(matrix_mul(adjoint, J), M), J, "preserved Witt form")
        return M

    matrices = [mat(v, -eps) for v in vectors]
    rejects(lambda: mat(vectors[1], eps), "incorrect sign")
    for i, M in enumerate(matrices):
        values = set()
        for N in matrices:
            upper = matrix_mul(M, N)[0][-1]
            reverse = matrix_mul(N, M)[0][-1]
            values.add(plus(upper, scale(-1, reverse)))
        require(len(values), p if i else 1, "nondegenerate commutator")
    return len(matrices)


# The finite row changes in Lower L2 and the smallest fixed dimensions in L4.
LOW = {"A": {3: (11, 15), 5: (9, 13), 7: (9, 13)},
       "C": {3: (18, 22), 5: (12, 16), 7: (10, 14)},
       "O": {3: (19, 27), 5: (17, 25), 7: (17, 25)}}


def dim_bounds(family, q):
    return LOW[family][min(q, 7)]


def transfer(family, q):
    yield family, q, 1
    yield family, q * q, 1
    if q in (9, 25, 49):
        yield family, {9: 3, 25: 5, 49: 7}[q], 2
    if family in "CO":
        yield "A", q, 1
    if family == "A":
        yield "O", q, 2
        yield "C", q, 2


def thresholds():
    checks = 0
    for family in LOW:
        a = 4 if family == "O" else 2
        for q in (3, 5, 7, 9, 25, 49):
            d0, d1 = dim_bounds(family, q)
            require(d1 - 2 * a, d0, "nested supports")
            for target, ambient, factor in transfer(family, q):
                for start, end in zip((d0, d1), dim_bounds(target, ambient)):
                    require(factor * start >= end, True, "target threshold")
                    checks += 1
            rejects(lambda: require(d1 - 1 - 2 * a >= d0, True, "short residual"),
                    "one dimension lower")
    # Enumerate the family and parameter patterns at the smallest available degree.
    fixed = {}
    for host in LOW:
        for q in (3, 5, 7, 9, 25, 49):
            n = dim_bounds(host, q)[1]
            cases = [(host, q, 2), (host, q**2, 2)]
            if q in (9, 25, 49):
                cases.append((host, {9: 3, 25: 5, 49: 7}[q], 1))
            if host in "CO":
                cases.append(("A", q, 2))
            if host == "A":
                cases.extend([("C", q, 1), ("O", q, 1)])
            for family, k, denom in cases:
                h = (n + denom - 1) // denom
                if family == "C":
                    h += h % 2
                key = family + ("3" if k == 3 else "*")
                fixed[key] = min(fixed.get(key, h), h)
    require(fixed, {"A3": 8, "A*": 7, "C3": 12, "C*": 8, "O3": 14, "O*": 13},
            "fixed minima")
    print("threshold comparisons", checks, "fixed minima", sorted(fixed.items()))


if __name__ == "__main__":
    lattice()
    root_tests()
    cell_tests()
    folded_cells()
    exchange()
    for p in (3, 5):
        print("line radical at", p, "symplectic and unitary representatives",
              form_test(p, False), form_test(p, True))
    thresholds()
    print("positive and mutation tests passed")
