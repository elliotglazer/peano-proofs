"""Small independent table checks for Weight.md."""

from collections import Counter
from itertools import combinations, product


def require(claim, message):
    if not claim:
        raise AssertionError(message)


def points(dim):
    """The projective points over F5, normalized at the first nonzero entry."""
    return [x for x in product(range(5), repeat=dim)
            if next((v for v in x if v), 0) == 1]


def incidence(dim):
    lines = points(dim)
    hypers = [sum(1 << i for i, x in enumerate(lines)
                  if sum(a * b for a, b in zip(u, x)) % 5 == 0) for u in lines]
    return lines, hypers


def triple_counts(hypers):
    return Counter((a & b & c).bit_count() for a, b, c in combinations(hypers, 3))


def geometry():
    lines, hypers = incidence(4)
    planes = {a & b for a, b in combinations(hypers, 2)}
    counts = triple_counts(hypers)
    require(len(lines) == len(hypers) == 156, "rank-four point count")
    require(len(planes) == 806 and all(p.bit_count() == 6 for p in planes), "plane count")
    require(set(counts) == {1, 6}, "three hyperplanes must have a common line")
    small = triple_counts(incidence(3)[1])
    require(set(small) == {0, 1}, "rank-three negative case")
    print("triple intersections rank 4", sorted(counts.items()), "rank 3", sorted(small.items()))
    return lines, hypers, sorted(planes)


# D_22 x D_6. Each pair (a,b) acts by x -> a + (-1)^b x.
elts = list(product(range(11), range(2), range(3), range(2)))
index = {x: i for i, x in enumerate(elts)}
X = frozenset(range(len(elts)))
one = frozenset({0})


