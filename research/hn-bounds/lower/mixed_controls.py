"""Regression checks for the additional inter-cell cases."""
from fractions import Fraction as Q
from itertools import permutations

from check_controls import check, numerical
from mixed import Mixed, WIDTH
from verify import S, add, sub


def enclose(points):
    w = Q(*WIDTH)
    coords = [Q(x*S)/w for p in points for x in p]
    return [x//1 for x in coords], [-((-x)//1) for x in coords]


def include(g, points, point, known):
    lo, hi = enclose(points+[sub(points[i], points[j])
                            for i, j in g.delta if i < j])
    l, h = enclose([point])
    site = tuple((x+y)//2 for x, y in zip(l,h))
    g.cells = (((site,),),)
    check(g.possible((0,1,known,0),lo,hi), 'lost a real circle intersection')
    g.cells = ((((99*S,0,-99*S),),),)
    check(not g.possible((0,1,known,0),lo,hi), 'admitted a remote cell')


def geometric():
    # Coordinates in this test are physical projections before division by w.
    # Each vertex q of the triangular lattice has six neighbours q+d.
    directions = set()
    for sign in (1,-1):
        directions.update(permutations((2*sign,-sign,-sign)))
    same = Mixed((0,0))
    edge = Mixed((2,1))
    two = Mixed((4,4,3))
    tri = Mixed((6,5,3))
    count = 0
    for origin in ((0,0,0),(4,-1,-3),(-5,7,-2)):
        for a in directions:
            for b in directions:
                if a == b:
                    continue
                p, q = add(origin,a), add(origin,b)
                opposite = add(p,b)
                adjacent = sub(a,b) in directions
                for point in (origin,opposite):
                    include(edge if adjacent else same, [p,q], point, -1)
                if opposite != origin:
                    include(tri if adjacent else two, [p,q,origin], opposite, 2)
                if adjacent:
                    for s in (origin,opposite):
                        lo, hi = enclose([p,q,s,sub(p,q),sub(p,s),sub(q,s)])
                        check(tri.tighten(lo,hi,()), 'lost an equilateral triangle')
                count += 1
    print('circle control configurations', count)


if __name__ == '__main__':
    geometric()
    numerical(WIDTH, (3,40), Q(3,2), 451, 81)
