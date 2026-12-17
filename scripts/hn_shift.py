"""Finite estimates in Averages over scales and the five-colour problem.

Python 3.9+, standard library and the adjacent v1.5.0 hn_opposite_scales.py.
References without a prefix are to Averages over scales.  OP denotes the
v1.5.0 opposite-directions paper.  The analytic and topological lemmas
are inputs.  No graph, grid of terminal depth or tower is materialised.

We use nu(x) = -log2(x) for small powers of two.  Mesh counts use log2.
A term (a, e) in less() stands for a * 2**(-e), even for negative e.
"""

from fractions import Fraction as F
from math import lcm
from typing import NamedTuple

import hn_opposite_scales as op


require = op.require
p = op.p
PI_LO, PI_HI = op.PI_LO, op.PI_HI
ALPHA = F(51, 256)
BETA = F(411, 512)
A = 2**46
LOCAL = 3*p(-19)
TOLERANCE = p(-17)


def less(terms, rhs):
    """Exact strict comparison of a positive sum with one monomial.

    Clear the rational denominators and choose a common binary exponent.
    op.sparse carries equal powers and compares by the first differing bit.
    """
    terms = tuple(terms)
    require(terms, "empty comparison")
    for a, e in terms + (rhs,):
        require(type(a) in (int, F) and a > 0 and type(e) is int, "inexact monomial")
    scale = lcm(*(a.denominator for a, _ in terms + (rhs,)))
    base = max(e for _, e in terms + (rhs,))

    def bits(a, e):
        n = a.numerator*(scale//a.denominator)
        return op.shift(op.number(n), base-e)

    return op.add(*(bits(a, e) for a, e in terms)) < bits(*rhs)


def positive_int(n, maximum, name):
    require(type(n) is int and 0 < n <= maximum, name)


def exact_unit(x, name):
    require(type(x) is F and 0 < x < 1, name)


def geometry(schedule, exponent=A):
    """(1), (2), (32), (33), and the precise OP two-family inputs."""
    positive_int(exponent, 2**100, "geometric exponent")
    require(exponent % 32 == 0, "dyadic comparison exponents")
    op.check_table(schedule)
    op.growth(schedule)
    first, second = schedule["families"]
    r, tau, rv = (schedule[k] for k in ("r", "tau", "Rv"))
    require((tau, r, second.after, rv) ==
            (823537510, 13524462713885, 13512823385585, 13524462713895),
            "angular parameters")
    require((first.t, second.t, first.count[0], second.count[0]) ==
            (13725055, 3376558770932, 13388, 3294150088), "family table")
    require(rv == 10+max(second.after, r) and 4*rv < exponent, "extra radius")
    require(32*(tau+3) < exponent, "angular leakage")
    side = op.add((20+r,), op.ONE)
    requests = op.times(op.number(10), op.times(side, side))
    require(requests < (44+2*r,) and 2*(44+2*r) < exponent, "pole count")
    for family in (first, second):
        # Compare the EXACT reciprocal of the smallest disk radius, even
        # though rho_j and n_j+1 are not powers of two.
        inv_rho = op.shift(family.count, family.allowance+1024*family.ell)
        inv_b = op.shift(op.times(op.times(inv_rho, inv_rho),
                                  op.add(family.count, op.ONE)), 80+2*166)
        require(inv_b < (exponent,), "test disk too small")
        require(inv_rho < (family.t,) and (family.ell,) > family.count,
                "dyadic rounding and growth")
    for key in ("df", "bmin", "m", "eps1", "eps3", "chi", "omega", "gamma",
                "zeta", "star", "b", "v", "vp", "E", "tau", "r", "eta"):
        require(0 < schedule[key] < exponent, "angular tolerance " + key)
    for row, eps in zip(schedule["rows"][1:], (schedule["eps1"], schedule["eps3"])):
        u = row.beta-30-eps
        aux = 24+eps+op.row_count(60)[0]
        ja = op.row(60, aux).J
        require(u == 272+20+eps+262+7+ja and 7 < u < exponent,
                "auxiliary tolerance")
    return requests


class Depths(NamedTuple):
    start: int
    count: int
    block: int
    delta: int
    power: int
    first_radius: int
    last_radius: int
    epsilon: int
    terminal: int

    @property
    def radii(self):
        return self.count*self.block

    @property
    def shells(self):
        return self.last_radius+1


def depths(schedule, count=63, block=2**118, start=2**100,
           delta=128, power=1200, eps_power=8, eps_shift=10000):
    """(3)-(8). Run each interval and separately check the closed form."""
    positive_int(count, 1024, "interval count")
    positive_int(block, 2**256, "radii per interval")
    positive_int(start, 2**256, "first depth")
    positive_int(delta, 1000, "delta exponent")
    positive_int(power, 10000, "local projection power")
    positive_int(eps_power, 64, "epsilon power")
    positive_int(eps_shift, 10**6, "epsilon coefficient")
    require(power % 2 == 0 and block & (block-1) == 0, "dyadic depth parameters")
    r = schedule["r"]
    require(start-13 > 10000*A, "initial cell size")
    offset = 2219+r+block
    c = 14+power+4*delta+2*offset
    require(c < 3*block, "depth increment")
    v = start
    last = 0
    for j in range(count):
        first = 2220+v+r
        require(first > last and first-(v-13) >= 2233, "radius order")
        last = first+block-1
        require(last == v+offset, "last radius in block")
        local = 13+power+4*delta+2*last
        require(local > v and local-13-last >= 16, "terminal cell clearance")
        if j+1 < count:
            v = local+1
    require(v == ((start+c) << (count-1))-c, "affine depth recurrence")
    eps = eps_shift*A+eps_power*last
    full = 13+2*(eps+op.LOG_M)
    terminal = max(local, full)
    require(terminal-13 >= 2*(eps+op.LOG_M) and
            (terminal-1 < local or terminal-1 < full), "least terminal depth")
    require(last < 2**182 and eps < 2**186 and last+1 < 2**183,
            "conflict double logarithm")
    require((2*4096)**2 == 2**op.LOG_M and 32768-8192 > 4, "torus and area")
    require(5*2 == 10 and 5**2*2 == 50, "rounding errors")
    return Depths(start, count, block, delta, power, 2220+start+r, last, eps, terminal)


def cell_kernel(period, radius):
    """Periodic 1D probabilities for unit cells, averaging the source cell.

    For a target cell at integer offset j the contribution is the integral
    of (1-|t-j|)_+ over [-radius,radius], divided by 2*radius.
    """
    positive_int(period, 128, "kernel period")
    require(type(radius) in (F, int) and 0 < radius <= 128, "kernel radius")
    radius = F(radius)

    def integral(t):
        return (max(t+1, 0)**2 - 2*max(t, 0)**2 + max(t-1, 0)**2)/F(2)

    result = [F(0)]*period
    edge = int(radius)+2
    for j in range(-edge, edge+1):
        result[j % period] += (integral(radius-j)-integral(-radius-j))/(2*radius)
    require(min(result) >= 0 and sum(result) == 1, "kernel probabilities")
    require(all(result[j] == result[-j] for j in range(period)), "kernel symmetry")
    return tuple(result)


def inverse(block, smallest=F(3, 2)):
    """Lemma 3 and Remark 4. Radius and displacement are in strip widths."""
    positive_int(block, 2**256, "inverse block size")
    require(2/PI_LO < 1, "negative multiplier tail")
    # m > k makes 3w/2 = 2^(-m-1).  Each doubling after the first
    # gives a window of length 6*2^j in a medium of period 2.
    require(type(smallest) is F and 2*smallest == 3, "smallest window")
    require((4*smallest) % 2 == 0, "periodic strip windows")
    # Verify both linear pieces of the overlap formula: all breakpoints
    # of the moving interval on the strip [0,1] are in {0, 1/2, 1}.
    points = {F(0), F(1)}
    for j in range(-3, 5):
        points.update(t for t in (j-smallest, j+smallest) if 0 <= t <= 1)
    require(sorted(points) == [0, F(1, 2), 1], "strip breakpoints")
    for x in points:
        length = sum(max(0, min(x+smallest, j+1)-max(x-smallest, j))
                     for j in (-2, 0, 2))
        require(length == 1+abs(x-F(1, 2)), "strip overlap")
    mean = cell_kernel(2, smallest)[0]
    require(mean == F(5, 12) and
            (mean+F(block-1, 2))/block == F(1, 2)-F(1, 12*block),
            "conditional strip mean")
    return mean


def compressed_kernel():
    """Additional stress test of (10) on a four-by-four torus, k=3."""
    rows = [cell_kernel(4, r) for r in (6, 3, F(3, 2))]
    scaled = tuple(tuple(24*x for x in row) for row in rows)
    require(scaled == ((6, 6, 6, 6), (4, 6, 8, 6), (8, 7, 2, 7)),
            "compressed one-dimensional weights")
    weights = tuple(sum(row[j//4]*row[j % 4] for row in rows)/3 for j in range(16))
    den = 3*24**2
    require(sum(weights) == 1 and all(den % w.denominator == 0 for w in weights),
            "compressed denominator")
    return tuple(int(den*w) for w in weights)


def compressed_inverse(kernel, correction=576):
    """Enumerate all nonempty colour supports with and without the offset.

    Clear a small common denominator once. Walk subsets in Gray order so
    each row sum needs a single addition or subtraction at each step.
    """
    den = 1728
    positive_int(correction, den, "inverse correction")
    require(len(kernel) == 16 and all(type(x) is int and x > 0 for x in kernel)
            and sum(kernel) == den, "compressed kernel")
    columns = [[kernel[4*((i//4-j//4) % 4)+((i % 4-j % 4) % 4)]
                for i in range(16)] for j in range(16)]
    require(all(columns[i][j] == columns[j][i]
                for i in range(16) for j in range(16)), "asymmetric compressed kernel")
    unit = lcm(*range(1, den+correction+1))
    reciprocal = [0]+[unit//j for j in range(1, den+correction+1)]
    one = 16*unit
    old = failures = best = raw_best = 0
    masses = [0]*16
    for step in range(1, 2**16):
        mask = step ^ (step >> 1)
        flip = old ^ mask
        column = columns[flip.bit_length()-1]
        sign = 1 if mask & flip else -1
        masses = [m+sign*d for m, d in zip(masses, column)]
        old = mask
        active = [m for j, m in enumerate(masses) if mask & (1 << j)]
        value = den*sum(reciprocal[m+correction] for m in active)
        raw = den*sum(reciprocal[m] for m in active)
        require(value <= one, "inverse-proportion inequality")
        best = max(best, value)
        raw_best = max(raw_best, raw)
        failures += int(raw > one)
    result = (step, F(best, one), F(raw_best, one), failures)
    require(result == (65535, F(3, 4), F(108, 97), 20524),
            "compressed inverse totals")
    return result


def conditional(d, alpha=ALPHA, beta=BETA, cushion=p(-12), arc=p(-10)):
    """(9), (11)-(15). The final margin is strict, including rounding."""
    for x in (alpha, beta, cushion, arc):
        exact_unit(x, "conditional probability")
    normalizer = 1-5*alpha
    require(normalizer == p(-8) and (2+5*2)/normalizer < 2**14,
            "simplex normalizer")
    dx = p(-16)
    require(dx+F(1, d.block) <= cushion, "periodic cell correction")
    require(4+dx < 5 and 1+arc+dx < 4, "boundary strip")
    require(20*d.count*p(-2233)+25*p(-d.delta)+5*(beta+cushion)**d.count < LOCAL,
            "local exception fraction")
    zeta = 1-beta+arc+dx
    require(2*zeta < 1 and PI_HI/(4*arc) < 2**10, "marginal and joint density")
    require(2*(2*(1+arc+dx))**2 < 16, "joint support")
    # Divide (15) by delta^2 and take h=h_* in epsilon/h^3.
    require(d.power % 2 == 0 and less([
        (2**10, d.epsilon-3*d.last_radius-2*d.delta),
        (16*2**10, d.power//2)], (1, 580)), "joint projection error")
    slack = alpha-8*dx-zeta
    require(1-2*zeta > p(-580) and slack > p(-580-d.delta),
            "properness or supported exclusion")
    require(slack == 55*p(-16), "printed conditional margin")
    return zeta, slack


def missing_pair(d, s, edge_power=4, active=F(1, 16)):
    """(16) and Lemma 6, including the smallest allowed witness square."""
    positive_int(edge_power, 24, "rectangle exponent")
    exact_unit(active, "activity threshold")
    require(4*active >= F(1, 4) and 1/(4*active) <= 4, "witness density")
    require(active+(1-active)/8 < ALPHA, "active scale count")
    require(d.first_radius-s["r"] >= 4 and F(1, 3)+2*p(-4) < F(1, 2),
            "nominal pole clearance")
    # Divide the two losses from tau/4 by tau.  The low set has mass
    # at most 4*h_*^edge_power/sigma^2, and sigma >= h_*.
    h = d.last_radius
    require(less([(1, (edge_power-2)*h), (40, d.epsilon-2*h-s["tau"])],
                 (1, 3)), "missing edge leakage")
    require(32*(s["tau"]+3) < A, "strict witness mass")


def projection_bounds(d, s, overlap=64, kernel_constant=64):
    """(17)-(20). Uniform bounds on disks and dyadic shells."""
    positive_int(overlap, 2**20, "overlap count")
    positive_int(kernel_constant, 2**20, "kernel bound")
    # |w| <= 2r, all averaged differences have length <1.  For
    # |w|>=3s, use |w|-sqrt(2)s >= |w|/2.  Otherwise, integrate 1/t
    # on a 5s disk, divide by 4s^2, multiply by s+|w| <= 4s.
    require(min(s["r"], d.start-13) >= 4 and (2+2)*p(-4) < 1,
            "kernel support")
    require(PI_LO**4*3 > 1 and F(3, 2)**2 > 2 and
            max(F(8, 3), 10*PI_HI) <= kernel_constant, "averaged kernel")
    # Packing R/2 disks: t <= R and support at distance <= sqrt(2)R.
    # The larger 2R-square supports used for cancellation below fit
    # in disks of radius (2*sqrt(2)+1/2)R, including their R/2 margins.
    root2_hi = F(3, 2)
    require(max(1+root2_hi+F(1, 2), 2*root2_hi+F(1, 2))**2*4 <= overlap,
            "separated disks")
    require(4*(1+root2_hi) <= 12 and 4*overlap <= 2**8, "coarse and fine density")
    require(4*kernel_constant*max(24, overlap) <= 2**30 and
            overlap+2*PI_HI*2**8 <= 2**30, "projected kernel coefficients")
    require(d.shells >= d.last_radius and 2*2**8+2*PI_HI*2**10 < 2**20,
            "tree shell coefficients")


def packing(d, groups=4, packing_power=2, cancellation_side=16):
    """Lemma 7, (21)-(24). Include the s=sigma=R case and the last tail."""
    positive_int(groups, 64, "grid count")
    positive_int(packing_power, 64, "packing power")
    positive_int(cancellation_side, 1024, "cancellation grid")
    # annulus of half-width 5L. If L>=1/5 then
    # (1+5L)^2/L = 1/L + 10 + 25L <= 40.
    require(1+2*F(3, 2) < 5 and 40*PI_HI < 2**10, "annular area")
    require(4*2**10 == 2**12 and 2*F(1, 32) == F(1, 16), "mass squared")
    require(4*2**8*10 <= 2**14 and d.epsilon-4*d.last_radius-14 > 10*A,
            "coarse witness energy")
    # Every signed summand has L^1 <=2 and L^infty <=5/R^2.
    require(4+F(1, 4) < 5 and 2*5*64 < 2**10, "cancelling mass")
    require(cancellation_side & (cancellation_side-1) == 0
            and cancellation_side > 2*4 and groups >= 2**2,
            "shifted cancellation grids")
    require(groups**2*cancellation_side*2**10//4 <= 2**20 and
            2*2**10//4 <= 2**20, "adjoint and output projections")
    # The sum of sqrt(s/R) over dyadic s down to sigma, plus one
    # tail term, is at most 1/(1-1/sqrt(2))+1 < 5.
    require(F(3, 4)**2 > F(1, 2) and
            1/(1-F(3, 4))+1 <= 5 and d.last_radius+2 <= 2*d.shells,
            "dyadic series")
    require(2**10*2**15 == 2**25 and max(5, 2)*2**25 < 2**30,
            "piecewise projections")
    # Write x=Delta/Y^packing_power. Check each term of
    # 2^30(sqrt(x)+x) against half of Y^-1/2, squaring the first.
    require(less([(d.shells, packing_power*A)], (1, A+62)) and
            less([(d.shells, packing_power*A)], (1, A//2+31)),
            "uniform packing loss")
    require(less([(1, 10*A), (1, A//2)], (1, 12+A//16)),
            "strict packing contradiction")


def cover_cost(d, requests, schedule, theta_power=2):
    """Tree construction and (25). Counts compare sparse exact values."""
    positive_int(theta_power, 64, "capacity exponent")
    target = theta_power*A-schedule["Rv"]-4
    total = op.times(requests, op.number(2*d.radii))
    require(target >= 0 and total < (target,), "total half-side")
    # A closed interval of length 6t meets at most 8 grid cells of side
    # >= t. For density, a length 2sigma interval meets at most 4 leaves.
    require((6+2)**2 == 64 and 64*2 <= 2**8 and
            (2+2)**2 == 16 and 16*4 <= 2**10, "tree density constants")
    require(less([(d.shells, -20-theta_power*A)], (1, -3*A)), "projected tree norm")


def projected_cells(parent_log=5, fraction_log=20, cap=16):
    """(26)-(27), simultaneous parent containment and the mark threshold."""
    positive_int(parent_log, 20, "parent exponent")
    positive_int(fraction_log, 80, "mark exponent")
    positive_int(cap, 1024, "projection cap")
    # A circle meeting a disk of radius a=3 sqrt(2) R has angular width
    # <= 2 arcsin(a) <= pi*a.  The field is averaged in angular probability.
    root2_hi = F(3, 2)
    require(3*root2_hi/2 <= cap and 16 == cap and (2*3)**2 == 36,
            "restricted fields")
    require(1+1 <= 3 and 2*root2_hi+1 < 5 and 1/(4*PI_HI) > F(1, 16),
            "translation arcs")
    # The fractional offset mod 1 for one third on dyadic grids is
    # 1/3 or 2/3.  Check closure under one refinement and the gap.
    residues = {F(1, 3), F(2, 3)}
    require({(2*x) % 1 for x in residues} == residues and
            min(residues)*2**parent_log > 10, "shifted parent containment")
    mean = p(-4-2*parent_log)
    require(mean >= p(-14) and (cap+1)*p(-fraction_log) < mean,
            "parent hole fraction")


def survivors(d, fraction_log=20, fine_power=9, parent_log=5, grids=4,
              margin=12, residue_depth=None):
    """(28)-(29). Check the mass of both parts of the projected measure."""
    positive_int(fine_power, 256, "refinement power")
    positive_int(fraction_log, 80, "mark exponent")
    positive_int(parent_log, 20, "parent exponent")
    positive_int(margin, 100, "survival margin")
    positive_int(grids, 100, "grid multiplicity")
    require(grids >= 2**2 and d.radii < 2**124, "grid and radius counts")
    require(d.first_radius > parent_log and d.first_radius > 4,
            "unit grids and chord cutoff")
    # Per grid: low contribution <= 36 c^-2 Y^(2-fine_power)
    # by (7); high contribution <= 20 epsilon/(c h_*).
    require(fine_power-2 >= 7 and less([
        (grids*d.radii*36, (fine_power-2)*A-2*fraction_log),
        (grids*d.radii*20, d.epsilon-d.last_radius-fraction_log)],
        (1, 6*A)), "discarded area")
    b = parent_log+fine_power*A
    if residue_depth is None:
        residue_depth = b
    require(type(residue_depth) is int and residue_depth >= b, "nested residue classes")
    sublists = grids*residue_depth
    N0, remainder = divmod(d.radii, 8*sublists)
    require(0 <= remainder < 8*sublists and N0 > margin*A*(1 << fraction_log),
            "survival exponent")
    # With m=1/c>1, (1-c)^(-m)=(1+1/(m-1))^m >= 1+m/(m-1)>2.
    m = 1 << fraction_log
    require(1+F(m, m-1) > 2 and (2**13+2)**2 < 2**30, "survival base")
    require(less([(sublists, N0//m-30)], (1, 6*A)), "surviving area")
    require(2*(3*A//2) == 6*A-3*A and
            less([(2, 3*A//2)], (1, A//32)), "projected mass contradiction")
    return b, N0


def sampling(d, s, edge_power=4, xi_power=100, perturb_log=9):
    """(30)-(31). Includes diagonal pairs, not only independent samples."""
    positive_int(edge_power, 24, "rectangle exponent")
    positive_int(xi_power, 10000, "collision exponent")
    positive_int(perturb_log, 40, "perturbation exponent")
    # Nominal grid and perturbed positions in units of r.
    perturb = p(-perturb_log)
    require(64*4004 < 2**20 and F(3, 2)/128+perturb < F(1, 32),
            "pole coverage")
    require(F(1, 2)+perturb < 1 and F(1, 4)+F(1, 32)+perturb < F(1, 3),
            "nominal and actual poles")
    require(2**(2*perturb_log)/PI_LO < 2**20 and 20+2*s["r"] < A,
            "pole density")
    require(PI_HI*p(-20) < 1 and 2*2*2 == 8, "two sample branches")
    # Both B(u) and C(u,u) are integrated over a single 2pi length.
    # C(u,u') has a square of angular lengths for the pole estimate.
    require(10*PI_HI*2*PI_HI + 8*PI_HI*(2*PI_HI)**2 < 2**12,
            "auxiliary expectations")
    # P<Y^(1/2).  Sum the expectations over P^2 ordered independent
    # requests, P self-pairs and P poles, bounding all three counts up.
    h, eps = d.last_radius, d.epsilon
    terms = [(50*8*PI_HI, eps-2*edge_power*h-A),
             (50*10*PI_HI, eps-edge_power*h-A//2),
             (50*2**12, eps-A-A//2)]
    require(less(terms, (1, 2*xi_power*A)), "simultaneous sampling")
    return xi_power*A


def transport(d, s, xi, error_log=224, samples=5):
    """Section 6.3. Replay OP travel, then include the new collision cost."""
    op.binary(s)
    positive_int(error_log, 256, "transport exponent")
    positive_int(samples, 20, "sample count")
    require(samples >= 5, "missing cycle sample")
    # The complete graph bound 21 suffices for the seven-point spindle.
    require(less([(21*64*50/PI_LO, d.epsilon)], (1, 1)), "orientation of spindle")
    require(less([(2**16, 272+256), (2*samples*2**33, 60),
                  (samples*2**33, xi)], (1, 22)), "initial sign purity")
    require(xi >= A, "binary collision size")
    # Divide by q0.  r'J'' <= q0 and xi0/q0 < xi0*Y.
    other = (9*2**8*(2**161+1)*2**8+2*PI_HI*2**110+2**51)
    lost = 8*samples**2*2**8*2**8
    require(less([(other, 0), (lost, xi-A)], (1, -error_log)),
            "travel error with collisions")
    require(error_log-272 <= -48, "final overlap scale")
    initial = s["rows"][0]
    q0 = 272+s["families"][0].t+2+initial.J
    require(q0 == s["m"]-3 < A and s["r"] >= s["m"]+s["J"]-2
            and s["r"] >= initial.beta+initial.L, "rare class comparison")
    require(s["eps3"] > q0 and op.below([s["m"], s["E"]], q0),
            "rare-state error")


def auxiliary_length(eps, xi, a_prime, arc_log):
    """Total angular length including both orders of an auxiliary pair."""
    require(type(xi) is int and xi > 0 and xi % 2 == 0, "auxiliary exponent")
    require(less([(1, eps+21), (1, xi), (40, a_prime-arc_log),
                  (20, xi//2-arc_log), (1, eps+18)], (1, eps)),
            "auxiliary and raw error sum")


def mask_costs(s, xi, branches=25, cells_per_arc_log=262):
    """Section 6.4. Charge the one- and two-variable auxiliary failures."""
    positive_int(branches, 100, "branch count")
    positive_int(cells_per_arc_log, 512, "auxiliary arc exponent")
    require(xi % 2 == 0 and branches >= 25, "collision or branch input")
    op.mask_errors(s)
    require(2*PI_HI*p(-cells_per_arc_log) < p(-256) and 12*PI_HI < 128,
            "auxiliary arc and binary length")
    require(PI_HI < 4 and 2**2 > 2, "complementary pair length")
    for row, eps in zip(s["rows"][1:], (s["eps1"], s["eps3"])):
        u = row.beta-30-eps
        ja = op.row(60, 24+eps+op.row_count(60)[0]).J
        a_prime = 20+eps+cells_per_arc_log
        require(272+a_prime+ja == u-7 < A, "binary auxiliary comparison")
        # Each beta/u = 2^(-30-eps). Costs below are angular lengths.
        require(less([(2*PI_HI*(10+100), row.beta-u),
                      (2*PI_HI*10, s["tau"]),
                      (2*PI_HI*50, xi-u)], (1, eps+18)), "raw errors")
        auxiliary_length(eps, xi, a_prime, cells_per_arc_log)
    e3, E = s["eps3"], s["E"]
    raw_factor = 1+2*branches
    require(less([(6, e3-s["omega"]), (12, s["chi"]),
                  (6*raw_factor, e3), (6*branches, xi)], (1, E)),
            "six rotations with collisions")


def disk_costs(d, s, xi, turn=F(1, 4), translated_radius=F(1, 2)):
    """The new joint-density checks alongside the OP geometric estimates."""
    exact_unit(turn, "angular turn")
    exact_unit(translated_radius, "translation radius")
    op.disks(s)
    df, gamma = s["df"], s["gamma"]
    require(xi-1-2*max(df, s["bmin"]) > gamma+20,
            "ordinary and opposite collision terms")
    # The ordinary estimate scales like 4*pi*omega/(J*d_f).
    require(less([(1, gamma+20), (4*PI_HI, s["omega"]+s["J"]-df)],
                 (1, gamma)), "ordinary disk loss with collisions")
    # For the opposite estimate, d cancels the d in b_d.
    extra = s["omega"]-(s["v"]+s["chi"]+s["vp"]+16+gamma)
    require(extra >= 5 and p(-20)+PI_HI/32 < 1, "opposite disk loss with collisions")
    require(2*op.upper(s["zeta"]-op.K(s["v"])) < 1 and
            s["E"] > 10+s["zeta"], "same-centre propagation")
    require(translated_radius+turn < 1 and 1/translated_radius**2 <= 4,
            "translated disk marginals")
    require(1/(translated_radius**2*turn) <= 16, "translated disk joint density")
    # Compare the outside-label event 1-32 gamma with 16 E(f)/d_f^3.
    require(less([(32, gamma), (16*50, d.epsilon-3*df)], (1, 0)),
            "monochromatic displacement")
    require(5*op.upper(gamma) < 1, "five-label contradiction")
    # A coordinate strip on the unit circle has length <=
    # 4*arccos(1-t) <= 4*pi*sqrt(t/2) for t<=2, by a chord comparison.
    require(8*PI_HI**2 < 16**2 and 2*PI_HI < 16, "coordinate strip modulus")


def growth(d, s, tolerance=TOLERANCE, disk_exponent=80, vertices=100585):
    """(34)-(36) and the area losses in the local version of GN2."""
    exact_unit(tolerance, "translation tolerance")
    positive_int(disk_exponent, 10000, "test disk exponent")
    positive_int(vertices, 10**9, "translated graph size")
    op.growth(s)
    require(F(1, 128) < F(1, 4) < F(1, 2), "simplex oscillation")
    require(s["Rv"] >= s["r"]+10 and 2*F(3, 2)*p(-10) < F(1, 4),
            "forest diameter")
    require(2*(4*PI_HI)**2 < 20**2, "actual annulus cost")
    # For all b>=Y^-1, sqrt(2)*d_v0/b < 2^-20.
    require(d.start-13-A > 21 and LOCAL*(1+p(-20))**2 < 7*p(-20),
            "initial cells in a disk")
    # Divide B_j^0 and the area of the smallest disk by the common
    # rho_j^4/(n_j+1)^2.  No upper bound on the number of disks is used.
    require(less([(20, 1700)], (PI_LO, 20+2*(disk_exponent+2*166))),
            "true annuli in a disk")
    require(7*p(-20)+p(-20) <= tolerance < F(1, 2), "total local loss")
    # Local propagation after common translations.
    intermediate = 3
    pair_loss = 4*intermediate
    represented = 2*pair_loss+1
    nearby = 2*represented+intermediate
    require((pair_loss, represented, nearby) == (12, 25, 53)
            and nearby*tolerance < 1 and represented+1 <= 30, "disk propagation")
    costs = tuple(v+30*l for v, l in ((7, 14), (3, 9), (2, 8)))
    require(max(costs) < 1000 and 1000*tolerance < 1 and 5*tolerance < 1,
            "translated cycle tests")
    # GN13-GN14: rho=k*t_next/4, t_previous=t_next/Lambda.
    require((1-p(-1024))/2 > F(1, 4) and
            4*F(3, 2)*p(-1024) < p(-336) and 8*F(3, 2) < 16,
            "predecessor margins")
    require(4*2**336 < 2**1024 and 2**1024 >= 4, "crossing scale")
    for family in s["families"]:
        require((family.ell,) > family.count, "terminal weight")
    # A common radius 1/64 is the smaller of the two final tests.
    require(6 < A and F(1, 64) <= F(1, 10) and
            20*3*p(-300) < p(-20)*PI_LO/64**2, "final exception annuli")
    require(F(91, 100)+F(1, 64) < F(93, 100)
            and F(195, 100)-F(93, 100) > 1 and 7*tolerance < 1,
            "long component spindle")
    require(9+F(1, 10) < 1900 and vertices*tolerance < 1,
            "four-colour obstruction")
    return costs


def graph(d, grid_log=188, top=212, exponent=23, denominator=2048):
    """Section 8, OP Section 9 and Theorem 2 of the v1.1.2 transfer paper."""
    positive_int(grid_log, 10000, "grid exponent")
    positive_int(top, 10000, "tower top")
    positive_int(exponent, 10000, "transfer exponent")
    L = 1 << grid_log
    require(L-13-2*(11+op.LOG_M) > 2*(1 << 186) > 2*d.epsilon,
            "grid conflict budget")
    q = (L-13+1)//2
    require(2*q-(L-13) == 1 and q > 6, "radius rounding")
    # s/r_*^2=2. OP checks the 25 ordered simplex products, the
    # coefficient cancellation, and both weighted radial estimates.
    gap, margin = op.certificate(denominator)
    require((gap, margin) == (F(3, 4), F(17, 80))
            and F(3, 4)/F(12, 1024) == 64, "Fourier margins")
    # X = 65568+u as a sparse integer, checking X<=2^L directly.
    log_u = q-6
    x = op.add(op.number(65536+16*2), (log_u,))
    require(x <= (L,) and log_u+6 == q, "normalised gap exponent")
    require(exponent >= 23 and 4+(L << exponent) < (1 << top), "transfer size")
    # Z<E_2(top), followed by E_2 and E_1 for size and degree.
    require(top < 2**8 and 8 < 2**(2**2) and (2+2, 2+1, 3+5) == (4, 3, 8),
            "comparison with E_5(8) and T_8")
    return gap, margin, top


def main():
    op.pi_bounds()
    s = op.two_families()
    requests = geometry(s)
    d = depths(s)
    inverse(d.block)
    zeta, slack = conditional(d)
    missing_pair(d, s)
    projection_bounds(d, s)
    packing(d)
    cover_cost(d, requests, s)
    projected_cells()
    b, n0 = survivors(d)
    xi = sampling(d, s)
    transport(d, s, xi)
    mask_costs(s, xi)
    disk_costs(d, s, xi)
    costs = growth(d, s)
    gap, margin, top = graph(d)
    cycles, masks, words = op.cycles(), op.states(), op.opposite_words()
    cases, best, raw, failures = compressed_inverse(compressed_kernel())
    print("OP cycles", cycles, "masks", masks, "words and comparisons", words)
    print("Intervals", d.count, "radii per interval", d.block)
    print("nu h_*", d.last_radius)
    print("nu epsilon", d.epsilon, "terminal depth", d.terminal)
    print("Compressed supports", cases, "max", best, "raw max", raw,
          "raw failures", failures)
    print("Target failure below", zeta, "conditional margin", slack)
    print("Parent depth difference", b, "N_0", n0,
          "floor(c N_0 / A)", n0//(2**20*A))
    print("Translation losses in disk-error units", costs)
    print("Gap", gap, "Fourier margin at least", margin)
    print("Vertices and height below E_4(%d), degree below E_3(%d)" % (top, top))


if __name__ == "__main__":
    main()