def mul(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return index[((a + (-1) ** b * u) % 11, b ^ v,
                  (c + (-1) ** d * w) % 3, d ^ z)]


tab = [[mul(x, y) for y in elts] for x in elts]
inv = [row.index(0) for row in tab]
conj = [[tab[tab[inv[h]][g]][h] for g in X] for h in X]
alpha = [index[(3 * a % 11, b, c, d)] for a, b, c, d in elts]
C = frozenset(x for x in X if alpha[x] == x)
primes = (2, 3, 11)


def closure(gens):
    found = {0}
    todo = [0]
    while todo:
        x = todo.pop()
        for g in gens:
            y = tab[x][g]
            if y not in found:
                todo.append(y)
                found.add(y)
    return frozenset(found)


def all_subgroups():
    lists = {one: ()}
    todo = [one]
    while todo:
        h = todo.pop()
        for g in X - h:
            new = lists[h] + (g,)
            k = closure(new)
            if k not in lists:
                lists[k] = new
                todo.append(k)
    return lists


gens = all_subgroups()
norm = {h: frozenset(x for x in X if all(conj[x][g] in h for g in gens[h]))
        for h in gens}
inv_groups = [h for h in gens if all(alpha[g] in h for g in gens[h])]


def conjugates(h, group):
    return {frozenset(conj[x][a] for a in h) for x in group}


def join(groups):
    return closure(set().union(*(gens[h] for h in groups)))


def meet(groups):
    ans = X
    for h in groups:
        ans = ans & h
    return ans


def part(n, s):
    result = 1
    while n % s == 0:
        result *= s
        n //= s
    return result


def core(y, s):
    return join(h for h in gens if h <= y and y <= norm[h] and len(h) % s)


def check_actions():
    require(len(C) == 12, "common fixed group")
    for x in X:
        y = x
        for _ in range(5):
            y = alpha[y]
        require(y == x, "operator order")
        require(all(alpha[tab[x][z]] == tab[alpha[x]][alpha[z]] for z in X), "action")
        require(all(tab[tab[x][z]][u] == tab[x][tab[z][u]] for z in X for u in X),
                "table associativity")
    derived = closure({tab[inv[x]][conj[y][x]] for x in X for y in X})
    require(len(derived) == 33 and all(conj[y][x] == x for x in derived for y in derived),
            "solubility")
    print("group, derived, common fixed, subgroups, invariant", len(X), len(derived),
          len(C), len(gens), len(inv_groups))


def check_normalizers():
    cases = 0
    for y in gens:
        for s in primes:
            outer = core(y, s)
            for p in gens:
                if p <= y and len(p) == part(len(p), s):
                    require(core(y & norm[p], s) <= outer, "normalizer test (6)")
                    cases += 1
    print("normalizer comparisons", cases)


def hall_and_sylow():
    d = {}
    for s in primes:
        maximal = {g for g in inv_groups if len(g) == part(len(X), s)}
        require(maximal and conjugates(next(iter(maximal)), C) == maximal, "transitivity")
        for g in inv_groups:
            if len(g) == part(len(g), s):
                require(any(g <= h for h in maximal), "invariant Sylow extension")
            if C <= g:
                require(all(len(h & g) == part(len(g), s) for h in maximal), "equation (1)")
        ys = []
        for y in (X, C):
            hallorder = len(y) // part(len(y), s)
            hall = {h for h in inv_groups if h <= y and len(h) == hallorder}
            require(hall and conjugates(next(iter(hall)), C) == hall, "invariant Hall orbit")
            d[s, y] = meet(hall)
            require(C <= norm[d[s, y]], "Hall intersection fixed under C")
            for g in inv_groups:
                if g <= y and len(g) % s:
                    require(any(g <= h for h in hall), "invariant Hall extension")
                    if C <= norm[g]:
                        require(g <= d[s, y], "largest invariant subgroup")
            ys.append((len(hall), len(d[s, y]), len(core(y, s))))
        print("prime, Sylows, Hall data in X,C", s, len(maximal), *ys)
    require(core(X, 11) < d[11, X] and norm[d[11, X]] != X, "must separate intersection and core")
    return d


def verify_values(lines, hypers, planes, d):
    # The first coordinate e of E acts as alpha**e.
    kernel = sum(1 << i for i, l in enumerate(lines) if l[0] == 0)
    require(kernel in hypers and kernel.bit_count() == 31, "kernel hyperplane")
    values = [X if l[0] == 0 else C for l in lines]

    def balanced(family):
        return all((k if l[0] == 0 else k & C) <= j
                   for k in set(family) for l, j in zip(lines, family))

    require(balanced(values), "line comparisons")
    w = sum(map(len, values))
    print("initial weight", w)
    nsteps, qsteps = [], []
    for u in inv_groups:
        if u == one:
            continue
        if norm[u] != X:
            nsteps.append(sum(len(y & norm[u]) for y in values))
        else:
            qsteps.append(sum(len(y) // len(y & u) for y in values))
    require(nsteps and qsteps and max(nsteps + qsteps) < w, "ambient descent")
    print("proper normalizer count and max, quotient count and max",
          len(nsteps), max(nsteps), len(qsteps), max(qsteps))

    total = (1 << len(lines)) - 1
    above = {u: [h for h in hypers if u & ~h == 0] for u in planes}
    require(all(len(family) == 6 for family in above.values()), "hyperplanes on a plane")
    for s in primes:
        restricted = [d[s, y] for y in values]
        b = join(set(restricted))
        require(balanced(restricted) and len(b) % s, "Hall intersection completion")
        require(all(k == b & y for k, y in zip(restricted, values)), "fixed groups in B_s")
        weight = sum(map(len, restricted))
        require(weight < w, "descent by deleting a prime")
        cores = {X: core(X, s), C: core(C, s)}
        trans = {u: meet(cores[y] for i, y in enumerate(values) if u >> i & 1)
                 for u in planes + hypers + [total]}
        for u, t in trans.items():
            require(t <= b, "intersection in B_s")
            for i, l in enumerate(lines):
                fixed = t if not l[0] else t & C
                if u >> i & 1:
                    v = u
                elif u.bit_count() == 6:
                    v, = (h for h in above[u] if h >> i & 1)
                else:
                    v = total
                require(fixed == trans[v], "fixed intersection (4)")
        r = join(set(trans[h] for h in hypers))
        require(all(t <= r for t in trans.values()), "generation on hyperplanes")
        require(r <= b and norm[r] == X, "normal join")
        print("prime, weight, completion, normal join", s, weight, len(b), len(r))

    # Two altered systems still have invariant soluble line groups
    # inside their centralizers, but violate balance.
    i, j = [k for k, y in enumerate(values) if y == X][:2]
    broken = values.copy()
    broken[i] = C
    require(not balanced(broken), "a missing line value was not detected")
    hall = [h for h in inv_groups if len(h) == 44]
    arbitrary = [d[3, y] for y in values]
    arbitrary[i], arbitrary[j] = hall[:2]
    require(not balanced(arbitrary), "inconsistent Hall choices were not detected")
    print("invalid line and incompatible Hall choices rejected")


def main():
    check_actions()
    check_normalizers()
    verify_values(*geometry(), hall_and_sylow())


if __name__ == "__main__":
    main()
