"""Finite controls for Euler classes and finite sums in permutation powers.
No stable map or assertion for unbounded p is certified by these loops.
"""
from itertools import product
from math import factorial, isqrt


def require(flag, message):
    if not flag:
        raise ValueError(message)


def acts(p):
    return [tuple((a*j+b) % p for j in range(p)) for a in range(1, p) for b in range(p)]


def rename(c):
    labels = {}
    return tuple(labels.setdefault(i, len(labels)) for i in c)


def parts(n):
    if n == 1:
        yield (0,)
    else:
        for a in parts(n-1):
            for b in range(max(a)+2):
                yield a+(b,)


def centre(c):
    n, s = len(c), sum(c)
    return tuple(n*x-s for x in c)


def words():
    pure = mixed = nd = checks = 0
    for p, bound in [(3, 4), (5, 4), (7, 3), (11, 2)]:
        group = acts(p)
        for r in range(2, bound+1):
            for c in product(range(r), repeat=p):
                u = centre(c)
                require(sum(u) == 0 and bool(any(u)) == (len(set(c)) > 1), "direction")
                if not any(u):
                    pure += 1
                    continue
                mixed += 1
                for g in group:
                    require(centre([c[j] for j in g]) == tuple(u[j] for j in g),
                            "equivariance")
                    checks += 1
                if len(set(c)) < p:
                    nd += 1
                    require(all(rename(c[h:]+c[:h]) != rename(c) for h in range(1, p)),
                            "translation")
        require(all(rename(g) == tuple(range(p)) for g in group), "all distinct")
    require((pure, mixed, nd, checks) == (25, 5736, 5706, 348420), "words")
    print("pure, mixed, nondiscrete mixed, equivariances", pure, mixed, nd, checks)


def flags():
    vertices = chains = fixed = 0
    for p in [3, 5, 7]:
        g = acts(p)
        qq = [q for q in parts(p) if 1 < len(set(q)) < p]
        stab, point = {}, {}
        for q in qq:
            vertices += 1
            stab[q] = {i for i, s in enumerate(g) if rename(q[j] for j in s) == q}
            require(0 in stab[q] and not (stab[q] & set(range(1, p))), "stabilizer")
            if len(stab[q]) > 1:
                common = [j for j in range(p) if all(g[i][j] == j for i in stab[q])]
                require(len(common) == 1, "fixed point")
                point[q] = common[0]
        for a, b in product(qq, repeat=2):
            if max(a) >= max(b) or len(set(zip(a, b))) != max(b)+1:
                continue
            chains += 1
            if len(stab[a] & stab[b]) > 1:
                fixed += 1
                require(point[a] == point[b], "face")
    require((vertices, chains, fixed) == (928, 16879, 2647), "flags")
    print("partitions, strict pairs, nonfree pairs", vertices, chains, fixed)

def choose(forms, h, last):
    # Coefficients in increasing order. Each tuple is a linear form.
    require(h >= 1 and all(len(v) == h and any(v) for v in forms), "bad form")
    for t in range(last+1):
        if all(sum(a*t**k for k, a in enumerate(v)) for v in forms):
            return t
    raise ValueError("no tip")


def hyperplanes(h, b):
    forms = []
    for i in range(b):
        f = [1]
        for j in range(i*(h-1), (i+1)*(h-1)):
            f = [v-j*w for v, w in zip([0]+f, f+[0])]
        forms.append(f)
    return forms


def obstruction():
    # Integer representatives, checked modulo the prime after multiplication.
    primes = [p for p in range(3, 252, 2) if all(p % j for j in range(2, isqrt(p)+1))]
    for p in primes:
        for m in range(1, 9):
            require(pow(factorial(p-1), m, p) == (-1)**m % p, "Euler coefficient")
            require(all(pow(t, p-1, p) == 1 for t in range(1, p)), "averaging")
    for p in [3, 5, 7, 11]:
        def carry(x, y):
            return (x+y)//p
        for x, y, z in product(range(p), repeat=3):
            require(carry(x, y)+carry((x+y) % p, z) ==
                    carry(y, z)+carry(x, (y+z) % p), "carry")
        for l in [1, 2, 3]:
            boundary = {}
            pairing = 0
            for word in product(range(p), repeat=l):
                pairing += all(carry(1, b) == 1 for b in word)
                v = tuple(t for b in word for t in (1, b))
                if 0 in v:
                    continue
                faces = [v[1:]] + [v[:i]+((v[i]+v[i+1]) % p,)+v[i+2:]
                                    for i in range(len(v)-1)]+[v[:-1]]
                for i, f in enumerate(faces):
                    if 0 not in f:
                        boundary[f] = boundary.get(f, 0)+(-1)**i
            require(pairing == 1 and all(k % p == 0 for k in boundary.values()), "cycle")
    print(len(primes), "primes, 8 powers, 12 normalized cycles")


def dimension(d, p, m):
    require(m > 0 and 0 <= d < 2*m*(p-1), "ray dimension")


def charts(d, p, m):
    dimension(d+p-2, p, m)


def main():
    words()
    flags()
    obstruction()
    for h, b in product(range(2, 11), range(1, 13)):
        require(choose(hyperplanes(h, b), h, b*(h-1)) == b*(h-1), "integer grid")
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        charts(p-1, p, 1)
        dimension(2*p-3, p, 1)
    for f, msg in [(lambda: choose([(0, 0)], 2, 5), "bad form"),
                   (lambda: choose(hyperplanes(5, 4), 5, 15), "no tip"),
                   (lambda: charts(7, 7, 1), "ray dimension"),
                   (lambda: dimension(24, 7, 2), "ray dimension")]:
        try:
            f()
        except ValueError as exc:
            require(str(exc) == msg, "unexpected rejection")
        else:
            raise ValueError("bad control accepted")
    print("108 grids; 16 endpoints; 4 rejections")


if __name__ == "__main__":
    main()
