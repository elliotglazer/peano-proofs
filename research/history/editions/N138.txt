"""Exact checks for localized angular rows and a five-colour energy bound.

Python 3.11+ with no inputs or third-party dependencies. Run this file directly.
All inequalities use integers, dyadic exponents or fractions. Small geometric
diagnostics supplement, and do not prove, the analytic estimates.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
from typing import NamedTuple


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def inv(k):
    """Small inverse powers only. Prevent accidental expansion of a depth."""
    check(type(k) is int and 0 <= k <= 2**20, "small dyadic exponent")
    return F(1, 1 << k)


def ceil_log(n):
    check(type(n) is int and n > 0, "positive logarithm")
    return (n - 1).bit_length()


PI_LO, PI_HI = F(25, 8), F(22, 7)
RT2_LO, RT2_HI = F(1414, 1000), F(1415, 1000)
DEPTH = 2**30
BLOCK = 16_700_000_000
LENGTHS = (3, 4, 4, 5)
TENT_LOSS = inv(12)
SKIP = 48
LOW = F(201, 2000)
TILT = F(143, 100)
QUADRATIC = F(49, 100)
GROWTH_LOG = 33
DELTA_LOG = 22
LAMBDA_LOG = 5
MASK_LOG = 11
AUX_LOG = 8
AUX_ARCS_LOG = 20
AUX_BINARY_LOG = 75
MAX_DISTANCE_LOG = 17
REG_LOG = 32
ERROR_POWER = 800
TRUNCATION = 250


def constants():
    check(RT2_LO**2 < 2 < RT2_HI**2, "root bounds")

    def atan(x, n):
        return sum((-1)**j * x**(2*j + 1) / (2*j + 1) for j in range(n))

    # Machin's identity and alternating bounds.
    a, b = F(1, 5), F(1, 239)
    check(PI_LO < 16*atan(a, 6)-4*atan(b, 3)
          and 16*atan(a, 5)-4*atan(b, 4) < PI_HI, "pi")
    # ln 2 = 2 atanh(1/3).
    hi = F(2, 3)+F(2, 81)/(1-F(1, 9))
    check(F(2, 3)+F(2, 81) > F(69, 100) and hi == F(25, 36), "logarithm")
    c = F(255, 256)
    check(c/hi > TILT and c/2 >= QUADRATIC > 0, "entropy coefficient")


def thresholds(lengths=LENGTHS, low=LOW, joint_log=13, beta=F(261, 400)):
    alpha = F(349, 1000)
    zeta = 1-beta+inv(10)+inv(16)
    # A tent has unit mass, support [-1,1]^2 and peak one before scaling.
    # Arc half-width h/2048 gives angular density pi*2048/h.
    check(RT2_HI*inv(11) < inv(10) and PI_HI*2**11 < 2**joint_log,
          "triangular displacement")
    check(2*4*(1+inv(16))**2 < 16, "endpoint oscillation")
    check(zeta < F(1, 2)-inv(6) and alpha-16*inv(16)-zeta > inv(12),
          "target comparison")
    check((1-3*low)/2-alpha >= F(1, 4000), "triangulation")
    # Average over all radii, taking the third threshold with weights w_i/16.
    # Apply AM--GM to w_i*(U_i+2^-12), then undo those four factors.
    n = len(lengths)
    check(n == 4 and sum(lengths) == 16 and min(lengths) > 0, "interval lengths")
    prod = 1
    for w in lengths:
        prod *= w
    loss = (F(sum(lengths), n)*(beta+inv(12)))**n / prod
    check(20*n*inv(2233)+25*inv(128)+5*loss+inv(20) < F(31, 32),
          "fine exception")
    check(F(1, 32*5) > F(1, 256) and 2*100 < 2**10, "representatives")
    check(2**joint_log*(inv(1000)+16*inv(600+256)) < inv(580+256),
          "projected pair")


def quotient(skip=SKIP, mesh_log=40, regularizer_log=REG_LOG):
    """Bounds at R <= 2^-60 and sigma/R <= 2^-skip."""
    r, s = inv(60), inv(skip)
    check(2*RT2_HI+RT2_HI*s < 3 and 2*RT2_HI < 3, "chord radii")
    check(18*RT2_HI < 26 and F(3, 2)*26 == 39, "reflected tent")
    check(39*r+3*s <= inv(46), "reflected support error")
    reg = inv(regularizer_log)
    check(reg+inv(46) <= F(9, 8)*reg, "quotient regularization")
    check(2*s <= inv(45) and RT2_HI/4 < F(1, 2)
          and 8*PI_HI < 32, "short arc at the source")
    # The loss after removing 2^-45 is a b^2/(a^2+b^2), b^2 = 36*kappa.
    check(regularizer_log % 2 == 0, "dyadic square root")
    b = 6*inv(regularizer_log//2)
    check(b*b == 32*F(9, 8)*reg and 4*(inv(45)+b/2)+8*inv(mesh_log) < TENT_LOSS,
          "quotient mean loss")
    # Norm squared of T is (2/3)^2. Project N and B separately, and use
    # the trial quotient only to bound the error of the orthogonal projection.
    norm = (2*F(1, 3))**2
    residual = 2*(norm/4+norm/4)
    check(residual == F(4, 9) and 4*residual/reg**2 < 2**65,
          "projected parent residual")
    for a in (F(0), b/4, b/2, b, 2*b, F(1)):
        check(b/2-a*b**2/(a**2+b**2) == b*(a-b)**2/(2*(a**2+b**2)),
              "ratio identity")


def cap(beta, p=None):
    """Exponent in F(beta). p is the negative log of the test mass."""
    if p is not None:
        check(0 <= p < beta, "localized mass")
    return (40 if p is None else 36-p)+2*beta+ceil_log(7+beta)


def row_mesh(beta, radius):
    check(0 <= radius <= 2**36 and 0 <= beta+1 <= 2**36, "row scope")
    return 6+beta+261+radius+5*(beta+1)


class Family(NamedTuple):
    count: int
    rho: int
    half_side: int
    next_allowance: int
    disk_upper_log: int


def family(allowance, rows, cutoff, growth=GROWTH_LOG, delta=DELTA_LOG):
    # The actual sums fit easily. Round counts up before spatial recursion.
    classes = 2**12*(1+(1 << (16+cutoff)))**2
    raw = classes+sum(1 << cap(beta, p) for beta, p in rows)
    count = ceil_log(raw)
    check(1 << (count-1) < raw <= 1 << count, "count rounding")
    rho = allowance+count+growth*(count+1)
    half_side = rho+6
    after = 420+2*rho+count
    # n+1 <= 2n. This gives an upper bound on the negative disk logarithm.
    disk = 80+2*delta+2*rho+count+1
    check(after-1 >= disk+240 and after > half_side+8, "contacts and annuli")
    check(allowance >= 300 and half_side > rho+4, "growth input")
    return Family(count, rho, half_side, after, disk)


class Schedule(NamedTuple):
    A: int
    r: int
    rv: int
    tau: int
    eps3: int
    chi: int
    J3: int
    beta3: int


def schedule(size_log=24):
    """Compute both ordered families from the mask and rotation inputs."""
    def mask(ep):
        ja = row_mesh(60, 24+ep+cap(60))
        u = AUX_BINARY_LOG+7+AUX_LOG+ep+AUX_ARCS_LOG
        return u+MASK_LOG+ep, u, ja

    ep1 = 6
    b1, u1, ja1 = mask(ep1)
    one = family(300, ((60, None), (b1, 10+ep1)), MAX_DISTANCE_LOG)
    t1 = one.half_side
    j0 = row_mesh(60, t1+3)
    j1 = row_mesh(b1, t1+3)
    m = max(198+t1, 420+j1)
    chi = m+22
    lam2 = 16+m
    log_K = 128+16*16
    zeta = 24+log_K+j1
    cutoff = max(MAX_DISTANCE_LOG, zeta, 40+32+lam2)
    omega = 20+36+log_K
    ep3 = 28+chi+omega
    b3, u3, ja3 = mask(ep3)
    two = family(one.next_allowance, ((b3, 10+ep3),), cutoff)
    t2 = two.half_side
    j3 = row_mesh(b3, t2+3)
    df = chi+3+j3+log_K
    bmin = 12+chi+lam2+2+t2+j3
    tau = ep3+20
    # beta_0/L_0, beta_i/(16 L_i), angular trims and spatial minima.
    r = max(j0-6, j1-2, j3-2, 130+chi+j3, df, m+j3-2,
            bmin, t1+4, t2+4)
    rv = 10+max(two.next_allowance, r)
    A = 1 << size_log
    check((cap(60), b1, j0, j1, m, zeta, ep3, tau, b3, j3, r, rv, ja1, ja3)
          == (167, 133, 11004, 11442, 11862, 11850, 12352, 12372, 24825,
              1440265, 2755081, 2755091, 829, 13175), "angular table")
    check((cap(b1, 10+ep1), cap(b3, 10+ep3)) == (294, 37339), "localized counts")
    check(one == (295, 10363, 10369, 21441, 21146)
          and two == (37340, 1291034, 1291040, 2619828, 2619533),
          "spatial table")
    check(max(j0, ja1, ja3) <= 2**16 and j0 < j3 and r-j3 >= m-2
          and 195+t1 <= m-3 and min(ep3, m+6) > m and r >= j0-6,
          "binary inputs")
    check(u1 == 116 and u3 == 12462 and m+6 > zeta+10
          and cutoff == 11950 and (df, bmin) == (1452536, 2755081),
          "auxiliary inputs")
    check(2*(44+2*r) < A and 4*rv < A and 32*(tau+3) < A
          and max(one.disk_upper_log, two.disk_upper_log, df, bmin, m, ep3,
                  u1, u3, chi, omega, b1, b3, cutoff, 195+t1) < A,
          "geometric budget")
    check(rv > r+5 and min(t1, t2) > 300 and 3*inv(300) < F(1, 32),
          "enclosing rectangle")
    return Schedule(A, r, rv, tau, ep3, chi, j3, b3)


def row(local_log=36, p_offset=10):
    """Scalar constants in (R)–(S). Use positive geometric majorants."""
    # The polar integral prefactor multiplies 2 ln(2/lambda).
    check(F(25, 36)/PI_LO**3 < 1 and F(3, 4)-2*inv(5) > F(1, 2),
          "diagonal density")
    # The sum of the two angular readings is squared. At fixed radius
    # both shifted tests have the same L2 norm squared, bounded by p.
    # Thus the factor 4 in the constant-amplitude calculation becomes 4p.
    check(2*2 == 2**2 and 2**26*(4*inv(31)+inv(32)) < F(1, 4)
          and 5*2**31*4 < 2**40 and 5*2**31*4 < 2**local_log, "row list")
    check(13*inv(4)-inv(5) > F(3, 4) and 1-inv(3)-inv(5) > 13*inv(4),
          "row approximation")
    # beta_i/2 = p_i u_i/4. The two endpoint comparison tolerances
    # below also allow detecting the bad tail by a finite angular mesh.
    for ep, u, beta in [(6, 116, 133), (12352, 12462, 24825)]:
        check(beta+1 == (p_offset+ep)+u+2 and beta == MASK_LOG+u+ep,
              "localized tolerance")
        check((inv(4)+PI_HI*inv(6))*inv(beta-u) < inv(3)
              and F(5, 16)+inv(3) < F(1, 2), "localized displacement")
    check(2*3*4 < 8**2 and 8*RT2_HI*2 < 2**14
          and 2*8*8*RT2_HI < 2**8 and 2*2*8*4 == 128,
          "cosine strips")
    check(128+256*2 < 2**14 and 256*2 <= 2**14, "two ends of angular interval")
    # 1/sqrt(2) < 3/4. For the two losses, the sums of the
    # first-moment tails give factors <= 2**20.
    check(RT2_HI/2 < F(3,4) and 2**14*3*4 < 2**20
          and 2**16*2 < 2**20, "row truncation sums")
    check(16*2**14*2*4 < 2**22 and 16*2**16*2 < 2**22,
          "row derivative sums")
    check(1+140+2**35+2*2**36 < 2**38, "upper shell count")
    check(2**20*(inv(70)+2**38*inv(140)) < inv(45), "row loss")
    check(2**(22+5)*(2**70+2**(38+140)) < 2**210
          and 3*inv(260)*2**210 < inv(45)
          and 3*3*inv(45) < inv(32), "row variation")


def transport(k_log=18, aux=AUX_BINARY_LOG, main=193,
              separation=MAX_DISTANCE_LOG, max_sup=3, omitted=F(0)):
    d, ell = inv(separation), inv(10)
    alpha_lo = F(1154,1000)
    alpha_hi = F(1155,1000)
    # The Taylor error in log(1+w) and the inverse cosine through C^2.
    d0 = inv(10)
    check(2*d0+d0**2 < inv(8)
          and (2-d0)/(1-d0)**2 < 3 and 4+2*(2+d0) < 10
          and 16+16*((1+2*d)**2+2*d)+20 < 128
          and d*(1+2*inv(main)) < d0, "Taylor bounds")
    check(alpha_lo**2 < F(4,3) < alpha_hi**2, "word leading constant")
    check(1-F(1, 2)*F(2, 100)**2 > F(99, 100)
          and alpha_lo*(F(1, 100)-F(1, 100)**3/6) > 128*d
          and alpha_lo/2-128*d-3*ell*F(6, 5) > F(1, 2),
          "fixed point and translation")
    check(alpha_lo/2-128*d > F(9,16)
          and alpha_hi+128*d < F(6,5)
          and alpha_lo*F(99,100)-128*d > F(9,10),
          "word velocities")
    check(F(12,5)/(1-F(6,5)*d) < 4*F(69,100)
          and F(6,5)/(1-F(6,5)*d)**2 < 2
          and 2*2*16 == 64 and 2*2*PI_HI*2 < 32, "word distortion")
    check(PI_HI/3+2*d < 2*F(9,16) and F(1,56)/PI_HI > inv(8),
          "arc travel and spindle")
    check(inv(8)-inv(61)-inv(10) > inv(10)
          and PI_HI*inv(6+60) < inv(11)
          and 2**10*(inv(aux)+5*2**11*(2*inv(60)+inv(128))) < inv(30),
          "initial sign")
    check((1+2*d)**8 < 2 and (1-2*d)**8 > F(1, 2), "partial derivatives")
    check(20*(2**8-1) < 2**13 and 8*2**7*(20+2**13) < 2**24
          and 2**13*2*2**8 <= 2**22 < 2**25, "branch perturbation")
    missing = 9*2**8*(2**26+1) + 8*25*2**8*inv(100)
    check(missing < 2**39 and 4*missing+4*PI_HI*2**24 < 2**44,
          "rotation sign error")
    check(2*(18+8*25*2*inv(100)) < 2**6 and 2*16*2**6 == 2**11,
          "undisplaced sign error")
    check(2*(16*2**44+512*2**14) < 2**56
          and 2*16*2**14 < 2**27, "word test pullback")
    check(2**56*inv(main)+2*2**27*inv(main) < inv(40)
          and 2**11*inv(aux) < inv(40)
          and 17*inv(9)*ell+inv(39) < ell/16-2*d, "fixed arc mass")
    check(2*ell*F(6,5)/(1-F(6,5)*d) < F(1,101)
          and F(3,2)+d+2*ell < 2, "shift to the middle")
    # Work on a parent [p,p+L] inside I = [p,p+ell]. Use the largest
    # number of inverse steps still covering the prescribed half. The
    # next step fails, so the pullback contains F^-1(I), up to endpoints.
    Lmin = ell/(1+F(6,5)*d)
    check(Lmin >= F(999,1000)*ell and ell-Lmin <= F(6,5)*d*ell,
          "adaptive pullback")
    check(F(1,2)+2*d/Lmin < F(3,5) and F(99,100)*ell > ell/2,
          "adaptive midpoint")
    # After ceil(1.5/d) inverse steps the image is too short in either branch.
    check(2*d+F(101,100)*ell/(1+F(135,100)) < Lmin/2,
          "adaptive stopping")
    # On the restricted domain the sup/mean derivative ratio is <= exp(64 ell).
    check((ell/2+2*d)/(Lmin*(1-64*ell)) < F(3,5)
          and 64/(1-F(3,5)) == 160
          and F(1)/(1-224*ell) < 2, "inverse branch contraction")
    check(PI_HI*inv(18)+2*d < ell/32 and 2*3*ell < F(1, 100),
          "arc cover")
    check(ell/(Lmin*(1-160*ell)) < max_sup and 160*ell < 1,
          "iterated branches")
    # In every child, the retained preimage has length >= Lmin and
    # loses at most 6*d*ell/5 of the original sign integral.
    check(inv(9)*ell-F(6,5)*d*ell >= inv(10)*ell
          and inv(10)/2 == inv(11), "child sign mass")
    check(16*(2+6)+512+16 < 2**12
          and 2*max_sup*(16*2**56+2**12*2**27) < 2**65
          and 2*max_sup*16*2**11 < 2**18, "transport on disjoint cells")
    k = 2**k_log
    # Count interior boundary hits on disjoint intervals, or allow both
    # neighbours. The 5 bits below include this duplication and sup W'.
    check(F(3,5)**2 < F(1,2) and k//2 > 2**16+18+5+3+80,
          "terminal cell length")
    check(2**18*(1+k)*max(2**65*inv(main),2**18*inv(aux)) < inv(20),
          "total transport")
    check((inv(11)-inv(30))*2*PI_LO*inv(10) >
          inv(11)*(inv(80)+omitted)+inv(20), "opposite signs")


def masks(s, mask_log=MASK_LOG, aux_log=AUX_LOG, coarse=6):
    check(2*PI_HI*inv(AUX_ARCS_LOG) < inv(MAX_DISTANCE_LOG)
          and 15*PI_HI < 128, "auxiliary arcs")
    # Separate single failures, two-centre failures and successful
    # sample collision tails. The smallest u_i is 2^-12462.
    check(50*s.A > 100+s.eps3+AUX_ARCS_LOG+7
          and 100*s.A > 100+s.eps3+12462+10
          and 100*s.A > s.chi+40, "mask tails")
    # p_i = epsilon_i / 1024 for the pole and up to ten samples, each
    # with five rows. Another 20*pi*tau pays for forbidden sample labels.
    check(mask_log == 11 and inv(21)+2*PI_HI*55*inv(10)
          +20*PI_HI*inv(20)+40*inv(aux_log)+inv(100) < 1,
          "raw lengths")
    check(6*(3*inv(28)+2+51*inv(28)+25*inv(40)) < 2**16
          and 2**41*inv(130) < 1, "maximal deletions")
    check(inv(20)+8*inv(20) < 1 and inv(20)+64*inv(20+384) < 1,
          "two Jacobians")
    check(2*inv(3) < 1 and 8*inv(12)*2 < 1 and 2*inv(40) < F(1, 2),
          "inverse branches")
    check(48*inv(16)+2*inv(24)+4*inv(64)+5*inv(coarse) < F(1, 8)
          and 8*inv(16) < 1, "coarse motion")
    check(4*(2*PI_LO-inv(64))/30 > F(1, 2)
          and 2*(2*PI_LO-inv(64)-F(6, 8))/18 > F(1, 2), "opposite lengths")
    check(1-32*inv(36) > F(1, 2) and 5*inv(36) < 1
          and 98*s.A > 1+20+36 and (700-3)*s.A > 5, "disk collisions")
    check(10+3*15+5*12 <= 2**12 and 15+12 <= 2**12, "cycle classes")


def state_words():
    """Enumerate the six-slot state words with disjoint consecutive states."""
    four = repeated = five = 0
    for w in product(range(3), repeat=6):
        if any(w[i] == w[i-1] for i in range(6)):
            continue
        four += 1
        count = sum(w[i] != w[i-3] for i in range(6))
        if not count:
            repeated += 1
            check(len(set(w[:3])) == 3 and w[:3] == w[3:], "three-period word")
        else:
            check(count >= 2, "opposite slots at four labels")
    for w in product(range(5), repeat=6):
        diff = [(w[i]-w[i-1]) % 5 for i in range(6)]
        if not all(t in (1, 4) for t in diff):
            continue
        five += 1
        check(diff.count(1) == 3 and sum((w[i]-w[i-3]) % 5 in (1, 4)
                                        for i in range(6)) >= 4,
              "opposite slots at five labels")
    check((four, repeated, five) == (66, 6, 100), "state counts")
    return four, repeated, five


def annular_signs(gamma_log=20, width=F(1, 16), zeta_log=14, H=F(1, 48)):
    """The four-cycle and triangle tests use radians."""
    g, z = inv(gamma_log), inv(zeta_log)
    t = inv(301)  # upper bound, with actual delta_a equal to t*g/2
    check(2*g-(2*g)**3/6 > 3*g/2
          and 2+t*(g+1/g) < 3*(1-t*g), "annular signs")
    check(14*26*g < inv(11) and inv(12) < F(1, 768), "triangle shift")
    check(gamma_log+2 == DELTA_LOG
          and 2**128*inv(300+DELTA_LOG) < g/4
          and 100*inv(300+DELTA_LOG) < g/4, "angular trim")
    check(36*g < F(3, 5)*z and F(1, 4)+2*F(3, 10) < 1, "flip chain")

    def cosine(x, n):
        return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(n))

    lo, hi = F(585, 1000), F(586, 1000)
    check(cosine(lo, 4) > F(5, 6) > cosine(hi, 5)
          and PI_HI/6 < lo and hi < PI_LO/3, "cosine angle")
    # Three angles spaced by lambda. Discard the complement twice and
    # a right strip of length Delta = 2*lambda - pi/3 per retained gap.
    check(0 < 2*lo-PI_HI/3 and 2*hi-PI_LO/3 < F(1, 7), "two-step rotation")
    check(2*width < F(1, 7) and 4*F(1, 7)+72*g < PI_LO/3
          and all(2*(4-j)*width+72*g+j*(2*hi-PI_LO/3) < PI_LO/3
                  for j in range(5)), "three-angle margin")
    check(PI_LO/3-z > 1 and width+2*H < 1 and 2*H < 3*width/4
          and width/8-H/4 > g, "one excluded direction")
    check(2*(1-z)*(H-H**3/6) > F(15, 8)*H and 2*(2+z) < F(17, 4),
          "correction derivatives")
    check(F(15, 8)/4-F(17, 8)/16 == F(43, 128)
          and (2+z)*z < F(43, 128)*H**2, "correction distance")
    u = 3*H/8
    check(2*(u-u**3/6) > inv(60) and 2-2*cosine(u, 3) > inv(60),
          "corrected radius limits")


def three_angle_diagnostic():
    """Discrete half-open gaps, seams and binary values on retained slots."""
    cases = 0
    for n in range(12, 30):
        for delta in range(1, (n+6)//7):
            if (n+delta) % 2 or 7*delta >= n:
                continue
            step = (n+delta)//2
            for g in range(1, 5):
                lower = n-2*g-g*delta
                if lower < 1:
                    continue
                for cuts0 in combinations(range(1, n), g-1):
                    cuts = (0,)+cuts0+(n,)
                    gap = [-1]*n
                    starts = []
                    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
                        for j in range(a+1, b):
                            gap[j] = i
                        starts.extend(range(a+1, b-delta))
                    good = [j for j in starts if gap[(j+step) % n] >= 0]
                    check(len(good) >= lower, "retained angular steps")
                    for signs in range(1 << (g-1)):
                        j = good[signs % len(good)]
                        labels = []
                        for pos in (j, j+step, j+2*step):
                            periods, residue = divmod(pos, n)
                            i = gap[residue]
                            check(i >= 0, "trimmed direction")
                            labels.append(((signs >> i)+periods) % 2)
                        x, y, z = labels
                        check(x != z and (x == y or y == z), "equal neighbours")
                        cases += 1
    return cases


def adaptive_diagnostic():
    """An affine model for the restricted return intervals, ell scaled to 1.

    The toy slope exceeds the one used in the proof so that exact rational
    powers remain small. Modes test an exact midpoint, a displaced midpoint
    and a half already attained by an inverse power.
    """
    d = inv(6)
    factor = 1+d

    def cover(length):
        scale = F(1)
        steps = 0
        while scale >= length*factor:
            scale /= factor
            steps += 1
        check(scale/factor < length <= scale, "last covering power")
        pre = length/scale
        check(1/factor < pre <= 1 and scale < F(3, 5), "child interval")
        return pre, scale, steps

    count = exact = 0
    for mode in range(3):
        level = [(F(0), F(1), F(1))]
        for _ in range(7):
            children = []
            for base, slope, L in level:
                split = L/2
                if mode == 1:
                    split += d/2
                elif mode == 2:
                    split = cover(split)[1]
                check(L/2 <= split <= L/2+2*d, "adaptive split")
                for a, b in ((F(0), split), (split, L)):
                    pre, ratio, steps = cover(b-a)
                    check(steps > 0 and ratio*pre == b-a, "exact half image")
                    count += 1
                    exact += int(pre == 1)
                    children.append((base+slope*a, slope*ratio, pre))
            right = F(0)
            for start, slope, L in children:
                check(start == right, "adjacent restrictions")
                right = start+slope*L
            check(right == 1 and sum(s for _, s, _ in children) <= 3,
                  "complete adaptive tiling")
            level = children
    check(0 < exact < count, "full and shortened domains")
    return count, exact


def row_diagnostic():
    """Cyclic tests of the two branch polar bound and the restricted norm."""
    paired = tails = 0
    for phi in product((-1, 0, 1), repeat=8):
        if sum(map(abs, phi)) > 2:
            continue
        for j in range(8):
            check(sum((x+phi[i-j])**2 for i, x in enumerate(phi)) <= 4*2,
                  "two rotated row tests")
            paired += 1
    # Tail threshold 2. The mass budget is 3/2 slots out of 5. Saturate
    # the largest absolute error and put half a unit on the next largest.
    for residual in product((-3, -1, 0, 2, 4), repeat=5):
        values = sorted(map(abs, residual), reverse=True)
        best2 = 2*values[0]+values[1]
        check(best2 == max(2*abs(x)+abs(y) for i, x in enumerate(residual)
                           for j, y in enumerate(residual) if i != j),
              "fractional row norm")
        check(best2 > 2*3 or sum(x > 2 for x in values) <= 1,
              "localized tail")
        tails += 1
    return paired, tails


def safe_motion(growth=GROWTH_LOG, transverse=F(1, 15), reach=F(1, 6)):
    # In the dominant predecessor case rho = k*t_next/2. Then
    # 2 rho/Lambda bounds the total doubled temporary half-sides.
    rho_max = inv(300)
    delta = inv(DELTA_LOG)
    lam = inv(LAMBDA_LOG)
    check(2*RT2_HI*inv(growth) < inv(29) < delta/2
          and 4*RT2_HI < 16, "dominant predecessor")
    check(2*16*rho_max*2**132*2 < F(1, 2), "safe radius speed")
    widths = 2*inv(growth)/(delta*lam)+inv(79)*delta*rho_max/lam
    check(widths < F(1, 30) and 4*widths*lam < F(1, 2)
          and 20*widths < 1, "temporary annuli")
    check(4*widths < 2*transverse and transverse*lam < F(1, 20),
          "safe chain perturbation")
    # Derivatives of B(u) = sqrt(1-u^2) - 1 on |u| <= 5 lambda_a.
    small = 5*rho_max*delta*lam
    check(1-small**2 > F(1, 4) and (1-small**2)**3 > F(1, 4)
          and 2*(2+reach) <= 6 and max(1+2, 2+2, 2+reach) < 5, "path derivative bounds")
    check(F(1, 8)+4*reach < 1-reach
          and 1/(2*(1+reach)) >= F(3, 7) > F(1, 3)
          and 2/(1-reach) <= F(12, 5) < 3, "larger four-edge reach")
    # The longitudinal coordinates of p1, p2 and p3 are each within
    # 10 lambda_a^2 of the reference point, and the transverse within 2 lambda_a.
    check(max(1+3**2, (2+reach)**2+F(1, 8)) <= 10
          and (10*rho_max*delta*lam)**2+4 < 16, "intermediate vertices")
    check(F(3, 4)-F(1, 16)-6*rho_max*delta*lam > F(1, 2)
          and 2*(4*lam*delta+16)*rho_max*2 < F(1, 16),
          "transverse speed")
    d = inv(80)/lam**2
    check(d == inv(70) and 2*d < min(F(1, 8), reach), "disk displacement")
    check(d+2*transverse < reach
          and d+8*transverse*(d+2*transverse) < F(1, 8), "disconnected safety")
    check(4*lam+2*inv(80) < F(1, 6) < F(1, 5)
          and F(4, 6) < 1 and 32-20-1 > 0, "band margins")


def final_motions():
    check(4*PI_HI*RT2_HI < 20 and 4*PI_HI*2*RT2_HI < 64
          and 256*64*inv(240) < inv(100), "local disk loss")
    check(16*inv(60) < inv(50) and 8*inv(60)+F(1, 4) < 1,
          "rotated translations")
    cost, shift, edge = inv(17), inv(50), inv(100)
    check(shift+2*edge < cost and 7*edge < 3*cost
          and 4*3 == 12 and 2*12+1 == 25
          and shift+7*edge < 3*cost and 53*cost < 1, "binary disk errors")
    for v, neighbors in ((7, 14), (3, 9), (2, 8)):
        points = v+neighbors
        edges = points*(points-1)//2
        check(points <= 21 and edges <= 210
              and neighbors*(30*cost+shift)+(v+edges)*edge < 1000*cost < 1,
              "common test motion")
    check(F(91, 100)+inv(6) < F(93, 100) and F(195, 100)-F(93, 100) > 1,
          "spindle reach")
    vertices = 121+52*(1939-7)
    check(vertices == 100585 and vertices*(vertices-1)//2 < 2**34
          and 2**8*20*3*inv(300) < inv(270)
          and vertices*inv(270)+2**34*inv(500) < PI_LO*inv(12),
          "last two tests")


def grid_diagnostic():
    """Offsets in thirds of a lattice step on a torus with four parents."""
    count = 0
    for m in (1, 2, 4, 8, 16, 32):
        period = 3*m
        for x in (-1, 0, 1, 2, period-1, period, 4*period-1):
            for d in range(-period-1, period+2):
                hits = sum(((x-3*j)//period) % 4 == ((x+d-3*j)//period) % 4
                           for j in range(m))
                # hits/m vs the tent at d/(3m). Use integer arithmetic.
                error = abs(3*hits-max(0, period-abs(d)))
                check(error <= 3 and (d % 3 != 0 or error == 0), "finite mesh")
                count += 1
    return count


def trial_diagnostic():
    """Compare mean of quotients with quotient of means on small cells."""
    reg = inv(REG_LOG)
    pairs = [(N, B) for B in (F(0), reg, F(1, 2), F(1))
             for N in sorted({F(0), B/2, B})]
    count = different = 0
    for cells in product(pairs, repeat=3):
        n = sum(x for x, _ in cells)/3
        b = sum(y for _, y in cells)/3
        actual = [x/(y+reg) for x, y in cells]
        projection = sum(actual)/3
        trial = n/(b+reg)
        for (x, y), value in zip(cells, actual):
            check((value-trial)*(y+reg) == x-n-trial*(y-b), "quotient identity")
        best = sum((v-projection)**2 for v in actual)
        error = sum((v-trial)**2 for v in actual)
        bound = sum((x-n)**2+(y-b)**2 for x, y in cells)
        check(best <= error <= 2*bound/reg**2, "trial residual")
        count += 1
        different += int(trial != projection)
    check(count == 1000 and 0 < different < count, "trial and projection")
    return count, different


def reflected_diagnostic():
    """Rational unit vectors, tiny source squares and cutoff boundary cases."""
    def mul(p, q):
        return p[0]*q[0]-p[1]*q[1], p[0]*q[1]+p[1]*q[0]

    def add(p, q):
        return p[0]+q[0], p[1]+q[1]

    def sub(p, q):
        return p[0]-q[0], p[1]-q[1]

    def norm2(p):
        return p[0]**2+p[1]**2

    R = inv(61)
    sigma = R*inv(SKIP)

    def tent(p):
        return max(F(0), 1-abs(p[0])/R)*max(F(0), 1-abs(p[1])/R)

    def turn(t):
        q = R*t/2
        return (1-q*q)/(1+q*q), 2*q/(1+q*q)

    turns = [turn(F(k, 2)) for k in (-4, -2, -1, 0, 1, 2, 4)]
    directions = [(F(1), F(0)), (F(3, 5), F(4, 5)),
                  (F(0), F(1)), (F(-5, 13), F(12, 13))]
    inner = R*(1-inv(50))
    points = [(F(0), F(0)), (R/2, F(0)), (F(0), R/2),
              (inner, F(0)), (-inner, F(0)), (F(0), inner),
              (R/2, -3*R/4), (-7*R/8, R/4), (R, -R)]
    offsets = [(sigma, sigma), (sigma, -sigma), (-sigma, sigma), (-sigma, -sigma)]
    count = active = left_only = right_only = 0
    for t, w, v, u in product(directions, points, offsets, turns):
        # x = 0. Use the turns as multipliers, avoiding trigonometric rounding.
        s = mul(t, u)
        y0 = add(t, v)
        y = add(w, s)
        a0 = max(F(0), tent(w)-inv(45))
        first = tent(sub(y, y0))
        if norm2(sub(s, t)) <= (R*a0/4)**2:
            check(first >= a0/2, "short-arc samples")
        if not first:
            continue
        check(norm2(sub(s, t)) < (3*R)**2, "support at s")
        for q in turns:
            z = mul(s, q)
            reflected = mul(mul(s, t), (z[0], -z[1]))
            check(norm2(z) == norm2(reflected) == 1, "rational directions")
            delta = sub(add(s, t), add(z, reflected))
            check(norm2(delta) == norm2(sub(s, z))*norm2(sub(t, z)),
                  "angular reflection identity")
            left, right = tent(sub(y, z)), tent(sub(add(w, reflected), y0))
            count += 1
            left_only += int(left > 0 and right == 0)
            right_only += int(right > 0 and left == 0)
            if left:
                active += 1
                check(norm2(sub(s, z)) < (3*R)**2
                      and norm2(sub(t, z)) < (6*R)**2
                      and norm2(delta) <= (18*R*R)**2, "reflected chords")
                check(abs(left-right) <= 26*R+2*sigma/R, "reflected tent cost")
    check(0 < active < count and min(left_only, right_only) > 0,
          "unequal support cases")
    return count, active, left_only, right_only


def depths(s, block, power):
    """Unequal blocks of radii. Their chronological order matters."""
    v, last = DEPTH, 0
    check(block >= 2**16 and F(1, block)+inv(16) < inv(12), "inverse correction")
    for multiple in LENGTHS:
        first = 2220+v+s.r
        check(first > max(last, 60) and first-(v-13) >= 2233, "ordered radii")
        last = first+multiple*block-1
        endpoint = 13+1200+4*128+2*last
        check(endpoint-13-last >= 16 and endpoint > v, "projection width")
        v = endpoint+1
    check(sum(w << (3-i) for i, w in enumerate(LENGTHS)) == 53
          and last == 8*DEPTH+7*1726+15*(2219+s.r)+53*block, "depth recurrence")
    e = last+power*s.A
    terminal = max(endpoint, 13+2*(e+26))
    check(terminal-13 >= 2*(e+26), "terminal depth")
    return last, e


def area_and_sampling(s, power, h, J, truncation):
    """Cell losses, true exceptions, mixture and angular sampling."""
    A = s.A
    theta = 100+s.rv
    check(power*A-1010-2*(DEPTH-13) > 20 and DEPTH-13 > 15*A,
          "discarded cells")
    check((DEPTH-13)//2 > 7*A+26+17 and 160**2*2 <= 2**17
          and power*A > 7*A+17+6 and 7*A > 3*A+160 and 7*A > 500,
          "coarse projection")
    check(RT2_HI*inv(14) < F(1, 4), "representative displacement")
    # sigma occupies a leaf of side sigma, at most 16 leaves at each point.
    check(16*2**16 == 2**20 and 2*PI_HI*2**20+2**9 < 2**24
          and 30+24 <= 64, "mixture norm")
    check(20*J*16 < 2**100 and 20+theta+4+s.tau+4 < power*A,
          "cover and target mass")
    check(64+ceil_log(1+h)+theta < A and 2*(3+A//2)+A < 10*A
          and 3+A//2+20+theta < 10*A, "rectangle extraction")
    check(2*6*PI_HI < 2**8 and 2*4*(2*PI_HI)**3*50 < 2**18
          and (10*PI_HI+2**12)*50 < 2**18, "sample prefactors")
    # Leave two extra bits on each of three contributions to xi_0^2.
    check((power-2*truncation-1)*A > 200*A+18+2
          and (truncation-10-1)*A > 200*A+8+2
          and (power-11)*A > 200*A+18+2, "sample budgets")
    check((power-700)*A > 6, "energy safety margin")


def entropy(s, *, block=BLOCK, power=ERROR_POWER, H=2_800_000, b=13_300,
            steps=32, reserve=120, charge=930, truncation=TRUNCATION,
            quadratic=QUADRATIC):
    """Exact weighted Jensen and frequency-depth accounting."""
    h, e = depths(s, block, power)
    J = sum(LENGTHS)*block
    area_and_sampling(s, power, h, J, truncation)
    theta = 100+s.rv
    limit = 30+64+ceil_log(1+h)+theta+2*(s.tau+3)
    check(limit < H, "entropy budget")
    t0 = s.tau+reserve
    tilt = t0+256
    check((steps+1)*2**65*inv(reserve-3) < inv(40), "suitability")
    check(b > tilt, "positive tilt")
    check(tilt-t0-2*60 == 136 and F(100, 69) < 2, "tilted moment")
    # Each depth is counted at most 2*l times. The factor 8 is from
    # the first entropy comparison with the test -8 Q_b H_P.
    l = [b << j for j in range(steps)]
    terms = [F(16*q, q-tilt) for q in l]
    check(sum(terms) < charge, "multiplicity")
    # Paste the parent estimates into one function on area 2^30. Use
    # ||g||_2/m <= 2^((H-30)/2) and Cauchy--Schwarz in both pairings.
    check((b << steps)-t0-H > 140 and power*s.A-(H-30)-36 > 140,
          "terminal residual")
    check(8*(steps*(inv(60)+inv(135))+2*inv(70)) < inv(40), "scalar tails")
    # Multiply the convex lower bound by the parent probabilities, treating
    # all missing radii as zero. Then apply Jensen across grids and radii.
    B = LOW-inv(16)-F(SKIP, J)-TENT_LOSS-inv(40)
    check(0 < B < 1 and 0 <= quadratic <= F(255, 512), "quadratic entropy")
    lower = TILT*(B+quadratic*B**2)
    upper = F((b+charge)*H, J)+inv(40)
    check(lower > upper, "resolution count")
    return h, e, limit, t0, tilt, terms, lower, upper


def certificate(e, offset=38, claimed=None):
    """Reference shell and direct agreement. The same grid also works below."""
    q = e+offset
    L = 2*q+13
    check(2*(e+37) < L-13 and 2*q == L-13, "certificate depth")
    # Each unordered pair contributes at most s^3/2 in energy. The shell
    # contains at most 48/s cells per site, with the pair count halved.
    check(12*PI_HI < 48 and F(48, 2*2048) == F(12, 1024)
          and F(2**11, 1024) == 2, "shell count")
    # Both orders get 2w/5. Cancel the coefficient of W locally and in
    # the objective, then keep the positive Fourier slack.
    a = 2*F(2, 5)
    gap = 1-F(1, 4)
    check(a*F(5, 4) == 1 and a/4 == F(1, 5)
          and 2*RT2_HI <= 4 and 4*F(12, 1024) == F(3, 64)
          and F(1, 4)-a*F(3, 64) == F(17, 80), "labelled margin")
    check(4*gap/(5*a*F(12, 1024)) == 2**6, "normalization")
    normalized = q-6
    if claimed is not None:
        check(claimed >= normalized, "certificate exponent")
    return e+26, normalized, L


def transition_certificate(e, offset=38, beta_units=162,
                           mass_loss=1, radial=F(5, 8), moment=F(33, 64)):
    """Absolute radial errors for the rational lower transition weights."""
    q = e+offset
    side = 2**13
    check(q >= 9 and side**2 == 2**26 and offset-26 == 12,
          "transition depth")
    beta_min = F(4*side-1, side**2)/PI_HI
    check(beta_min > beta_units*inv(20), "boundary deficit")
    # The decreasing energy for v=sqrt(x) J(x) controls v and v' for x>=3.
    def partial(n):
        vals = [F(-9, 4)**j/factorial(j)**2 for j in range(n+1)]
        return sum(vals), sum(F(2*j, 3)*x for j, x in enumerate(vals))
    values = [partial(j) for j in (6, 7)]
    bound, slope = F(261, 1000), F(340, 1000)
    check(all(abs(x) < bound and abs(y) < slope for x, y in values)
          and F(9, 4*7*8) < 1 and 3*((slope+bound/6)**2
                                      +F(37, 36)*bound**2) < F(2, 3),
          "radial energy")
    # sin^2 a <= 4a/5 from a^2, a-1/4, 1 in the three successive ranges.
    check(F(1, 2) <= F(4, 5) and F(5, 4)/5 == F(1, 4)
          and F(4, 5)*F(5, 4) == 1 and F(8, 3)*F(4, 5)/2 == F(16, 15),
          "sine interpolation")
    check(1-RT2_HI*inv(18) >= F(3, 4) and 2*(1-RT2_HI*inv(18)) > 1,
          "near-unit radii")
    # eta/s <= 1/2 + s; 4 eta/sqrt(s) <= 4*moment/512.
    check(F(1, 2)+inv(18) <= moment and F(16, 15)*moment < F(371, 500)**2
          and 4*moment*inv(9)+F(371, 500) < F(3, 4), "rounding moment")
    check(radial-F(4, 5)*F(3, 4) >= F(1, 40), "transition Fourier margin")
    # Fewer than 2^(4L) unordered pairs, each rounded down to within
    # epsilon*2^(-21-4L). The following quantities are multiples of epsilon.
    z = radial*inv(offset-26)
    g = 1-mass_loss*inv(20)-z
    check(mass_loss*inv(20) > inv(21) and z == 160*inv(20)
          and g > 0, "local and objective margins")
    check(g > (1+inv(20))*(1-beta_min) and g-inv(20) > 1-beta_min,
          "strict normalization")
    check(2**22*inv(21) == 2 and 2**22*inv(offset-26)/40 > 25,
          "scaled transition margins")
    return e+26


def transition_diagnostic():
    """One-step rounding in the whole grid and overlap in a clipped square."""
    vectors = [(1, 0, 1), (0, -1, 1), (3, 4, 5), (5, -12, 13),
               (-8, 15, 17), (-7, -24, 25)]
    count = 0
    for log_s, (a, b, c) in product((4, 6, 9, 17), vectors):
        s = inv(log_s)
        u, v = F(a, c), F(b, c)
        check(u*u+v*v == 1, "rounding direction")

        def law(x):
            lo = x//s
            p = x/s-lo
            return ((lo*s, 1-p), ((lo+1)*s, p))

        total = linear = absolute = variance = area = 0
        for (x, px), (y, py) in product(law(u), law(v)):
            weight = px*py
            a1, a2 = x-u, y-v
            ell = u*a1+v*a2
            diff2 = a1*a1+a2*a2
            check(1+ell > 0 and (1+ell)**2 <= x*x+y*y <= (1+ell+diff2)**2,
                  "rounding remainder")
            total += weight
            linear += weight*ell
            absolute += weight*abs(ell)
            variance += weight*ell**2
            area += weight*(4-abs(x))*(4-abs(y))
            count += 1
        check(total == 1 and linear == 0 and variance <= s*s/4
              and absolute <= s/2, "unrestricted transitions")
        check(area == (4-abs(u))*(4-abs(v)), "clipped transitions")
    return count


def transfer(e, target=50):
    """Apply the new two-dimensional graph exponent, for each certificate."""
    old, new = 1224*(e+45), 1224*(e+39)
    check(2**(target-1) < new < old < 2**target, "graph exponent")
    return 2**target-old, 2**target-new

def rejects(function, reason, *args, **changes):
    try:
        function(*args, **changes)
    except ArithmeticError as error:
        check(str(error) == reason, "unexpected failure: " + str(error))
    else:
        raise ArithmeticError("accepted a broken control: " + reason)


def controls(s, e):
    cases = [
        (thresholds, "fine exception", (), dict(lengths=(2, 4, 5, 5))),
        (thresholds, "fine exception", (), dict(beta=F(653, 1000))),
        (thresholds, "target comparison", (), dict(beta=F(652, 1000))),
        (thresholds, "triangulation", (), dict(low=F(7, 64))),
        (thresholds, "triangular displacement", (), dict(joint_log=12)),
        (quotient, "reflected support error", (), dict(skip=47)),
        (quotient, "quotient mean loss", (), dict(mesh_log=16)),
        (quotient, "quotient mean loss", (), dict(regularizer_log=30)),
        (quotient, "projected parent residual", (), dict(regularizer_log=34)),
        (schedule, "geometric budget", (), dict(size_log=23)),
        (row, "row list", (), dict(local_log=35)),
        (row, "localized tolerance", (), dict(p_offset=9)),
        (transport, "terminal cell length", (), dict(k_log=17)),
        (transport, "total transport", (), dict(aux=73)),
        (transport, "fixed arc mass", (), dict(separation=16)),
        (transport, "iterated branches", (), dict(max_sup=1)),
        (transport, "transport on disjoint cells", (), dict(max_sup=4)),
        (transport, "opposite signs", (), dict(omitted=inv(7))),
        (masks, "raw lengths", (s,), dict(aux_log=5)),
        (masks, "coarse motion", (s,), dict(coarse=5)),
        (annular_signs, "triangle shift", (), dict(gamma_log=19)),
        (annular_signs, "three-angle margin", (), dict(width=F(1, 12))),
        (annular_signs, "one excluded direction", (), dict(H=F(1, 40))),
        (annular_signs, "correction distance", (), dict(zeta_log=13)),
        (safe_motion, "temporary annuli", (), dict(growth=32)),
        (safe_motion, "safe chain perturbation", (), dict(transverse=F(1, 17))),
        (safe_motion, "disconnected safety", (), dict(transverse=F(1, 10))),
        (safe_motion, "larger four-edge reach", (), dict(reach=F(1, 5))),
        (entropy, "sample budgets", (s,), dict(power=701)),
        (entropy, "sample budgets", (s,), dict(truncation=210)),
        (entropy, "sample budgets", (s,), dict(truncation=300)),
        (entropy, "suitability", (s,), dict(reserve=110)),
        (entropy, "positive tilt", (s,), dict(b=12748)),
        (entropy, "multiplicity", (s,), dict(charge=905)),
        (entropy, "entropy budget", (s,), dict(H=2_780_000)),
        (entropy, "terminal residual", (s,), dict(steps=7)),
        (entropy, "resolution count", (s,), dict(block=16_500_000_000)),
        (entropy, "resolution count", (s,), dict(quadratic=F(0))),
        (entropy, "quadratic entropy", (s,), dict(quadratic=F(1, 2))),
        (certificate, "certificate depth", (e,), dict(offset=37)),
        (certificate, "certificate exponent", (e,), dict(claimed=e+31)),
        (transition_certificate, "boundary deficit", (e,), dict(beta_units=163)),
        (transition_certificate, "rounding moment", (e,), dict(moment=F(17, 32))),
        (transition_certificate, "transition Fourier margin", (e,), dict(radial=F(3, 5))),
        (transition_certificate, "local and objective margins", (e,), dict(mass_loss=0)),
        (transition_certificate, "strict normalization", (e,), dict(mass_loss=2)),
        (transfer, "graph exponent", (e,), dict(target=49)),
    ]
    for function, reason, args, changes in cases:
        rejects(function, reason, *args, **changes)
    return len(cases)


def main():
    constants()
    thresholds()
    quotient()
    s = schedule()
    row()
    transport()
    masks(s)
    annular_signs()
    safe_motion()
    final_motions()
    h, e, limit, t0, tilt, terms, low, high = entropy(s)
    check((limit, t0, tilt, len(terms)) == (2_780_075, 12492, 12748, 32),
          "entropy table")
    check(F(905449, 1000) < sum(terms) < F(905450, 1000) < 930,
          "exact entropy sum")
    check(low > F(15038, 100000) > F(14912, 100000) > high, "entropy margins")
    periodic, shell, L = certificate(e)
    localized = transition_certificate(e)
    check((h, e, periodic, shell, localized, L) ==
          (893731306174, 907153078974, 907153079000, 907153079006,
           907153079000, 1814306158037), "final exponents")
    old, improved = transfer(e)
    check((old, improved) == (15544538123368, 15544538130712), "graph surpluses")
    words, moves = state_words(), three_angle_diagnostic()
    branch, rows, overlap = adaptive_diagnostic(), row_diagnostic(), transition_diagnostic()
    check((moves, branch, rows, overlap) == (274778, (762, 127), (1032, 3125), 96),
          "discrete diagnostic counts")
    grids, trial, reflected = grid_diagnostic(), trial_diagnostic(), reflected_diagnostic()
    check((grids, trial, reflected) == (2772, (1000, 846), (3220, 1805, 155, 44)),
          "quotient diagnostic counts")
    negative = controls(s, e)
    print("Localized angular row and energy checks passed.")
    print("Row tests (rotations, tails):", rows)
    print("Adaptive child intervals (total, full domain):", branch)
    print("Six-slot words (four, repeated, five):", words)
    print("Three-angle cases:", moves)
    print("Grid offsets:", grids, "Trial cells (total, unequal means):", trial)
    print("Reflections (total, active, left only, right only):", reflected)
    print("Transition rounding outcomes:", overlap)
    print("Entropy charge in (905.449, 905.450). Lower > 0.15038, upper < 0.14912.")
    print("Minimum-radius exponent:", h)
    print("Energy exponent:", e)
    print("Periodic agreement exponent:", periodic)
    print("Uniform shell certificate exponent:", shell)
    print("Transition certificate exponent:", localized)
    print("Certificate depth:", L)
    print("E4(50) exponent surpluses (shell, transition):", old, improved)
    print("Rejected", negative, "invalid scalar variants.")


if __name__ == "__main__":
    main()
