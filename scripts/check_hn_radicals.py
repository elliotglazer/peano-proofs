"""Exact finite checks accompanying Parts IV to VII of the radical paper.

The constant calculations use rational inequalities. Small examples test the
identities and the implementation. The general estimates are proved on paper.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, prod


def margins():
    gamma = F(1, 512)
    J, K, low = 512, 2**18, 2**62
    assert F(6, J) + F(8, low) < F(1, 64)
    assert J*K == 2**27 and 2*J*K == 2**28
    # Occupied classes have size >= N/(Jg)-2, with N >= low.
    assert 200*J*K <= low
    # Use 2^x <= 1+x on [0,1] for each small exponential.
    assert 56*gamma < 1
    close = 96*F(101, 3200)**2*(1+10*gamma)
    small = F(101*301, 20_000)*(1+56*gamma)*F(100, 99)*F(27, 511)
    large = F(2*J, K)*(1+36*gamma)
    assert close < F(1, 8) and small + large < F(1, 8)
    assert F(1, 512*J*2**32)-F(1, low) > F(1, 2**54)
    assert F(1, 512*J)-F(1, 2**32)-F(J+1, low) > F(1, 2**54)
    assert 3*512+9 == 1545 and 4*1545+6 < 8192
    assert 8192*1024 == 2**23
    assert 4 + 2**23 < 2**32
    print("Both first-pair discard costs are below 1/8 and both second-pair bounds exceed 2^-54")


def walks():
    total = 0
    for length in range(2, 13):
        for mask in range(1, 2**length):
            occupied = [i for i in range(length) if mask >> i & 1]
            if len(occupied) == 1:
                continue
            u = min(occupied)
            steps = [v-u for v in occupied[1:]]
            L = max(steps)
            g = gcd(*steps)
            queue = deque([0])
            distance = {0: 0}
            while queue:
                r = queue.popleft()
                for step in steps:
                    t = r + step
                    w = t % L
                    if w not in distance:
                        distance[w] = distance[r] + 1 + int(t >= L)
                        queue.append(w)
                    assert 0 <= 2*r <= 2*t <= 4*length
            assert set(distance) == set(range(0, L, g))
            for i in range(length):
                if (i-u) % g:
                    continue
                v = next(z for z in occupied if (i-z) % (2*g) == 0)
                multiples, residue = divmod((i-v)//2, L)
                assert distance[residue] + abs(multiples) <= 3*length
                assert 2*(residue+L*multiples)+v == i
                total += 1
    print("Verified", total, "finite propagation paths in all blocks up to length 12")


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def power(b, j):
    if j < 0:
        return power((b[0], -b[1]), -j)
    out = (1, 0)
    for _ in range(j):
        out = mul(out, b)
    return out


def identities():
    count = 0
    for b in ((F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13))):
        terms = {i: power(b, i) for i in range(-40, 41)}
        for p, x, h in product(range(-2, 3), range(-11, 12), range(1, 12)):
            for s in (0, 1):
                lhs = terms[p+x+2*h][s]-terms[p+x][s]
                rhs = 2*(terms[abs(x+h)][0]*terms[p+h][s]-terms[abs(x)][0]*terms[p][s])
                assert lhs == rhs
                count += 1
        for q in (1, 2, 3):
            for d1, d2, c in product(range(1, 6), range(1, 6), range(4)):
                d, r = q*d1, q*d2
                poly = 2*(terms[d+r][0]-terms[abs(d-r)][0])
                assert mul(terms[c], (poly, 0)) == tuple(
                    terms[c+d+r][s]+terms[c-d-r][s]-terms[c+d-r][s]-terms[c-d+r][s]
                    for s in (0, 1))
                assert poly == -4*terms[d][1]*terms[r][1]
                count += 1
    print("Verified", count, "translation and symmetric two-chord identities")


def actual_gram():
    # A rational unit b in the Gaussian plane. For powers j>=0 use the
    # character e((x+2y)/6) on coordinates reduced mod 6, valid because
    # the chosen real and imaginary denominators are powers of five. Both parity
    # restrictions and the two Gram comparisons are tested exactly.
    b = (F(3, 5), F(4, 5))
    terms = {j: power(b, j) for j in range(-36, 37)}

    def kernel(x):
        a, b = x
        def cosine(z):
            j = z.numerator * pow(z.denominator, -1, 6) % 6
            return F((2, 1, -1, -2, -1, 1)[j], 2)
        return F(cosine(a+2*b)+cosine(-b+2*a), 2)**2

    tested = 0
    for q, offset in product((1, 2, 3), (0, 1)):
        for mask in range(1, 256):
            clumps = {}
            count = 0
            for parity in (0, 1):
                positions = [offset + q*i for i in range(parity, 8, 2) if mask >> i & 1]
                total = 0
                for i, j in product(positions, repeat=2):
                    c, d = (i+j)//2, abs(i-j)//2
                    pair = kernel((terms[i][0]-terms[j][0], terms[i][1]-terms[j][1]))
                    assert pair == kernel(mul(terms[c], (2*terms[d][1], 0)))
                    total += pair
                    if i > j:
                        clumps.setdefault((d, (c-offset) % (2*q)), []).append(c)
                assert total >= sum(kernel(terms[i]) for i in positions)**2
                count += total
            assert 2*count >= sum(kernel(terms[offset+q*i]) for i in range(8) if mask >> i & 1)**2
            for (d, _), centres in clumps.items():
                x = 2*terms[d][1]
                total = 0
                for k, l in product(centres, repeat=2):
                    c, r = (k+l)//2, abs(k-l)//2
                    P = 2*(terms[d+r][0]-terms[abs(d-r)][0])
                    total += kernel(mul(terms[c], (P, 0)))
                assert total >= sum(kernel(mul(terms[k], (x, 0))) for k in centres)**2
            tested += 1
    print("Both Gram lower bounds pass on", tested, "finite masks and progressions")


def stepanov():
    # Q >= (100D)^2. Bound the linear-system surplus divided by DQ.
    assert F(15, 2)-F(15, 10000)-F(15, 10000)-2-F(18, 100) > 0
    assert 2*(F(1, 2)+16) <= 40
    # Direct counts over the prime field, with f of degrees below p.
    # For p=5, the exact cosine of 2 pi/5 is (sqrt(5)-1)/4.
    # Compare the resulting rational + radical expression by squaring.
    count = 0
    for p in (3, 5):
        for degree in range(1, p):
            for coeff in product(range(p), repeat=degree):
                if not coeff[-1]:
                    continue
                vals = [sum(c*x**j for j, c in enumerate(coeff, 1)) % p for x in range(p)]
                counts = [0]*p
                for x in vals:
                    for y in vals:
                        counts[(x-y) % p] += 1
                assert all(counts[t] == counts[-t] for t in range(p))
                bound = (degree-1)**2 * p
                if p == 3:
                    assert counts[0]-counts[1] <= bound
                else:
                    a = 2*(bound-counts[0]) + counts[1]+counts[2]
                    b = counts[1]-counts[2]
                    # a >= b sqrt(5)
                    if b >= 0:
                        assert a >= 0 and a*a >= 5*b*b
                    elif a < 0:
                        assert a*a <= 5*b*b
                count += 1
    print("Stepanov margins and", count, "prime-field exponential sums pass")


def elimination_checks():
    n = 0
    for D in range(2, 25):
        c = [(-1)**i * (3*i+1) for i in range(D)] + [2**D]
        m = [2**D * comb(D, s) for s in range(D)]
        common = (2**D * factorial(D))**(D+1)
        for s in range(D):
            a = D-s
            ms = prod(m[:s+1])
            assert common % ms == 0
            for AL in (31, 512, 1111):
                phase = [F(k**3 + 7, 19997) for k in range(D)]
                row = sum(c[r] * comb(r, a) * AL**(D-r) * phase[r-a]
                          for r in range(a, D+1))
                residue = prod(m[:s]) * row
                for i in range(s):
                    scale = prod(m[:s]) // prod(m[:i+1])
                    weight = c[a+i] * comb(a+i, a) * AL**(s-i)
                    residue -= scale * weight * prod(m[:i+1]) * phase[i]
                assert residue == ms * phase[s]
                n += 1
    print(f"Verified {n} triangular elimination steps and divisibilities")


def tags():
    total = 0
    for size in (4, 8, 16):
        points = []
        for j, r in product(range(4), range(size//4)):
            d = size*size+r*r
            points.append(mul(power((0, 1), j),
                              (F(size*size-r*r, d), F(2*size*r, d))))
        assert len(set(points)) == size
        assert all(x*x+y*y == 1 and (-y, x) in points for x, y in points)
        if size == 8:
            # WP requires quarter-turn invariance. Full tag invariance fails.
            t = (F(63, 65), F(16, 65))
            assert t in points and power(t, 2) not in points
            assert all((65*x).denominator == 1 for x, _ in points)
            assert 65*power(t, 2)[0] == 57 + F(8, 65)
        directions = {(x-u, y-v) for (x, y), (u, v) in product(points, repeat=2)}
        for (a, b), (c, d) in product(directions, repeat=2):
            det = a*d-b*c
            if not det:
                continue
            assert abs(det) >= F(1, 16*size**8)
            assert max(map(abs, (a, b, c, d))) <= abs(det)*32*size**8
            total += 1
    print("Verified", total, "nonparallel tag systems and the counterexample to group closure")


def circle():
    a = [F((-9)**j, factorial(j)**2) for j in range(15)]
    b = [x*j/3 for j, x in enumerate(a)]
    y, z = F(150646, 10**6), F(276684, 10**6)
    assert 0 < sum(a[:-1]) < sum(a) < y
    assert 0 < sum(b[:-1]) < sum(b) < z
    assert 6*((z+y/12)**2+F(145, 144)*y*y) < F(16, 25)
    print("J(6), its derivative and the planar tail energy bound pass")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    margins()
    walks()
    identities()
    actual_gram()
    stepanov()
    elimination_checks()
    tags()
    circle()
