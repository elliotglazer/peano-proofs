"""PS-T04. Small complete assembly model. No asymptotic test is inferred."""
from collections import Counter
from itertools import combinations


def check(value, detail):
    if not value:
        raise ValueError(detail)


def parity(a):
    return bin(a).count("1") % 2


n = 4
bits = [(i, i) for i in range(n)] + list(combinations(range(n), 2))
interior = [sum(1 << p for p, (i, j) in enumerate(bits)
                if v >> i & 1 and v >> j & 1) for v in range(1 << n)]
words = range(1 << len(bits))
pairs = [(a, b) for a in range(1, 16) for b in range(1, 16) if a != b]


def mask(a, b):
    q = [int(bool(parity(s & a) or parity(s & b))) for s in range(1 << n)]
    m = sum(q[1 << i] << i for i in range(n))
    for r, (i, j) in enumerate(bits[n:], n):
        s = (1 << i) + (1 << j)
        m |= (q[s] ^ q[1 << i] ^ q[1 << j]) << r
    for v in range(1 << n):
        check(parity(m & interior[v]) == q[v], "masked toggles")
    return m


masks = [mask(a, b) for a, b in pairs]


def selector(x):
    return int(bin(x & 7).count("1") >= 2)


def seed(x):
    return (x >> (3 + 3*selector(x))) & 7


def fibers():
    groups = {}
    for x in words:
        key = (selector(x), x & ~(7 << (3 + 3*selector(x))))
        groups.setdefault(key, []).append(seed(x))
    check(all(sorted(s) == list(range(8)) for s in groups.values()), "fiber bijection")
    check(len(groups) == 128, "partition")
    cnt, bad = 0, 0
    for b in range(1, 16):
        q = interior[b]
        for z in words:
            if z & q:
                continue
            i = selector(z)
            if selector(z | q) != i or q & (7 << (3+3*i)):
                bad += 1
                continue
            check(seed(z) == seed(z | q), "paired index")
            outcomes = Counter()
            for m in masks:
                a, c = parity(z & m), parity((z | q) & m)
                outcomes[a, c] += 1
                outcomes[1-a, 1-c] += 1
            check([outcomes[a, c] for a in range(2) for c in range(2)]
                  == [42, 168, 168, 42], "exact law")
            check(105 != outcomes[0, 0], "independent labels should fail")
            cnt += 1
    print("masks=%d distinct=%d, fibers=%d, exact paired laws=%d, skipped=%d"
          % (len(pairs), len(set(masks)), len(groups), cnt, bad))


def prescribe(b, z):
    if b == 15:
        return (1, 0)
    return (parity(z ^ b), parity((z >> 4) ^ b))


def table(exclude):
    labels = [((31*j+11) % len(masks), parity(5*j)) for j in range(8)]
    out = []
    exceptions = set()
    for x in words:
        index, side = labels[seed(x)]
        y = parity(x & masks[index]) ^ side
        cliques = [b for b, m in enumerate(interior)
                   if bin(b).count("1") >= 3 and x & m in (0, m)]
        if cliques:
            exceptions.add(x)
            largest = max(bin(b).count("1") for b in cliques)
            top = [b for b in cliques if bin(b).count("1") == largest]
            b = top[0]
            y = 0
            if not exclude and len(top) == 1:
                y = prescribe(b, x & ~interior[b])[int(bool(x & interior[b]))]
        out.append(y)
    extra = sum(out) - len(words)//2
    old = list(out)
    flip = int(extra > 0)
    choices = [x for x in words if x not in exceptions and out[x] == flip]
    for x in choices[:abs(extra)]:
        out[x] ^= 1
    check(sum(out) * 2 == len(words), "exact balance")
    matched = 0
    for b in range(1, 16):
        h = bin(b).count("1")
        if h < 3:
            continue
        q = interior[b]
        for z in words:
            if z & q:
                continue
            pair = out[z], out[z | q]
            check((old[z], old[z | q]) == pair, "large correction")
            if exclude:
                check(pair == (0, 0), "suppression")
            elif pair != prescribe(b, z):
                check(b != 15 and any(c != b and bin(c).count("1") == h
                      and x & m in (0, m) for c, m in enumerate(interior)
                      for x in (z, z | q)), "miss without competitor")
                continue
            matched += 1
    print("exclude=%d, large words=%d, flips=%d, large matches=%d/65"
          % (exclude, len(exceptions), abs(extra), matched))


if __name__ == "__main__":
    fibers()
    table(False)
    table(True)
