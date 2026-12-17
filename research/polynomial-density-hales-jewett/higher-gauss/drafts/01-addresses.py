"""HG-C04. Independent finite checks for §§76–78. Python 3.9+."""
from itertools import product
from collections import Counter
from fractions import Fraction as F


def require(b, why):
    if not b:
        raise ArithmeticError(why)


def group(e, elementary=False):
    if elementary:
        return lambda x, y: x ^ y, lambda x: x
    return lambda x, y: (x + y) % e, lambda x: (-x) % e


def subgroup_check(e, elementary=False):
    add, neg = group(e, elementary)
    B = range(e)
    triples = tuple(product(B, repeat=3))
    ii = {t: i for i, t in enumerate(triples)}
    plus = [[ii[tuple(add(x, y) for x, y in zip(t, u))] for u in triples]
            for t in triples]
    # All subgroups of B^4 / diagonal in difference coordinates.
    H0 = frozenset([0])
    found = {H0}
    todo = [H0]
    while todo:
        H = todo.pop()
        for j in range(1, len(triples)):
            if j in H:
                continue
            K = set(H)
            d = j
            while d not in H:
                K.update(plus[d][x] for x in H)
                d = plus[d][j]
            R = frozenset(K)
            if R not in found:
                found.add(R)
                todo.append(R)
    singles = {t for b in range(1, e) for t in
               [(b, 0, 0), (0, b, 0), (0, 0, b), (b, b, b)]}
    counts = [0] * 3
    forgot_first = 0
    for H in found:
        R = {triples[i] for i in H}
        if R & singles:
            counts[0] += 1
            if all(x == y == z for x, y, z in R & singles):
                forgot_first += 1
            continue
        B1 = {a for a, b, c in R}
        B2 = {b for a, b, c in R if a == 0}
        pairs = {(a, b) for a, b, c in R}
        require(len(H) == len(B1)*len(B2) == len(pairs), "fiber sizes")
        if len(H) < e*e:
            counts[2] += 1
            require(min(len(B1), len(B2)) < e, "small restriction")
            continue
        counts[1] += 1
        L = {(a, b): c for a, b, c in R}
        L2 = [L[x, 0] for x in B]
        L3 = [L[0, x] for x in B]
        L1 = [add(x, neg(add(L2[x], L3[x]))) for x in B]
        require(all(len(set(phi)) == e and
                    all(phi[add(x, y)] == add(phi[x], phi[y])
                        for x, y in product(B, repeat=2))
                    for phi in (L1, L2, L3)), "automorphisms")
        require(all(c == add(L2[a], L3[b]) for a, b, c in R),
                "kernel graph")
    require(forgot_first > 0, "first slot is also a single")
    print("B", "C2xC2" if elementary else "C%d" % e, "subgroups", len(found),
          "single/full/small", *counts, "first-only", forgot_first)


def masks(e):
    T = tuple(range(0, e*e, e))
    S = range(e*e)
    H = lambda u: (u[0], u[1], (u[0] + u[1]) % (e*e))
    t_id = {(0, 0, c) for c in T}
    times = set()
    byslot = Counter()
    for t in t_id:
        for v in product(S, repeat=2):
            x = tuple((a + b) % (e*e) for a, b in zip(t, H(v)))
            require(x not in times, "double time representation")
            times.add(x)
            u = tuple(b % e for b in v)
            byslot[u] += 1
            on_t = tuple((a-b) % (e*e) for a, b in zip(x, H(u)))
            require(all(i in T for i in on_t), "nonsplit lift")
            require((on_t[2]-on_t[1]-on_t[0]) % (e*e) == t[2],
                    "quotient class changed")
    require(len(times) == e**5 and len(byslot) == e**2 and
            set(byslot.values()) == {e**3}, "slot partition")
    require(all((e*s) % (e*e) != 0 for s in S if s % e == 1),
            "unexpected additive section")
    # All triples on T^3 admit exactly |H(T^2)| possible fourth times.
    defects = {H(w) for w in product(T, repeat=2)}
    require(len(defects) == e**2 and
            all((d[2]-d[0]-d[1]) % (e*e) == 0 for d in defects),
            "defective group relation")
    # The section 0,..,e-1 is not additive in the quotient.
    require(((e-1)+1) % (e*e) != 0, "carry missing")
    print("nonsplit", e*e, "quotient", e, "times", len(times),
          "slots", len(byslot), "fourth lifts", len(defects))


