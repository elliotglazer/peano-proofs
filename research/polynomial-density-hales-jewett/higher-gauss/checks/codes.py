"""HG-C01. Exact small cases of signed geometry and pure moments, Python 3.9+."""
from itertools import combinations, product
from math import prod
import sys


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def rref(rows, p):
    """Reduced rows of their span, in the original order of coordinates."""
    a = [list(r) for r in rows]
    d = 0
    for i in range(len(a[0]) if a else 0):
        k = next((j for j in range(d, len(a)) if a[j][i] % p), None)
        if k is None:
            continue
        a[d], a[k] = a[k], a[d]
        inv = pow(a[d][i], -1, p)
        a[d] = [inv * x % p for x in a[d]]
        for j in range(len(a)):
            if j != d and a[j][i]:
                a[j] = [(x - a[j][i] * y) % p for x, y in zip(a[j], a[d])]
        d += 1
    return tuple(tuple(r) for r in a[:d])


def subspaces(n, d, p):
    for piv in combinations(range(n), d):
        free = [(i, j) for i, b in enumerate(piv)
                for j in range(b + 1, n) if j not in piv]
        a = [[int(j == b) for j in range(n)] for b in piv]
        for coeff in product(range(p), repeat=len(free)):
            for (i, j), v in zip(free, coeff):
                a[i][j] = v
            yield tuple(tuple(row) for row in a)


def dot(x, y, signs, p):
    return sum(a * b * c for a, b, c in zip(x, y, signs)) % p


def isotropic(basis, signs, p):
    return all(dot(x, y, signs, p) == 0 for i, x in enumerate(basis)
               for y in basis[:i + 1])


def graph_test(basis, p, t):
    reduced = rref(basis, p)
    if len(reduced) != t or any(reduced[j][j] != 1 for j in range(t)):
        return False
    if any(sum(r[i] for r in reduced) % p != 1 for i in range(2 * t)):
        return False
    return isotropic(reduced, [1] * t + [-1] * t, p)


def standard(t, p):
    # Shorten at coordinate zero. Complete the final negative coordinate
    # by pairing with the all-ones vector. Every other entry is free.
    signs = [1] * t + [-1] * t
    for sub in subspaces(2 * t - 2, t - 1, p):
        short = tuple((0,) + z + ((sum(z[:t - 1]) - sum(z[t - 1:])) % p,)
                      for z in sub)
        if isotropic(short, signs, p):
            yield ((1,) * (2 * t),) + short


def all_words(basis, p):
    return [tuple(sum(a * b for a, b in zip(c, column)) % p
                  for column in zip(*basis))
            for c in product(range(p), repeat=len(basis))]


def formula(t, p):
    return prod(1 + p**j for j in (range(1, t) if p == 2 else range(t - 1)))


def times(x, y):
    # Exact group ring product before reducing by 1+z+...+z^(p-1).
    v = [0] * len(x)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            v[(i+j) % len(x)] += a*b
    return v


def add_multiple(v, x, n):
    for j, a in enumerate(x):
        v[j] += a*n


def canon(v):
    return tuple(a - v[-1] for a in v[:-1])


def signal(x, y, p):
    # Amplitude and p-th root exponent. Binary signal is real.
    return (1 + (3*x + y + 2*x*y) % 7, (x*x*y + y*y + x) % p)


def pure_rays_2(p):
    # Each affine subspace of the plane has a unique listed chart.
    for x, y in product(range(p), repeat=2):
        yield 0, ((x, y, 0),)
    for m in range(p + 1):
        for c in range(p):
            for l in range(p):
                for q in range(1 if p == 2 else p):
                    yield 1, tuple((u if m < p else c,
                                    (m*u+c) % p if m < p else u, (l*u+q*u*u) % p)
                                   for u in range(p))
    diag = range(1 if p == 2 else p)
    for a, b, c in product(range(p), repeat=3):
        for d, e in product(diag, repeat=2):
            yield 2, tuple((x, y, (a*x+b*y+c*x*y+d*x*x+e*y*y) % p)
                           for x, y in product(range(p), repeat=2))


def pure_moments(p, t):
    # For f=1 and f=signal return sums over all pure rays of
    # |sum f conjugate(P)|^(2t), omitting common counting factors.
    den, num = [0] * p, [0] * p
    count = 0
    for j, ray in pure_rays_2(p):
        count += 1
        unit, g = [0] * p, [0] * p
        for x, y, phase in ray:
            unit[-phase % p] += 1
            amp, e = signal(x, y, p)
            g[(e-phase) % p] += amp
        for vec, target in ((unit, den), (g, num)):
            norm = times(vec, [vec[-k] for k in range(p)])
            power = [1] + [0] * (p-1)
            for _ in range(t):
                power = times(power, norm)
            add_multiple(target, power, p**((2-j)*t))
    return count, den, num


