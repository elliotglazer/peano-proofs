"""PBG-08. Integer interval checks of finite radial and positive loss.
old_disk.py is the unmodified finite phase enumerator of PB-03.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm
from old_disk import SCALE, group, extend, radial_interval, boundary, cosine


def characters(sizes, points):
    for row in product(*(range(1 if n % 2 else 2) for n in sizes)):
        yield tuple(sum(x*y for x, y in zip(a, row)) & 1 for a in points)


def inspect(sizes, depth):
    data = group(sizes)
    pts, units, add, paths = data
    n = len(pts)
    zero = (0,)*n
    tables = {zero}
    bits = list(characters(sizes, pts))
    tot = 0
    for d in range(1, depth+1):
        tables = extend(tables, d, sizes, data)
        m, r = lcm(*sizes)**d, 2**d
        if d == 2:
            neg = 0
            for tab in tables:
                # The mean of the phase is nonnegative in real part or
                # at least -1/sqrt(8), except at exactly two smaller means.
                z = sum(cosine(a, m) for a in tab)
                if z < 0 and 8*(z+2*n)**2 > (SCALE*n)**2:
                    if boundary(tab, m, d, data):
                        assert z == -(SCALE*n)//2
                    else:
                        # On a possibly degenerate group the exceptional
                        # five-character class pulls back by a surjection.
                        choices = product(*(range(5 if h % 5 == 0 else 1) for h in sizes))
                        assert any(all((2*m*sum(x*y for x, y in zip(a, row))**2
                                        - 5*v) % (5*m) == 0 for a, v in zip(pts, tab))
                                   for row in choices)
                        assert 5*(z+2*n)**2 <= (SCALE*n)**2 <= 5*(z-2*n)**2
                    neg += 1
            print('quadratic exceptional', 'x'.join(map(str,sizes)) or '1', neg)
            continue
        if d < 3:
            continue
        tot += len(tables)
        endpoints = {tab for tab in tables if boundary(tab, m, d, data)}
        radial = set()
        positive = set()
        for ell in bits[1:]:
            assert m % r == 0
            for e in (m//r, -m//r):
                for s in endpoints:
                    radial.add(tuple((v+e*b) % m for v, b in zip(s, ell)))
                for other in bits:
                    positive.add(tuple((e*b*(1-2*u)) % m for b, u in zip(ell, other)))
        assert radial <= tables and positive <= tables
        assert endpoints.isdisjoint(radial) and zero not in positive
        # s=sin^2(pi/r) lies in [(S-cos-2)/(2S),(S-cos+2)/(2S)].
        # G=(r-2)s/r.
        s = SCALE - cosine(1, r)
        extra1 = None
        extra2 = None
        for tab in sorted(tables):
            lower, upper, z = radial_interval(tab, m, r)
            u = (SCALE*n-z)*2
            if tab == zero:
                assert u == 0
            elif tab in positive:
                assert abs(u-n*s) <= 6*n
            else:
                assert u-n*s > 6*n
                x = (u-n*s-6*n)*10**9//(2*n*SCALE)
                if extra1 is None or x < extra1:
                    extra1 = x
            if tab in endpoints:
                assert lower <= 0 <= upper
            elif tab in radial:
                assert 2*lower <= (s+2)*n*n*r*(r-2)
                assert 2*upper >= (s-2)*n*n*r*(r-2)
            else:
                assert 2*lower > (s+2)*n*n*r*(r-2)
                x = (2*lower-(s+2)*n*n*r*(r-2))*10**9//(2*n*n*r*r*SCALE)
                if extra2 is None or x < extra2:
                    extra2 = x
        name = 'x'.join(map(str,sizes)) or '1'
        print(name,d,len(tables),len(endpoints),len(radial),len(positive),extra2,extra1)
    return tot


if __name__ == '__main__':
    cases = [((),3), ((2,),8), ((3,),5), ((4,),5), ((5,),4), ((6,),4),
             ((7,),3), ((8,),4), ((2,2),5), ((2,3),4), ((2,4),3),
             ((3,3),3), ((2,2,2),3)]
    print("group d tables endpoints radial positive strict-margin-radial/1e9 strict-margin-positive/1e9")
    print("d>=3 total including repeats",sum(inspect(sizes,d) for sizes,d in cases))

    # The third difference fails on the four-cycle for the apparent
    # degree-two progression, and every order d>=3 rules out its scaled form.
    for d in range(2,65):
        r = (0,1,0,-1)
        for _ in range(d+1):
            r = tuple(b-a for a,b in zip(r,r[1:]+r[:1]))
        assert max(map(abs,r)) == 2**((d+1)//2) < 2**d
    print("cyclic progression excluded at every degree 2 through 64")

    # A genuine positive equality example need not be radial equality.
    data = group((2,2))
    tab = (0,0,1,7)
    lo,hi,z = radial_interval(tab,8,8)
    assert abs(2*(4*SCALE-z)-4*(SCALE-cosine(1,8))) <= 24
    assert 2*lo > (SCALE-cosine(1,8)+2)*16*8*6
    print("positive equality outside radial equality verified at d=3")
