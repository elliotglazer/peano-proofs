"""Exact checks for Finite six-chromatic unit-distance graphs in the plane.

These examples test the estimates at selected parameters. The conclusion
for the full graph uses the proof in the paper.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, lcm, prod


def check(condition, name):
    if not condition:
        raise ValueError(name)


def estimates(e, *, rank=72, drift=21, delta=F(4, 25), tau=F(41, 250)):
    s = 3*e+160
    m = s+1024
    J = (1 << rank)*m
    n = 1 << 16
    B = n//2
    b = 4*m
    w, Lam = 32*B*B*b, B**3*b
    omega = F(1, 1 << 18)
    gamma = omega**2/16
    check(gamma == F(1, 1 << 40) and gamma*2**42 == 4, "threshold")
    # First and second sums of real inner products. The admissible lengths
    # are positive and their sum is at most B.
    a0 = delta*delta/8-F(1, 2*n)
    check(a0 > 0 and 2*(a0*a0-F(1, 2*n)) > omega, "Gram sums")
    check(B*(B-1)//2 <= n*n//8 and delta+F(2, 8192) < F(161, 1000),
          "arc comparison")
    # These estimates track bit lengths. No R, Q or W is expanded.
    check(Lam == 2**47*m and w == 2**37*m, "powers")
    check((B*b).bit_length() <= b and 2*w*15 < 16*Lam, "induction")
    # 1/ln(2)>10/7. Bound log of the final fractional power of L.
    check(30+19+m.bit_length()+180*m-1280*F(m, 7) < 0, "residual")
    check(145*Lam+2*w*41+B*(7+15+40) <= 256*Lam, "packing")
    check(500*256*Lam < (2**17*m << 180), "packing scale")
    # Bound the additive parts after removing log L / 500 or 2 log L / 500.
    check(2**17*m*2**180 > 40*(4+200*m*B+2*43+B+16),
          "rational approximation")
    check(gamma/2 > F(1, B**3) and gamma/2*B**4 >= B, "local density")
    check(B+2*((B-1)*61+b)+1 < 16*B*b, "local valuation")
    check(512*180+1+40 <= 2**17 and 13*2**42 <= 2**46, "directions")
    check(2*64*63 < 2**13-64 and 2**(64+31) < 63**16, "collisions")
    check((1+2)**2 < 2**(64-60), "signed lines")
    # Worst t-independent terms in the count after division by m*t,
    # t >= 128. The grid lifts are counted at the current subset size.
    check(80+4*m.bit_length()+200*m*B <= 2**23*m, "scale ratio")
    check(2**46//128+2**30 < 2**40, "subset")
    check(2**23//128+2**40+146*(2**47//128)+84*2**37 <= 3*2**46,
          "scalar count")
    log_subsets = 180*2**13
    check(8*(2**40+8)+log_subsets < 2**44, "row and adjugate")
    check(6*2**46+2**44 < 2**49 and 2*2**40+log_subsets < 2**42, "lifts")
    check(2*(2**19*B+2**17+8) < 2**36, "all lifts")
    check(F(1, 8) < (F(2, 5)-F(1, 64))**2, "rounding")
    check((18*(F(7, 8)-F(2, 5))-8)*F(2, 3) > F(4, 25), "first tail")
    check(2*F(1, 2**64) < 128*omega/8, "second tail")
    check((2**49+2**42)*128*m < 8*J*omega and
          (2**50+2**42)*m < J*omega/8 and
          2**36*m < J*omega/(8*2**13), "union")
    # Estimate size of the grid interpolation movement, then the two
    # prefix failure probabilities. The constants in the bounds are rounded up.
    check(5*n*2 < 2**20 and 20+16*s-drift*m < -5*m, "drift")
    check((5*J).bit_length() < 5*m-4*s, "total drift")
    check((2*J*6).bit_length() < m//2 and drift <= 21,
          "exceptional fraction")
    check(2*(e+97) < m and 3*2*22+810-1200 <= -30, "prefix average")
    check(180+44+5 < 633 and 633+22+1 < 700, "denominators")
    check((4*n*J).bit_length() < 90*m, "angles")
    # Agreement inequalities after division by epsilon or by M.
    kappa = 1-6*tau
    check(kappa > 0 and 1/kappa+1/kappa**2 < 4096 and
          1/(kappa*tau)+1/kappa**2 < 4608, "weights")
    check((1-F(1, 2**10))*F(31, 32)/36 > F(1, 38), "tiles")
    cost = 38*(F(300, 2**39)+F(1024, 2**64))
    check(1/tau+cost < F(61, 10), "projection")
    check(7+33280*F(49, 20) <= 82000 and F(61, 10)*38 < 16**2,
          "Lipschitz")
    freeze = F(38, 2**54)+82000*16*(F(1, 2**47)+F(1, 2**320))
    check(freeze < F(1, 10000) and cost+freeze < F(1, 1000), "freezing")
    check(F(999, 1000)-F(61, 10)*F(161, 1000) > F(16, 1000)
          and F(16, 1000)/(49*38) > F(1, 2**17), "agreement")
    check(24+e+1 < 1200*m and F(31, 4*2**24) > F(1, 2**22), "simple graph")
    check(1400*m+5 < J and J.bit_length() < 200*m, "order")
    return J, J+1400*m+4


def chebyshev():
    # Use the exact rotation (3+4i)/5 for a finite test of both differences.
    rot = [(F(1), F(0))]
    for _ in range(32):
        x, y = rot[-1]
        rot.append(((3*x - 4*y)/5, (4*x + 3*y)/5))
    for l, r in product(range(1, 17), repeat=2):
        t = 2*(rot[l+r][0] - rot[abs(l-r)][0])
        assert t == -4*rot[l][1]*rot[r][1]
        assert (t*5**(l+r)).denominator == 1
    # Determinant and barycentric coordinates in the rational list.
    N = 128
    for indices in combinations(range(11), 3):
        z = [(F(N*N-j*j, N*N+j*j), F(2*N*j, N*N+j*j)) for j in indices]
        (x, y), (r, s), (u, v) = z
        det = (x-u)*(s-v) - (y-v)*(r-u)
        full = abs(det)
        for j in indices:
            full *= N*N + j*j
        assert full.denominator == 1 and full > 0
        for a, b in [(1, 0), (0, 1)]:
            c = ((s-v)*a - (r-u)*b)/det
            d = ((x-u)*b - (y-v)*a)/det
            assert (full*c).denominator == (full*d).denominator == 1
            assert c*x + d*r - (c+d)*u == a
            assert c*y + d*s - (c+d)*v == b


def parity():
    # Enumerate all interval families on seven indices.
    n = 7
    intervals = [(s, l) for s in range(n) for l in range(1, min(s, n-1-s)+1)]
    for mask in range(1 << len(intervals)):
        family = [z for k, z in enumerate(intervals) if mask & (1 << k)]
        closed = {s for s, _ in family}
        while True:
            new = {2*s-h for s, l in family for h in closed if abs(s-h) < l}
            if new <= closed:
                break
            closed.update(new)
        def key(h):
            return h % 2, sum(x <= h for x in closed) % 2
        for s, l in family:
            assert sum(s-l < h < s+l for h in closed) % 2 == 1
            if not {s-l, s+l} & closed:
                assert key(s-l) != key(s+l)


def interpolation():
    """Compute in Q[D]/(D^2-c^2+4) using coordinates on 1,D."""
    c = F(1319, 660)
    disc = c*c-4

    def mul(x, y):
        return x[0]*y[0]+disc*x[1]*y[1], x[1]*y[0]+x[0]*y[1]

    def powers(v):
        out = [(F(1), F(0))]
        for _ in range(6):
            out.append(mul(out[-1], v))
        return out

    def det(z, y):
        return z[0]*y[1]-z[1]*y[0]

    def solve(z, y, w):
        a, b = det(w, y)/det(z, y), det(z, w)/det(z, y)
        return a, b, lcm(a.denominator, b.denominator)

    beta = powers((c/2, F(1, 2)))
    U = [F(0), F(1)]
    for _ in range(5):
        U.append(c*U[-1]-U[-2])
    P = prod(z.numerator for z in U[1:])
    check(all(gcd(P, i) == 1 for i in range(2, 39)), "small primes")
    good = []
    for b in range(4):
        val = 1-b*b*disc
        alpha = powers(((1+b*b*disc)/val, 2*b/val))
        good.append(gcd(P, val.numerator*prod(z[1].numerator for z in alpha[1:])) == 1)
    check(good == [False, False, False, True], "excluded residues")
    w = {(v, h): mul(beta[v], alpha[h]) for v in range(6) for h in range(3)}
    count = extra = 0
    for left, v, right in combinations(range(6), 3):
        for h, g in permutations(range(3), 2):
            for x in range(left, right+1):
                target = w[x, h]
                row = w[left, h], w[right, h]
                col = w[v, h], w[v, g]
                a, b, d = solve(*row, target)
                check((a, b) == (U[right-x]/U[right-left], U[x-left]/U[right-left]),
                      "sine coefficients")
                e, f, t = solve(*col, target)
                check(P % d == 0 and gcd(t, P) == 1, "denominators")
                i = pow(d, -1, t)
                j = (1-i*d)//t
                coeffs = a*d*i, b*d*i, e*t*j, f*t*j
                check(all(c.denominator == 1 for c in coeffs), "integral span")
                value = tuple(sum(c*y[k] for c, y in zip(coeffs, row+col)) for k in (0, 1))
                check(value == target, "interpolation")
                count += 1
                extra += d > 1
    # With only the three even row sites, reduction modulo 1319
    # precludes the first odd site. The vertical pair is essential here.
    check(all(beta[j][1].numerator % 1319 == 0 for j in (0, 2, 4))
          and gcd(beta[1][1].numerator, 1319) == 1, "row obstruction")
    check((count, extra) == (540, 300), "case count")
    return count, extra


def coarse_cells():
    # Two nearby reference cosets. A pair can cross a tile boundary
    # without crossing a coarse boundary between its two possible endpoints.
    mesh, period, blocks = 3, 11, 4
    n = blocks*period
    size = mesh*period
    # Positions are in units of 1/mesh. The shift by one fine step
    # moves to the next index on the same coset. A shift by one small
    # unit changes cosets. Test each offset and direction.
    from collections import Counter

    def column(x, o):
        cell = (x-o)//size
        start = o+cell*size+(x-o) % mesh
        return [(start+i*mesh) % (n*mesh) for i in range(period)]

    def shift(x, v):
        return (x-v) % (n*mesh)

    for v in (-mesh, -1, 1, mesh):
        for x in range(n*mesh):
            cost = 0
            for o in range(size):
                a = Counter(shift(y, v) for y in column(x, o))
                b = Counter(column(shift(x, v), o))
                cost += sum((a-b).values()) + sum((b-a).values())
            check(F(cost, period*size) <= F(8*(abs(v)+mesh), size), "columns")
    # A point at 5 goes into the neighbouring tile [6,12) under
    # both 5+2 and 5+3. Neither coarse value is lost on the full coset.
    check(5//6 != 7//6 == 8//6 and 7//3 == 8//3, "tile crossing")


def main():
    if not __debug__:
        raise RuntimeError("Run the diagnostics without -O.")
    for e in (0, 1, 7, 100, 259025, 10**9):
        estimates(e)
    controls = [
        (dict(rank=69), "union"),
        (dict(drift=20), "drift"),
        (dict(delta=F(3, 20)), "Gram sums"),
        (dict(tau=F(1, 6)), "weights"),
    ]
    for variant, error in controls:
        try:
            estimates(259025, **variant)
        except ValueError as exc:
            check(str(exc) == error, "wrong rejection")
        else:
            raise ValueError("negative control accepted")
    chebyshev()
    parity()
    count, extra = interpolation()
    coarse_cells()
    e = 258999+26
    J, inner = estimates(e)
    check(2*J == 7350448433183294428731670528 and 2*J < 10**28, "application")
    check(2**91 < inner < 4*10**27 < 2**92, "Corollaries 2 and 15")
    check(2*inner+2 == 2*J+2800*778259+10 < 2**93, "bit-length cutoff")
    print("6 parameter cases, 4 rejected changes")
    print("256 Chebyshev pairs, 165 triples, 512 interval families")
    print(f"{count} integral interpolations, {extra} nonintegral row formulas")
    print("row obstruction and coarse cells checked")
    print(f"e={e}, J={J}, 2J={2*J} < 10^28")
    print(f"2^91 < J+1400m+4={inner} < 4*10^27 < 2^92")
    print(f"2J+2800m+10={2*inner+2} < 2^93")


if __name__ == "__main__":
    main()
