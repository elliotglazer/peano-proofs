"""Finite regression examples for research/314/{nilpotence,gluing}.md.

Run python3 scripts/check_314.py (Python >= 3.10). Inputs are all below.
Failures raise exceptions even if Python is run with optimizations.
The tests do not certify the general topological or arithmetic argument.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd, lcm


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def reject(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("negative example was accepted")


# B.3 and D.5. Integer vectors indexed by compositions.
@lru_cache(None)
def words(n):
    if not n:
        return ((),)
    return tuple((i,) + w for i in range(1, n + 1) for w in words(n - i))


@lru_cache(None)
def boundary(w):
    return {
        w[:i] + (u, k - u) + w[i + 1:]: (-1) ** i * comb(k, u)
        for i, k in enumerate(w) for u in range(1, k)
    }


def differential(chain):
    out = Counter()
    for word, a in chain.items():
        for other, b in boundary(word).items():
            out[other] += a * b
    return {v: n for v, n in out.items() if n}


def is_cycle(chain, p):
    require(all(x % p == 0 for x in differential(chain).values()), "not a cycle")


def multiply(left, right, p):
    out = Counter()
    for v, a in left.items():
        for w, b in right.items():
            out[v + w] += a * b
    return {v: x % p for v, x in out.items() if x % p}


def monomials(n, p):
    # The Boolean flag records exterior generators.
    generators = []
    k = 1
    while k <= n:
        x = {(k,): 1}
        is_cycle(x, p)
        generators.append((k, x, p != 2))
        if k > 1:
            y = {v: (c // p) % p for v, c in differential(x).items() if (c // p) % p}
            is_cycle(y, p)
            if p == 2:
                require(y == {(k // 2, k // 2): 1}, ("squares", p, k, y))
            else:
                generators.append((k, y, False))
        k *= p

    def build(index, weight, chain):
        if weight == n:
            yield chain
        elif index < len(generators):
            inc, gen, exterior = generators[index]
            copies = (n - weight) // inc
            if exterior:
                copies = min(copies, 1)
            yield from build(index + 1, weight, chain)
            for _ in range(copies):
                weight += inc
                chain = multiply(chain, gen, p)
                yield from build(index + 1, weight, chain)

    return list(build(0, 0, {(): 1}))


def insert(pivots, vector, p):
    row = {v: c % p for v, c in vector.items() if c % p}
    while row:
        key = min(row)
        head = row[key]
        if key not in pivots:
            inv = pow(head, -1, p)
            pivots[key] = {v: (c * inv) % p for v, c in row.items()}
            return True
        for v, c in pivots[key].items():
            r = (row.get(v, 0) - head * c) % p
            if r:
                row[v] = r
            else:
                row.pop(v, None)
    return False


def columns(limit=14):
    count = basis_count = 0
    for k in range(1, limit + 1):
        count += len(words(k))
        by_length = defaultdict(list)
        for w in words(k):
            require(not differential(boundary(w)), ("boundary squared", w))
            by_length[len(w)].append(w)
        for p in (2, 3, 5, 7, 11):
            cycles = defaultdict(list)
            for v in monomials(k, p):
                require(len(set(map(len, v))) == 1, ("inhomogeneous", k, p, v))
                is_cycle(v, p)
                cycles[len(next(iter(v)))].append(v)
                basis_count += 1
            incoming = {}
            for j in range(1, k + 1):
                outgoing = {}
                for w in by_length[j]:
                    insert(outgoing, boundary(w), p)
                for v in cycles[j]:
                    require(insert(incoming, v, p), ("dependent", p, k, j, v))
                require(len(incoming) + len(outgoing) == len(by_length[j]),
                        ("missing class", p, k, j))
                incoming = outgoing
    return count, basis_count


# D.6. Compare iterated bar generators with the stable Hilbert series.
def bar_histories(p, shift=201, width=200):
    require(shift > width >= 0, "outside stable counting range")
    bound = shift + width
    gens = Counter({("t", 0): 1})
    for _ in range(shift):
        new = Counter()
        for (kind, degree), multiplicity in gens.items():
            if p == 2 or kind == "e":
                power = degree + 1
            else:
                if degree + 1 <= bound:
                    new["e", degree + 1] += multiplicity
                power = p * degree + 2
            while power <= bound:
                new["t", power] += multiplicity
                power *= p
        gens = new
    dim = [1] + [0] * width
    q = 1
    while q <= width + 1:
        if p != 2:
            for s in range(width, 2 * q - 2, -1):
                dim[s] += dim[s - (2 * q - 1)]
        if q > 1:
            step = q - 1 if p == 2 else 2 * q - 2
            for s in range(step, width + 1):
                dim[s] += dim[s - step]
        q *= p
    for s, d in enumerate(dim):
        require(d == gens["t", shift + s] + gens["e", shift + s], ("history", p, s))
    return sum(dim)


# M.1 and G.8 through G.12. Exhaust the subgroups of a given table.
def p_power(n, p):
    while n > 1 and n % p == 0:
        n //= p
    return n == 1


def normal_terms(entries, expected):
    require(sorted(entries) == sorted(expected), "wrong normalizer indices")


def group(name, elements, mul, expected):
    elems = list(elements)
    index = {x: i for i, x in enumerate(elems)}
    table = [[index[mul(x, y)] for y in elems] for x in elems]
    G = frozenset(range(len(elems)))
    E = frozenset({0})
    require(all(table[0][x] == table[x][0] == x for x in G), "identity")
    require(all(table[table[x][y]][z] == table[x][table[y][z]]
                for x, y, z in product(G, repeat=3)), "associativity")
    inv = [row.index(0) for row in table]
    require(all(table[inv[x]][x] == 0 for x in G), "inverse")

    def generate(gens):
        acc, todo = {0}, [0]
        while todo:
            x = todo.pop()
            for g in gens:
                y = table[x][g]
                if y not in acc:
                    acc.add(y)
                    todo.append(y)
        return frozenset(acc)

    generating, subs, cyclic = {E: []}, [E], defaultdict(set)
    for H in subs:
        for x in G - H:
            gs = generating[H] + [x]
            K = generate(gs)
            cyclic[H].add(K)
            if K not in generating:
                generating[K] = gs
                subs.append(K)
    require(G in subs, "ambient group absent")
    subs.sort(key=lambda H: (len(H), sorted(H)))
    ii = {H: j for j, H in enumerate(subs)}
    under = {K: [I for I in subs if I <= K] for K in subs}
    conj = {I: [frozenset(table[table[g][x]][inv[g]] for x in I)
                for g in sorted(G)] for I in subs}
    classes, canonical = {}, {}
    for K in subs:
        canonical[K] = {I: min((conj[I][g] for g in K), key=ii.get)
                        for I in under[K]}
        classes[K] = [I for I in under[K] if canonical[K][I] == I]

    def normalizer(K, I):
        return frozenset(g for g in K if conj[I][g] == I)

    if p_power(len(G), 2) or p_power(len(G), 3):
        distance = {}
        for K in subs:
            for H in under[K]:
                distance[K, H] = 0 if K == H else 1 + min(
                    distance[L, H] for L in under[K]
                    if H <= L and K in cyclic[L] and normalizer(K, L) == K)
        for K in subs:
            for L in under[K]:
                for H in under[L]:
                    require(distance[K, H] <= distance[K, L] + distance[L, H], "chain")
        if name == "D16":
            require(distance[G, E] == 2 and
                    distance[G, generate([index[0, 1]])] == 3, "D16 example")

    # Enumerate the N_K(I)/I orbits in (K/H)^I. Test the stabilizers
    # before dividing by I and compare with conjugacy classes inside H.
    triples = 0
    for K in subs:
        for H in under[K]:
            coset = {g: min(table[g][h] for h in H) for g in K}
            reps = set(coset.values())
            observed = defaultdict(list)
            for I in classes[K]:
                normal = normalizer(K, I)
                fixed = {g for g in reps if conj[I][inv[g]] <= H}
                while fixed:
                    g = min(fixed)
                    orbit = {coset[table[k][g]] for k in normal}
                    require(orbit <= fixed, "coset orbit")
                    fixed -= orbit
                    pre = conj[I][inv[g]]
                    stab = {k for k in normal if coset[table[k][g]] == g}
                    predicted = {table[table[g][h]][inv[g]] for h in normalizer(H, pre)}
                    require(stab == predicted, "stabilizer")
                    observed[canonical[G][I]].append(ii[canonical[H][pre]])
            wanted = defaultdict(list)
            for T in classes[H]:
                wanted[canonical[G][T]].append(ii[T])
            for J in classes[G]:
                require(sorted(observed[J]) == wanted[J], "subgroup multiplicity")
                triples += 1
    if name == "wreath64":
        K = generate([index[5, 0], index[10, 0], index[0, 1]])
        J = generate([index[0, 2]])
        indices = [len(K) // len(normalizer(K, I)) for I in classes[K]
                   if canonical[G][I] == canonical[G][J]]
        normal_terms(indices, [1, 1, 2])

    # Solve the triangular rational mark equations, then check their
    # values on every subgroup, including non-representatives.
    denoms = {}
    for p in (2, 3):
        def residual(H):
            return frozenset.intersection(*[
                L for L in under[H] if normalizer(H, L) == H
                and p_power(len(H) // len(L), p)])

        val = {I: int(residual(I) != residual(G)) for I in subs}

        def mark(I, H):
            n = sum(B <= H for B in conj[I])
            require(n % len(H) == 0, "nonintegral orbit mark")
            return n // len(H)

        coef = {}

        def gap(I):
            return val[I] - sum(a * mark(I, H) for H, a in coef.items() if a)

        for I in reversed(classes[G]):
            coef[I] = Fraction(gap(I), mark(I, I))
        require(all(gap(I) == 0 for I in subs), "wrong marks")
        denoms[p] = lcm(*(a.denominator for a in coef.values()))
        require(gcd(p, denoms[p]) == 1, "nonlocal denominator")
    if name == "S4":
        require(denoms == {2: 3, 3: 2}, "S4 denominators")
    actual = (len(subs), len(classes[G]), triples)
    require(actual == expected, (name, actual))
    print(name, *actual)


def groups():
    # Pairs represent r^a s^b. In Q8, s^2 = r^2.
    def dihedral(n, square):
        return lambda x, y: ((x[0] + (-1)**x[1] * y[0] + square*x[1]*y[1]) % n,
                             x[1] ^ y[1])

    def heisenberg(x, y):
        return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3,
                (x[2] + y[2] + x[0] * y[1]) % 3)

    def wreath(x, y):
        v, j = x
        w, k = y
        rotated = ((w << j) | (w >> (4 - j))) & 15
        return (v ^ rotated, (j + k) % 4)

    def compose(x, y):
        return tuple(x[i] for i in y)

    print("group subgroups conjugacy_classes triples")
    group("D8", product(range(4), range(2)), dihedral(4, 0), (10, 8, 272))
    group("D16", product(range(8), range(2)), dihedral(8, 0), (19, 11, 935))
    group("Q8", product(range(4), range(2)), dihedral(4, 2), (6, 6, 108))
    group("UT3(3)", product(range(3), repeat=3), heisenberg, (19, 11, 770))
    group("wreath64", product(range(16), range(4)), wreath, (129, 47, 64390))
    group("S3", permutations(range(3)), compose, (6, 4, 60))
    group("S4", permutations(range(4)), compose, (30, 11, 1650))


def main():
    reject(lambda: is_cycle({(2,): 1}, 3))
    reject(lambda: bar_histories(2, shift=1, width=1))
    reject(lambda: normal_terms([1, 2], [1, 1, 2]))
    print("3 invalid examples rejected")
    count, rank = columns()
    require((count, rank) == (16383, 189), "columns")
    print("compositions", count, "basis vectors", rank)
    totals = [bar_histories(p) for p in (2, 3, 5, 7, 11, 13, 17, 19)]
    require(totals == [647878, 6682, 407, 138, 39, 34, 26, 22], "bar totals")
    print("bar totals", *totals)
    groups()
    print("Finite examples passed.")


if __name__ == "__main__":
    main()
