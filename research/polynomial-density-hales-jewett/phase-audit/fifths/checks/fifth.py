"""Exact finite regressions for the fifth-root synthesis and sparse pair estimates."""
from itertools import product
from collections import Counter


def check(statement):
    if not statement:
        raise ArithmeticError("regression")


E = range(5)
def scale(s, x):
    return tuple(s*a % 5 for a in x)


def beta(x, y):
    return sum(a*b*c for a, b, c in zip(x, y, (1, 1, -1, -1))) % 5


def wt(x):
    return sum(a != 0 for a in x)


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def orbit(x):
    return {scale(a, x) for a in (1, 2, 3, 4)}


def star(x, y):
    return min(dist(x, z) for z in orbit(y))


def opp(x, y):
    return x == y or x == scale(-1, y)


def rank_two(p, q):
    return any(p) and any(q) and p not in orbit(q)


def isotropic():
    null = [v for v in product(E, repeat=4) if beta(v, v) == 0]
    tally = Counter()
    for p, q in product(null, repeat=2):
        if beta(p, q):
            continue
        a, b, c, d = list(zip(p, q))
        if any(not any(u) for u in (a, b, c, d)):
            continue
        if rank_two(p, q):
            for i in range(1, 4):
                cols = (a, b, c, d)
                j, k = [u for u in (1, 2, 3) if u != i]
                check(bool(rank_two(a, cols[i])) == bool(rank_two(cols[j], cols[k])))
        else:
            r = p if any(p) else q
            sq = [(a*a*c) % 5 for a, c in zip(r, (1, 1, -1, -1))]
            check(sorted(sq) == [1, 1, 4, 4])
        hits = (opp(c, a) and opp(d, b), opp(d, a) and opp(c, b),
                opp(b, scale(2, a)) and opp(d, scale(2, c)))
        check(any(hits))
        if star(a, b):
            check(sum(hits) == 1 and not hits[2])
        tally[1+int(rank_two(p, q)), sum(hits)] += 1
    print("isotropic rows", len(null), "positive ranks and pairing multiplicities",
          sorted(tally.items()))
    check(len(tally) >= 2)
    # In F13 there are non-permutation orthogonal rotations.
    check((2**2+6**2) % 13 == 1 and 2*6+6*(-2) == 0)
    print("negative control F13 orthogonal column (2,6) has two nonzero entries")


def rectangles():
    ncases = low = 0
    def rect(z, u, v):
        return (z, (z+u+v) % 5, (z+u) % 5, (z+v) % 5)
    for z, u, v, w, r, s in product(E, repeat=6):
        check(beta(rect(z, u, v), rect(w, r, s)) == (u*s+v*r) % 5)
    for n in range(1, 4):
        for u, v in product(product(E, repeat=n), repeat=2):
            pairs = sum((u[i]*v[j]+v[i]*u[j]) % 5 != 0
                        for j in range(n) for i in range(j+1))
            check(4*pairs >= wt(u)*wt(v))
            low += pairs < wt(u)*wt(v)
            ncases += 1
    check(low > 0)
    print("rectangle pairings 15625, count tests", ncases, "full-product failures", low)
    tested = 0
    for d in range(1, 101):
        for t in range(1, d+1):
            num = (15*(d+t))**(32*t)
            exponent = (144*32-d if t <= 16 else 160*t-2*t*t-2*(d-t)) + 2*t*d
            check(num <= (t**(32*t)) << exponent)
            tested += 1
    h = 2**36
    check(h >= 11*8*10**8 and (1 << 40) > 1250*40000*41)
    check(1+2*(625**2+625*2**157) < 2**170)
    check(1+1250*(625**2+625*2**157) < 2**180)
    check(625*2**163 < 2**180)
    print("exact rectangle cost exponents", tested, "constant budgets passed")


def split():
    k, j = 12, 1
    one = (1,)*k
    masses = {one: 3, scale(2, one): 6, (2,)+one[1:]: 5,
              (4,)*4+(0,)*8: 7, (4,)*4+(1,)+(0,)*7: 3}
    total = sum(masses.values())
    near = sum(masses[x]*masses[y] for x, y in product(masses, repeat=2)
               if 1 <= star(x, y) <= j)
    mu = Counter()
    for x in masses:
        check(10*wt(x) >= k and scale(-1, x) not in masses)
        for y in orbit(x):
            mu[y] += masses[x]
    check(sum(mu.values()) == 4*total)
    expected = sum(mu[x]*mu[y]*(1 << (k-dist(x, y)))
                   for x, y in product(mu, repeat=2) if x != y)
    diagonal = sum(m*m for m in mu.values())
    actual = 0
    for bits in range(1 << k):
        keep = [i for i in range(k) if bits & (1 << i)]
        fibers, tops = Counter(), Counter()
        for x, m in mu.items():
            w = tuple(x[i] for i in keep)
            fibers[w] += m
            tops[w] = max(m, tops[w])
        check(sum(m*tops[w] for w, m in fibers.items()) >= diagonal)
        actual += sum(m*m for m in fibers.values()) - diagonal
    check(actual == expected and 0 < expected <= 16*((near << k)+(total**2 << (k-j))))
    print("split tests", 1 << k, "total, nearby, scaled collisions", total, near, actual)
    # Simultaneous alignment of retained coordinates of a projectively near pair
    # can identify either [y] or [2y], and the latter must be charged.
    y = (2,)*5+(1,)
    x = (1,)*6
    check(star(x, y) == 1 and min(dist(x, y), dist(x, scale(-1, y))) > 1)
    print("negative control signed distance misses a scalar-near pair")
    for q in (1, 2, 3):
        for u in product(E, repeat=q):
            if not any(u):
                continue
            for d, e in product(product(E, repeat=2), repeat=2):
                c = sum((a*(b-r)) % 5 != 0 for a in u for b, r in zip(d, e))
                check(c == wt(u)*dist(d, e))
    print("crossing Hamming exponents passed")


isotropic()
rectangles()
split()


def dispersion():
    # Over all 12^4 four-tuples in the two-dimensional construction,
    # compare the bilinear defect to the matching rule. Here m=6.
    labels = [(0, 1)]+[(1, a) for a in E]
    m = len(labels)
    col = [scale(c, L) for L in labels for c in (1, 2)]
    exact = 0
    matrices = set()
    for ids in product(range(2*m), repeat=4):
        a,b,c = (sum(col[j][i]*col[j][l] for j in ids) % 5
                 for i,l in ((0,0),(0,1),(1,1)))
        freq = Counter(ids)
        balanced = all(freq[i] == freq[i+1] for i in range(0,2*m,2))
        check(balanced == (a == b == c == 0))
        if balanced:
            exact += 1
        else:
            matrices.add((a,b,c))
    check(exact == 6*m+12*m*(m-1))
    minimum = 625
    for a,b,c in matrices:
        nonzero = sum((a*u*x+b*u*y+b*v*x+c*v*y) % 5 != 0
                      for u,v,x,y in product(E, repeat=4))
        minimum = min(minimum, nonzero)
        check(nonzero >= 400)
    print("dispersion exact tuples", exact, "defects", len(matrices),
          "minimum ordered discrepancies per block", minimum)


dispersion()
