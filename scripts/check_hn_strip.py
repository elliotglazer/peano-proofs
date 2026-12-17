"""Exact finite checks for the red unit pair / blue seven-point line example.

Half-turn symmetrization of Hoff, Hu & Liu, arXiv:2611.14131v1, Appendix B.3.
Unit-pair weights have been reassigned: these products vanish on admissible
assignments and only their sum matters to the radial inequality. See
research/hadwiger-nelson-strip.md. Use Python 3.8+, with no dependencies.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import factorial

# Rows i=0,...,8, columns i,...,17-i, including the diagonal. Each entry
# is twice the coefficient on a vertex or an UNORDERED pair. Reflect by
# (i,j) -> (17-j,17-i) to complete the array before inserting the unit term.
HALF = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (-107, 0, -1, -21, -24, 34, -28, 16, 0, 0, 79, 21, 59, 56, 116, 52),
    (-98, 0, -114, -200, -115, -35, -86, 152, 0, 0, 184, 134, 147, 200),
    (-39, 0, -190, -200, -106, -104, 123, 173, 0, 0, 177, 134),
    (-20, 0, -164, -169, -110, 123, 117, 200, 0, 0),
    (16, 0, -120, -110, 99, 119, 138, 140),
    (-98, 0, -80, 130, 186, 200),
    (-17, 0, -165, 186),
    (44, -180),
)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def distance2(p, q):
    a, b = divmod(p, 9)
    x, y = divmod(q, 9)
    return (a-x)**2 + (a-x)*(b-y) + (b-y)**2


def local():
    table = {}
    for i, row in enumerate(HALF):
        check(len(row) == 18 - 2*i, "row length")
        for j, v in enumerate(row, i):
            table[i, j] = table[17-j, 17-i] = v
    check(len(table) == 18 * 19 // 2, "incomplete table")
    check(all(not v for p, v in table.items() if distance2(*p) == 1), "unit")
    table[0, 1] = -978
    grouped = Counter()
    for p, v in table.items():
        grouped[distance2(*p)] += v
    check(all(v % 2 == 0 for v in grouped.values()), "half-integer radial")
    check(sum(map(abs, table.values())) == 2 * 6199, "coefficient budget")
    check(grouped.pop(0) == -638, "constant term")
    edge = [(1 << i) | (1 << j) for i, j in combinations(range(18), 2)
            if distance2(i, j) == 1]
    lines = [127 << j for j in (0, 1, 2, 9, 10, 11)]
    check(len(edge) == 33, "strip edge count")
    scores = Counter()
    for red in range(1 << 18):
        if any(red & h == h for h in edge) or not all(red & h for h in lines):
            continue
        score = sum(v for (i, j), v in table.items()
                    if red & (1 << i) and red & (1 << j))
        scores[score] += 1
    count = sum(scores.values())
    check(count == 751 and min(scores) >= 2, "local inequality failed")
    print("admissible masks", count, "minimum twice the score", min(scores))
    return {d: v // 2 for d, v in grouped.items() if v}


def tail(b):
    # J(1) and J'(1). The two consecutive partial sums enclose each value.
    denom = 4**6 * factorial(6)**2
    terms = [(-1)**j * (denom // (4**j * factorial(j)**2)) for j in range(7)]
    for end in (6, 7):
        j0 = sum(terms[:end])
        j1 = sum(2*j*y for j, y in enumerate(terms[:end]))
        check(76*denom < 100*j0 < 77*denom, "Bessel value at 1")
        check(-45*denom < 100*j1 < -43*denom, "Bessel derivative at 1")
    check(7**2 * 4 + 5 * 77**2 < 4 * 90**2, "Bessel energy")
    t = {d: next(q for q in range(1, 10001) if d*q**4 >= 10**16) for d in b}
    total = sum(abs(c)*t[d] for d, c in b.items())
    check(9 * total < 319 * 10**6, "Bessel tail for x >= 100")
    print("tail numerator", total)


def radial(b):
    h, n = 256, 1200
    den = 4*h*h
    curv = sum(d*abs(c) for d, c in b.items())
    check(curv == 2*33982, "curvature")
    check(10 * 9 * max(b) * 100**2 <= 4 * 9 * (n+1)**2, "series ratio")
    check(32 * sum(map(abs, b.values())) * 10 * 9**(n+1) < 10**(n+1),
          "series remainder")
    div = factorial(n)**2 * den**n
    coeff = []
    # div/(j!^2 den^j) from j=n back to zero. The recurrence is integral.
    scale = 1
    for j in range(n, -1, -1):
        coeff.append(scale * sum(c * (-d)**j for d, c in b.items()))
        scale *= j*j*den
    coeff[-1] -= 319*div

    @lru_cache(None)
    def value(u):
        z = 0
        for c in coeff:
            z = z*u*u + c
        return z

    def verify(u, step):
        # Upper bound from linear interpolation, before adding the 1/32 tail.
        top = 8*h*h*max(value(u), value(u+step)) + (curv//2)*step**2*div
        if 16*top <= -8*h*h*div:
            return 1
        check(step > 1 and step % 2 == 0, "mesh failed")
        return verify(u, step//2) + verify(u+step//2, step//2)

    n_intervals = sum(verify(j*h, h) for j in range(100))
    print("intervals", n_intervals, "nodes", value.cache_info().currsize,
          "kernel <= -1/32 on [0,100]")


if __name__ == "__main__":
    weights = local()
    print("weights by squared distance", sorted(weights.items()))
    tail(weights)
    radial(weights)
