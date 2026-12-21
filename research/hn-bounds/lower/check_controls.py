"""Independent arithmetic and regression controls for the colouring argument."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import sys
from verify import (FAR, NEAR, ORIGIN, S, TILES, WIDTH, Geometry, add,
                    automorphisms, bits, closure, covers, edges, label,
                    lattice, paths, small_graph, sub)


def check(flag, issue):
    if not flag:
        raise ArithmeticError(issue)


def arctan(x, n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


def numerical(width, tangent, beta, m, n):
    """Here m is the lower bound and n is the excluded vertex count."""
    w = Q(*width)
    z = Q(*tangent)
    u = 2*z/(1+z*z)
    check(w == (1-z*z)/(1+z*z) and w*w+u*u == 1, 'Pythagorean parameters')
    r = Q(173205, 100000)
    R = Q(173206, 100000)
    check(r*r < 3 < R*R, 'sqrt(3)')
    check(w/r-u < 1-w/r < w/2, 'triangle bound')
    check(w/r-u < 2*w-w/r-1 or beta == 2 or Q(3, 2)*w-1 > R*(w/r-u)/2,
          'inter-cell triangle bound')
    check(1+4*w*w-2*R*w > 4*w*w/3 and 2*w-1 > R*u, 'direction bound')
    check((1/w+2/r)**2 < 7 and 2+2/w < 5, 'centre domains')
    lower = 16*arctan(Q(1,5), 6)-4*arctan(Q(1,239), 7)
    upper = 16*arctan(Q(1,5), 7)-4*arctan(Q(1,239), 6)
    pi1, pi2 = Q(333,106), Q(355,113)
    check(pi1 < lower < upper < pi2, 'Machin bounds')
    t = 2*arctan(z, 4)
    coeff = (beta-1)/2-2*w*w
    check(coeff < 0, 'arctangent direction')
    integral = ((2-(beta-1)/2)*w*u+coeff*t+(2*w*w+Q(1,2))*pi2/6
                -r*(w*w-w+Q(3,4)+(beta-1)*(1-w)**2/2))
    p = 4*integral/(pi1*w*w)
    check((m-1)*p < 5, 'probability upper bound')
    d = 2*m//n
    deg = 2*d*m - n*d*(d+1)//2
    cap = n*(n-1)-deg
    journal = Q(4*(37*m-155*(n-2)), 9)
    conf = Q(4*(73*m-305*(n-2)), 18)
    check(cap < min(journal, conf), 'crossing comparison')
    print('width', w, 'weight', beta, 'probability upper bound', p)
    print('m >=', m, 'n >=', n+1, 'degree sum lower bound', deg,
          'crossing cap', cap, 'journal', journal, 'conference', conf)


def structural():
    check(len(TILES) == 19 and len(NEAR) == 12 and len(FAR) == 6, 'lattice cardinalities')
    check(set(lattice(4)) == {p for p in lattice(16) if max(map(abs, p)) <= 4},
          'lattice domain')
    for p in TILES:
        for q in TILES:
            check(label(add(p, q)) == label(p) ^ label(q), 'lattice parity')
    for shape in ((2,2,2,2), (3,2,2), (4,2)):
        h = paths(shape)
        group = list(automorphisms(shape))
        for p in group:
            check(set(edges(h)) == {tuple(sorted((p[i],p[j]))) for i,j in edges(h)},
                  'path permutation')
        all_covers = {u for u in range(1 << len(h))
                      if all((u>>i | u>>j)&1 for i, j in edges(h))}
        minimal = {u for u in all_covers if not any(u ^ (1<<j) in all_covers for j in bits(u))}
        check(minimal == set(covers(h)), 'minimal vertex covers')
    check(not small_graph((14,13,11,7)), 'failed to reject K4')
    check(not small_graph((28,28,3,3,3)), 'failed to reject K2,3')
    check(small_graph((10,5,10,5)), 'false exclusion of a square')
    p, _ = closure((10,5,10,5))
    check(add(p[0],p[2]) == add(p[1],p[3]), 'rhombus closure')
    e = Geometry((2,1))
    l, h = e.initial((ORIGIN,ORIGIN),True)
    check(not e.exclude(l, h, (), Counter()), 'rejected a feasible unit edge in one cell')
    l, h = e.initial((ORIGIN,ORIGIN),False)
    for j in range(6,9):
        l[j] = h[j] = 0
    check(not e.tighten(l, h, ()), 'accepted zero length as one')
    # Enclose actual unit vectors in three-coordinate boxes using rational
    # rotation parameters and interval bounds for sqrt(3).
    w = Q(*WIDTH)
    g = isqrt(3*10**18)
    for i in range(-64,65):
        t = Q(i,19)
        x, y = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        values = [[S*2*x/w]*2, [], []]
        for q in (Q(g,10**9), Q(g+1,10**9)):
            values[1].append(S*(-x+q*y)/w)
            values[2].append(S*(-x-q*y)/w)
        lo = [min(v)//1 for v in values]
        hi = [-((-max(v))//1) for v in values]
        l, h = lo+[0]*3+lo, hi+[0]*3+hi
        check(e.tighten(l,h,()), 'lost feasible rational direction')
    print('structural and negative controls passed')


if __name__ == '__main__':
    print('Python', sys.version.split()[0])
    structural()
    numerical((836,845), (3,41), Q(2), 427, 78)
