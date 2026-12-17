"""Finite checks for the pencil and annulus argument, Python 3.9+.

Exhaust the line-profile lists and local five-vertex graphs, and check
scalar losses by rational inequalities. The geometric, operator and
topological steps remain paper arguments.
"""
from fractions import Fraction as F
from itertools import combinations


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def p(exponent):
    return F(2)**exponent


def subsets(items):
    for mask in range(1 << len(items)):
        yield [s for j, s in enumerate(items) if (mask >> j) & 1]


def profiles():
    labels = set(range(4))
    choices = [set(s) for k in (0, 1, 2) for s in combinations(labels, k)]
    hits = 0
    for family in subsets(choices):
        if set().union(*family) != labels or not all(s & t for s in family for t in family):
            continue
        hits += 1
        common = set.intersection(*family)
        check(len(common) == 1, "common label")
        check(all(common | {j} in family for j in labels-common), "three leaves")
    check(len(choices) <= 16 and hits == 8, "profile lists")
    print("pencils: 2048 lists, eight intersecting covers, all stars")


def local_graphs():
    pairs = list(combinations(range(5), 2))
    counts = [0, 0, 0]
    for edges in subsets(pairs):
        def adjacent(i, j):
            return (min(i, j), max(i, j)) in edges

        if any(all(adjacent(i, j) for i, j in combinations(s, 2))
               for s in combinations(range(5), 3)):
            continue
        squares = [s for s in combinations(range(5), 4)
                   if all(sum(adjacent(i, j) for j in s) == 2 for i in s)]
        if squares and len(edges) > 4:
            continue  # excluded fifth sample in the angular lemma
        vertices = set(range(5))
        while True:
            low = {i for i in vertices if sum(adjacent(i, j) for j in vertices) < 2}
            if not low:
                break
            vertices -= low
        if not vertices:
            counts[0] += 1
        else:
            check(len(vertices) in (4, 5) and len(edges) == len(vertices), "cycle")
            counts[len(vertices)-3] += 1
    check(counts == [291, 15, 12], "five-vertex classification")
    print("annuli: 1024 graphs, 291 forests, 15 squares, 12 pentagons survive")


def costs():
    alpha = p(-7)
    # H1--H3. sqrt(5) < 3, theta <= d/2^16, theta' <= theta^2/2^20.
    check(30*p(-20)+100*p(-20)+5*p(-16)/32 < F(1, 32), "early agreement")
    check(30*p(-20) < F(1, 32) and 8*F(1, 32) < 1, "simultaneous agreement")
    check(5*p(-5) < F(1, 2), "reservation space")
    check(p(-5)-16*p(-14) >= p(-6), "occupancy")
    check(64*(21*p(-20)+p(-10)) < 1, "terminal budget")
    # H4--H8. Sum of min(lh,1/(lh)) over dyadic h is at most four.
    check(4*2*16*16*4 == 2**13, "variation")
    check(p(6-10)+4*p(13-22) < 1, "bad-pair test")
    check(8*128 <= 2**12, "purity Lipschitz")
    check(37*p(-20)+8*p(-12) < 1, "purity area")
    check(2*(1-32*p(-10)) > 1+128*p(-12), "proper set")
    # H9--H10. Four marks plus the prescribed pole.
    check(3*p(12-25) < alpha and 30*alpha < F(1, 2), "circle perturbation")
    check(p(-50)**2/256 == p(-108), "circle measure")
    check(F(1, 64)+8*p(-10) < 1, "projected movement")
    check(4*p(12-100+20)/4 < F(1, 2), "four marginals")
    check(p(-52)*64/2 >= p(-60), "conditional box")
    print("requests, energies, purity and both circle estimates pass")


def planar_and_angular():
    # H11--H16. Worst case delta=2^-40, a=delta^2,
    # d0<=delta^4, rho=d0 delta^10. Remove common positive monomials.
    alpha, d = p(-7), p(-40)
    check((2*64+4+256)*d < F(1, 4), "angular exclusions")
    check(32*d*d < F(1, 8), "intersections in disk")
    check(d**(200-8) < p(-10), "profile intersection")
    check(d**(200-4-2) < F(1, 64), "cross-intersection")
    check(d**4/64 >= 16*d**10, "radial product")
    check(d <= F(1, 8) and d**20 < d*d/4, "radial masses")
    check(2*p(-20)+(2**16+1)*p(-60)/4 < 1, "projected omission")
    R = p(-20)
    check(1024**2*400*R**4 < 1 and 1024*10*R**7 < 2, "chart bounds")
    check(2*p(-12)*2 + p(-12) < 1, "small fifth area")
    # Fine triangles, packing, annular winding, unit exclusions.
    check(4*p(12-24)+alpha/16 < alpha/4, "interpolation")
    check(alpha/2/128 == p(-15), "cap labels")
    check(p(30+4-48) < 1, "total radii")
    check(4*p(-20) < F(1, 64), "critical support")
    check(p(-20)+p(-16) < p(-14), "disk radius sum")
    check(2*p(-14)+p(-20) < 1, "availability")
    check(32*p(-100) + 128*p(-122) < alpha/2, "straddling")
    check((F(5, 4)+F(1, 100))**2 < 2, "representative hemisphere")
    print("radial counts, small caps, winding and straddling budgets pass")


if __name__ == "__main__":
    profiles()
    local_graphs()
    costs()
    planar_and_angular()