def richness():
    # Four copies of both binary residues outside the first.
    for first in (0, 1):
        d = first + sum(1 << i for i in range(5, 9))
        for residue in (0, 1):
            words = [h for h in range(512)
                     if bin(h & d).count("1") % 2 == residue]
            ideal = {0, d}
            actual = {a for a in range(512)
                      if len({bin(a & h).count("1") % 2 for h in words}) == 1}
            require(ideal == actual, "rich-mask annihilator")
    # Without richness, the zero fiber of (1,1) in C3 is just (0,0).
    sparse = [(i, j) for i, j in product(range(2), repeat=2) if (i+j) % 3 == 0]
    require(sparse == [(0, 0)] and len({i for i, j in sparse}) == 1,
            "expected non-character on a sparse fiber")
    print("rich B=C2 4 fibers, all 512 characters each, C3 sparse control")


def quartet(k):
    # T=k Z/k² and B=C_k on two rows. Average the actual product
    # f(t) f(t+x) f(t+y) f(t+x+y), first by its numerator only.
    n = k*k
    T = range(0, n, k)
    S = list(product(range(n), repeat=2))
    f = [(17*x + 11*y + 5*x*y + x*x - 7*y*y) % 19 - 9 for x, y in S]
    plus = [[((a+c) % n)*n + (b+d) % n for c, d in S] for a, b in S]
    minus = [[((a-c) % n)*n + (b-d) % n for c, d in S] for a, b in S]
    raw = Counter(((a+x) % n)*n + (b+y) % n for a, b in product(T, repeat=2)
                  for x, y in product(range(2), repeat=2))
    diff = Counter()
    for i, c in raw.items():
        for j, d in raw.items():
            diff[minus[i][j]] += c*d
    # Difference law in one row has nontrivial surviving multipliers
    # cos²(pi*a/k) <= 1/2 for k=2,3,4. Use independent half-retention.
    thin = Counter()
    inter = Counter()
    for i, (a, b) in enumerate(S):
        thin[i] = (1 + n*(a == 0))*(1 + n*(b == 0))
        inter[i] = (1 + 3*n*(a == 0))*(1 + 3*n*(b == 0))
    # For both directions conditioned on their *common* intersection,
    # the same retained rows must be used. Do not use two independent
    # 1/4-retention thinnings here.
    face = [Counter({i: 1 for i, (a, b) in enumerate(S)
                     if (x or a == 0) and (y or b == 0)})
            for x, y in product(range(2), repeat=2)]
    corr = [[sum(f[t]*f[plus[t][i]]*f[plus[t][j]]*f[plus[plus[t][i]][j]]
                 for t in range(len(S))) for i in range(len(S))]
            for j in range(len(S))]
    def Q(p, q):
        return F(sum(ri*rj*corr[i][j] for i, ri in p.items() for j, rj in q.items()),
                 len(S)*sum(p.values())*sum(q.values()))
    a, b, c = Q(diff, diff), Q(diff, thin), Q(thin, thin)
    d = sum(Q(p, p)*j for p, j in zip(face, (9, 3, 3, 1)))/16
    require(0 <= a <= b <= c <= d, "multiplier order")
    # Deliberately replacing masks by full-group averages loses a direction.
    full = Q(face[-1], face[-1])
    require(a > full, "expected failure of unrestricted projection bound")
    print("quartets", k, a, b, c, d, "full", full)


if __name__ == "__main__":
    for size in (2, 3, 4, 5):
        subgroup_check(size)
    subgroup_check(4, True)
    for size in (2, 3):
        masks(size)
    richness()
    for size in (2, 3, 4):
        quartet(size)

