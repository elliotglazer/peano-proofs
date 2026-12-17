"""Finite checks for Opposite directions and simultaneous scales.

Python 3.9+, standard library only.  References to O, TT, GN, AA and SM
are to the earlier plane paper.  No colouring or graph is expanded.

In the schedules, store a small power x as nu x = -log2 x.  For counts,
Lipschitz constants, K and mesh sizes store log2 instead.  Thus products
become sums and the minimum of small powers becomes a maximum.  Counts
that are not powers of two use sparse exact arithmetic below.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from typing import NamedTuple


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def p(e):
    """Ordinary (small) rational powers, with a guard against huge shifts."""
    require(type(e) is int and abs(e) <= 10000, "ordinary power out of range")
    return F(2)**e


def sparse(exponents):
    """Represent a positive integer by its set bits, largest first.

    Tuples in this canonical form have the ordinary integer ordering,
    even at bit positions far too large to use as ordinary shift counts.
    """
    bits = set()
    for e in exponents:
        require(type(e) is int and e >= 0, "invalid bit position")
        while e in bits:
            bits.remove(e)
            e += 1
        bits.add(e)
    require(bits, "empty positive integer")
    return tuple(sorted(bits, reverse=True))


def number(n):
    require(type(n) is int and n > 0 and n.bit_length() <= 10000, "ordinary integer")
    return tuple(i for i in reversed(range(n.bit_length())) if (n >> i) & 1)


def add(*terms):
    return sparse(e for t in terms for e in t)


def times(x, y):
    return sparse(i+j for i in x for j in y)


def shift(x, i):
    require(type(i) is int and i >= 0, "negative shift")
    return tuple(j+i for j in x)


def ceil_log(x):
    return x[0] + int(len(x) > 1)


ONE = (0,)
LOG_M = 26


def row_count(beta):
    return (48+4*beta,)


def class_count(b):
    # 2^12 (1+2^16/b)^2. The ceiling in the definition is exact.
    require(type(b) is int and b > 0, "class radius")
    x = (16+b, 0)
    c = shift(times(x, x), 12)
    require(c[0] == 44+2*b and c < (45+2*b,), "class count")
    return c


class Family(NamedTuple):
    allowance: int
    count: tuple
    ell: int
    t: int
    ceil_B: int
    after: int


def family(D, count):
    """Round the actual rational scales before checking the printed formulas."""
    require(type(D) is int and D >= 300, "family allowance")
    require(count == sparse(count), "noncanonical count")
    N = count[0]
    plus = add(count, ONE)
    require(N >= 101 and plus < (N, N-100), "count remainder")
    pure = len(count) == 1
    ell = ceil_log(shift(count, 1))
    require((ell,) > count and ell == N+(1 if pure else 2), "growth steps")
    # Exact reciprocal of rho, then of B^0 = 2^-1700 rho^4/(n+1)^2.
    inv_rho = shift(count, D+1024*ell)
    t = ceil_log(shift(inv_rho, 6))
    square = times(inv_rho, inv_rho)
    inv_B = shift(times(times(square, square), times(plus, plus)), 1700)
    require(inv_B > (t,) and (t,) > shift(inv_rho, 4), "family scale order")
    after = 8 + max(t, ceil_log(inv_B))
    c = D+N+1024*ell
    require(t == c+(6 if pure else 7), "initial square rounding")
    require(after == 1709+4*c+2*N, "next allowance rounding")
    require((t-1,) < shift(inv_rho, 6) <= (t,), "initial dyadic bracket")
    require((after-1,) < shift(inv_B, 8) <= (after,), "allowance dyadic bracket")
    return Family(D, count, ell, t, ceil_log(inv_B), after)


class Row(NamedTuple):
    beta: int
    L: int
    J: int
    R: int


def row(beta, radius):
    require(type(beta) is int and type(radius) is int and beta > 0 and radius > 0,
            "positive row exponents")
    L = 381 + 3*radius + 21*(beta+1)
    return Row(beta, L, 6+L+beta, 2+L+beta)


def mask(beta0, eps, j0=None):
    """Use the old maximum only when j0 is supplied (TT7)."""
    aux = 24+eps+row_count(beta0)[0]
    Jaux = row(beta0, aux).J
    if j0 is None:
        require(beta0 == 60, "new auxiliary row")
        binary, star, mesh, base = 272, 262, Jaux, 591
    else:
        require(beta0 == 4096, "old auxiliary row")
        binary, star, mesh, base = 4096, 1030, max(j0, Jaux), 5183
    a_prime = 20+eps+star
    u = binary+mesh+7+a_prime
    beta = 30+u+eps
    require(beta == base+2*eps+mesh and a_prime > star-6, "auxiliary accuracy")
    require(mesh >= Jaux > 10 and aux-3-row_count(beta0)[0] == 21+eps,
            "auxiliary row and cap")
    if j0 is None:
        require(Jaux == 6+381+3*(24+eps+288)+21*61+60, "auxiliary mesh")
    return beta


def K(v):
    require(v >= 1, "determinant cutoff")
    return 128+16*v


def finish(families, rows, m, E, gamma, omega, v, vp, J, a):
    """Common last minima.  The term 4m/J uses the original binary radius."""
    first, coarse, fine = rows
    require(J >= fine.J, "fine mesh")
    chi = 16+E
    df = chi+3+J+K(v)
    bmin = 12+chi+vp+a+J
    tau = max(r.beta for r in rows)
    r = max(first.beta+first.L, coarse.R+2, fine.R+2, 130+chi+J,
            df, m+J-2, bmin, max(f.t+4 for f in families))
    eta = max(2*tau, 20+gamma+2*df, 20+gamma+2*bmin)
    B = families[-1].after
    Rv = 10+max(B, r)
    variance = 18+2*tau
    W = max(B, eta)
    delta = 16+W+LOG_M
    n = (36 if len(families) == 2 else 2**5500)*(100+W)
    Jh = shift(number(n), 42+variance+Rv)
    # The half-side allowance for all variance squares is R_v/16.
    require(12+LOG_M-42 == -4, "variance allowance")
    require(r == bmin and tau == fine.beta, "active final minima")
    require(Rv >= r+10 and W >= eta >= 2*tau, "terminal tolerances")
    return dict(families=families, rows=rows, m=m, E=E, gamma=gamma,
                omega=omega, chi=chi, v=v, vp=vp, J=J, a=a, df=df, bmin=bmin,
                tau=tau, r=r, eta=eta, B=B, Rv=Rv, variance=variance, W=W,
                delta=delta, n=n, Jh=Jh, logJh=ceil_log(Jh))


def two_families():
    beta0, star, eps1 = 60, 256, 16
    beta1 = mask(beta0, eps1)
    f1 = family(300, add(row_count(beta0), row_count(beta1), class_count(star)))
    initial, coarse = (row(beta, f1.t+3) for beta in (beta0, beta1))
    a0 = f1.t+2
    m = 272+a0+3+initial.J
    v = 16
    zeta = 24+K(v)+coarse.J
    vp = 16+m
    b = max(star, zeta, 40+2*v+vp)
    E = m+6
    gamma, chi = 36, 16+E
    omega = 16+gamma+chi+max(K(v), 5+v+vp)
    eps3 = 16+chi+omega
    beta3 = mask(beta0, eps3)
    f2 = family(f1.after, add(row_count(beta3), class_count(b)))
    fine = row(beta3, f2.t+3)
    result = finish((f1, f2), (initial, coarse, fine), m, E, gamma, omega,
                    v, vp, fine.J, f2.t+2)
    result.update(star=star, a0=a0, zeta=zeta, b=b, eps1=eps1, eps3=eps3)
    return result


def comparison(family_count):
    """Old five-family schedule and the isolated four-family change, Section 5.3."""
    require(type(family_count) is int and family_count in (4, 5), "comparison family count")
    beta0, star = 4096, 1024
    f1 = family(300, add(row_count(beta0), class_count(star)))
    initial = row(beta0, f1.t+3)
    a0 = f1.t+2
    m = 4096+a0+initial.J+3
    eps1 = 60+2*m
    beta1 = mask(beta0, eps1, initial.J)
    f2 = family(f1.after, row_count(beta1))
    coarse = row(beta1, f2.t+3)
    # O7-O9 with m = mu from TT5. Both coarse masks use the same row.
    v1 = 16+coarse.J
    z1 = 20+v1+K(v1)
    c, va, ma = 8+z1, 24+m, 24+2*m
    b1 = max(star, coarse.R+2, 24+c+2*va+2*K(va))
    p0 = 24+c+ma+K(va)
    f3 = family(f2.after, class_count(b1))
    a1 = f3.t+2
    JM = 24+c+va+a1
    E4 = 60+max(2*m, z1, p0+ma+JM, c+a1+ma)
    if family_count == 5:
        vs = 36+m
        local_B = 32+m+coarse.J
        w = max(z1+7, 20+local_B+2*K(vs))
        vp = 26+w
        E = max(E4, m+6, 32+w)
        v = max(v1, va, vs, vp)
    else:
        vp, E, v = va, max(E4, m+6), max(v1, va)
    gamma, chi = 36+m, 16+E
    omega = 16+gamma+chi+K(v)
    eps3 = 16+chi+omega
    beta3 = mask(beta0, eps3, initial.J)
    f4 = family(f3.after, row_count(beta3))
    fine = row(beta3, f4.t+3)
    families = (f1, f2, f3, f4)
    if family_count == 5:
        J = max(fine.J, w)
        b = 30+2*vp+2*K(vp)+J
        f5 = family(f4.after, class_count(b))
        families += (f5,)
        a = f5.t+2
    else:
        J, b, a = fine.J, b1, a1
    result = finish(families, (initial, coarse, fine), m, E, gamma, omega,
                    v, vp, J, a)
    result.update(star=star, a0=a0, b1=b1, a1=a1, b=b, eps1=eps1,
                  eps3=eps3, va=va, v1=v1)
    return result


# Section 5.1, two columns read across in each row.
TABLE = (
    (3335, 13388), (13725055, 54928677), (41176902, 41248952),
    (54902234, 41249360), (54902322, 109804579), (164706851, 823537510),
    (3294150088, 3376558770932), (13512823385585, 10147794138433),
    (10147849041076, 13524462713885), (13524462713885, 27048925427826),
    (1647075038, 13524462713895), (27048925427826, 973761315405336),
)
CEIL_JH = 13526109789025
COMPARISON = {
    5: ((16432, 2699591532, 282758583064268, 11650095722378641412,
         71783208879232868040140),
        294645896151946072747537945, 147322948646884908708122096),
    4: ((16432, 2699591532, 282758583064268, 11607516297287613892),
        47618671531488616831401, 71522027347608792063818),
}


def check_table(s, table=TABLE, ceil_Jh=CEIL_JH):
    require((2*4096)**2 == 2**LOG_M and 2*4096 == 2**13, "square dimensions")
    f1, f2 = s["families"]
    initial, coarse, fine = s["rows"]
    actual = (
        (coarse.beta, f1.count[0]), (f1.t, f1.after), (initial.J, coarse.J),
        (s["m"], s["zeta"]), (s["b"], s["omega"]), (s["eps3"], fine.beta),
        (f2.count[0], f2.t), (f2.after, s["J"]), (s["df"], s["bmin"]),
        (s["r"], s["eta"]), (s["variance"], s["Rv"]), (s["W"], s["n"]),
    )
    require(len(table) == len(actual), "schedule table length")
    for i, (row1, row2) in enumerate(zip(actual, table), 1):
        require(row1 == row2, f"schedule table row {i}: {row1}")
    require(s["logJh"] == ceil_Jh, "ceiling log J_h")
    require(f1.count[0] == row_count(coarse.beta)[0]
            and f2.count[0] == row_count(fine.beta)[0], "leading row counts")
    require(s["m"] == 277+f1.t+initial.J and s["zeta"] == 408+coarse.J,
            "coarse scale identities")
    require(s["omega"] == 16+36+s["chi"]+5+16+s["vp"]
            and s["bmin"] == 14+s["chi"]+s["vp"]+f2.t+s["J"]
            and s["W"] == s["eta"] == 56+2*s["bmin"], "fine scale identities")


def check_comparison(s, target):
    counts, fill, eta = target
    require(tuple(f.count[0] for f in s["families"]) == counts, "comparison counts")
    require((s["B"], s["eta"]) == (fill, eta), "comparison B or eta")
    require(s["W"] == max(fill, eta), "comparison W")
    require(s["n"] == 2**5500*(100+s["W"]), "comparison interval count")
    require(s["a1"] > s["b1"] and s["a"] > s["b"], "class separation ranges")


def interval_ratio(five, four):
    x, y = five["n"], four["n"]
    require(type(x) is int and type(y) is int and y > 0, "integer interval counts")
    require(4119*y < x < 4120*y, "interval ratio")
    require(x*(100+four["W"]) == y*(100+five["W"]), "common interval multiplier")
    return F(x, y)


def below(exponents, threshold):
    """Test sum(2^-x) < 2^-threshold by clearing one common denominator."""
    base = max(max(exponents), threshold)
    return sparse(base-x for x in exponents) < (base-threshold,)


def growth(s):
    fs = s["families"]
    Rv, r, B = s["Rv"], s["r"], s["B"]
    require(fs[0].allowance == 300 and fs[-1].after == B, "endpoint allowances")
    require(Rv > r+5 and Rv >= B+10, "variance radius")
    require(below([Rv]+[f.allowance for f in fs], 5), "total allowances")
    for j, f in enumerate(fs):
        require(f == family(f.allowance, f.count), "family reconstruction")
        if j:
            require(f.allowance == fs[j-1].after, "allowance chain")
        require(f.after >= f.allowance+8 and r >= f.t+4, "pole clearance")
        tail = [Rv]+[g.allowance for g in fs[j+1:]]
        require(below(tail, f.after-1) and below(tail, max(f.t, f.ceil_B)),
                "future allowances")
        require(B >= f.ceil_B+8, "initial exception")
    require(s["a0"] > s["star"] and s["a"] > s["b"], "separation ranges")
    # Mesh b/4 on side 4004.  The two clearance tests are in units of t_j.
    require(4*4004 < 2**16 and 2 < 4**2, "partition coverage")
    require(F(1, 2)-F(1, 16) > F(1, 8) and F(1, 2)+F(1, 16*32) < 1,
            "row balls and squares")
    require(F(1, 4)+F(1, 16*32) < 1, "representative squares")
    require(21*p(-1700) < p(-1600), "temporary exception budget")
    require((1+20*(1+len(fs)))*p(-300) < F(1, 10**8), "actual annuli")


def depths(s):
    """Check the affine depth recurrence by sparse integer comparisons.

    The first start is 1.  With multiplier b and additive term c the last
    start is b^(n-1) + c*(b^(n-1)-1)/(b-1) <= b^(n-1)*(1+c).
    """
    r, W, delta, n, Jh = s["r"], s["W"], s["delta"], s["n"], s["Jh"]
    require(len(s["families"]) in (2, 4, 5), "depth family count")
    require(n > 1 and delta == 16+W+LOG_M, "interval inputs")
    require(Jh == shift(number(n), 42+s["variance"]+s["Rv"]), "radius count")
    require(ceil_log(Jh) == s["logJh"], "radius logarithm")
    # P = 10(1+2^(20+nu r))^2. The information about P retained here
    # is enough also for the exact ceiling at the last full projection.
    q = (20+r, 0)
    P = times(number(10), times(q, q))
    require(P < (44+2*r,), "request count")
    P2 = times(P, P)
    logP4 = ceil_log(times(P2, P2))
    # nu h_min = v+offset.  nu H = v+2220+nu r.
    offset = add(number(2219+r), Jh)
    require(offset < shift(Jh, 1), "radius offsets")
    # The least next start forced by d_l <= 2^-16 h_min is v+offset+30.
    short = add(offset, number(30))
    new = len(s["families"]) == 2
    if new:
        # d_l <= 2^-1200 delta_0^4 h_min^2, l+1 = 2v+c.
        c = add(number(13+1+1200+4*delta), shift(offset, 1))
        require(c == add(number(1214+4*delta+2*(2219+r)), shift(Jh, 1)),
                "local recurrence")
        require(c < times(number(3), Jh), "recurrence increment")
        multiplier, budget, loss = 1, n+5, 640
    else:
        # SM3, with full projection in every interval.  Its least next
        # start is 8v+c.  Only 4 log P needs a ceiling.
        c = add(number(14+2*LOG_M+2*(48+W+2*delta)+logP4), shift(offset, 3))
        require(c < times(number(9), Jh), "SM3 increment")
        multiplier, budget, loss = 3, 3*n+16, 48
    require(c > short, "strictly separated radius lists")
    start = shift(add(ONE, c), multiplier*(n-1))
    if new:
        require(start < shift(Jh, n+1), "last interval start")
    h = add(start, offset)
    # log P < 44 + 2 nu r. Here h is a bound on nu h_*.
    inv_eps = add(number(loss+W+2*delta+2*(44+2*r)), shift(h, 2))
    require(inv_eps < shift(Jh, budget), "inverse conflict bound")
    if new:
        # Terminal start is fixed. Both mesh tests only increase its end.
        # M sqrt(d_l) <= eps requires l >= 13+2 log M+2 log(1/eps).
        full = add(number(13+2*LOG_M+2*(loss+W+2*delta)+logP4), shift(h, 3))
        local = add(number(13+1200+4*delta), shift(h, 1))
        require(max(full, local) < shift(Jh, budget+2), "terminal depth")
        require(n == 36*(100+W) and n < 2**50, "new interval count")
        require(budget+s["logJh"] == 987287425194366 < 10**15, "conflict exponent")
    else:
        old_bound = 5590 if len(s["families"]) == 5 else 5578
        require(budget+s["logJh"] < 2**old_bound, "SM3 conflict exponent")
    return budget+s["logJh"]


LABELS = frozenset(range(5))
FOUR = (frozenset((0, 2)), frozenset((1, 3)), frozenset((4,)))
FIVE = tuple(frozenset((i, (i+2) % 5)) for i in range(5))


def cycles():
    """Each undirected simple cycle is determined by its unordered edge set."""
    counts = []
    for length in (3, 4, 5):
        edge_sets = {frozenset(frozenset((w[j-1], w[j])) for j in range(length))
                     for w in permutations(range(5), length)}
        counts.append(len(edge_sets))
    a, b, c = counts
    require(counts == [10, 15, 12], "labelled cycles")
    require(max(a+3*b+5*c, b+c) < 2**12, "cycle class allowance")
    return tuple(counts)


def masks(length, groups):
    """Include every joint vector of actual sample labels compatible with a mask."""
    require(length in (3, 4, 5), "cycle length")
    edges = [frozenset((j, (j+1) % length)) for j in range(length)]
    count = 0
    assignments = {}
    for size in (1, 2):
        for subset in combinations(range(5), size):
            allowed = frozenset(subset)
            choices = [allowed-edge for edge in edges]
            if not all(choices):
                continue
            count += 1
            if length == 3:
                require(any(c <= {3, 4} for c in choices), "triangle assignment")
                continue
            group = frozenset((4,)) if length == 4 and 4 in allowed else allowed
            require(group in groups, "missing mask state")
            for label in group:
                require(frozenset((label,)) in choices, "no prescribing edge")
            for selected in product(*choices):
                require(group <= set(selected), "unforced state")
                require(assignments.setdefault(selected, group) == group,
                        "inconsistent coarse and fine masks")
    require(count == {3: 9, 4: 7, 5: 5}[length], "mask count")
    if length != 3:
        require(set(assignments.values()) == set(groups), "mask coverage")
    return count


def states(four=FOUR, five=FIVE):
    require(len(four) == 3 and len(five) == 5, "state counts")
    counts = (masks(3, ()), masks(4, four), masks(5, five))
    for groups in (four, five):
        for a, b in combinations(groups, 2):
            require(len(a | b) >= 3, "overlapping state ambiguity")
        for j, rare in enumerate(groups):
            others = [g for g in groups if g != rare]
            if len(groups) == 3:
                for pair in product(*others):
                    require(len(set(pair)) == 2 and all(g.intersection(pair) for g in others),
                            "four-cycle binary choice")
                require(LABELS-others[0]-others[1] == rare, "four-cycle complement")
            else:
                pair = {(j+3) % 5, (j+4) % 5}
                require(all(g & pair for g in others), "five-cycle binary choice")
                require({k for k, g in enumerate(groups) if not g & rare}
                        == {(j-1) % 5, (j+1) % 5}, "five-cycle adjacency")
                missing = (j+4) % 5
                require(LABELS-rare-groups[(j+1) % 5] == {missing}
                        and missing in groups[missing], "five-cycle complement")
    return counts


def walks(groups):
    return [w for w in product(range(len(groups)), repeat=6)
            if all(not groups[w[j]] & groups[w[j-1]] for j in range(6))]


def opposite_words(restricted=(0, 1)):
    """Test the U,V margin only. No comparison at the outside state X."""
    four, five = walks(FOUR), walks(FIVE)
    distributions = []
    comparisons = 0
    for words, groups in ((four, FOUR), (five, FIVE)):
        hist = Counter()
        for w in words:
            slots = sum(not groups[w[i]] & groups[w[i-3]] for i in range(6))
            hist[slots] += 1
            if groups == FIVE:
                steps = [(w[i]-w[i-1]) % 5 for i in range(6)]
                require(sorted(steps) == [1, 1, 1, 4, 4, 4], "signed increments")
                require(slots >= 4, "opposite five-cycle slots")
            elif slots == 0:
                require(w[:3] == w[3:] and len(set(w)) == 3, "periodic word")
                require(w != w[1:]+w[:1], "trivial rotation")
                for other in four:
                    comparisons += 1
                    # The two signs of kappa forbid adjacent slots of the
                    # old U,V occurrences, with both words good.
                    consistent = all(w[i] not in (other[i-1], other[(i+1) % 6])
                                     for i in range(6) if w[i] in restricted)
                    require(consistent == (other == w), "periodic word propagation")
            else:
                require(slots >= 2, "opposite four-cycle slots")
        distributions.append(tuple(sorted(hist.items())))
    require(distributions == [((0, 6), (4, 18), (6, 42)), ((4, 30), (6, 70))],
            "opposite slot counts")
    require(comparisons == 396, "periodic word comparisons")
    return len(four), len(five), comparisons


PI_LO, PI_HI = F(3), F(22, 7)


def pi_bounds():
    # pi/4 = atan(1/2)+atan(1/3). Both angles are positive and their
    # sum is below pi/2. The tangent addition formula gives tangent one.
    def trunc(k):
        return 4*sum(F((-1)**j, (2*j+1)*q**(2*j+1))
                     for q in (2, 3) for j in range(k+1))
    require(PI_LO < trunc(5) < trunc(6) < PI_HI, "pi bounds")


def upper(nu):
    """A rational upper bound on 2^-nu, rounding *up* if nu exceeds 128."""
    require(type(nu) is int and nu >= 0, "normalised exponent")
    return p(-min(nu, 128))


def binary(s, steps=3, distortion=9):
    first, _, _ = s["rows"]
    require(type(steps) is int and type(distortion) is int, "integer transport bounds")
    require(first.beta == 60 and s["star"] == 256 and s["eta"] >= 120,
            "binary constants")
    d, beta = p(-256), p(-60)
    q = p(-272)*d
    require(d+2*q < p(-10) and 2000+2+1+4 < 4096, "branch clearance")
    require(3 < (2-F(1, 8))**2 and 7*p(-120)*64 < PI_LO/2, "spindle placement")
    require(1/(128*7*2*PI_HI*2) > p(-14), "initial row mean")
    require(p(-14)-beta/2 > 2*p(-16)
            and p(-16)-PI_HI*beta/64 > p(-17), "initial cell level")
    require(2**16*(q+5*2**17*(2*beta+3*beta)) < p(-22), "initial purity")
    require(first.J > 10 and 2*PI_HI*p(-10) < F(1, 128), "starting length")
    # Velocity and curvature, including the Taylor remainder.
    remainder = p(224)*d
    require((F(1, 2)+remainder)**2 < F(1, 3)
            and F(4, 3) < (2-remainder)**2, "word velocity")
    lengths = tuple(abs(j-2)+2+abs(j) for j in (-2, 0, 2))
    require(max(lengths) == 8 and all(l % 2 == 0 for l in lengths), "word parity")
    require(2**41*(2**8-1) < 2**50 and 51+8 == 59 < 160, "word displacement")
    require(8*2**7*2**40*(2**50+2) < 2**110, "derivative comparison")
    require(2*9*2**8*(2**161+1)+8*2**110+2**51 < 2**224, "transport error")
    lo, hi = F(1, 128), F(3, 256)
    require(F(1, 2)-2*lo > F(1, 8) and lo*(1+2*d) < hi,
            "enlargement step")
    # ln(2) > 2*(1/3+1/(3^3*3)) by the positive atanh series.
    ln2_low = 2*(F(1, 3)+F(1, 81))
    require(F(2)/(1-2*d) < 4 and 4*8*hi < ln2_low, "enlargement distortion")
    relative = 2*(p(-22)+8*p(224-272)/(2*PI_LO))
    require(relative < p(-20), "enlarged purity")
    require(2*PI_HI/3+d < steps, "rotation steps")
    # -ln(1-2d) <= 2d/(1-2d) also bounds ln(1+2d).
    require(2*steps/(1-2*d) < distortion*ln2_low, "rotation distortion")
    require(p(distortion)*hi <= 2*PI_LO, "one-turn length")  # PI_LO < pi
    error_per_d = p(224-272)
    # Divide the error lengths and the overlap by l >= 1/128.
    misses = p(distortion)*(p(-20)+steps*error_per_d/lo)
    hits = p(-20)+d*error_per_d/lo
    require(misses+hits < p(-distortion)-2*d/lo, "overlap contradiction")


def mask_errors(s):
    first, coarse, fine = s["rows"]
    eps1, eps3, tau = s["eps1"], s["eps3"], s["tau"]
    J, r, m, E, chi = (s[k] for k in ("J", "r", "m", "E", "chi"))
    require(s["eta"] >= 2*tau and r >= first.L+first.beta, "binary displacement")
    require(r >= max(coarse.R+2, fine.R+2), "sample displacement")
    for actual, eps in ((coarse, eps1), (fine, eps3)):
        j0 = None if len(s["families"]) == 2 else first.J
        require(actual.beta == mask(first.beta, eps, j0), "mask accuracy")
        require(tau >= actual.beta and actual.beta >= eps+30, "mask leakage")
        require(actual.J == actual.L+actual.beta+6, "row mesh")
    # The probabilities in the row estimates must be converted to lengths.
    # Auxiliary cap length = 8 F(beta_0) a_aux = 2^-21 eps.
    # The remaining centre classes contribute at most 20 J_* a'.
    require(2*PI_HI < 64 and 2*PI_HI*7 < 128, "auxiliary comparisons")
    require(F(1, 2)+F(1, 4)+PI_HI/64 < 2, "row displacement cost")
    raw = 6*PI_HI + 2*PI_HI*(10+10+50*(2+3))
    require(raw <= 2**12 and p(-21)+20*p(-20)+p(12-30) < 1, "raw error length")
    require(chi == E+16 and eps3 == 16+chi+s["omega"] and s["omega"] > 0,
            "fine purity scales")
    require(6*(p(-32)+2*p(-16)+51*p(-32)) < 1, "six-rotation loss")
    require(r >= 130+chi+J and 41 < 130, "positive branch trim")
    require(E >= m+6 and eps3 >= m and 1+p(-6) < 8, "rare-state failure")
    require(r >= J+m-2, "binary sample mesh")
    require(PI_LO*2-p(-6) > 0 and F(4, 30)*(2*PI_LO-p(-6)) > F(1, 2),
            "five-cycle opposite frequency")
    require(F(2, 18)*(2*PI_LO-p(-6)-F(6, 8)) > F(1, 2),
            "four-cycle opposite frequency")


def disks(s):
    """First determinant cutoff v, opposite cutoffs lam at y and vp at x."""
    first, coarse, fine = s["rows"]
    new = len(s["families"]) == 2
    require(new or len(s["families"]) == 4, "single-pair schedule")
    v, vp, b, m, r, E = (s[k] for k in ("v", "vp", "b", "m", "r", "E"))
    chi, J, omega, gamma = (s[k] for k in ("chi", "J", "omega", "gamma"))
    df, bmin, eta = (s[k] for k in ("df", "bmin", "eta"))
    require(J >= fine.J and m == (272 if new else 4096)+s["a0"]+first.J+3,
            "binary tolerance")
    require(bmin == 12+chi+vp+s["a"]+J and s["a"] > b, "minimum disk")
    require(r >= bmin and r >= df and eta >= 20+gamma+2*max(df, bmin),
            "disk exception allowances")
    require(df == chi+3+J+K(v) and df >= 8+2*v, "ordinary determinant shift")
    require(omega >= 16+gamma+chi+K(v), "ordinary disk purity")
    require(p(-20)+32*PI_HI*p(-16) < 1, "ordinary disk loss")
    require(gamma >= 36 and (8+2*p(-20))*upper(gamma) < 1, "common disk label")
    lam = v if new else vp
    require(vp >= lam and vp > m+3, "first projection")
    if new:
        zeta = s["zeta"]
        require(zeta == 24+K(lam)+coarse.J and b >= zeta and E > 10+zeta,
                "propagation across gaps")
        require(zeta >= 7+2*lam and zeta-K(lam) > lam, "diagonal correction")
        require(F(3, 2)*PI_HI < 2*PI_LO and 2*2 == 4, "angular pullback")
        lost = (48*upper(lam)+2*upper(zeta-coarse.J-K(lam))
                +4*upper(E)+5*upper(s["eps1"]))
        require(lost < F(1, 8), "diagonal margin")
        require(b >= 40+2*lam+vp, "opposite projection margin")
    else:
        require(vp == s["va"] and v == max(vp, s["v1"])
                and s["b"] == s["b1"], "isolated change of cutoff")
        require(below([b, r], coarse.R), "two-root coarse mask")
        require(b >= 30+2*vp+2*K(vp)+coarse.J, "old upper separation")
        require(b-1-2*vp > vp+2, "old projection margin")
    require(b >= 7+2*lam and b-K(lam) > 1, "opposite determinant shift")
    lost = (32*upper(lam)+2*upper(b-coarse.J-K(lam))
            +4*upper(E)+5*upper(s["eps1"]))
    require(lost < F(1, 2), "opposite-state preservation")
    # ell >= lambda' d/2.  The perturbation is at most 2b_d, where
    # b_d = 2^-12 chi lambda' d/J. Normalize the two errors by gamma.
    require(b-lam >= 3 and 4*p(-12) < F(1, 2) and 16*p(-12) < 1,
            "small determinant geometry")
    extra = omega-(16+gamma+chi+lam+vp)
    if new:
        require(extra >= 5, "two-family disk purity")
    else:
        require(extra == K(v)-2*vp and PI_HI*upper(extra) < F(1, 2),
                "four-family disk purity")
    require(p(-20)+PI_HI*upper(extra) < 1 and 5*upper(gamma) < 1,
            "opposite disk loss")


def moment(s, mark=F(23, 128), cost=F(17, 100), saving=F(24, 25)):
    """Constants in the marked-cell tangent estimate and its iteration."""
    n, W = s["n"], s["W"]
    require(all(isinstance(x, F) and 0 < x < 1 for x in (mark, cost, saving)),
            "exact moment parameters")
    require(F(7, 6)*p(-8) < F(31, 32)-saving, "small-value tangent")
    require(F(7, 6)**32 < (1+cost*F(32, 31))**31, "large-value tangent")
    require(cost*F(257, 256)**2/mark < saving, "marked fraction")
    require(2220+13 == 2233 and cost*20*p(-2233) < p(-2200), "boundary cells")
    require(n == 36*(100+W) and n < 2**50 and n*p(-2200) < F(1, 2),
            "moment iteration")
    # (1+x)^n <= 1/(1-nx) when 0 <= nx < 1, by binomial comparison.
    # Z <= 6(7/6)^Z follows from the first-order binomial lower bound.
    require(5*5*2*6 == 300 and F(7, 6)**9 > 4 and 9*8 == 2*36,
            "moment consequences")
    require(50*p(LOG_M-100)+25*p(-16) < F(1, 4), "exception fraction")


def local_projection(alpha=F(3, 16), mark=F(23, 128), power=1200):
    require(isinstance(alpha, F) and isinstance(mark, F), "exact projection inputs")
    require(1-5*alpha == F(1, 16) and 5*(2+5*2)/(1-5*alpha) < 2**10,
            "simplex normalisation")
    require(type(power) is int and power >= 16 and power % 2 == 0, "local mesh")
    # d_l/h <= 2^-16, including at the terminal mesh.
    dx = p(-16)
    require(4+dx < 5 and 1+p(-9)+dx < F(257, 256)
            and 1+p(-10)+dx < 1+p(-9), "enlarged marking square")
    require(2*(2*(1+p(-10)+dx))**2 < 16 and PI_HI/4 < 1, "local area and density")
    # Divide the joint moment by delta_0^2. Use W, h_* and 1/P <= 1,
    # h_* <= h, and sqrt(d_l) <= 2^(-power/2) delta_0^2 h.
    joint = 2**10*(p(-640)+16*p(-(power//2)))
    require(joint < p(-580), "joint projection")
    require((1-2*mark)*p(-512) > p(-580), "common good scale")
    require((alpha-8*dx-mark)*p(-256) > p(-580), "supported label")
    require(50*p(-640) < p(-40), "terminal energy")
    # Divide by tau, exploiting W <= eta <= tau^2. Square after
    # subtracting the first term from the positive threshold per label.
    remaining = F(1, 32)-10*p(-640)/(4*alpha)
    require(remaining > 0 and p(-18)/alpha < remaining**2, "two small rows")


def components(s):
    require(64*4004 < 2**20 and 2 < (64//32)**2, "pole coverage")
    require(F(1, 4)+2*p(-2220) < F(1, 2)
            and F(1, 4)+F(1, 32)+2*p(-2220) < 1, "supported square")
    require(F(1, 32)+F(1, 8) < F(1, 4)
            and 2*(F(1, 32)+F(1, 128)) < F(1, 2), "incident pole radii")
    require(3*p(-10) < F(1, 128) and F(2, 64)+F(1, 128) < F(1, 8),
            "variance detour")
    area = 4*p(-20)*32**2
    shift_error = 8*p(-2220)*32
    require(max(area, shift_error) < F(1, 64), "component loss")
    for size in range(1, 6):
        gap = 1-(5-size)*F(3, 16)-size*F(3, 16)
        require(gap == F(1, 16) and gap > 2*(area+shift_error), "component gap")
    require(F(1, 2)-F(1, 4) > 0, "linear interpolation support")
    require(2*(4*PI_HI)**2 < 20**2, "annulus area")
    require(s["Rv"] >= s["r"]+10 and s["B"] >= 300, "component allowances")


def median_and_long(s, gamma_exponent=160):
    n = s["n"]
    gamma = p(-gamma_exponent)
    # Sine on the half-quadrant and cosine within 2 gamma.
    require(2*gamma < PI_LO/4 and 2*gamma-(2*gamma)**3/6 > gamma/2
            and 1-(2*gamma)**2/2 > gamma/2, "median direction")
    require(((n+3)//4+1)//2*8 >= n and gamma_exponent == 160, "median scale count")
    # eta_b = gamma/2, t = rho/2, delta = t eta_b/16.
    delta_ratio = gamma/64
    require(delta_ratio == p(-166) and p(-336) < delta_ratio/2, "starting radius")
    require(p(-301) <= gamma/16, "crossing radius")
    delta = p(-300)*delta_ratio
    # Worst endpoint in each band, squared-distance test divided by t eta_b.
    require(F(4, 16)*(1+delta)+F(1, 8) < 2 and 2*(1-2*delta) > F(4, 16),
            "band crossing")
    require(F(91, 100)+F(1, 64) < F(93, 100)
            and F(195, 100)-F(93, 100) > 1, "translated spindle")
    require(PI_LO/(7*64**2)-F(1, 10**8) > F(1, 10**4), "long-scale area")
    require(4*300*10**4*2**LOG_M < n and F(3, 20) > F(1, 8), "short-scale count")
    require(F(100585, 10**8) < PI_LO/100 and 9+F(1, 10) < 1900, "last translation")


def certificate(denominator=2048, z=F(1, 4)):
    """Local score and margins in units of the common pair weight."""
    require(type(denominator) is int and denominator > 0 and isinstance(z, F),
            "certificate input")
    # In units of s, each cell's radius is 1/sqrt(2). Selected target
    # cells fit between radii 1-3s and 1+3s. Count unordered pairs.
    require(2 < 2**2 and 12*PI_HI < 48, "annular area")
    upper_mass = F(48, 2*denominator)  # W_0*r_0
    agreement = F(2**11*2, denominator)  # strict lower bound, sqrt(s)/r0 >= 1
    require(agreement >= 2, "weighted agreement")
    require(upper_mass <= F(12, 1024), "pair mass")
    entry, scalar = F(2, 5), F(1, 5)
    matrix = 2*entry
    for i, j in product(range(5), repeat=2):
        simplex = F(5*int(i == j)-1, 4)
        require(scalar+matrix*simplex == int(i == j), "simplex products")
    # The W_0 coefficients cancel in a/4 - z - A.
    require(matrix/4 == scalar, "coefficient cancellation")
    gap = 1-z
    deviation = 4*upper_mass  # 2 sqrt(2s)/r_0 <= 4
    margin = z-matrix*deviation
    require(gap == F(3, 4) and deviation <= F(3, 64)
            and margin >= F(17, 80), "Fourier constants")
    require(4*gap/(5*matrix*upper_mass) >= 64, "normalised gap")
    return gap, margin


def towers(conflict, budget=10**15, top=50, exponent=23):
    """Compare the actual power expressions without forming the towers."""
    require(all(type(x) is int and x > 0 for x in (conflict, budget, top, exponent)),
            "integer tower parameters")
    require(conflict < budget, "double logarithm budget")
    L = (budget+2,)
    # (L-13)/2 - 11 - log M > 2^budget.
    require(L > add((budget+1,), number(13+2*(11+LOG_M))), "dyadic conflict scale")
    require(L >= number(13+4), "cell side")
    # L is even. q = ceil((L-13)/2) = L/2-q_loss, and s/r0^2 = 2.
    q_loss = 13//2
    require(13-2*q_loss == 1, "dyadic radius rounding")
    # X = 65568+u with u=2^(L/2-q_loss-6).  X < 2u < 2^L.
    half_L = (budget+1,)
    require(65536+16*2 == 65568 < 2**17 and half_L > number(17+q_loss+6),
            "transfer input")
    require(q_loss+6 > 1 and 2**6 == 64, "reciprocal gap")
    # log Z = 4 + 2^23 log X <= 4 + 2^23 L.
    require(exponent >= 23 and add(number(4), shift(L, exponent)) < (budget+26,),
            "transfer exponent")
    require(number(budget+26) < (top,), "tower top")
    # Z < E_3(top), followed by E_2 for size and heights, E_1 for degrees.
    require((3+2, 3+1) == (5, 4), "tower heights")
    T3 = 2**(2**2)
    require(T3 < top < 2**T3 and (3+5, 4+5) == (8, 9), "comparison with T8 and T9")
    return 5, 4, top


def main():
    pi_bounds()
    print("Cycles", cycles(), "masks", states(), "words and comparisons", opposite_words())
    two, four, five = two_families(), comparison(4), comparison(5)
    check_table(two)
    check_comparison(four, COMPARISON[4])
    check_comparison(five, COMPARISON[5])
    depth_bounds = {}
    for s in (five, four, two):
        growth(s)
        mask_errors(s)
        depth_bounds[len(s["families"])] = depths(s)
        print("Families", len(s["families"]), "nu W", s["W"],
              "ceil log J_h", s["logJh"])
    print("Five/four interval ratio", interval_ratio(five, four), "in (4119, 4120)")
    binary(two)
    disks(two)
    disks(four)
    moment(two)
    local_projection()
    components(two)
    median_and_long(two)
    value = depth_bounds[2]
    print("Two-family intervals", two["n"], "double logarithm below", value)
    gap, margin = certificate()
    print("Certificate gap", gap, "Fourier margin at least", margin)
    size, degree, top = towers(value)
    print("Vertex and height bound E_%d(%d), degree bound E_%d(%d)"
          % (size, top, degree, top))


if __name__ == "__main__":
    main()
