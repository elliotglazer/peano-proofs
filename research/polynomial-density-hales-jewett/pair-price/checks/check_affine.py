"""Exhaust all F2^2 affine fibers for px:affine.
Pure checks use exact integer Walsh signs throughout. Python 3.9+.
"""
from itertools import product
from fractions import Fraction


def require(ok):
    if not ok:
        raise ArithmeticError("affine diagnostic failed")


def subspaces(d):
    old = {frozenset((0,))}
    while True:
        new = old | {U | frozenset(x ^ v for x in U)
                     for U in old for v in range(1 << d) if v not in U}
        if new == old:
            return new
        old = new


def swap(y):
    return (y >> 1) | ((y & 1) << 1)


def walsh(x, y):
    return (-1)**bin(x & y).count("1")


def main():
    H = range(4)
    # N=|E^2|=4, r+4z stands for (r,z).  The test matrix on
    # two active sites is X times the swap matrix.
    tested = scores = bad_sign = singular = 0
    for U in subspaces(4):
        cosets = {frozenset(u ^ x for u in U) for x in range(16)}
        for L in cosets:
            # Keep a positive but possibly non-affine subset.
            heavy = {x for x in L if x % 3 != 0} or {min(L)}
            size = Fraction(len(L), 4)
            density = Fraction(len(heavy), 4)
            fourier = {(r, c): sum(walsh(c, z) for z in H
                                   if r + 4*z in L)
                       for r, c in product(H, repeat=2)}
            for X in (0, 1):
                tested += 1
                T = [r for r in H if r+4*X*swap(r) in U]
                D = len(T)
                P = {u//4 ^ (X*swap(u % 4)) for u in U}
                require(len(P)*D == len(U))
                counts = []
                Z = {}
                for y in H:
                    hits = [r for r in H if r+4*(y ^ (X*swap(r))) in L]
                    V = sum(r+4*(y ^ (X*swap(r))) in heavy for r in H)
                    counts.append(V)
                    require(not hits or set(hits) == {hits[0] ^ r for r in T})
                    for t in H:
                        z = sum(walsh(r, t) for r in hits)
                        Z[(y, t)] = z
                        k = sum(c*walsh(r, t)*walsh(b, y)*walsh(b, X*swap(r))
                                for (r, b), c in fourier.items())
                        require(k == 4*z)
                        wrong = sum(c*walsh(r, t)*walsh(b, y)
                                    for (r, b), c in fourier.items())
                        bad_sign += k != wrong
                        require(abs(z) == (D if hits and
                                all(walsh(r, t) == 1 for r in T) else 0))

                support = [a for a, z in Z.items() if z]
                require(len(support)*D*D == 4*len(L))
                singular += int(len(support) < 16)
                y0, t0 = support[0]
                # Affine quadratic criterion: each third difference is zero.
                def point(a):
                    return (a[0] ^ y0, a[1] ^ t0)
                diffs = [point(a) for a in support]
                for a, b, c in product(diffs, repeat=3):
                    third = 1
                    for i, j, l in product((0, 1), repeat=3):
                        v = point((i*a[0] ^ j*b[0] ^ l*c[0],
                                   i*a[1] ^ j*b[1] ^ l*c[1]))
                        require(Z[v] != 0)
                        third *= Z[v]//D
                    require(third == 1)
                for j in range(1, 7):
                    # Jensen and hit score at threshold amplitude 1.
                    require(Fraction(sum(v**(j+1) for v in counts), 4) >=
                            density**(j+1)*(D/size)**j)
                    require(Fraction(sum(abs(z)**j for z in Z.values()), 16)
                            <= D**j)
                    scores += 1
                    for cutoff in (1, 2, 4, 5):
                        kappa = Fraction(j, 5)
                        score = sum((counts[y]-kappa) for (y, t), z in Z.items()
                                    if abs(z) >= cutoff)/Fraction(16)
                        expect = ((density-kappa*size/D)/D
                                  if D >= cutoff else 0)
                        require(score == expect)
    require(bad_sign > 0 and tested == 614)
    # Non-splitting: H=Z/4, C=2Z/4, pi=mod 2.  No additive section.
    require(not any(u % 2 == 1 and 2*u % 4 == 0 for u in range(4)))
    print(f"px:hitwave {tested} coset/matrix pairs, {singular} proper supports")
    print(f"px:highscore {scores*4} scores, {scores} Jensen and moment checks")
    print(f"phase omission rejected {bad_sign} times, nonsplit Z/4 tested")


if __name__ == "__main__":
    main()

