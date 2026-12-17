"""T3H small diagnostics. Standard library, no input, no arithmetic theorem depends on these."""
from fractions import Fraction as Q


def need(ok, name):
    if not ok:
        raise ValueError(name)


# Exact Q[A]/(A^3-2), power basis. Only addition and multiplication are used.
def elt(a=0, b=0, c=0):
    return (Q(a), Q(b), Q(c))


def add(*args):
    return tuple(map(sum, zip(*args)))


def prod(a, b):
    c = [Q(0)] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return elt(c[0]+2*c[3], c[1]+2*c[4], c[2])


zero = elt()
alpha = elt(0, 1)
v = elt(Q(-3, 5), Q(1, 5))
minus_v = prod(elt(-1), v)


def ex(j):
    return (elt(j), zero, zero)


def ey(t):
    return (zero, t, zero)


def group(*word):
    x = y = z = zero
    for u, t, w in word:
        x, y, z = add(x, u), add(y, t), add(z, w, prod(x, t))
    return x, y, z


need(prod(alpha, prod(alpha, alpha)) == elt(2), "power reduction")
need(all(x**3 != 2 for x in (-2, -1, 1, 2)), "rational root test")
roots = [x for x in range(125) if pow(x, 3, 125) == 2]
need(len(roots) == 1 and (roots[0]-3) % 25 == 0 and roots[0] != 3, "lift")
print("T3H-08 root mod 125:", roots[0], "valuation of alpha-3: 2")
need(group(ex(5), ey(v), ex(-5), ey(minus_v)) ==
     (zero, zero, elt(-3, 1)), "commutator")
print("T3H-08 center in basis 1,alpha,alpha^2: (-3,1,0)")
for size in (5, 125, 625):
    accepted = []
    for j in range(size):
        x, y, z = group(ey(v), ex(j), ey(minus_v))
        need((x, y, z) == (elt(j), zero, elt(Q(3*j, 5), Q(-j, 5))), "conjugate")
        need(group(ex(5), ey(v), ex(j), ey(minus_v), ex(-5)) == (x, y, z), "third prefix")
        if all(u.denominator == 1 for u in z):
            accepted.append(j)
    need(accepted == list(range(0, size, 5)), "offset lattice")
    print("T3H-08 integral offsets on", size, "nodes:", len(accepted))
need(5 % 5 == 0 and (5//5) % 5 != 0, "shift in rescaled nodes")
print("T3H-08 shift 5 has coordinate 1 on rescaled nodes")
# A rank-one diagonal projection on F_2^M returns only its selected bit.
M = 9
vectors = range(1 << M)
supports = [1 << j for j in range(M)]
for active in supports:
    need(len({x & active for x in vectors}) == 2, "individual rank")
need([x for x in vectors if not any(x & a for a in supports)] == [0], "common kernel")
print("T3H-09 over F_2: 9 maps of rank 1 on 9 coordinates, joint kernel dimension 0")
# R0 B0=2^(584+168N); X=nB=2^(1224+960N); 2^23 Q R R0^5 / n=2^(209-272N).
for N in (2, 3, 7, 19):
    s = 1 << (4*N)
    R0 = (1 << 80)*s**6
    R = (1 << 140)*s**20
    Q0 = 64*s*s  # called Q in the basic contract
    n = Q0**60
    B = (1 << 24)*R**6
    need((1 << 24)*R0**7 == 1 << (584+168*N), "old scale")
    need(n*B == 1 << (1224+960*N), "new scale")
    need(1+(n*B)**2 < (1 << (2100*N+4000)), "new threshold comparison")
    need((1 << 23)*Q0*R*R0**5*(1 << (272*N-209)) == n, "loss ratio")
print("T3H-05,06,10 scale tests N=2,3,7,19 passed; normalized upper bound at 2: 2^-335")
# AR3-D03. Represent polynomials mod T^2 as (constant, linear coefficient).
def jet(a, b):
    return a[0]*b[0], a[0]*b[1]+a[1]*b[0]


def square(a):
    return jet(a, a)


pos = jet(square((1, 1)), square((3, 1)))
neg = jet((Q(9, 16), 0), square(square((2, 1))))
det = tuple(a-b for a, b in zip(pos, neg))
need(det == (0, 6), "AR3-D03")
print("T3H-11 constant and first coefficient of displacement determinant: 0,6")
need([i for i in range(9) if i % 3 == 2 and pow(i, 3, 9) == i] == [8], "Teichmuller")
print("T3H-13 in Z/9: [1]+[1]=2, [2]=8")
