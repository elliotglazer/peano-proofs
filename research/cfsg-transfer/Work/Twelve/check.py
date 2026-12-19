"""Small local checks for Exclusion.md. Standard library, Python 3.10+."""
from itertools import permutations, product


def require(test, reason):
    if not test:
        raise ValueError(reason)


class Group:
    """Use explicit multiplication tables after constructing the examples."""

    def __init__(self, labels, multiply):
        self.index = {x: i for i, x in enumerate(labels)}
        self.all = set(self.index.values())
        require(len(self.all) == len(labels), "duplicate label")
        self.tab = matrix = [
            [self.index[multiply(x, y)] for y in labels] for x in labels
        ]
        for a, row in enumerate(matrix):
            require(row[0] == a and matrix[0][a] == a, "identity")
            require(set(row) == self.all, "row permutation")
            require({r[a] for r in matrix} == self.all, "column permutation")
            for b in self.all:
                require(matrix[row[b]] == [row[x] for x in matrix[b]], "associativity")
        self.inv = [row.index(0) for row in matrix]
        self.involutions = {x for x in self.all if x and matrix[x][x] == 0}

    def mul(self, *args):
        value = 0
        for x in args:
            value = self.tab[value][x]
        return value

    def conjugate(self, x, y):
        return self.mul(self.inv[y], x, y)

    def comm(self, x, y):
        return self.mul(self.inv[x], self.conjugate(x, y))

    def orbit(self, x, subgroup):
        return {self.conjugate(x, g) for g in subgroup}

    def centralizer(self, subset, subgroup):
        return {x for x in subgroup if all(self.comm(x, y) == 0 for y in subset)}

    def generated(self, generators):
        step = set(generators)
        seen, queue = {0}, [0]
        for x in queue:
            for g in step:
                y = self.tab[x][g]
                if y not in seen:
                    seen.add(y)
                    queue.append(y)
        return seen

    def coset(self, x, subgroup):
        return {self.tab[x][u] for u in subgroup}

    def involution_power(self, x):
        value = x
        for _ in range(len(self.all)):
            if value == 0:
                return None
            if value in self.involutions:
                return value
            value = self.tab[value][x]
        raise ValueError("order exceeds group size")


# Quaternion labels 0,1,2,3 are 1,i,j,k. Bit 4 changes sign.
def quaternion(x, y):
    a, b = x & 3, y & 3
    minus = a != 0 and b != 0 and (a == b or (b - a) % 3 == 2)
    return x ^ y ^ (4 if minus else 0)


S3 = list(permutations((1, 2, 3)))
identity = S3[0]


def compose(p, r):
    return tuple(p[x - 1] for x in r)


def act(p, x):
    return p[x - 1] if x else 0


def qact(p, x):
    # Odd permutations negate all three imaginary units.
    if not x & 3:
        return x
    parity = sum(a > b for i, a in enumerate(p) for b in p[i + 1:]) % 2
    return (x & 4) ^ (4 * parity) ^ act(p, x & 3)


def c_product(lhs, rhs):
    a, b, p = lhs
    c, d, r = rhs
    u = quaternion(a, qact(p, c))
    v = quaternion(b, qact(p, d))
    # Quotient by the simultaneous central sign.
    return u ^ (v & 4), v & 3, compose(p, r)


def other_product(lhs, rhs):
    # A separate example C2 x (V semidirect S3).
    s, v, p = lhs
    t, w, r = rhs
    return s ^ t, v ^ act(p, w), compose(p, r)


def check_marks(c, z, q, n, v, w, delta):
    require(len({z[0], z[1], z[2]}) == 3 and set(z) == v - {0},
            "four labels")
    require(all(x in c.involutions for x in w), "basis involutions")
    for i, j, k in permutations(range(3)):
        require(c.comm(w[i], w[j]) == z[k], "commutator rule")
    require(c.generated(list(v) + list(w)) == n, "generate N")
    require(delta == c.mul(*w) and delta in q, "delta product")
    require(c.orbit(delta, n) == c.coset(delta, v), "delta orbit")
    squares = []
    for mask in range(8):
        x = c.mul(*(w[i] for i in range(3) if mask >> i & 1))
        values = {c.mul(u, u) for u in c.coset(x, v)}
        expected = 0 if mask.bit_count() != 2 else z[(7 - mask).bit_length() - 1]
        require(values == {expected}, "square on a coset")
        squares.append(expected == 0)
    return [i for i, flag in enumerate(squares) if flag]


def check_classes(group, central, other):
    require(not central & other, "classes overlap")
    require(central | other == group.involutions, "involution partition")
    require(all(group.orbit(x, group.all) <= part
                for part in (central, other) for x in part), "conjugacy")


