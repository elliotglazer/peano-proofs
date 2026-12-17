"""HJ-R8. Controls for ordered replacement and finite character tests.

Use integer calculations only. The kernel test uses a small list length to
check the exact identities independently of the final concentration bounds.
"""
from itertools import product
from math import comb, prod


def require(x):
    if not x:
        raise ValueError("failed finite identity")


def unions():
    # All two-colour cardinality profiles on five positions.
    profiles = 0
    for C in product(range(2), repeat=5):
        require(any(C[a-1] == C[b-1] == C[a+b-1]
                    for a in range(1, 5) for b in range(1, 6-a)))
        profiles += 1
    # Without stabilization by cardinality, making disjoint sets successive
    # by moving sites in a fixed ambient word is invalid.
    def palette(pair):
        a, b = pair
        return {min(U) % 2 for U in (a, b, a | b)}
    require(len(palette(({1}, {3}))) == 1)
    require(len(palette(({1}, {2}))) == 2)
    print("cardinality profiles", profiles, "unstabilized replacement rejected")


G = tuple(product(range(4), repeat=2))
zero = (0, 0)
powers = ((1, 0), (0, 1), (-1, 0), (0, -1))


def dot(v, z):
    return (v[0]*z[0]+v[1]*z[1]) % 4


def add(u, v, c=1):
    return tuple((x+c*y) % 4 for x, y in zip(u, v))


def linear(a, v):
    return tuple(sum(c*x[i] for c, x in zip(a, v)) % 4 for i in range(2))


def squared(indices):
    return sum(sum(powers[t][i] for t in indices)**2 for i in range(2))


def test(v, K):
    l = 3
    common = ((0, 1),)*len(v)
    box = set()
    for u in product(range(-K, K+1), repeat=len(v)):
        z = linear(u, v)
        if z == zero:
            require(linear(u, common) == zero)
        box.add(z)
    tests = [a for a in G if a not in box]
    require(tests)
    D = []
    for i in range(l):
        D.append({x: prod((4, 2, 0, 2)[(dot(a, x)-i) % 4]**K for a in v)
                  for x in G})
        require(sum(D[i].values()) >= len(G)*comb(2*K, K)**len(v))
        for a in tests:
            require(all(sum(D[i][x]*powers[dot(a,x)][j] for x in G) == 0
                        for j in range(2)))
    mass = 0
    means = {a: 0 for a in tests}
    moments = {(a, b): 0 for a in tests for b in tests}
    for points in product(G, repeat=l):
        w = prod(D[i][x] for i, x in enumerate(points))
        if not w:
            continue
        mass += w
        values = {a: squared([dot(a, x) for x in points]) for a in tests}
        for a in tests:
            means[a] += w*values[a]
            for b in tests:
                moments[a, b] += w*values[a]*values[b]
    require(mass == prod(sum(d.values()) for d in D))
    require(all(y == l*mass for y in means.values()))
    off = on = 0
    for (a, b), s in moments.items():
        cov = mass*s-means[a]*means[b]
        if add(a, b) not in box and add(a, b, -1) not in box:
            require(cov == 0)
            off += 1
        elif cov:
            on += 1
    require(on > 0)
    return off, on


def main():
    unions()
    off = on = broken = 0
    for K in (1, 2, 3):
        for v in (((1, 0), (1, 0)), ((1, 0), (1, 2))):
            x, y = test(v, K)
            off += x
            on += y
        # The relation v1 + v2=0 would be false for the repeated
        # target (0,1), (0,1). Its prescribed first-angle mean is below one.
        v = ((1, 0), (3, 0))
        total = sum(prod((4, 2, 0, 2)[(dot(a, x)-1) % 4]**K for a in v) for x in G)
        broken += (total < len(G)*comb(2*K, K)**len(v))
    require(off > 0 and broken == 3)
    print("tilted covariance zeros", off, "nonzero allowed pairs", on,
          "inconsistent relation rejected", broken)


if __name__ == "__main__":
    main()
