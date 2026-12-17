"""Verify two six-colour Fourier obstructions in R^3 using integer arithmetic.

The first example's tetrahedron shapes come from de Oliveira Filho and Vallentin, section 3.1.
Run with Python 3.8 or later. No third party packages or graph files are used.
See research/hadwiger-nelson-three.md for the derivation of all error bounds.
"""
from collections import Counter
from itertools import combinations, product
from math import factorial

SCALE = 10**9
WEIGHT = 10**5
Z0, Z1 = 3962, 45366
B = (4687, 6895, 1086)
SQUARES = (
    (300000000, 400000000, 400000000, 417157288),
    (1900000000, 1900000000, 1900000000, 189372038),
    (2000000000, 2000000000, 2000000000, 225148227),
)
MESH = 20
END = 50
DEG = 128
DEN = MESH**2 * SCALE
FAC = factorial(2 * DEG + 1)
# If q = u/DEN then poly(u)/DIV = sum (-q)^j/(2j+1)!.
DIV = FAC * DEN**DEG
COEFF = tuple((-1)**j * (FAC // factorial(2 * j + 1)) * DEN**(DEG - j)
              for j in range(DEG + 1))


def check(condition, description):
    if not condition:
        raise ValueError(description)


def poly(u):
    v = COEFF[-1]
    for c in reversed(COEFF[:-1]):
        v = v * u + c
    return v


def geometry():
    for a, b, c, d in SQUARES:
        def gram(x):
            return (3 * SCALE**2 + 4 * (a*a + b*b + c*c + x*x)
                    - (a+b+c+x)**2 - 2 * (a+b+c+x) * SCALE)
        check(gram(d-1) > 0 > gram(d+1), "failed root bracket")
        check(3 * (d + 1) < a+b+c+SCALE, "expected the smaller root")
        check(min(a, b, c, d-1) * 25 > 4 * SCALE, "radius > 2/5")
        check(max(a, b, c, d+1) <= 2 * SCALE, "radius squared <= 2")


def local():
    count = 0
    for col in product(range(6), repeat=5):
        score = 1 - sum(x == col[0] for x in col[1:])
        score += sum(x == y for x, y in combinations(col[1:], 2))
        check(score >= 0, "local inequality failed")
        count += 1
    check(len(B) == len(SQUARES) and min(B) > 0, "shape weights")
    check(Z0 > 0 and Z1 > 0, "radial weights")
    check(Z0 + Z1 + 4 * sum(B) == WEIGHT, "normalization")
    # 5 times the negative of the chromatic objective, in units of 1/WEIGHT.
    gap5 = Z1 - 5 * Z0 - 2 * sum(B)
    check(gap5 == WEIGHT - 6 * (Z0 + sum(B)) == 220, "labelled margin")
    print("local assignments", count, "labelled gap", gap5, "/", 5 * WEIGHT)


def radial():
    coeff = Counter({SCALE: Z1})
    for b, radii in zip(B, SQUARES):
        for q in radii:
            coeff[q] += b
    check(sum(coeff.values()) + Z0 == WEIGHT, "total weight")
    check(max(coeff) * END**2 <= 5000 * SCALE, "Taylor range")
    check(5000**(DEG + 1) * 10**9 < factorial(2 * DEG + 3), "Taylor remainder")
    check((Z1 + 8 * sum(B)) <= 3 * WEIGHT, "second derivative")
    check(END * Z0 > Z1 + 10 * sum(B) + END * 40, "tail margin")
    # Radius error < 2/SCALE, |sinc'| <= 1. Weighted nodal error < 2e-7.
    check(2 * END + 1 < 200, "node error in billionths")
    check(800000 - 200 - 10**9 // (8 * MESH**2) > 400000, "mesh margin")
    minimum, where = 2 * WEIGHT * DIV, None
    for j in range(END * MESH + 1):
        y = Z0 * DIV + sum(w * poly(j*j*x) for x, w in coeff.items())
        check(y > 80 * DIV, "node %s" % j)
        if y < minimum:
            minimum, where = y, j
    print("nodes", END * MESH + 1, "minimum times 10^9 rounded down",
          minimum * 10**9 // (WEIGHT * DIV), "at", where, "/", MESH)
    print("certified radial lower bound 1/2500, including the tail")


def two_tetrahedra():
    # Distances in units 1/(8 sqrt 2). Squared distances in units 1/128.
    vertices = [tuple(4*z for z in signs)
                for signs in product([-1, 1], repeat=3)
                if signs[0] * signs[1] * signs[2] == 1]

    def dist(x, y):
        return sum((a-b)**2 for a, b in zip(x, y))

    check(len(vertices) == 4, "tetrahedron")
    check(all(dist(x, y) == 128 for x, y in combinations(vertices, 2)),
          "unit edges")
    # All weights except the objective are in thousandths.
    w = Counter({128: 2620})
    for coord, weight in [(0, 100), (7, 170)]:
        w[128] -= 6 * weight
        for v in vertices:
            w[dist((coord,) * 3, v)] += weight
    check(w == {128: 1000, 48: 400, 27: 170, 251: 510}, "second symbol")
    check(5 * 91 - 2620 + 8 * (100 + 170) == -5, "second objective")
    check(sum(q*x for q, x in w.items()) < 3 * 128 * 1000, "curvature")
    # r >= lower[q]/100 gives sum of weights/r at most 5/2.
    lower = {128: 100, 48: 60, 27: 45, 251: 140}
    check(all(128 * lower[q]**2 <= 10000 * q for q in w), "radii")
    check(sum((100*x + lower[q]-1)//lower[q] for q, x in w.items()) < 2500,
          "second tail")
    check(32 * (91 - 1) > 2500, "tail gap")
    # Apply the alternating series bound after truncating:
    # after the negative term of index 79 the remaining tail is positive.
    denom = 128 * 16**2
    check(max(w) * 512**2 < 160 * 161 * denom, "decreasing tail")
    f = factorial(159)
    div = f * denom**79
    coeff = [(-1)**j * (f // factorial(2*j+1)) * denom**(79-j)
             for j in range(80)]

    def lower_sinc(u):
        t = 0
        for c in reversed(coeff):
            t = t * u + c
        return t

    minimum, where = min(
        (91 * div + sum(x * lower_sinc(q*j*j) for q, x in w.items()), j)
        for j in range(513)
    )
    check(5 * minimum >= 8 * div, "second mesh lower bound")
    check((8-5) * 2048 > 5000, "second interpolation error")
    print("two tetrahedra, 513 nodes, minimum lower bound times 10^9",
          minimum * 10**6 // div, "at", where, "/ 16")
    print("certified labelled gap 1/1000 and radial lower bound 1/1000")


if __name__ == "__main__":
    geometry()
    local()
    radial()
    two_tetrahedra()
