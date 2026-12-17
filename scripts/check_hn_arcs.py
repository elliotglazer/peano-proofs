"""Exact scalar and finite combinatorial diagnostics for short-arc comparisons.

Run under Python 3.11 or newer. No dependencies, auxiliary files, or graph
search. The geometric and probabilistic lemmas require the proofs in the text.
All comparisons here use integer and rational arithmetic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def check(ok, name):
    if not ok:
        raise ValueError(name)


def ball_links(large=F(1, 4), margin=F(1, 2**14)):
    ax, diag = F(1, 16), F(2, 9)
    check((F(1, 8)-F(1, 64))/(1-F(1, 64)) >= F(1, 9), "cones")
    # Select an atom with probability 1/3, avoid at most two neighbours.
    select = F(1, 3)*(1-F(1, 3))**2
    first = (1-large)*(1-72*ax**2-2*large)*select
    second = (1-diag**2/large)*(1-ax**2/large-2*large)*select
    check(first > ax**2, "first atom")
    check(second > diag**2, "second atom")
    check(1-2*diag**2/large > 2*large, "third atom")
    check(large**2 > diag**2, "representatives")
    gaps = []
    for delta, eta in [(F(1, 32), margin), (F(1, 50), F(1, 2**12))]:
        for rho, weight in [(ax, F(3, 5)), (diag, F(1, 7))]:
            gaps.append(weight*rho**2-delta*rho-eta)
    check(min(gaps) > 0, "cut accuracy")
    return min(gaps), first-ax**2, second-diag**2


def polynomial(a, b):
    return (a[0]*b[0], a[1]*b[0]+a[0]*b[1], a[1]*b[1])


def angular_estimates(power=20, shift=F(1, 4)):
    n = 1 << power
    check(F(6, 7)**2 < F(3, 4) < F(7, 8)**2, "root")
    check(F(1299, 100)**2 < F(675, 4) < 13**2, "tilt")
    check(13**2 + (F(15, 2)+F(3, 4))**2 < 32**2, "offset norm")
    check(F(1, 200)+F(7, 8)*(F(1, 2)+shift)+F(1024, n) <= F(2, 3), "radius")
    check(2*F(225+128+1, n) < F(1, 512), "Taylor remainder")
    # Factors and the second-coordinate signs stay nonnegative to 1/sqrt(2).
    check(F(2, 3)**2 > F(7, 8)**2/2 and F(5, 12)**2 > F(1, 8), "tent signs")
    rows = [
        ((F(2, 3), -F(7, 8)), (F(5, 12), F(1, 2))),
        ((F(2, 3), F(6, 7)), (F(5, 12), -F(1, 2))),
        ((F(4, 3), -F(7, 8)), (F(5, 12), -F(1, 2))),
    ]
    polys = []
    for first, second in rows:
        c, b, a = polynomial(first, second)
        c -= F(1, 4)
        a += F(1, 2)
        check(c > 0 and a > 0 and (b >= 0 or b*b < 4*a*c), "diagonal quadratic")
        polys.append((c, b, a))
    check(polys == [
        (F(1, 36), -F(1, 32), F(1, 16)),
        (F(1, 36), F(1, 42), F(1, 14)),
        (F(11, 36), -F(33, 32), F(15, 16)),
    ], "coefficients")
    pi = F(22, 7)
    ax = 1-pi/8-F(1, 512)-F(3, 5)
    diag = F(1, 4)-pi**2/96-F(1, 512)-F(1, 7)
    check(min(ax, diag) > 0, "arc width")
    return ax, diag


def displacement(x, y):
    return y[0]-x[0], y[1]-x[1]


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def offsets(n, defect=0):
    # Compute the nearest half-grid ordinate without floating point.
    check(n % 2 == 0 and n >= 2**20, "grid parity")
    floor = isqrt(3*n*n)
    nearest = floor + int((2*floor+1)**2 < 12*n*n)
    m, l = (0, 0) if nearest % 2 else (15, -13)
    j = (nearest+1+m)//2 + defect
    check((4*j-2-2*m-1)**2 <= 12*n*n <= (4*j-2-2*m+1)**2, "half-integer")
    f, g = (n, m), (n//2+l, j)
    check(all(0 <= x <= n for x in f+g), "indices")
    up = (0, 1)
    samples = [(0, 0), f, g]
    ax = {f, displacement(up, f), (0, n)}
    diag = {g, displacement(up, g), displacement(f, g), displacement(add(up, f), g)}
    for i in range(4):
        s, t, u = samples
        check(displacement(s, t) in ax, "axial list")
        check({displacement(s, u), displacement(t, u)} <= diag, "diagonal list")
        if i < 3:
            samples[i] = add(samples[i], up)
    check(samples == [up, add(up, f), add(up, g)], "translation")
    norm = lambda v: sum(x*x for x in v)
    check(all(n*n <= norm(v) <= n*n+225 for v in ax), "axis")
    check(all((3*n-2)**2 <= 9*norm(v) <= (3*n+2)**2 for v in diag), "direct radius")
    return m


def triangular_lattice():
    norm = lambda x: x[0]**2+x[0]*x[1]+x[1]**2
    colour = lambda x: (x[0]+2*x[1]) % 3
    units = {x for x in product(range(-2, 3), repeat=2) if norm(x) == 1}
    check(len(units) == 6 and all(colour(x) != 0 for x in units), "units")
    for v in units:
        tips = [x for x in units if displacement(v, x) in units]
        check(len(tips) == 2 and colour(tips[0]) == colour(tips[1]), "reflection")
        check({0, colour(v), colour(tips[0])} == {0, 1, 2}, "colour")
    return len(units)


def plane_product(power=84, idle=F(21, 40)):
    # The three-plane areas are products of in-cell overlap weights.
    b, large, sig, rho = F(1, 6), F(23, 100), F(3, 32), F(2, 9)
    check((1-b)*(1-64*sig**2-2*b)*F(4, 27) > sig**2, "product first")
    check((1-rho**2/b)*(1-sig**2/b-2*large)*F(4, 27) > rho**2, "product second")
    check(large**2 > rho**2 and 1-2*rho**2/large > 2*large, "product third")
    n, q = 2**power, 160000
    # Worst power ratios occur at D0=1. sqrt(2Q/N) <= 566/(2^(power/2)*D0^(5/2)).
    rad = F(566, 2**(power//2))
    check(566**2 > 2*q and 5*10000**2 < 40000**2, "Pell mesh")
    check(2*q*rad+F(2*q*q, n) < F(1, 10000), "phase radius")
    check(2*(rad+F(3*q, n)) < F(1, 2**30), "phase angle")
    check(2*q+1+3*q+3+q+1 < 10**6, "index shifts")
    c, length = F(433, 500), F(11, 14)
    check(c**2 < F(3, 4) < (c+F(1, 10000))**2, "rational direction")
    du = F(1, 2**28)+F(4, n)+F(1, 10000)
    da = F(1, 5000)+F(1, 2**27)+F(4, n)+F(1, 20000)
    check(2*(da+2*du+F(1, n)) < F(1, 256), "rational error")
    check(1-length/2-F(1, 256) > F(3, 5), "product axis")

    def integrate(x, y, z, t, k, r):
        main = x*z+(x*t-y*z)*length/2-y*t*length**2/3
        hinge = k*max(F(0), length-r)**2*(3*x-y*(2*length+r))/(6*length)
        return main-hinge

    for b0, base, plus, minus, required in (
        (433, 480, 341, 357, F(1, 3)), (67, 910, 553, 537, idle)
    ):
        b0 = F(b0, 1000)
        a0, d0 = 1-b0/2, 1-c*b0
        check(a0 > c*length and d0 > length/2, "positive tents")
        left = integrate(a0, c, d0, F(1, 2), 1, 2*c*b0)
        right = integrate(d0, F(1, 2), a0, c, 2*c, b0/(2*c))
        check(a0*d0 > F(base, 1000) and left > F(plus, 1000)
              and right > F(minus, 1000), "exact means")
        check(F(min(base, plus, minus), 1000)-F(1, 256) > required, "side means")
    z = 10**6
    check(F(1, 5000)+F(z, 2**30)+F((z+1)**2, n) < F(1, 800), "stair radius")
    check(F(1, 2**30)+F(2*z+2, n) < F(1, z), "stair direction")
    check(F(867, 1000)-F(1, 20) == F(817, 1000), "stair phase")
    check(2*(F(1, 800)+F(1, z)+F(1, 100)) < F(23, 1000), "stair allowance")
    check(F(23, 1000)+F(2, 40000) < F(1, 40), "stair at rest")
    worst = F(817, 1000)
    check((1-worst/2)*(1-F(867, 1000)*worst)-F(23, 1000) > F(149, 1000),
          "stair in motion")
    margins = []
    for ax, dg, delta, eta in [
        (F(3, 5), F(1, 3), F(1, 18), F(1, 2**14)),
        (F(3, 5)**2, idle/3, F(1, 32), F(1, 2**14)),
        (F(3, 5)**3, idle**2/3, F(1, 50), F(1, 2**16)),
        (F(39, 40), F(149, 1000)*F(39, 40), F(1, 32), F(1, 2**14)),
    ]:
        for r, weight in [(sig, ax), (rho, dg)]:
            margins.append(weight*r*r-delta*r-eta)
    check(min(margins) > 0, "product accuracy")
    return min(margins)


def phase_sample(d):
    # A deterministic example at the lower N limit. All rounding comparisons
    # use exact integer square roots, including those used in the search.
    n = (1 << 84)*d**6
    p, q = 2, 1
    while q < 40000*d:
        p, q = 2*p+3*q, p+2*q
    check(p*p-3*q*q == 1 and q < 160000*d, "Pell iteration")

    def round_root(x):
        value = 3*x*x
        floor = isqrt(value)
        return floor+int(4*value > (2*floor+1)**2)

    def root_test(x, z, numerator):
        return (q*z-numerator)**2 < 3*(q*x)**2 < (q*z+numerator)**2

    for l in range(1, q+1):
        z = round_root(n-l)
        if root_test(n-l, z, 2):
            break
    else:
        raise ValueError("first rotation")
    r2 = 2*n*l-l*l
    m0 = isqrt(r2-1)+1
    m0 += (z+1-m0) % 2
    for m in range(m0, m0+2*q, 2):
        z1 = round_root(m)
        if (n-l-z1) % 2 == 0 and root_test(m, z1, 4):
            break
    else:
        raise ValueError("second rotation")
    f = (n-l, m)
    g = ((n-l-z1)//2, (z+m+1)//2)
    check((z+m+1) % 2 == 0, "phase parity")
    check(all(0 < x <= n for x in f+g), "phase box")
    norm = lambda x: sum(i*i for i in x)
    check(n*n <= norm(f) < (n+F(1, 10000*d))**2, "phase norm")
    for k in range(1, q+1):
        odd = 2*k+1
        z2 = round_root(odd)
        if z2 % 2 == 0 and root_test(odd, z2, 4):
            break
    else:
        raise ValueError("final rotation")
    i, j = 2*k+1, -z2//2
    f1, g1 = add(f, (0, i)), add(g, (j, k))
    for direction in (f1, g1, displacement(f1, g1)):
        radius = F(1, 500*d)
        check((n-radius)**2 <= norm(direction) <= (n+radius)**2, "stair endpoint")
    return (q, l, k)


def projection(bound=128):
    pi_up, pi_low = F(22, 7), F(3)
    check(pi_up**2 < 10 and pi_up+4 < 8, "first derivative")
    check((1-F(1, 96))/4 > F(1, 5) and F(1, 4)*F(4, 9) == F(1, 9), "end quarter")
    check(27*pi_up**2 < 270 and (1-4/pi_low**2)/9 > pi_up**2/270, "defect")
    check(F(2, 3)*270*400 == 72000 and F(72000, 16) == 4500, "low")
    check(F(8*2, 3) < 3**2 and pi_low**2/270 == F(1, 30), "split")
    check(3*30*64 == 5760 and max(4500, 5760) <= 2**13, "high")
    check(2*2**13 <= bound**2, "tensor bound")
    check(bound*F(1, 2**9) <= F(1, 4), "coarsening")
    check(F(1, 4)*F(3, 2) < F(1, 2) < F(3, 4)**2, "sine pairing")
    check(F(15, 16)*3*4 > pi_up**2, "norm lower")
    return bound


def alignment(ratio=38, cut=F(1, 3), scaling=1280):
    # Worst ratios use M=1, 1/rho < 2. 'tau' denotes the square root here.
    n, tau, margin = 2**16, F(1, 2**40), F(1, 2**28)
    H, b0 = F(1, 2**ratio), F(1, 128)
    check(2*b0-F(16, n) > F(1, 80), "mean weight")
    error = F(32, n)+4*n*H/b0+4*H/n
    check(error < F(1, 800), "alias weight")
    check((H+2*tau)/margin < F(1, 128), "unmatched")
    check((n+3*margin)**2 < 4*n*n*(1-(n+3*margin)**2*tau*tau), "derivative")
    check(1-n*n*tau*tau > F(1, 2), "square roots")
    check(n**4*tau*tau <= F(1, 2**16), "Taylor")
    check(12*n*margin+n**4*tau*tau < b0 and 2*b0 == F(1, 64), "affine phase")
    check((n+3*margin)*tau < 3, "interval grouping")
    check(F(10, scaling) <= F(1, 128), "additive")
    wrong = cut+F(1, 16)+F(4, 128)
    check(F(31, 32)-2*wrong > F(1, 10), "sign")
    check(2*(margin*tau)**2 < F(1, 256), "strip margin")
    check(F(1, 4)+F(1, 64)+F(2, 128)+F(1, 32)+2*margin*tau/scaling < F(1, 3),
          "triangle")
    return F(1, 800)-error


def transfer(k, d, e, a, endpoint=False):
    b, m = (k-1).bit_length(), (d-1).bit_length()
    sigma = F(1, 2**a)
    delta = (1 if endpoint else 1-sigma)/F(k)
    t = e+m+6
    r = 2*(e+2*b+m+16+a)
    h = r+e+m+b+10+a
    # The three costs in units of epsilon, or epsilon/k^2 as appropriate.
    boundary = F(2*d, 1 << (t-e))
    proj = F(512*d*k*k, 1 << (r//2-e))
    pad = delta*F(8*d*k*k, 1 << (h-r-e))
    value = (1-delta*k)*(1-boundary)-(1+delta)*proj-pad
    check(value >= F(7, 8)*sigma, "sharp tolerance")
    check(t+h == 4*e+5*b+4*m+48+3*a, "cell exponent")
    check(h+3 == 3*e+5*b+3*m+45+3*a, "arc exponent")
    coarse = F(1, 2*k*k)
    value0 = ((1-k*coarse)*(1-boundary)-(1+coarse)*proj/sigma
              -coarse*F(8*d*k*k, 1 << (m+10)))
    check(value0 >= F(1, 3), "coarse tolerance")
    for refinement in (0, 1, 3, 100):
        ratio = 1 << refinement
        for c in (4, 8):
            num = 2*c*d*ratio
            j = num//coarse
            check(F(c*d*ratio, j) <= coarse/2, "rounding")
    return value/sigma


def scalars():
    cases = list(product((1, 2, 3, 5, 17, 256), (1, 2, 3, 127, 128, 255, 256, 511),
                         (0, 1, 32, 386391), (0, 1, 5, 32)))
    worst = min(transfer(*args) for args in cases)
    e, b = 386365+26, 3
    cells = []
    for d in range(1, 257):
        m = (d-1).bit_length()
        h = 3*e+4*b+3*m+42
        mesh = 2*h+20+4*b
        cells.append(2*d*(e+m+6+mesh))
    check(max(cells) == 512*(7*e+202) < 2**31, "refined count")
    check(e//6 == 64398 < 65535, "conditional order")
    return len(cases), worst, max(cells)


def controls():
    tests = (
        (lambda: angular_estimates(power=18), "Taylor remainder"),
        (lambda: angular_estimates(shift=F(1, 3)), "radius"),
        (lambda: ball_links(margin=F(1, 4096)), "cut accuracy"),
        (lambda: ball_links(large=F(1, 3)), "second atom"),
        (lambda: offsets(2**20+1), "grid parity"),
        (lambda: offsets(2**20, 1), "half-integer"),
        (lambda: plane_product(80), "phase radius"),
        (lambda: plane_product(idle=F(13, 25)), "product accuracy"),
        (lambda: projection(127), "tensor bound"),
        (lambda: alignment(34), "alias weight"),
        (lambda: alignment(cut=F(7, 20)), "sign"),
        (lambda: alignment(scaling=1279), "additive"),
        (lambda: transfer(5, 1, 1, 4, endpoint=True), "sharp tolerance"),
    )
    for fn, expected in tests:
        try:
            fn()
        except ValueError as exc:
            check(str(exc) == expected, "unexpected control: " + str(exc))
        else:
            raise ValueError("invalid control was accepted")
    return len(tests)


if __name__ == "__main__":
    print("cut, first and second atom margins", *map(str, ball_links()))
    print("axial and diagonal angular margins", *map(str, angular_estimates()))
    samples = [2**i for i in range(20, 257)] + [2**20+2*i for i in range(128)]
    choices = Counter(offsets(n) for n in samples)
    check(set(choices) == {0, 15}, "both tilts")
    print("triangular tests", len(samples), "tilts", sorted(choices.items()),
          "oriented units", triangular_lattice())
    print("product cut margin", plane_product(), "phase samples",
          [phase_sample(d) for d in (1, 2, 3)])
    print("projection bound", projection(), "affine margin", alignment())
    print("scale quadruples, worst charge, maximum cell exponent", *scalars())
    print("invalid variants rejected", controls())
