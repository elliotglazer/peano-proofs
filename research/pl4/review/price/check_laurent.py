#!/usr/bin/env python3
"""Exact adversarial examples for the torus calculations. Python 3.9+."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations


def check(ok, where):
    if not ok:
        raise AssertionError(where)


def product(a, b):
    """Scalar Laurent polynomials, using integer exponents."""
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] += x*y
    return {i: x for i, x in out.items() if x}


def add(*args):
    out = defaultdict(int)
    for term in args:
        for i, x in term.items():
            out[i] += x
    return {i: x for i, x in out.items() if x}


def scaled(c, a):
    return product({0: c}, a)


def square(a):
    return product(a, a)


def sqrt_at_order(d, first, n):
    """Assume the chosen root has first term first*s^-1."""
    check(min(d) == -2 and d[-2] == first*first, "leading discriminant")
    u = {-1: first}
    for j in range(n + 1):
        u[j] = (d.get(j-1, 0) - square(u).get(j-1, 0))/(2*first)
    return u


def laurent():
    # These rational samples test the algebra. Algebraic independence in
    # the general construction is a separate formal argument.
    y, x2, y2 = Q(5, 2), Q(10, 3), Q(247, 48)
    check((x2*x2-4)*(y2*y2-4)+4*(y-2) == Q(229, 18)**2, "middle bar")
    step = through = broken = 0
    for x in [Q(1), Q(3), Q(4), Q(7, 11), Q(-13, 7)]:
        S = {-1: 1, 1: x*x/2}
        pins = [x*x, y*y, x2*x2, y2*y2]
        for a,b,d,labels,root in [
                (S, {0:y}, S, (0,1,0), Q(3, 2)),
                ({0:x2}, {0:y2}, {0:y}, (2,3,1), Q(229,18)),
                ({0:x2}, S, {0:y2}, (2,0,3), Q(8,3))]:
            u,v,D = square(a),square(b),square(d)
            check([u[0],v[0],D[0]] == [pins[i] for i in labels], "pin")
            delta = add(product(add(u,{0:-4}),add(v,{0:-4})),
                        scaled(4,d),{0:-8})
            for sign in (1,-1):
                z = (sqrt_at_order(delta,sign*root,17)
                     if min(delta) < 0 else {0: sign*root})
                c = scaled(Q(1,2), add(product(a,b),z))
                for error in (0,1):
                    cp = add(c,{4:error})
                    w, abc = square(cp), product(product(a,b),cp)
                    check(square(abc) == product(product(u,v),w), "z^2=uvw")
                    rem = add(u,v,w,scaled(-1,abc),{0:-2},scaled(-1,d))
                    failed = any(i <= 12 and v for i,v in rem.items())
                    check(failed == bool(error), "Fricke perturbation")
                    broken += failed
                step += 1
        p = square(S)
        check(p[-2] and p[0]**2 - 4*p[-2]*p[2] == 0, "pole test")
        through += 1
    print("Laurent samples |", through, "pin lists |", step, "root choices",
          "|", broken, "perturbations detected | chosen mixed test vanishes on each list")


def matrix_det():
    # Eight independent variables are encoded by exponents in base 8.
    # All total degrees here are <= 4, so multiplication gives no carries.
    x = [{8**i:1} for i in range(8)]
    a,b = x[:4],x[4:]
    one = [{0:1},{},{},{0:1}]

    def tr(m):
        return add(m[0],m[3])

    def det(m):
        return add(product(m[0],m[3]),scaled(-1,product(m[1],m[2])))

    ab = [add(*(product(a[2*i+t],b[2*t+j]) for t in range(2)))
          for i in range(2) for j in range(2)]
    basis = [one, a, b, ab]
    minor = {}
    for p in permutations(range(4)):
        v = {0:(-1)**sum(p[i] > j for i in range(4) for j in p[i+1:])}
        for col, row in enumerate(p):
            v = product(v,basis[col][row])
        minor = add(minor,v)
    f = add(product(square(tr(a)),det(b)),product(square(tr(b)),det(a)),
            square(tr(ab)),scaled(-1,product(product(tr(a),tr(b)),tr(ab))),
            scaled(-4,product(det(a),det(b))))
    check(f and not add(minor,f), "matrix basis sign")
    bad = add(minor,f,scaled(2,product(product(tr(a),tr(b)),tr(ab))))
    check(bad, "reversed mixed sign undetected")
    print("Matrix basis |", len(minor), "monomials in the determinant",
          "| wrong mixed sign leaves",len(bad))


def tiling():
    # Four rows and four bricks per row on a period-eight transverse circle.
    cells = [(i,2*j+i%2) for i in range(4) for j in range(4)]
    def neighbors(i,j):
        return [cells.index(((i+r)%4, (j+s)%8))
                for r,s in [(-1,-1),(-1,1),(0,2),(1,1),(1,-1),(0,-2)]]
    adj = [neighbors(*cell) for cell in cells]
    check(all(len(set(a)) == 6 for a in adj), "face overlap")

    def weight(i,mask):
        # A birth or death has no proper contact intervals.
        occ = [(mask >> j)&1 for j in adj[i]]
        return sum(x > occ[k-1] for k,x in enumerate(occ))-1

    swaps = broken = 0
    for i,row in enumerate(adj):
        for j in row:
            if j < i:
                continue
            # The answer depends only on neighbors of one of the two tiles.
            env = sorted(set(adj[i]+adj[j])-{i,j})
            for subset in range(1<<len(env)):
                m = sum((1<<k) for t,k in enumerate(env) if (subset>>t)&1)
                first = weight(i,m)+weight(j,m|(1<<i))
                second = weight(j,m)+weight(i,m|(1<<j))
                check(first == second, "two-face interchange")
                wrong = weight(i,m)+weight(j,m)
                broken += int(first != wrong)
                swaps += 1
    ordering = [0,2,1,3] + list(range(4,12)) + [15,13,14,12]
    mask = 0
    changes = []
    for i in ordering:
        changes.append(weight(i,mask))
        mask |= 1<<i
    check(changes == [-1,-1,1,1]+[0]*8+[1,1,-1,-1], "bend convention")
    check(broken, "no stale-neighbor control")
    print("Tiled sheet |",swaps,"adjacent swap environments |",
          broken,"stale-neighbor failures | total quantum shift",sum(changes))


def reflection():
    def mul(a,b):
        return tuple(sum(a[2*i+t]*b[2*t+j] for t in range(2))
                     for i in range(2) for j in range(2))

    def reflected(d):
        # Dual parity is odd on A, even on I. Symbols s,t are dual to
        # each other, so their common coefficient alone is recorded.
        return (0,-d[2],d[1],0)

    def pos(z):
        return (0,-z,1,0)

    def neg(z):
        return (0,1,-z,0)

    def swap(z):
        return (-z,0,0,1)

    count = defects = 0
    f = (-1,0,0,1)
    for z in range(-12,13):
        check(mul(f,reflected(pos(z))) == mul(neg(-z),f),"dual positive")
        check(reflected(neg(z)) == pos(-z),"dual negative")
        check(swap(z) == mul(swap(-z),f),"reflected passage")
        defects += int(swap(z) != swap(-z))
        count += 1
    check(defects, "missing reflection basis sign")
    print("Crossing mates |",count,"signed differences |",defects,
          "failures without the conjugating sign")


if __name__ == "__main__":
    laurent()
    matrix_det()
    tiling()
    reflection()