def moment_check(p, t, spaces):
    # Sum products literally over two independent columns of each space.
    scores, wrong = [0] * p, [0] * p
    graph = [0] * p
    for basis in spaces:
        g = graph_test(basis, p, t)
        words = all_words(basis, p)
        for x, y in product(words, repeat=2):
            values = [signal(u, v, p) for u, v in zip(x, y)]
            amp = prod(a for a, _ in values)
            sign = sum(e if i < t else -e for i, (_, e) in enumerate(values))
            scores[sign % p] += amp
            wrong[sum(e for _, e in values) % p] += amp
            if g:
                graph[sign % p] += amp
    count, den, num = pure_moments(p, t)
    left = canon(times(scores, den))
    right = canon([a * len(spaces) * p**(2*t) for a in num])
    check(left == right and any(left), "51.2 signed pure-power identity")
    check(tuple(a*p for a in right) != left, "normalization mutation")
    if p > 2:
        check(canon(times(wrong, den)) != right, "unsigned mutation")
    if p == 2:
        check(canon(scores)[0] >= canon(graph)[0] >= 0, "real graph lower sum")
    print("    moments rays=%d exact=%s" % (count, left))


def counts():
    for p, n in ((2, 5), (3, 4), (5, 3)):
        for t in range(1, n+1):
            spaces = tuple(standard(t, p))
            graph_count = sum(graph_test(b, p, t) for b in spaces)
            check(len(spaces) == formula(t, p), "51.1 count")
            check(graph_count > 0, "nonempty graph event")
            if t > 1:
                for r in range(1, t):
                    # Span of r unit vectors with their diagonal copies.
                    count = sum(all(not any((row[i]-row[t+i]) % p for i in range(r))
                                    for row in b) for b in spaces)
                    check(count == formula(t-r, p), "51.1 inclusion")
            print("p=%d t=%d standard=%d graphs=%d" % (p, t, len(spaces), graph_count))
            if (p == 2 and 2 <= t <= 4) or (p != 2 and 2 <= t <= 3):
                moment_check(p, t, spaces)


def rigidity_rank(k, p):
    return len(rref([tuple(a*b % p for a, b in zip(x, y))
                     for i, x in enumerate(k) for y in k[:i+1]], p))


def binary_example():
    # A fully specified integer fixture. Neither origin nor classification
    # of the code is an input. Each of its relevant properties is checked.
    t = 12
    basis = tuple(tuple((i == 23 or i-j in (11, 9, 7, 6, 5, 1, 0)) * 1
                        for i in range(24)) for j in range(t))
    check(graph_test(basis, 2, t), "binary graph and all-ones condition")
    words = all_words(basis, 2)
    weights = {r: sum(sum(x) == r for x in words) for r in range(25)}
    d = min(r for r in weights if r and weights[r])
    check(d == 8 and weights[0] == 1, "binary distance")
    for root in range(24):
        pivot = next(x for x in basis if x[root])
        k = rref([tuple((a - x[root] * b) % 2 for a, b in zip(x, pivot))
                  for x in basis], 2)
        k = tuple(x[:root]+x[root+1:] for x in k)
        check(len(k) == t-1 and rigidity_rank(k, 2) == 2*t-2, "52.3 all roots")
        check(isotropic(k, [1] * (2*t-1), 2), "52.3 signed kernel")
        check(len(rref(k + ((1,) * (2*t-1),), 2)) == t, "punctured dimension")
    bad = tuple(tuple(int(i == j or i == t+j) for i in range(2*t)) for j in range(t))
    check(graph_test(bad, 2, t) and rigidity_rank(bad[1:], 2) < 2*t-2,
          "permutation graph is nonrigid")
    changed = list(basis)
    changed[0] = changed[0][:-1] + (0,)
    check(not graph_test(changed, 2, t), "altered parity")
    print("binary length=24 words=%d d=%d weights=%s" %
          (len(words), d, [(k, v) for k, v in weights.items() if v]))
    print("all 24 root constraints have rank 22")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 -I -B checks/codes.py")
    counts()
    binary_example()
    print("HG-C01 PASS including altered sign, scale, rigidity and parity controls")
