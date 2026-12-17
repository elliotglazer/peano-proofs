"""HM-C01. Exact finite Fourier tests, no nonstdlib input."""
from collections import Counter
from itertools import chain, combinations, permutations, product
from math import factorial, prod


def require(test, description):
    if not test:
        raise AssertionError(description)


# Uniform phase i^p, then nonnegative integer multiplicity per Z/4 frequency.
def mul(x, y):
    p, a = x
    q, b = y
    out = Counter()
    for u, r in a.items():
        for v, s in b.items():
            out[tuple((i + j) % 4 for i, j in zip(u, v))] += r * s
    return (p + q) % 4, out


def many(xs):
    seq = iter(xs)
    result = next(seq)
    for x in seq:
        result = mul(result, x)
    return result


def conj(x):
    return -x[0] % 4, Counter({tuple(-i % 4 for i in u): r for u, r in x[1].items()})


def joint(inputs):
    # M on role-invariants for a sum-zero joining.
    p = sum(x[0] for x in inputs) % 4
    common = set.intersection(*(set(x[1]) for x in inputs))
    return p, Counter({tuple(-i % 4 for i in k): prod(x[1][k] for x in inputs)
                       for k in common})


def scaled(x, c):
    return x[0], Counter({u: c * r for u, r in x[1].items()})


def check(w, m):
    names = range(w)
    probes = range(4)
    roles = range(m)
    col = range(1, m - 1)
    width = 1 + len(probes) * len(col)

    def vec(t, slots):
        return tuple(slots.get(i, 0) % 4 if a == t else 0
                     for a in names for i in range(width))

    def index(i, r):
        return 1 + i * len(col) + r - 1

    def one(i, j, r):
        # A_{r,i} at transverse role j. Sum of phases zero along either axis.
        n = j + 1 if j + 1 < m else -m * (m - 1) // 2
        vals = [1] + [(i + 1) * b for b in col]
        if r == 0:
            slots = {0: 1}
        elif r in col:
            slots = {index(i, r): 1}
        else:
            slots = {0: -1, **{index(i, b): -1 for b in col}}
        phase = (vals[r] if r + 1 < m else -sum(vals)) * n
        return phase % 4, Counter(vec(t, slots) for t in names)

    def permute(k, perm, slots):
        return tuple(k[width * (perm[t] if r in slots else t) + r]
                     for t in names for r in range(width))

    def orbit(k):
        return frozenset(permute(k, p, range(width)) for p in permutations(names))

    def weight(x):
        require(all(d == 1 for d in x[1].values()), "unexpected multiplicity")
        require(all(orbit(k).issubset(x[1]) for k in x[1]), "split orbit")
        return len(x[1])

    def forget(x, i):
        return x[0], Counter({u: z for u, z in x[1].items() if all(
            u[width * t + index(i, r)] == 0 for t in names for r in col)})

    def h(i, j):
        return one(i, j, 1)

    def k(i, j):
        return many(one(i, j, r) for r in range(2, m))

    def xy(i, b, j):
        return mul(h(i, j), conj(h(b, j))), mul(conj(k(i, j)), k(b, j))

    def common(i, b, j):
        x, y = xy(i, b, j)
        require(x[0] == y[0], "wrong common phase")
        return x[0], x[1] & y[1]

    for i, j in product(probes, roles):
        f = one(i, j, 0)
        hk = mul(h(i, j), k(i, j))
        require(forget(hk, i) == conj(f), "8.3")
        require(forget(hk, i) != f, "negative 8.3")
        require(weight(hk) == w ** (m - 1), "first site")
        for r in roles:
            inputs = [one(i, t, r) for t in roles if t != j]
            require(joint(inputs) == conj(one(i, j, r)), "7.4")
    for i, b in permutations(probes, 2):
        for l in roles:
            x, y = xy(i, b, l)
            c = common(i, b, l)
            require(weight(x) == w ** 2 and weight(y) == w ** (2 * (m - 2)),
                    "product weight")
            require(weight(c) == w and conj(c) == common(b, i, l), "common")
            require(forget(mul(c, h(b, l)), b) == h(i, l), "8.4")
            require(forget(mul(c, conj(h(b, l))), b) != h(i, l), "negative 8.4")
            # X/W is the average of C under permutations of role 1 at b.
            rows = Counter(permute(key, p, {index(b, 1)})
                           for key in c[1] for p in permutations(names))
            require((c[0], rows) == scaled(x, factorial(w - 1)), "projection")
            for j0 in roles:
                if l == j0:
                    continue
                inputs = [xy(i, b, j)[int(j != j0)] for j in roles if l != j]
                require(conj(joint(inputs)) == c, "8.5")
                require(joint(inputs) != c, "negative 8.5")
                require(conj(joint([xy(i, b, j)[0] for j in roles if l != j])) != c,
                        "negative mixed input")

    edges = tuple(product(range(2), range(2, 4)))
    full = [many(h(i, j) if i < 2 else conj(h(i, j)) for i in probes) for j in roles]
    pats = set()

    def event(j, positions):
        p, coeffs = full[j]
        for e in positions:
            a, b = edges[e]
            coeffs = {u: z for u, z in coeffs.items() if all(
                (u[t * width + index(a, 1)] + u[t * width + index(b, 1)]) % 4 == 0
                for t in names)}
        return p, Counter(coeffs)

    for j in roles:
        require(weight(full[j]) == w ** 4, "four sites")
        for u in full[j][1]:
            key = tuple(u in event(j, [e])[1] for e in range(4))
            pats.add(key)
    for a, b in combinations(range(4), 2):
        endpoints = set(chain(edges[a], edges[b]))
        for j in roles:
            val = event(j, [a, b])
            require(weight(val) == w * w, "path or matching count")
            xs = [t for t in roles if t != j]
            args = [event(xs[0], [a]), event(xs[1], [b])]
            args += [full[t] for t in xs[2:]]
            require(conj(joint(args)) == val, "intersection")
            if len(endpoints) == 4:
                require(mul(common(*edges[a], j), common(*edges[b], j)) == val,
                        "disjoint products")
    print("W=%d m=%d labels=%d graph-patterns=%d exact checks pass"
          % (w, m, len({orbit(u) for u in full[0][1]}), len(pats)))


if __name__ == "__main__":
    for W, M in product((2, 3), (3, 4)):
        check(W, M)
    print("Rejected errors at (8.3), (8.4), (8.5), and homogeneous input to (8.5).")
