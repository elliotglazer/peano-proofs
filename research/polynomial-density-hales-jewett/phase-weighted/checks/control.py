"""Small exact diagnostics for the weighted and inverse arguments. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def wt(v):
    return bin(v).count("1")


def parity(v):
    return wt(v) % 2


def supports(n, d, ordered):
    seq = product(range(n), repeat=d) if ordered else combinations_with_replacement(range(n), d)
    return [sum(1 << i for i in set(x)) for x in seq]


def move_bits(supp, sites):
    return sum(1 << i for i, s in enumerate(supp) if not s & ~sites)


def legal(n, supp):
    for b in range(1, 1 << n):
        m = move_bits(supp, b)
        for x in range(1 << len(supp)):
            if x & m == 0:
                yield b, x, x | m


def small_symmetric():
    n = 4
    supp = supports(n, 2, False)
    changes = {b: move_bits(supp, b) for b in range(1, 1 << n)}
    maxima = [max(wt(b) for b, m in changes.items() if x & m in (0, m))
              for x in range(1 << len(supp))]
    thresholds = [1, 2, 4]
    trials, worst, split, control = 0, Q(0), 0, None
    for b, x, y in legal(n, supp):
        trials += 1
        a, c = sorted((maxima[x], maxima[y]))
        assert wt(b) <= a <= c <= a + wt(b) <= 2*a
        split_here = sum(a < t <= c for t in thresholds)
        split += split_here
        assert split_here <= 1
        for count in (1, 2):
            choices = list(combinations(range(n), count))
            masks = [sum(1 << j for j, s in enumerate(supp)
                         if any(s >> i & 1 for i in sites)) for sites in choices]
            assert len(set(map(wt, masks))) == 1
            damaged = sum(x & m != y & m for m in masks)
            assert Q(damaged, len(choices)) <= Q(count * wt(b), n)
            mismatch = sum((maxima[x] >= t) != (maxima[y] >= t)
                           or (c < t and x & m != y & m)
                           for t in thresholds for m in masks)
            frac = Q(mismatch, len(choices)*len(thresholds))
            worst = max(worst, frac)
            assert frac == Q(split_here, len(thresholds)) + (
                Q(damaged, len(choices))*Q(sum(c < t for t in thresholds), len(thresholds)))
            if count == 1 and wt(b) == 1 and x & masks[0] != y & masks[0]:
                control = True
    assert control and split > 0
    print("PT-C1 symmetric n=4 legal pairs", trials, "threshold splits", split)
    print("PT-C1 small-grid max branch mismatch", worst, "fixed singleton seed fails pointwise")


# F_2[x]/(x^4+x+1) in polynomial basis.
def mul(x, y):
    out = 0
    for j in range(4):
        if y >> j & 1:
            out ^= x
        x <<= 1
        if x & 16:
            x ^= 19
    return out


def field_schedule():
    n, d = 4, 2
    assert all(any(mul(x,y) == 1 for y in range(1,16)) for x in range(1,16))
    sub = {x for x in range(16) if mul(mul(x,x),mul(x,x)) == x}
    kernels = sorted({tuple(sorted(mul(x,y) for x in sub)) for y in range(1,16)})
    L = len(kernels)
    assert sub == {0,1,6,7} and L == (2**n - 1)//(2**gcd(n,d)-1) == 5
    assert all(sum(x in kernel for kernel in kernels) == 1 for x in range(1,16))
    supp = supports(n,d,True)
    masks = []
    for kernel in kernels:
        table = [int(s not in kernel) for s in range(16)]
        for i in range(n):
            for s in range(16):
                if s >> i & 1:
                    table[s] ^= table[s ^ (1 << i)]
        assert all(not table[s] or 1 <= wt(s) <= d for s in range(16))
        masks.append(sum(1 << supp.index(s) for s, b in enumerate(table) if b))
    assert len(set(masks)) == L
    for b in range(1,16):
        assert sum(parity(move_bits(supp,b) & m) for m in masks) == 4
    # Flip the duplicate coordinate with support {0,1} in every mask.
    assert any(sum(parity(move_bits(supp,b) & (m ^ (1 << 4))) for m in masks) != 4
               for b in range(1,16))

    def offset(x):
        code = 0
        for i,j in combinations(range(4),2):
            bit = (x >> (4*i+j)) & 1
            other = (x >> (4*j+i)) & 1
            code = 3*code + (0 if bit == other else 1 + bit)
        return code % (2*L)

    labels = [offset(x) for x in range(1 << len(supp))]
    def value(x, shift):
        j = (labels[x]+shift) % (2*L)
        return (-1)**(parity(masks[j % L] & x) + (j >= L))

    tables = [[value(x,j) for x in range(len(labels))] for j in range(2*L)]
    for j,t in enumerate(tables):
        assert sum(t) == 0
        assert all(t[x] == -tables[(j+L) % (2*L)][x] for x in range(len(t)))
    trials = 0
    for b,x,y in legal(n,supp):
        trials += 1
        assert labels[x] == labels[y]
        assert sum(t[x]*t[y] for t in tables) == -6
        assert sum(t[x] == t[y] == 1 for t in tables) == 1
    print("PT-C2 ordered n=4 kernels", kernels)
    print("PT-C2", trials, "legal pairs across 10 balanced tables, product -3/5, inclusion 1/10")
    print("PT-C2 duplicate coefficient changes exact pair expectation")


def locking():
    supp = supports(3,3,False)
    assert len(supp) == 10
    pairs = [(supp.index(s), len(supp)-1-supp[::-1].index(s)) for s in (3,5,6)]
    top = supp.index(7)
    def partial(x):
        d = tuple((x >> i ^ x >> j) & 1 for i,j in pairs)
        locked = any(d)
        topbit = (x >> top) & 1
        key = (d, topbit if locked else -1)
        free = locked
        return key, free
    slices = {}
    for x in range(1024):
        key, free = partial(x)
        fixed = x & ~(1 << top) if free else x
        labels = slices.setdefault((fixed,free),set())
        assert key not in labels
        labels.add(key)
    for _,x,y in legal(3,supp):
        assert partial(x) == partial(y)
    count = sum(partial(x)[1] for x in range(1024))
    assert count == 896
    assert all(len(v) == (2 if free else 1) for (_,free),v in slices.items())
    assert partial(0)[0] == partial(1 << top)[0]
    print("PT-C3 symmetric cubic n=3 locked", count, "/1024. Unfixed common bit would repeat seed")


def balance():
    outcomes = 0
    for t in range(256):
        good = [j for j in range(8) if t >> j & 1]
        if len(good) <= 4:
            continue
        r = len(good)-4
        pool = [j for j in good if j >= 2]
        choices = list(combinations(pool, r))
        assert choices
        outcomes += len(choices)
        assert all(len(good) - len(c) == 4 for c in choices)
        for j in range(8):
            p = Q(sum(j in c for c in choices),len(choices))
            assert p == (Q(r, len(pool)) if j in pool else 0)
            assert p <= Q(4*r, 8)
    # The first possible choice need not obey the marginal bound.
    assert 2 in next(combinations([2,3,4], 1)) and 1 > Q(4,8)
    print("PT-C4 rebalancing outcomes", outcomes, "deterministic first flip fails bound")


def interpolation():
    # Twice real part and 2/sqrt(3) times imaginary part of sixth roots.
    values = [(2,0), (1,1), (-1,1), (-2,0), (-1,-1), (1,-1)]
    def interpolant(j, component):
        out = Q(0)
        for center in (1,2,3):
            weight = Q(1)
            for h in (1,2,3):
                if h != center:
                    weight *= Q(j-h,center-h)
            out += values[center][component]*weight
        return out
    for k in (0,1):
        assert all(interpolant(j,k) == values[j][k] for j in (1,2,3))
    failures = 0
    on = 0
    for u in product(range(16),repeat=3):
        j = [wt(x) for x in u]
        f = [values[x][0] for x in j]
        p = [interpolant(x,0) for x in j]
        g = [a-b for a,b in zip(f,p)]
        target = f[0]*f[1]*f[2]
        result = p[0]*p[1]*p[2]+g[0]*p[1]*p[2]+p[0]*g[1]*p[2]+p[0]*p[1]*g[2]
        if sum(x not in (1,2,3) for x in j) <= 1:
            assert target == result
            on += 1
        else:
            failures += int(target != result)
    assert failures
    print("PT-C5 retained tensor equals target on",on,"points, exceptional mismatches", failures)


def common_exterior():
    # One bit each for interior, exterior. Exterior-only sign.
    # P projects to constants in the interior.
    val = [[Q((-1)**z) for z in (0,1)] for _ in (0,1)]
    norm = sum((sum(val[i][z] for i in range(2))/2)**2 for z in range(2))/2
    same = sum(val[i][z]*val[j][z] for i,j,z in product(range(2),repeat=3))/8
    separate = sum(val[i][z]*val[j][w] for i,j,z,w in product(range(2),repeat=4))/16
    assert norm == same == 1 and separate == 0
    for fi in range(-10,11):
        f=Q(fi,10)
        for gi in range(-100,101):
            g=Q(gi,10)
            assert f*max(-1,min(1,2*g)) >= 2*f*g-g*g
    print("PT-C6 projected norm",norm,"common exterior",same,"independent exterior",separate)
    print("PT-C6 checked clipped inequality on 4221 rational pairs")


if __name__ == "__main__":
    small_symmetric()
    field_schedule()
    locking()
    balance()
    interpolation()
    common_exterior()
