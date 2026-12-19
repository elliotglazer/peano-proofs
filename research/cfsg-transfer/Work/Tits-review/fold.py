"""Independent F4 root, Laurent identity, inversion and filtration calculations."""

from collections import Counter
from itertools import product
from binary import I, O, R, S, coeff, inverse, model, mul, order, power, r, require, s, value, w

weights = model["weights"]
h = (11, 21, 15, 8)
cartan = [(2, -1, 0, 0), (-1, 2, -2, 0), (0, -1, 2, -1), (0, 0, -1, 2)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def mix(a, i, b, j):
    return tuple(i*x+j*y for x, y in zip(a, b, strict=True))


def reflect(a, k):
    return mix(a, 1, cartan[k], -a[k])


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b, strict=True))


def pmul(*terms):
    # Finite Laurent polynomials in two indeterminates with matrix coefficients.
    p = {(0, 0): I}
    for f in terms:
        nxt = {}
        for (i, j), a in p.items():
            for (k, l), b in f.items():
                z = (i+k, j+l)
                c = add(nxt.get(z, O), mul(a, b))
                if c != O:
                    nxt[z] = c
                else:
                    nxt.pop(z, None)
        p = nxt
    return p


def letter(p, i, j):
    return {(d*i, d*j): u for d, u in enumerate(p) if u != O}


def moves(g):
    return [(i, j) for j, v in enumerate(g) for i in range(26) if v & 1 << i]


def shift(p):
    roots = {mix(weights[i], 1, weights[j], -1) for i, j in moves(p[1])}
    require(len(roots) == 1, "linear shift")
    a, = roots
    require(p[0] == I and all(mix(weights[i], 1, weights[j], -1) == tuple(2*k for k in a)
                              for i, j in moves(p[2])), "quadratic shift")
    return a


for i, v in enumerate(w):
    require(order(v, 2) and all(tuple(weights[j]) == reflect(weights[k], i)
                                for j, k in moves(v)), "reflection")
    t = {(d, 0): tuple((1 << j) if u[i] == d else 0 for j, u in enumerate(weights))
         for d in {u[i] for u in weights}}
    W = {(0, 0): v}
    X, Y = coeff[1, i], coeff[-1, i]
    require(pmul(letter(X, 1, 0), letter(Y, -1, 0), letter(X, 1, 0)) == pmul(t, W),
            "torus identity")
    require(pmul(letter(X, 1, 0), W) ==
            pmul(letter(Y, -1, 0), t, letter(X, -1, 0)), "Bruhat identity")

roots, dual, queue = {}, {}, []


def record(p, b):
    a = shift(p)
    if a in roots:
        require(roots[a] == p and dual[a] == b, "path independence")
    else:
        require(len(roots) < 48, "root cap")
        roots[a], dual[a] = p, b
        queue.append(a)


for i in range(4):
    require(shift(coeff[1, i]) == cartan[i] and dot(cartan[i], h) == 1, "simple")
    record(coeff[1, i], cartan[3-i])
for a in queue:
    for i, g in enumerate(w):
        p = tuple(mul(g, m, g) for m in roots[a])
        require(shift(p) == reflect(a, i), "root reflection")
        record(p, reflect(dual[a], 3-i))
    require(pmul(letter(roots[a], 1, 0), letter(roots[a], 0, 1)) ==
            {(i, j): v for i, j, v in [(0, 0, I), (1, 0, roots[a][1]), (0, 1, roots[a][1]),
                                       (2, 0, roots[a][2]), (0, 2, roots[a][2])] if v != O},
            "additive letter")
require(len(roots) == 48 and all(roots[tuple(-x for x in cartan[i])] == coeff[-1, i]
                                 for i in range(4)), "signed roots")
height = {a: dot(a, h) for a in roots}
positive = {a for a in roots if height[a] > 0}
require(len(positive) == 24 and all(dual[dual[a]] == a != dual[a] and dual[a] in positive
                                    for a in positive), "partner pairs")
for i in range(4):
    require({a for a in positive if reflect(a, i) not in positive} == {cartan[i]},
            "simple inversion set")
print("Laurent identities 8, additive letters 48, positive pairs 12")

pairs = terms = 0
stats = Counter()
for a, b in product(roots, repeat=2):
    if a == b or tuple(-k for k in a) == b:
        continue
    pairs += 1
    # First find a short product at one by exhaustive subset tests.
    options = [(i, d-i, mix(a, i, b, d-i)) for d in range(2, 6) for i in range(1, d)
               if mix(a, i, b, d-i) in roots]
    x, y = value(roots[a]), value(roots[b])
    lhs = mul(x, y, x, y)
    choices = []
    for mask in range(1 << len(options)):
        subset = [p for j, p in enumerate(options) if mask & (1 << j)]
        if mul(I, I, *(value(roots[c]) for _, _, c in subset)) == lhs:
            choices.append(subset)
    require(len(choices) == 1, "commutator search")
    subset, = choices
    # Then compare all coefficients in F2[t,u], without relying on the grid at one.
    x, y = letter(roots[a], 1, 0), letter(roots[b], 0, 1)
    require(pmul(x, y, x, y) == pmul(*(letter(roots[c], i, j) for i, j, c in subset)),
            "polynomial commutator")
    if a in positive and b in positive:
        stats[len(subset)] += 1
        for _, _, c in subset:
            require(height[c] > max(height[a], height[b]) and
                    height[dual[c]] > max(height[dual[a]], height[dual[b]]),
                    "two-height condition")
            terms += 1
print("polynomial commutators", pairs, "positive pairs by number of terms", sorted(stats.items()))
print("two-height inequalities", terms)

weyl = {I: I}
elements = [I]
for g in elements:
    for i in range(4):
        a, b = mul(g, w[i]), mul(weyl[g], w[3-i])
        if a not in weyl:
            require(len(elements) < 1152, "Weyl cap")
            weyl[a] = b
            elements.append(a)
        require(weyl[a] == b, "Weyl reversal")
nonzero = [j for j, v in enumerate(weights) if any(v)]
paths = {tuple(g[j] for j in nonzero) for g in elements}
axes = {I[j] for j in nonzero}
require(len(nonzero) == len(axes) == 24 and len(paths) == len(weyl) == 1152
        and all(set(p) == axes for p in paths), "nonzero weight permutations")
fixed = {g for g in weyl if weyl[g] == g}
require(len(fixed) == 16 and {S, R} <= fixed, "fixed Weyl")
cells = []
for g in fixed:
    gi = inverse(g)
    inversion = {a for a in positive if height[shift(tuple(mul(gi, m, g) for m in roots[a]))] < 0}
    require({dual[a] for a in inversion} == inversion, "inversion pairs")
    cells.append(1 << (len(inversion)//2))
require(sum(cells) == 8775, "cell sum")
print("Weyl", len(weyl), "fixed", len(fixed), "sum", sum(cells), "cells", sorted(cells))
require(2**12*sum(cells) == 1755*20480 == 35942400, "full group")

# A separate check of both small fixed subgroups, using the coefficient graph.
from binary import x, induces

for letters, g, n in [([x[0], x[3]], s, 2),
                      ([x[1], x[2], mul(w[2], x[1], w[2]), mul(w[1], x[2], w[1])], r, 4)]:
    small = {mul(I, I, *(m for m, on in zip(letters, mask, strict=True) if on))
             for mask in product([False, True], repeat=len(letters))}
    require(len(small) == n*n and {m for m in small if induces(m, m)} == {power(g, i) for i in range(n)},
            "fixed positive groups")
print("fixed positive groups 2 4 verified on the graph")