def rejected(expected, checker, *args):
    try:
        checker(*args)
    except ValueError as exc:
        require(str(exc) == expected, "wrong negative result")
        print("rejected:", expected)
    else:
        raise ValueError("accepted mutation")


def main():
    c = Group(list(product(range(8), range(4), S3)), c_product)
    q = {i for (a, b, p), i in c.index.items() if p == identity}
    label = lambda a, b: c.index[a, b, identity]
    z0, z2 = label(4, 0), label(1, 1)
    z = (z0, c.mul(z0, z2), z2)
    v = {0, *z}
    n = c.centralizer(v, c.all)
    w0 = label(2, 2)
    w1 = c.index[0, 0, (1, 3, 2)]
    w2 = c.mul(w1, label(1, 0))
    w = (w0, w1, w2)
    delta = c.mul(*w)
    a = c.generated([*v, w0])
    t = c.generated(q | n)
    require([len(x) for x in (c.all, q, n, t, a)] == [192, 32, 32, 64, 8],
            "local orders")
    require(c.centralizer(q, q) == {0, z0}, "extraspecial center")
    require({c.comm(x, y) for x in q for y in q} == {0, z0}, "derived")
    require(c.centralizer(a, q) == a and a - {0} <= c.involutions, "A")
    require(all(c.orbit(x, c.all) <= a for x in a), "A normal")
    require(len({tuple(min(c.conjugate(x, g), c.mul(c.conjugate(x, g), z0))
                       for x in sorted(a)) for g in c.all}) == 6, "action")
    x3 = c.index[0, 0, (2, 3, 1)]
    require(c.centralizer({x3}, q) == {0, z0}, "three action")
    marks = (c, z, q, n, v, w, delta)
    zeros = check_marks(*marks)
    print("C Q N T A:", len(c.all), len(q), len(n), len(t), len(a))
    print("zero-square masks:", *zeros)

    p = c.centralizer({delta}, c.all)
    f = c.generated([*v, delta])
    require(len(p) == 16 and p <= q and p & n == f, "P and F")
    require({c.comm(x, y) for x in p for y in p} == {0, z0}, "P derived")
    require(c.orbit(z2, c.all) == a - {0, z0}, "six orbit")
    central = (a - {0}) | (c.involutions - q)
    other = c.orbit(delta, c.all)
    check_classes(c, central, other)
    require((len(central), len(other)) == (31, 12), "class sizes")
    require(c.involutions & (t - q) == c.coset(w1, v) | c.coset(w2, v),
            "outside the core")
    print("C class intersections:", len(central), len(other))
    print("P P' F:", len(p), 2, len(f))

    seeds = {(u, b) for u in c.coset(w1, v) for b in c.coset(w2, v)}
    seeds |= {(b, u) for u, b in seeds}
    pairs = {(c.conjugate(u, g), c.conjugate(b, g))
             for u, b in seeds for g in c.all}
    exact = {(u, b) for u in central for b in central if c.mul(u, b, u, b) == z0}
    require(len(seeds) == 32 and len(pairs) == 96 and pairs <= exact,
            "square count")
    at_z = sum(c.involution_power(c.mul(u, b)) == z0
               for u in central for b in other)
    require(at_z == 240 and at_z <= (len(central)-1)*len(other), "mixed at z")
    print("ordered central pairs with square z, constructed and total:",
          len(pairs), len(exact))
    print("mixed assigned to z in this example:", at_z)

    j = Group(list(product(range(2), range(4), S3)), other_product)
    d = j.index[1, 0, identity]
    j_v = {j.index[0, u, identity] for u in range(4)}
    j_z = j_v - {0}
    j_d = j.involutions - j_z
    check_classes(j, j_z, j_d)
    at_d = {(u, b) for u in j_z for b in j_d if j.involution_power(j.mul(u, b)) == d}
    require(at_d == {(u, j.mul(u, d)) for u in j_z}, "mixed at delta")
    print("I example order and mixed assigned to delta:", len(j.all), len(at_d))

    lo = len(pairs) + 1
    ratio = len(c.all) // len(j.all)
    hi = (len(central)-1)*len(other)//ratio + len(at_d)
    require((lo, hi) == (97, 93) and lo > hi, "incompatible bounds")
    print("proof lower and upper bounds:", lo, hi)

    rejected("commutator rule", check_marks, c, z, q, n, v, (w0,w1,w1), delta)
    rejected("delta product", check_marks, c, z, q, n, v, w, w0)
    rejected("involution partition", check_classes, c, central - {z0}, other)
    rejected("classes overlap", check_classes, j, j_z | {d}, j_d)
    print("all checks passed")


if __name__ == "__main__":
    main()
