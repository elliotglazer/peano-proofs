"""Alternative parity and centralizer check by right conjugation."""

from itertools import product
from binary import I, mul, inverse, power, order, gens, A, B, r, z, folded, require


def closure(steps, cap):
    """All labelled right products under the given generators."""
    queue, seen = [I], {I: 0}
    for a in queue:
        for b, n in steps:
            c = mul(a, b)
            p = seen[a] ^ n
            if c in seen:
                require(seen[c] == p, "bit conflict")
            else:
                require(len(queue) < cap, "closure cap")
                seen[c] = p
                queue.append(c)
    return seen


def subgroup(items, cap):
    """Choose generators in input order. Verify closure at each enlargement."""
    made = {I: 0}
    basis = []
    for a, n in items:
        if a not in made:
            basis.append((a, n))
            made = closure(basis, cap)
        require(made[a] == n, "membership label")
    require(len(made) == cap, "subgroup size")
    return made, [a for a, _ in basis]


def comm(a, b):
    return mul(inverse(a), inverse(b), a, b)


def central(a, b):
    return mul(a, b) == mul(b, a)


def orbit():
    # Use g^-1 v g, and a different traversal from the original program.
    # The inverse of r is used alongside the four original generators.
    steps = [(inverse(g), g, int(g == r)) for g in reversed(gens+[inverse(r)])]
    steps[0] = (r, inverse(r), 1)
    points = [z]
    lift = {z: (I, 0)}
    for v in points:
        h, p = lift[v]
        require(mul(inverse(h), z, h) == v, "transporter")
        for a, g, n in steps:
            w = mul(a, v, g)
            if w not in lift:
                require(len(points) < 1755, "orbit cap")
                points.append(w)
                lift[w] = (mul(h, g), p ^ n)
    require(len(points) == 1755, "orbit length")
    rev = {v: inverse(h) for v, (h, _) in lift.items()}
    returns = []
    for a, g, n in steps:
        for v, (h, p) in lift.items():
            w = mul(a, v, g)
            b = mul(h, g, rev[w])
            require(central(z, b), "return")
            returns.append((b, p ^ n ^ lift[w][1]))
    print("orbit", len(points), "signed edges", len(returns), "distinct returns", len(set(returns)))
    # The sign of r in this degree is not the desired character.
    r2 = mul(r, r)
    fixed = [sum(central(g, v) for v in points) for g in (r, r2)]
    require(fixed == [31, 91], "fixed points")
    print("r cycles", fixed[0], (fixed[1]-fixed[0])//2, (len(points)-fixed[1])//4)
    return returns


returns = orbit()
C, cgens = subgroup(returns, 20480)
require(C[r] == 1 and C[z] == 0 and C[B] == 0 and A not in C, "marked elements")
require(all(central(a, z) for a in cgens), "centralizer generators")
require(all(C[a] == i % 2 for i, a in enumerate(folded)), "root labels")
print("centralizer generated from returns", len(C), "chosen generators", len(cgens))
try:
    subgroup(returns+[(r, 0)], 20480)
except ValueError as e:
    require(str(e) == "membership label", "false return")
else:
    raise AssertionError("false return accepted")

# All exponents of the images of the four generators in the abelianization
# may be tested on maps to Z/4 by duality for abelian groups of exponent four.
characters = []
for p, q, t, u in product((0, 2), range(4), (0, 2), (0, 2)):
    if all(n % 4 == 0 for n in (3*(p+t), 5*(2*p+2*q+u), 13*(2*q+t+u),
                                13*(p+2*q+2*u+t))):
        characters.append((p, q, t, u))
require(characters == [(0, 0, 0, 0), (0, 2, 0, 0)], "abelianization")
upper = closure([(a, i % 2) for i, a in enumerate(folded)], 4096)
require(len(upper) == 4096 and upper.items() <= C.items(), "positive closure")
V = {a for a, p in upper.items() if p == 0}
D = {a for a, p in C.items() if p == 0}
require(len(V) == 2048 and len(D) == 10240, "even subgroup sizes")
require(order(B, 5), "order of B")
print("characters", characters, "U, V, D", len(upper), len(V), len(D))

# Compute J as the intersection of only two Sylow groups. Check normality
# explicitly and exhibit the complement action, avoiding the five-coset test.
Bi = inverse(B)
J = V & {mul(Bi, a, B) for a in V}
require(len(J) == 512 and z in J, "intersection")
vsteps, vg = subgroup(((a, 0) for a in sorted(V)), 2048)
require(set(vsteps) == V, "Sylow generators")
for g in vg+[B]:
    gi = inverse(g)
    require(all(mul(gi, a, g) in J for a in J), "normality")
# D=<V,B> by the prime index 5 and B not in V.
require(B not in V and B in D and V <= D, "generation")
b2 = mul(B, B)
t = next(v for v in sorted(V) if mul(inverse(v), B, v, inverse(b2)) in J)
require(power(t, 4) in J and mul(t, t) not in J, "complement")
require(len({mul(power(B, i), power(t, j), a) for i in range(5)
             for j in range(4) for a in J}) == len(D), "coset collection")
require({a for a in J if central(a, B)} == {I, z}, "five-fixed set")
require(central(z, B) and all(central(z, a) for a in J), "centrality")
print("J intersection", len(J), "B^t = B^2 modulo J, t order", next(i for i in range(1, 33)
                                                               if power(t, i) == I))
print("fixed in J by B", 2)

jb, jg = subgroup(((a, 0) for a in sorted(J)), 512)
require(set(jb) == J, "kernel generators")
center = {a for a in J if all(central(a, y) for y in jg)}
noncentral = next((a, b, c) for a in jg for b in jg for c in jg if not central(comm(a, b), c))
require(comm(comm(*noncentral[:2]), noncentral[2]) != I, "class")
a, b, c = folded[0], mul(folded[3], folded[1]), folded[6]
require({a, b, c} <= J and not central(comm(inverse(a), inverse(b)), c), "literal triple")
require(not order(mul(A, A, B), 13) and not (B in J), "invalid controls")
print("J generators", len(jg), "center order", len(center), "two noncentral commutator tests")
print("false return, bad kernel member and wrong product order rejected")
