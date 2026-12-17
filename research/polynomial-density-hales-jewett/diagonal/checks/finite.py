"""Small exact diagnostics for projection.tex and diagonal.tex. No proof uses them."""
from itertools import permutations, product
from collections import Counter, defaultdict


def require(ok, why):
    if not ok:
        raise ValueError(why)


def siblings(width, fixed):
    """Query order from the prescribed coordinate, via recursive substitution."""
    if width == 1:
        return []
    order = siblings(width // 2, fixed // 2)
    return [fixed ^ 1] + [2 * a + z for a in order for z in (0, 1)]


def proper(words, order, m):
    cells = [words]
    for pos in order:
        refined = []
        for cell in cells:
            d = defaultdict(list)
            for w in cell:
                d[w[pos]].append(w)
            if len(d) >= m:
                return False
            refined.extend(d.values())
        cells = refined
    return all(len(c) == 1 for c in cells)


def duplicate(m):
    # Each tuple is (initial letter, current positions, sign of its conjugation).
    factors = [(j, (j,), 1) for j in range(m)]
    for t in range(1, m):
        width = 1 << (t - 1)
        for h in range(width):
            j = 2 * h
            nxt = []
            for a, x, sign in factors:
                if x[j] == t:
                    require(t == a, "a different competitor was removed")
                    continue
                require(a != t or t in x[j + 1:], "lost next competitor")
                s, u = x[:j], x[j+1:]
                nxt.append((a, s + (x[j], t) + u, sign))
                nxt.append((a, s + (t, x[j]) + u, -sign))
            factors = nxt
        require(set(x[0] for x in factors) == {0, *range(t+1, m)}, "bad elimination")
    words = [x for a, x, sign in factors]
    width = 1 << (m - 1)
    require(len(words) == len(set(words)) == 1 << (width - 1), "multiplicities")
    flipped = 0
    for a, w, sign in factors:
        require(w.count(0) == 1, "missing root")
        flipped += sign != (-1) ** bin(w.index(0)).count("1")
        # Every doubling conjugates its second copy, not just at the root.
        v, parity = w, 0
        for t in range(m-1, 0, -1):
            for x, y in zip(v[::2], v[1::2]):
                require((x == t) != (y == t), "bad child")
                parity += int(x == t)
            v = [x for x in v if x != t]
        require(v == [0] and sign == (-1) ** parity, "conjugation")
    require(flipped > 0, "root path alone should not determine the sign")
    branches = Counter(w[0] for w in words)
    require(len(branches) == m, "incomplete alphabet")
    for j in branches:
        branch = [w for w in words if w[0] == j]
        require(proper(branch, siblings(width, 0), m), "improper branch")
    # At last letter, the unrestricted second pair has an unrestricted
    # endpoint. A single rectangular cut need not describe this branch.
    require(len(set(w[2] for w in words if w[0] == m-1)) == m, "weak control")
    print("m", m, "total", len(words), "first", [branches[j] for j in range(m)],
          "passes proper tree and fails uniform rectangular cut")


def phases():
    # On x+y+z=1, chi(x)=exp(2pi i x/3). Work with exponents mod 3.
    rows = [(x, y, (1-x-y) % 3) for x, y in product(range(3), repeat=2)]
    for x, y, z in rows:
        require((x + y) % 3 == (1-z) % 3, "M action")
        require((-z) % 3 == (-1+x+y) % 3, "R action")
        require((-z) % 3 != (1+x+y) % 3, "negative control missing conjugation")
    for a, b, c in product(range(3), repeat=3):
        counts = Counter((a*x + b*y + c*z) % 3 for x, y, z in rows)
        target = {a: 9} if a == b == c else {i: 3 for i in range(3)}
        require(counts == target, "non-diagonal coefficient or wrong coefficient")
    print("Z/3 joining 27 triples, M and R phases, wrong R phase rejected")


def nonabelian():
    G = list(permutations(range(3)))
    def mul(x, y):
        return tuple(x[y[i]] for i in range(3))
    def inv(x):
        return tuple(x.index(i) for i in range(3))
    rows = [(x, y, inv(mul(x, y))) for x, y in product(G, repeat=2)]
    for i, j in ((0,1), (0,2), (1,2)):
        require(len({(w[i], w[j]) for w in rows}) == len(rows), "improper independence")
    # Slice input x, parameter y with weight |G| 1_{y=t}, output z.
    # A_s^*A_t reindexes functions on x by x -> x s t^-1.
    identity = G[0]
    out = {(t, z): x for x, t, z in rows}
    back = {(s, x): z for x, s, z in rows}
    def entry(t, x):
        return out[t, back[identity, x]]
    failures = sum(entry(s, entry(t,x)) != entry(t, entry(s,x))
                   for s, t, x in product(G, repeat=3))
    require(failures > 0, "commutators did not detect missing stationarity")
    print("S3 joining proper independence, commutator support", failures, "of", len(G)**3)


def two_roles():
    # The transverse dimension constraint does not force 1 with m=2.
    require(all(2**(2-1) <= 2 for _ in range(2)), "negative dimension control")
    positive = 0
    for m in (3,4,5):
        for d in product(range(1,7), repeat=m):
            a = 1
            for n in d:
                a *= n
            if all(a <= n*n for n in d):
                require(max(d) == 1, "dimension inequality failed")
                positive += 1
    require(positive == 3, "missed all ones")
    print("dimension test m=3,4,5 all d_j from 1 through 6, m=2 allows (2,2)")


if __name__ == "__main__":
    for m in (3, 4, 5):
        duplicate(m)
    phases()
    nonabelian()
    two_roles()

