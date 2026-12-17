"""Exact stabilizer-coordinate and label tests. Python 3.9+, standard library."""
from itertools import product, permutations


def spans(n):
    """A basis for each subspace, in F_2^k with n=2^k elements."""
    groups = {frozenset((0,)): ()}
    current = [frozenset((0,))]
    while current:
        H = current.pop()
        for v in range(1, n):
            if v not in H:
                G = H | frozenset(x ^ v for x in H)
                if G not in groups:
                    groups[G] = groups[H] + (v,)
                    current.append(G)
    return groups


def add(xs):
    r = 0
    for x in xs:
        r ^= x
    return r


def normalize_phase(r):
    c = next(v for v in r if v is not None)
    return tuple((a - c) % 4 if a is not None else None for a in r)


def rays(n):
    # Values are exponents of i, or None for zero.
    out = set()
    for H, basis in spans(n).items():
        for j in range(n):
            if min(j ^ x for x in H) != j:
                continue
            k = len(basis)
            pairs = [(a, b) for a in range(k) for b in range(a)]
            for linear in product(range(4), repeat=k):
                for cross in product(range(2), repeat=len(pairs)):
                    r = [None] * n
                    for t in product(range(2), repeat=k):
                        u = j ^ add(x*a for x, a in zip(basis, t))
                        q = sum(x*a for x, a in zip(linear, t))
                        q += 2 * sum(c*t[a]*t[b] for c, (a, b) in zip(cross, pairs))
                        r[u] = q % 4
                    out.add(normalize_phase(r))
    return out


def weyl(r, u, v):
    return normalize_phase(
        tuple(None if r[x ^ u] is None else
              (r[x ^ u] + 2*bin(v & x).count('1')) % 4 for x in range(len(r))))


def gauss(terms):
    # Gaussian integer sum of powers of i.
    a = b = 0
    for x in terms:
        if x == 0:
            a += 1
        elif x == 1:
            b += 1
        elif x == 2:
            a -= 1
        else:
            b -= 1
    return (a, b)


def rotations(z):
    a, b = z
    return [z, (-b, a), (-a, -b), (b, -a)]


def pack(k, step):
    n = 1 << k
    all_rays = rays(n)
    ordered = sorted(all_rays, key=lambda r: tuple(-1 if a is None else a for a in r))
    m_pairs = m_restrictions = 0
    for r0 in ordered[::step]:
        translate = [weyl(r0, x//n, x % n) for x in range(n*n)]
        labels = list(dict.fromkeys(translate))
        assert len(labels) == n
        assert set(labels) <= all_rays
        # Identify the actual quotient addition in the chosen enumeration.
        idx = [labels.index(r) for r in translate]
        rep = [idx.index(x) for x in range(n)]
        plus = [[idx[x ^ y] for x in rep] for y in rep]
        assert all(idx[x ^ y] == plus[idx[x]][idx[y]]
                   for x in range(n*n) for y in range(n*n))
        subgroups = [frozenset((0,))]
        for G in subgroups:
            for x in range(1, n):
                H = G | frozenset(plus[x][g] for g in G)
                if H not in subgroups:
                    subgroups.append(H)
        for r in ordered:
            coeff = [gauss((a-b) % 4 for a, b in zip(r, rj)
                           if a is not None and b is not None) for rj in labels]
            if coeff[0] == (0, 0):
                continue
            m_pairs += 1
            P = frozenset(i for i, z in enumerate(coeff) if z != (0, 0))
            assert P in subgroups
            den = (n-r0.count(None))*(n-r.count(None))
            assert len(P)*sum(x*x for x in coeff[0]) == den
            assert (r == r0) == (len(P) == 1)
            rel = {j: rotations(coeff[0]).index(coeff[j]) for j in P}
            for H in subgroups:
                if not H <= P:
                    continue
                m_restrictions += 1
                projected = [
                    gauss((rel[j]+labels[j][x]) % 4
                          for j in H if labels[j][x] is not None) for x in range(n)]
                base = next(z for z in projected if z != (0, 0))
                ph = tuple(None if z == (0, 0) else rotations(base).index(z)
                           for z in projected)
                assert ph in all_rays
                if H == P:
                    assert ph == r
    from fractions import Fraction as frac
    def row_score(r, columns):
        # Squared Hilbert row norm, coefficients Gaussian integer phases for r.
        length = n-r.count(None)
        result = 0
        for f in columns:
            z = gauss((x-y) % 4 for x, y in zip(f, r)
                      if x is not None and y is not None)
            result += z[0]**2 + z[1]**2
        return frac(result, length)
    coord = [tuple(0 if i == j else None for i in range(n)) for j in range(n)]
    for F in (coord, coord[:2], ordered[::max(1,len(ordered)//3)][:3]):
        norm = sum(n-column.count(None) for column in F)
        score = {r: row_score(r, F) for r in ordered}
        peak = max(score.values())
        # mu=M, eta=mu/16.
        candidates = [r for r in ordered if 256*score[r]>=225*peak]
        eps = peak/(4*norm)
        delta2 = peak*eps**2/256
        covered = set()
        centers = []
        for r0 in candidates:
            if r0 in covered:
                continue
            centers.append(r0)
            labels = [weyl(r0, x//n, x % n) for x in range(n*n)]
            basis = list(dict.fromkeys(labels))
            reps = [labels.index(j) for j in basis]
            mass = [row_score(r, F) for r in basis]
            assert sum(mass) == norm
            for r in candidates:
                P = {i for i, y in enumerate(basis) if row_score(r, [y])}
                if 0 not in P or eps**2 * len(P)>1:
                    continue
                covered.add(r)
                generated = {0}
                for i in P:
                    if mass[i] >= delta2:
                        generated |= {basis.index(labels[reps[i] ^ reps[j]])
                                      for j in generated}
                assert generated == P
        assert covered == set(candidates)
        assert len(centers)*peak <= 2*norm
        print("  columns %d norm^2 %s peak^2 %s candidates %d centers %d" %
              (len(F), norm, peak, len(candidates), len(centers)))
    distance = sum(1 for r in ordered if r[0] is not None and n-r.count(None) == 2)
    assert distance == 4*(n-1)
    print("F2^%d rays %d centers %d pairs with overlap %d subgroup restrictions %d" %
          (k, len(ordered), len(ordered[::step]), m_pairs, m_restrictions))
    print("  rays at amplitude 1/sqrt(2) from delta_0", distance)


def labels():
    # A missing (1,3) edge permits nontrivial holonomy on the (1,2),(2,3) square.
    # All auxiliary arrows and edges in the same old class identify literally.
    def edge(bit12, bit23, changed_edge):
        if changed_edge == 12:
            return (bit12 ^ 1, bit23), bit23
        return (bit12, bit23 ^ 1), 0
    word = (0, 0)
    label = 0
    for a in (12, 23, 12, 23):
        word, flip = edge(*word, a)
        label ^= flip
    assert word == (0, 0) and label == 1
    print("missing-edge square closed on words, interchanged both labels")
    for n in range(1, 8):
        good = [p for p in permutations(range(n)) if all(p[p[i]] == p[i] for i in range(n))]
        assert good == [tuple(range(n))]
    print("idempotent bijection is identity for all 1..7 label permutations")


if __name__ == "__main__":
    pack(1, 1)
    pack(2, 1)
    pack(3, 1)
    labels()

