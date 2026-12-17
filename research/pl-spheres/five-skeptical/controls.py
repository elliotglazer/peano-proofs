"""Optional finite checks of joins in H3/F4. Only Python 3.9+ builtins.

Run with python3 -I -B controls.py. None is evidence of the universal
PA assertion outside these explicit examples.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from operator import add, sub


def need(test):
    if not test:
        raise ValueError("diagnostic failure")


def complement():
    # Positive oriented square based at (1,0). Crossing the negative
    # half-axis from above to below contributes +1. No sample vertex lies
    # on that half-axis, and each step is in a common open half-plane.
    square = [(1, 0), (1, 1), (-1, 1), (-1, -1), (1, -1), (1, 0)]

    def wind(walk):
        w = 0
        for (x, y), (X, Y) in zip(walk, walk[1:]):
            need(x * X > 0 or y * Y > 0)
            need(x > 0 or y != 0)
            if y * Y < 0 and x < 0:
                need(X < 0)
                w += (1 if y > 0 else -1)
        return w

    for j in range(-9, 10):
        step = square if j > 0 else square[::-1]
        turns = [(1, 0)] + step[1:] * abs(j)
        need(wind(turns) == j)
    # The triangles conv{(1,0), (0,1),(-1,-1)} in complementary
    # planes intersect only at their two barycenters in dimension four.
    tri = ((1, 0), (0, 1), (-1, -1))
    need(all(sum(c) == 0 for c in zip(*tri)))
    need((tri[0][0] - tri[2][0]) * (tri[1][1] - tri[2][1])
         - (tri[0][1] - tri[2][1]) * (tri[1][0] - tri[2][0]) == 3)
    print("Complement 19 strips, 18 nonzero winding obstructions.")
    print("Four-dimensional transverse disk test, both barycentric triples 1/3.")


def fan():
    # Marked endpoints do not rescue a uniformly small nonmonotone map.
    for j in range(2, 131):
        h = Fraction(1, 2 ** j)
        a = Fraction(1, 2)
        xs = [0, a - h, a, a + h, 1]
        ys = [0, a - h, a + h, a, 1]
        errors = [y - x for x, y in zip(xs, ys)]
        need(xs[::4] == ys[::4] and max(map(abs, errors)) == h)
        slopes = [(e1 - e0) / (x1 - x0)
                  for e0, e1, x0, x1 in zip(errors, errors[1:], xs, xs[1:])]
        need(min(slopes) == -2 and ys[2] > ys[3])
        # The pullback to the positively oriented one-dimensional domain
        # is not one-to-one. This is also an obstruction on a product box.
        need((ys[1] + ys[2]) / 2 == ys[3])
    # Fixed-model estimate at level.tex 301–315.
    e = Fraction(1, 8)
    c = e * (1 + e) + e
    need(c == Fraction(17, 64) < 1)
    print("129 fixed-end folds detected. Product secant margin", 1 - c)


def cone(u, entries):
    seq = (u,) + tuple(entries)
    return seq if len(set(seq)) == len(seq) else None


def perturbation():
    # Write a shuffle s by the nondegenerate base coordinate it takes
    # on successive vertices. We only need the first-coordinate test
    # before applying the twisting cocycle. An arbitrary normalized
    # cochain vanishes on a repeated index, not merely a repeated label.
    n = keep = bad = changed = 0
    for b, f in product(range(8), repeat=2):
        if b + f == 0:
            continue
        for horizontal in combinations(range(1, b + f + 1), b):
            s = [0]
            for i in range(1, b + f + 1):
                s.append(s[-1] + (i in horizontal))
            n += 1
            if s[1] == 0:
                # Cone insertions equal on every input.
                continue
            front = s[1:b + 1]
            if len(set(front)) != b:
                continue
            keep += 1
            need(front == list(range(1, b + 1)))
            tail = s[b:]
            need(tail == [b] * (f + 1))
            for t in range(1, min(5, len(tail)) + 1):
                for selection in combinations(tail, t):
                    u = cone(0, selection)
                    v = cone(s[1], selection)
                    if t >= 2:
                        need(u is None and v is None)
                    elif u != v:
                        bad += 1
            if b >= 2:
                # One degree farther down, the comparison can be nonzero
                # for t=2. The displayed cochain extends to a cocycle by
                # taking the coboundary of the edge indicator [b-1,b].
                lower = s[b - 1:b + 1]
                u = cone(0, lower)
                v = cone(s[1], lower)
                if u and not v:
                    changed += 1
    need((n, keep) == (12868, 56))
    need(bad > 0 and changed > 0)
    print("Shuffle tests", n, "front survives with first step moving", keep)
    print("Excluded t=1 differences", bad, "t=2 drop-two controls", changed)


def dot(u, v):
    return sum(u[i] * v[i + 1] - u[i + 1] * v[i]
               for i in range(0, len(u), 2))


def combine(u, v, scale):
    return [add(x, scale * y) for x, y in zip(u, v)]


def surgery():
    checks = 0
    for g in range(1, 9):
        n = 2 * g
        basis = [[int(i == j) for i in range(n)] for j in range(n)]
        for t in range(37):
            # Integral symplectic transvection and inverse with any
            # coefficient. The original pairing is fixed throughout.
            z = [((i + 2) * (t + 1) + i * i) % 5 - 2 for i in range(n)]
            a = (t % 7) - 3
            new = [combine(x, z, a * dot(z, x)) for x in basis]
            need([combine(x, z, -a * dot(z, x)) for x in new] == basis)
            basis = new
            u, v = basis[::2], basis[1::2]
            for i, j in product(range(g), repeat=2):
                need(dot(u[i], u[j]) == 0 == dot(v[i], v[j]))
                need(dot(u[i], v[j]) == (i == j) == -dot(v[j], u[i]))
                checks += 1
            if g >= 2:
                # A pointwise primitive isotropic list can still fail the
                # full-rank integral projection, via determinant -2.
                p, q = combine(u[0], u[1], 1), combine(u[0], u[1], -1)
                need(gcd(*p) == gcd(*q) == 1 and dot(p, q) == 0)
                need(dot(p, v[0]) * dot(q, v[1])
                     - dot(p, v[1]) * dot(q, v[0]) == -2)
                need(all(sub(dot(p, x), dot(q, x)) % 2 == 0 for x in basis))
    # F4 bigon coordinates (1-x^2-y,y). Ordered sheet interchange in
    # dimensions 3+3 changes sign, so frame orientations agree only
    # with opposite ordered signs.
    jac = [2, -2]
    for orientation in (-1, 1):
        need(orientation * jac[0] == ((-1) ** 9) * orientation * jac[1])
        need(orientation * jac[0] != orientation * jac[1])
    print("Integral pairing", checks, "entries,", 37 * 7, "index-two failures detected.")
    print("Both ordered corner signs agree after odd sheet exchange.")


if __name__ == "__main__":
    complement()
    fan()
    perturbation()
    surgery()
