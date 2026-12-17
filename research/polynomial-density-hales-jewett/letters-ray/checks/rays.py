#!/usr/bin/env python3
"""Exact finite spot checks for pure rays, restrictions and transport.
No external dependencies. All half-slices use Z/4 with the pairing xy/4.
Inputs and phases are discrete. Assertions are independent of -O.
"""

from itertools import product
from math import gcd


def require(statement):
    if not statement:
        raise AssertionError("failed a pure-ray identity")


def add(u, v):
    return tuple((x + y) % 4 for x, y in zip(u, v))


def scale(t, u):
    return tuple((t * x) % 4 for x in u)


def cyclic_order(u):
    return 4 // gcd(4, *u)


def subgroups(n):
    # All one- and two-generator subgroups with a direct presentation.
    # Every subgroup of (Z/4)^2 has such a presentation by elimination.
    ambient = list(product(range(4), repeat=n))
    seen = set()
    for u, v in product(ambient, repeat=2):
        d, e = cyclic_order(u), cyclic_order(v)
        if d < e:
            continue
        table = {add(scale(t, u), scale(s, v)): (t, s)
                 for t in range(d) for s in range(e)}
        if len(table) != d*e or frozenset(table) in seen:
            continue
        seen.add(frozenset(table))
        yield table, d, e


def cyclic_phases(d):
    # Values of 8 q(u) and 8 B(u,u) modulo 8, with q(0)=0.
    for v in range(8):
        for polar in range(0, 8, 8 // d):
            if not (d * v + d * (d-1)//2 * polar) % 8:
                yield v, polar


def phases(d, e):
    for (a, b), (c, f), g in product(cyclic_phases(d),
                                       cyclic_phases(e),
                                       range(0, 8, 8 // gcd(d, e))):
        yield {(t, s): (t*a + s*c + t*(t-1)//2*b +
                        s*(s-1)//2*f + t*s*g) % 8
               for t in range(d) for s in range(e)}


def normal(z):
    # -1 is off the support. The first nonzero vector value is fixed.
    shift = next((v for v in z if v >= 0), 0)
    return tuple(-1 if v < 0 else (v - shift) % 8 for v in z)


def ray_set(n):
    ambient = list(product(range(4), repeat=n))
    index = {v:i for i, v in enumerate(ambient)}
    rays = set()
    for table, d, e in subgroups(n):
        rest = set(ambient)
        rules = list(phases(d, e))
        while rest:
            base = min(rest)
            rest.difference_update(add(base, x) for x in table)
            for rule in rules:
                code = [-1] * len(ambient)
                for x, ts in table.items():
                    code[index[add(base, x)]] = rule[ts]
                key = normal(code)
                require(key not in rays)
                rays.add(key)
    return rays


# Exact arithmetic in Z[zeta_8] in the basis 1,z,z^2,z^3.
def twist(v, s):
    return tuple(v[(k-s) % 4] * (1 if (s-k) % 8 in (0,5,6,7)
                                    else -1) for k in range(4))


def norm(z):
    # returns the rational and sqrt(2) coefficients of |z|^2.
    a, b, c, d = z
    return (a*a+b*b+c*c+d*d, a*b-a*d+b*c+c*d)


def evaluate(z, edge):
    vals = []
    for x, y in product(range(4), repeat=2):
        v = [0] * 4
        for j, r in enumerate(z):
            if r >= 0:
                a, b = divmod(j, 4)
                m = (r + 2*(edge*a*b+a*x+b*y)) % 8
                v[m % 4] += 1 if m < 4 else -1
        vals.append(tuple(v))
    support = [v for v in vals if v != (0, 0, 0, 0)]
    require(support)
    ref = support[0]
    require(norm(ref)[0] * len(support) == 16 * sum(v >= 0 for v in z))
    require(norm(ref)[1] == 0)
    roots = {twist(ref, k): k for k in range(8)}
    require(len(roots) == 8)
    roots[(0, 0, 0, 0)] = -1
    return tuple(roots[v] for v in vals)


def lifts():
    # On the physical sites use pi:Z/8 -> Z/4. The repeated letter
    # carries offsets independently; pi has no group-homomorphic section.
    require(all(4 * t % 8 for t in (1, 5)))
    maps = []
    for a, b in product(range(4), repeat=2):
        maps.append(tuple(4*((t+a) % 4)+(t+b) % 4 for t in range(8)))
    for c in range(4):
        maps.append(tuple(4*c+(t % 4) for t in range(8)))
        maps.append(tuple(4*(t % 4)+c for t in range(8)))
    return maps


def examine():
    one, two = ray_set(1), ray_set(2)
    require(len(one) == 28)
    masks = lifts()
    slices, lost, wrong, checked = 0, 0, 0, 0
    for edge in (0, 1):
        images = set()
        for z in two:
            old = evaluate(z, edge)
            images.add(old)
            for index in masks:
                pulled = tuple(old[j] for j in index)
                require(pulled[:4] == pulled[4:])
                reduced = normal(pulled[:4])
                if max(reduced) < 0:
                    lost += 1
                else:
                    require(reduced in one)
                slices += 1
            # A deliberately nonlinear reindexing of Z/4 is not a
            # letter offset. It does not preserve the entire ray set.
            trial = normal(tuple(old[4*i+j] for i in (1, 0, 2, 3)
                                 for j in range(4)))
            wrong += int(trial not in two)
            checked += 1
        require(images == two)
    require(0 < lost < slices and 0 < wrong < checked)
    print("rays_Z4=%d rays_Z4_squared=%d" % (len(one), len(two)))
    print("images=%d slice_tests=%d vanishing=%d" % (checked, slices, lost))
    print("nonlinear_maps_failing_purity=%d" % wrong)


if __name__ == "__main__":
    examine()
