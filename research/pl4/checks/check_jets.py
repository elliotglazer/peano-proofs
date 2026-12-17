#!/usr/bin/env python3
"""Small tests of the PL4 pin, finite jets and last boundary.

Independent examples from hand-entered formulas. Python 3.9+ standard
library. No assertion about all parameters, jet lengths or modules.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


def require(test, where):
    if not test:
        raise ValueError(where)


def echelon(rows):
    result = {}
    for row in rows:
        row = list(map(Q, row))
        for pivot, values in sorted(result.items()):
            if row[pivot]:
                scale = row[pivot]
                row = [a - scale*b for a, b in zip(row, values)]
        j = next((i for i, value in enumerate(row) if value), None)
        if j is not None:
            result[j] = tuple(x/row[j] for x in row)
    return list(result.values())


def rank(rows):
    return len(echelon(rows))


def multiply(x, y, size):
    return [sum(x[i]*y[j-i] for i in range(j+1)) for j in range(size)]


def sqrt_jet(x, root):
    require(x[0] == root*root and root != 0, "singular root")
    y = [Q(root)]
    for j in range(1, len(x)):
        y.append((x[j]-sum(y[i]*y[j-i] for i in range(1, j))) / (2*y[0]))
    require(multiply(y, y, len(y)) == x, "root lift")
    return y


def chart_test(d):
    # The two equations on each bar have several branches. Take both
    # rational roots d_0 for D, then both roots of the second quadratic
    # in Q[r]/(r^2 - Delta_0). No division in that ring is needed.
    vals = [3, 5, 7, 11]
    series = [[Q(v*v), Q(1)] + [Q(0)]*(d-1) for v in vals]
    loops = [(0, 1, 0), (2, 3, 1), (2, 0, 3)]
    slots = [i for triple in loops for i in triple] + [0, 2]
    equations = [[int(j == i) - int(j == 11 + k)
                  for j in range(15)] for i, k in enumerate(slots)]
    require(rank(equations) == 11, "match rank")
    wrong = equations[:]
    wrong[2] = wrong[0]
    require(rank(wrong) == 10, "premature identification not detected")
    n = d + 1
    branches = 0
    for ia, ib, ic in loops:
        x, y, w = series[ia], series[ib], series[ic]
        u = multiply(x, y, n)
        for s in (-1, 1):
            comm = sqrt_jet(w, s*vals[ic])
            zterm = [x[i]+y[i]-2*(i == 0)-comm[i] for i in range(n)]
            c = multiply(u, zterm, n)
            disc = [q-4*v for q, v in zip(multiply(u, u, n), c)]
            require(disc[0] != 0, "singular chart")
            for sign in (-1, 1):
                h = sqrt_jet([t/disc[0] for t in disc], sign)
                # z = a + b r with a=u/2 and b=±(Delta/Delta_0)^(1/2)/2.
                a, b = [v/2 for v in u], [v/2 for v in h]
                aa, bb = multiply(a, a, n), multiply(b, b, n)
                ua, ub = multiply(u, a, n), multiply(u, b, n)
                ab = multiply(a, b, n)
                for i in range(n):
                    require(aa[i] + disc[0]*bb[i] - ua[i] + c[i] == 0
                            and 2*ab[i] == ub[i], "bar equation")
                branches += 1
    # Actual pants triples, in seam order 0 through 5.
    cuffs = [(0, 0, 0), (2, 2, 1), (3, 3, 1),
             (1, 1, 0), (2, 2, 3), (0, 0, 3)]
    for triple in cuffs:
        x, y, w = [series[i] for i in triple]
        z2 = multiply(multiply(x, y, n), w, n)
        z = vals[triple[0]]*vals[triple[1]]*vals[triple[2]]
        for root in (-z, z):
            require(x[0]+y[0]+w[0]-4 != root, "reducible pants")
            sqrt_jet(z2, root)
    print(f"jets through order {d} | {branches} bar branches | 12 pants "
          "branches | match ranks 11 and 10 (premature merge)")


# sl2 with ordered coefficients on H, E12, E21, one triple per jet order.
def bracket(v, w):
    out = [Q(0)]*len(v)
    for i in range(0, len(v), 3):
        a, b, c = v[i:i+3]
        for j in range(0, len(v)-i, 3):
            x, y, z = w[j:j+3]
            out[i+j] += b*z - c*y
            out[i+j+1] += 2*(a*y - b*x)
            out[i+j+2] += 2*(c*x - a*z)
    return tuple(out)


def jet_span(d, matrix, first):
    a, b, c, e = matrix
    require(a*e-b*c != 0, "noninvertible frame")
    # H, Ad(B) H, Ad(B^-1) H. Omit common nonzero denominators.
    vectors = [v + (0,)*(3*d) for v in [
        (1, 0, 0), (a*e+b*c, -2*a*b, 2*c*e), (a*e+b*c, 2*b*e, -2*a*c)
    ]]
    # ell = first*u + u^2.
    ell_h = [0]*(3*(1+d))
    if d >= 1:
        ell_h[3] = first
    if d >= 2:
        ell_h[6] = 1
    vectors.append(tuple(ell_h))
    base = echelon(vectors)
    while True:
        larger = echelon(base + [bracket(v, w) for v, w in combinations(base, 2)])
        if len(larger) == len(base):
            return len(base)
        base = larger


def lie_test():
    general = [(0, 1, -1, 2), (2, 1, -1, 0), (2, 3, 1, 2)]
    for d in range(7):
        for matrix in general:
            require(jet_span(d, matrix, 1) == 3*(d+1), "missing jet mode")
        # Constant B, ell=u^2. Odd powers are unavailable.
        require(jet_span(d, general[-1], 0) == 3*(d//2+1), "missing t1")
        # A normalizer of the diagonal, then a reducible pair.
        require(jet_span(d, (0, 1, -1, 0), 1) == 1 + int(d != 0),
                "trace-zero exception")
        require(jet_span(d, (2, 1, 0, 1), 1) < 3*(d+1), "common line")
    print("Lie spans | 21 full through order 6 | 21 exceptional tests")


def difference_test():
    def sample(alpha):
        return [[alpha**(a*j)*j**b for a in range(-2, 3) for b in range(5)]
                for j in range(25)]
    require(rank(sample(Q(2))) == 25, "difference separation")
    require(rank(sample(Q(-1))) == 10, "finite-order ratio")
    print("shift separation | rank 25 at 2 | rank 10 at -1")


def matrix_product(a, b):
    return [[sum(r*c for r, c in zip(row, col))
             for col in zip(*b)] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def action(matrix, shift):
    # (g, X) (Y,t) = (Ad(g)Y + t X, t), X=shift H.
    a, b, c, e = matrix
    det = a*e - b*c
    return [[Q(a*e+b*c, det), Q(-a*c, det), Q(b*e, det), shift],
            [Q(-2*a*b, det), Q(a*a, det), Q(-b*b, det), 0],
            [Q(2*c*e, det), Q(-c*c, det), Q(e*e, det), 0],
            [0, 0, 0, 1]]


def boundary_relations(A, B, subset):
    # Unknown columns v,w,s. Fixed vectors for A,B,BA on the three
    # cuffs, with cycle condition v-s=w-As=0. Set omitted inputs to 0.
    rows = []
    n = 4
    for i, matrix in enumerate((A, B, matrix_product(B, A))):
        for j, values in enumerate(matrix):
            r = [0]*(3*n)
            r[n*i:n*i+n] = values if i in subset else [0]*n
            r[n*i+j] -= 1
            rows.append(r)
    for i, matrix in enumerate((identity(n), A)):
        for j, values in enumerate(matrix):
            r = [0]*(3*n)
            r[2*n:] = values
            r[n*i+j] -= 1
            rows.append(r)
    return 3*n - rank(rows)


def boundaries_test():
    B = action((0, 1, -1, 3), 0)
    for first in (0, 1):
        A = action((2, 0, 0, 1), first)
        for m in range(4):
            for subset in combinations(range(3), m):
                r = boundary_relations(A, B, subset)
                require(r == int(first == 0 and m == 3), "cuff kernel")
    print("boundary relations | 16 cases | sole nonzero kernel "
          "for full constant example, dimension 1")


def gauge_test():
    slopes = [(a, b) for a, b in product(range(-5, 6), repeat=2)
              if gcd(a, b) == 1 and (a > 0 or (a == 0 and b > 0))]
    def nilpotent(a, b):
        return [[-a*b, a*a], [-b*b, a*b]]
    for v in slopes:
        n = nilpotent(*v)
        require(matrix_product(n, n) == [[0, 0], [0, 0]], "shear")
        require(rank(n + nilpotent(*v)) == 1, "parallel gauges")
    pairs = largest = 0
    for (a, b), (c, e) in combinations(slopes, 2):
        require(rank(nilpotent(a, b)+nilpotent(c, e)) == 2, "gauge kernels")
        largest = max(largest, abs(a*e-b*c))
        pairs += 1
    print(f"gauge axes | {pairs} independent pairs | determinant through "
          f"{largest} | {len(slopes)} parallel controls")


if __name__ == "__main__":
    chart_test(8)
    difference_test()
    lie_test()
    boundaries_test()
    gauge_test()
