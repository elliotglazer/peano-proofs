"""Exact finite diagnostics for the harmonic lift, Python 3.9+."""
from itertools import product
from math import gcd


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def plus(z, w):
    return z[0] + w[0], z[1] + w[1]


def mul(z, w):
    return z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0]


def norm(z):
    return z[0]**2 + z[1]**2


def summ(zs):
    total = (0, 0)
    for z in zs:
        total = plus(total, z)
    return total


def iroot(k):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]


def test_mixed():
    # A=Z4, two genuine rows and two temporary readings.  The row
    # readings extend a label (x,y) by 3x+2y and x+y.  The subgroup
    # B=<e_1+e_3,e_2+e_4> intersects both types of row.
    ij = list(product(range(4), repeat=2))
    readings = {(x, y): ((3*x+2*y) % 4, (x+y) % 4) for x, y in ij}
    def restrict(label):
        return tuple((a+b) % 4 for a,b in zip(label, readings[label]))
    fibers = {p: [l for l in ij if restrict(l) == p] for p in ij}
    require(max(map(len, fibers.values())) > 1, "no collisions in restriction")
    def dot(l, b):
        return sum(x*y for x,y in zip(l, b))
    def coeff(j, l):
        x, y = l
        return ((x+2*y+3*j) % 5 - 2, (3*x+y*j+1) % 7 - 3)
    def shifted(j, addr, b):
        return summ(mul(coeff(j, l), iroot(dot(l, addr)+dot(restrict(l),b))) for l in ij)
    # Uniform hidden j, common minus-orbit addr.  Direct sum averages
    # are left unnormalized to retain integer arithmetic.
    scores = {l: sum(norm(coeff(j, l)) for j in range(3)) for l in ij}
    projected = {p: 0 for p in ij}
    intercept_bad = 0
    for j in range(3):
        for a in ij:
            table = {b: shifted(j, a, b) for b in ij}
            for p in ij:
                direct = summ(mul(iroot(-dot(p,b)), table[b]) for b in ij)
                restricted = summ(mul(coeff(j,l), iroot(dot(l,a))) for l in fibers[p])
                require(direct == mul((16,0), restricted), "mixed transform")
                projected[p] += norm(restricted)
                intercept_bad += (norm(restricted) != sum(norm(coeff(j,l)) for l in fibers[p]))
    sharp = slack = 0
    for p in ij:
        require(projected[p] == 16*sum(scores[l] for l in fibers[p]), "minus orthogonality")
        for eta in ij:
            lhs = summ(mul(iroot(dot(l, eta)), (scores[l],0)) for l in fibers[p])
            lhs2 = norm(lhs)*16**2
            require(lhs2 <= projected[p]**2, "kernel domination")
            if projected[p]:
                sharp += lhs2 == projected[p]**2
                slack += lhs2 < projected[p]**2
    require(sharp and slack and intercept_bad, "unresponsive mixed checks")
    print("mixed fibers", sum(bool(v) for v in fibers.values()), "of", len(ij),
          "sharp", sharp, "strict", slack, "omitted-orbit mismatches", intercept_bad)


def mask_test():
    # E=Z/n, C=aE, A order a, Q=Z/a.  No splitting is assumed.
    checked = bad = nonsplit = 0
    for n in [4, 6, 8, 9, 12]:
        for a in range(2, n+1):
            if n % a:
                continue
            c = n//a
            # A character extending the quotient generator additively
            # would be x=1 mod a and a*x=0 mod n.
            has_section = any((a*x)%n == 0 for x in range(1,n,a))
            require(has_section == (gcd(a, c) == 1), "splitting criterion")
            nonsplit += not has_section
            # Compress the pair X,X' at each mask. The frequency
            # difference on the time axis is (X-X')/a mod c.
            for x in product(range(n), repeat=2):
                for v in product(range(c), repeat=2):
                    y = tuple((l-a*t) % n for l,t in zip(x,v))
                    for M in [(1,0), (1,1), (1,-1)]:
                        sx, sy, sv = (sum(z*b for z,b in zip(w,M)) for w in (x,y,v))
                        require((sx-sy)%a == 0, "quotient equality")
                        require((sv%c == 0) == (sx%n == sy%n), "time character")
                        if sv%c:
                            bad += 1
                        else:
                            # A uniform correction modulo C at the pins
                            # must work for both slots, for every target
                            # compensating physical displacement.
                            for d in range((-sx)%a, n, a):
                                cx = (-sx-d) % n
                                require(cx%a == 0 and (sy+d+cx)%n == 0, "common correction")
                        checked += 1
    require(bad and nonsplit, "mask negative control")
    print("cyclic signed and Boolean tests", checked, "nonsplit cases", nonsplit,
          "without time averaging", bad)


def strict_effects():
    # Three Pauli axes with unbiased rank-one outcomes, scaled by
    # common denominator 6. Strict effects have denominator 12.
    effects = [(1+x, 1-x, y, z) for x,y,z in
               [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
    mixed = [(a+1,b+1,c,d) for a,b,c,d in effects]
    require(tuple(map(sum,zip(*mixed))) == (12,12,0,0), "identity")
    det = lambda e: e[0]*e[1]-e[2]**2-e[3]**2
    require(all(det(e) == 0 for e in effects), "singular control")
    require(all(det(e) > 0 for e in mixed), "strict effects")
    # A fixed omission can be filled by any of the six outcomes.
    print("original singular", sum(det(e)==0 for e in effects),
          "strict determinants (denominator 144)", sorted(det(e) for e in mixed))


if __name__ == "__main__":
    test_mixed()
    mask_test()
    strict_effects()
