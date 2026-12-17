"""TG-EC43. Exact finite tests of E 13191--13354. Python 3.9+, standard library."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def require(cond, message):
    if not cond:
        raise ValueError(message)


def interpolation(nodes):
    """Coefficient-extracting rows on a complete grid, by Lagrange products."""
    require(len(nodes) > 0 and len(set(nodes)) == len(nodes), "duplicate or absent node")
    columns = []
    for x in nodes:
        col = [Q(1)]
        for y in nodes:
            if y == x:
                continue
            den = x - y
            new = [Q()] * (len(col) + 1)
            for i, val in enumerate(col):
                new[i] -= val * y / den
                new[i + 1] += val / den
            col = new
        columns.append(col)
    return tuple(zip(*columns))


def dot(row, vector):
    require(len(row) == len(vector), "inconsistent row")
    return sum(a*b for a, b in zip(row, vector))


def grid_checks():
    # The integral basis here is the ordinary basis of Q.
    counts = [0, 0, 0]
    for alphabet, B, q in [((0,), 3, 2), ((-1, 1), 3, 2), ((0, 1, 3), 2, 3)]:
        M = len(alphabet)
        nodes = tuple(range(1, B*M + 2))
        moments = interpolation(nodes)
        for i in range(B*M + 1):
            for j, row in enumerate(moments):
                require(dot(row, tuple(c**i for c in nodes)) == int(i == j), "moment")
                counts[0] += 1
        Z = range(-1, 2)
        margin = max(abs(x) for x in alphabet) * (B*M + 1)
        Zp = range(-1-margin, 2+margin)
        for w, z, c in product(alphabet, Z, nodes):
            matches = tuple(zp for zp in Zp if zp-c*w == z)
            require(matches == (z+c*w,), "wire multiplicity")
            counts[1] += 1
        # Inverse rows act on the vector (1,w,...,w^(M-1)).
        inverse = tuple(zip(*interpolation(alphabet)))
        labels = tuple(product(range(M), repeat=B))
        for label, z in product(labels, product(Z, repeat=B)):
            w = tuple(alphabet[i] for i in label)
            coeffs = []
            for e in labels:
                values = tuple(prod((zi+c*wi)**ei for zi, wi, ei in zip(z, w, e))
                               for c in nodes)
                coeff = dot(moments[sum(e)], values)
                require(coeff == prod(wi**ei for wi, ei in zip(w, e)), "leading term")
                coeffs.append(coeff)
            for candidate in labels:
                row = tuple(prod(inverse[j][k] for j, k in zip(candidate, e))
                            for e in labels)
                value = dot(row, coeffs)
                require(value == int(candidate == label), "exact label")
                # Reduce the recovered integer coefficient on this *same* index.
                require(value.denominator == 1 and value.numerator % q == int(candidate == label),
                        "coefficient reduction")
                counts[2] += 1
    print("TG-EC43 moments, wire inputs, exact array entries", *counts)


def controls():
    controls = []
    try:
        interpolation((1, 1, 2))
    except ValueError:
        controls.append("repeat-node")
    try:
        dot((1, 2), (1,))
    except ValueError:
        controls.append("short-column")
    # B=1, M=2, w=1. The prescribed coefficient is 1.
    grid = (1, 2, 3)
    first = interpolation(grid)[1]
    if dot(first, tuple(5-c for c in grid)) != 1:
        controls.append("opposite-shift")
    if dot(interpolation(grid)[2], tuple(5+c for c in grid)) != 1:
        controls.append("fixed-top-degree")
    # Sharing c across two sector copies and applying one degree-one row
    # misses the coefficient at degree one of each factor individually.
    if dot(first, tuple(c*c for c in grid)) != dot(first, grid)**2:
        controls.append("reuse-across-copies")
    # At w=0, picking the highest *nonzero* coefficient would pick 5.
    if dot(first, (5, 5, 5)) != 5:
        controls.append("highest-nonzero")
    # Alphabet (0,3) loses one distinct label if reduced before interpolation.
    try:
        interpolation(tuple(x % 3 for x in (0, 3)))
    except ValueError:
        controls.append("residue-alphabet")
    require(len(controls) == 7, "missed an altered input")
    print("TG-EC43 rejected changes", *controls)


if __name__ == "__main__":
    grid_checks()
    controls()

