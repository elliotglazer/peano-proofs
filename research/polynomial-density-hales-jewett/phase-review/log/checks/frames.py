#!/usr/bin/env python3
"""PC-X01. Integer checks of the adaptive frame and overlap formulas."""
from itertools import product
from math import comb


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def bits(n):
    return tuple(product((0, 1), repeat=n))


def dot(a, b):
    return sum(i*j for i, j in zip(a, b))


def amplitude_sq(exponents):
    # All amplitudes are powers of i. None represents zero.
    counts = [0, 0, 0, 0]
    for e in exponents:
        if e is not None:
            counts[e % 4] += 1
    return (counts[0]-counts[2])**2 + (counts[1]-counts[3])**2


def adaptive(n):
    # Fold a binary choice of physical axis and support order
    # into each branch. A sign is a difference of two in the exponent.
    def visit(remaining, history, labels):
        if not remaining:
            yield tuple(labels[i] for i in range(n))
            return
        i = remaining[history % len(remaining)]
        rem = tuple(j for j in remaining if j != i)
        offset = (3*history + len(remaining) + i) % 4
        for sign in (0, 1):
            yield from visit(rem, 2*history+sign,
                             {**labels, i: (offset+2*sign) % 4})
    return tuple(visit(tuple(range(n)), 1, {}))


def frame(widths, exterior_size):
    n = len(widths)
    words = bits(n)
    roots = tuple(product(range(4), repeat=n))
    width = sum(widths)
    occ = 2**(width-n)
    leaves = adaptive(n)
    require(len(leaves) == 2**n, "path count")
    for x in words:
        for y in words:
            square = amplitude_sq(dot(a, y)-dot(a, x) for a in leaves)
            require(square == (2**(2*n) if x == y else 0), "frame identity")

    def phase(x, r):
        # Endpoint strings with a nonconstant diagonal and shared exterior.
        if (dot(x, tuple(range(1, n+1))) + 4*r) % 7 == 0:
            return None
        return (dot(x, widths) + x[0]*x[-1] + 3*r*x[1]) % 4

    def quadratic(a):
        return sum(amplitude_sq(None if phase(x,r) is None else phase(x,r)+dot(a,x)
                                for x in words) for r in range(exterior_size))

    raw = [quadratic(z) for z in roots]
    cos4 = (1, 0, -1, 0)
    corrected, detected = [], 0
    for a in leaves:
        observed = 0
        for z, weight in zip(roots, raw):
            term = occ * weight
            for ai, zi in zip(a, z):
                term *= 1 + 2*cos4[(ai+zi) % 4]
            observed += term
        direct = quadratic(tuple(-j for j in a))
        # u_leaf=2^-n. Clear denominators from physical width,
        # four equatorial outcomes per coordinate, and exterior averaging.
        require(observed*2**n == direct*2**width * 4**n,
                "weighted ordered identity")
        corrected.append(direct)
        detected += int(direct != quadratic(a))
    require(detected > 0, "conjugation error not detected")
    diag = sum(phase(x, r) is not None for r in range(exterior_size) for x in words)
    require(sum(corrected) == 2**n*diag, "trace")
    require(0 < diag < 2**n*exterior_size, "singular example")
    if occ > 1:
        require(sum(corrected)//occ != sum(corrected), "omitted orbit weight")

    # For a frozen raw Y=2i^j use the numerator of 1+Re(lambda Y).
    # Earlier disk inputs have modulus one, ignored positions are zero.
    cases = 0
    for n_double in range(1,n):
        for z in roots:
            lhs = rhs = 0
            for a in leaves:
                x = [cos4[(ai+zi) % 4] for ai, zi in zip(a,z)]
                u = v = 1
                for j in range(n-1):
                    if j < n_double:
                        u *= abs(1+2*x[j])
                        v *= 2+x[j]
                    else:
                        u *= 1+x[j]
                        v *= 1+x[j]
                lhs += u
                rhs += v
            # Last position frozen at zero, representing the current derivative.
            require(lhs <= rhs == len(leaves)*2**n_double, "frozen frame budget")
            cases += 1
    print("widths", widths, "raw", len(raw), "paths", len(leaves),
          "occupation", occ, "diagonal", diag, "flipped entries", detected,
          "frozen", cases)


def overlap():
    count, higher, small, corrected = 0, 0, 0, 0
    for d in range(2,10):
        # support model, full position symmetry, no identifications
        # k_j for the last model counts surjections by inclusion-exclusion.
        rows = [[1]*d,
                [comb(d-1,j-1) for j in range(1,d+1)],
                [sum((-1)**(j-i)*comb(j,i)*i**d for i in range(j+1))
                 for j in range(1,d+1)]]
        for widths in rows:
            for v in range(2,25):
                def size(j, ks):
                    return sum(k*comb(j,i+1) for i,k in enumerate(ks))
                o = [size(j, widths) for j in range(v+1)]
                s = [size(j, rows[0]) for j in range(v+1)]
                h = [u+w for u,w in zip(o,s)]
                b = min(d,v-1)
                A = max(o[-1]-o[-2], (h[v]-h[b]+v-b-1)//(v-b))
                require(A <= 2*d*v**(d-1), "coarse exponent")
                if d == 2 and widths[-1] == 1 and v > 2:
                    require(A == v+3, "symmetric square")
                for c in range(1,b+1):
                    for t in range(1,v-c+1):
                        overhead = (o[c+t]-s[c+t])-(o[c]-s[c])
                        needed = overhead+2*(s[c+t]-s[c])
                        require(needed == h[c+t]-h[c] <= t*A, "secant")
                        higher += int(d>v)
                        small += int(c<d and c+t==v)
                        corrected += int(needed>t*(o[-1]-o[-2]))
                        count += 1
                for c in range(v):
                    require(o[v]-o[c] <= (v-c)*A, "exterior")
    require(min(higher,small,corrected)>0, "missing overlap cases")
    print("secants", count, "d>v", higher, "proper c full overlap", small,
          "missing secant rejected", corrected)


def conditioning_control():
    # Diagonal F(x,x)=1 on 00,11 only. The rank-one kernel has
    # F(00,11)=1. Its two-letter ordered functional is 4/4=1.
    # Dividing by the total mass 2/4 would give the false bound 2<=1.
    amplitudes = {z:amplitude_sq((0,z[0]+z[1]))
                  for z in product(range(4),repeat=2)}
    ordered = sum(a*4*(1,0,-1,0)[sum(z)%4] for z,a in amplitudes.items())
    require(ordered == 4*4**2 == 2*sum(amplitudes.values()), "normalization")
    print("two-letter order 1, renormalized order 2")


if __name__ == "__main__":
    frame((1,1,1), 4)
    frame((1,1,2), 4)
    frame((1,1,6), 4)
    frame((1,1,2,1,2), 2)
    conditioning_control()
    overlap()
    print("PASS  negative controls: conjugation, orbit weight, conditional mass, secant")
