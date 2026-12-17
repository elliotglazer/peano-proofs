"""Exact arithmetic for 'Spherical projections, entropy and finite
unit-distance graphs in three-space'.  Run with Python 3.11 or later.

The three integer continued-fraction rows are proof data.  The
remaining checks replay numerical margins and stress finite identities.
The unbounded inductions, geometry and measure estimates are proved in
the paper.  No floating-point logarithm is used.
"""
from fractions import Fraction as F
from math import factorial, isqrt, comb
from itertools import combinations, product


class CheckError(ValueError):
    pass


class Audit:
    def __init__(self):
        self.count = 0
        self.rejections = 0

    def require(self, condition, name):
        if not condition:
            raise CheckError(name)
        self.count += 1

    def reject(self, function, name):
        try:
            function()
        except CheckError as exc:
            self.require(str(exc) == name, "unexpected failure " + str(exc))
            self.rejections += 1
        else:
            raise CheckError("negative control passed " + name)


def tiny(n):
    """Small dyadic rational. Tower-sized powers are represented by exponents."""
    if not 0 <= n <= 300000:
        raise ArithmeticError("use comparisons of exponents instead")
    return F(1, 1 << n)


def ceil_log(n):
    if n <= 0:
        raise ArithmeticError("positive logarithm argument required")
    return (n-1).bit_length()


def exp_lower(x, m):
    return sum((x**j / factorial(j) for j in range(m+1)), F(0))


# (n, number of divisions, floor(log2(denominator)),
#  denominator mod 1000000007, floor(log2(V/residual)))
ROWS = ((1530, 924, 1535, 215947458, 1536),
        (13948, 8059, 13953, 748891735, 13957),
        (70240, 40990, 70240, 949039446, 70246))


def start(n):
    P = 2*n + 128
    B = 1 << P

    def W(x):
        y, value, j = B, 0, 0
        while y:
            value += (-1 if j & 1 else 1) * (y // (2*j + 1))
            y //= x
            j += 1
        return value

    I = 16*(W(25)//5) - 4*(W(239**2)//239)
    J = W(8)*isqrt(2*B*B)//(4*B)
    return P, B, I-2*J, 4*I


def verify_return(t, n, P, B, U, V, e, f):
    t.require(f > 0 and f % 2 == 1, "positive odd denominator")
    t.require(f+1 < 1 << (n+20), "odd length bound")
    gap = abs(f*U-e*V)
    t.require((gap << (n+6)) < V, "integer return error")
    t.require((128*f*(P+2) << (n+6)) < B, "atan error")
    return gap


def angular_rows(t):
    # tan(4 atan(1/5)) = 120/119, followed by subtraction.
    t.require(F(120*239-119, 119*239+120) == 1, "Machin identity")
    t.require(2*F(22, 7)*tiny(5) < F(1, 2), "angle slack")
    for n, count, bits, residue, quality in ROWS:
        P, B, U, V = start(n)
        t.require(V > 10*B and 0 < U < V, "positive angle")
        # Entrywise arctangent errors, combined by the identity
        # xi = 1/4 - atan(1/(2 sqrt(2)))/(2 pi).
        t.require(16*((P+2)//5+2)+4*((P+2)//239+2)
                  < 64*(P+2), "Machin floors")
        t.require((P+2)+2 < 4*(P+2), "half-angle floors")
        t.require(F(4+64, 5) < 128, "ratio error allowance")
        u, v, c, d, e, f = U, V, 0, 1, 1, 0
        for _ in range(count):
            t.require(v > 0, "division by zero")
            quotient, remainder = divmod(u, v)
            u, v = v, remainder
            c, d, e, f = e, f, c+quotient*e, d+quotient*f
        t.require(abs(c*f-d*e) == 1, "Euclidean determinant")
        gap = verify_return(t, n, P, B, U, V, e, f)
        t.require(gap > 0 and gap == v, "next Euclidean remainder")
        record = f.bit_length()-1, f % 1000000007, (V//gap).bit_length()-1
        t.require(record == (bits, residue, quality), "printed row")
        t.reject(lambda: verify_return(t, n, P, B, U, V, e, f+1),
                 "positive odd denominator")
        t.reject(lambda: verify_return(t, n, P, B, U, V, e+1, f),
                 "integer return error")
        print(f"odd n={n} divisions={count} row={record}")


def b(n):
    return n+20 if n in (1530, 13948, 70240) else ((n+22)**2 << 61)


def propagation(t, K=1 << 14):
    # These are margins.  The paper proves the inequalities for every N.
    # S>=272, n=sT, j/n<1/s.  Taylor tail ratio <=25/K.
    t.require(F(25, K) < tiny(9), "Taylor base")
    t.require(F(8*3*272, 271) < 25, "Taylor factorial margin")
    t.require(F(5, 4)-9*F(271, 272) < -7, "Taylor exponent")
    t.require(F(22, 7)*2*F(5, 4) < 8, "angular frequency")
    t.require(F(2, K)+F(1, 8)+F(1, 16) < F(1, 4),
              "integer row growth")
    t.require(F(1, 32)+F(1, 2)+F(2, 272) < 1,
              "Hermite amplification")
    t.require(F(4, K)+F(1, 16) < 1, "nonzero denominator")
    t.require(16*(F(1,5)-F(1,3*5**3)+F(1,5*5**5))
              -4*(F(1,239)-F(1,3*239**3)) < F(22,7), "pi majorant")
    for j in range(1, 13):
        t.require(2*pow(2, j, 3) % 3 != 0, "nonzero power trace")
    for N in (1, 2, 3, 7, 8, 52, 128, 1000, 13948, 70240, 3636986,
              1 << 108, 1 << 236, 1 << 4808):
        S = 16*(N+16)
        L, T = 8*K*S, 8*K*K*S
        n0 = S*T
        t.require(16*T*L == (N+16)**2 << 60, "height exponent")
        t.require(L*L == 8*n0 and 8 > 4, "pigeonhole exponent")
        t.require(1+ceil_log(L)+N <= S//8, "row height")
        t.require(2*ceil_log(L)+2 <= n0//16, "summand factors")
        t.require(52+2*ceil_log(S) <= S//2, "extrapolation setup")
        for j in range(17):
            s = S << j
            n = s*T
            t.require(2*s <= L and n <= L*T, "doubling")
            t.require(ceil_log(s**32) <= s, "factorial component")
            t.require(4+ceil_log(s)+ceil_log(T) <= S//2, "norm losses")
            t.require(ceil_log(s*T*T) <= 2*T, "derivative count")
            t.require(4*L*s+N*T < n, "integrality")
            t.require(2*ceil_log(L)+n0+T*(1+ceil_log(L)) <= 5*n//4,
                      "sum norm")
            t.require(5*n//4+ceil_log(T*L)+10*n < 16*T*L,
                      "rational derivative perturbation")
        t.require((S << 17) == L, "propagation endpoint")
        n = N
        t.require((n+22)**2*2**60 > n+11, "return budget overhead")
    # Direct finite test of the Hermite coefficient majorant at small s,T.
    for s in range(2, 13):
        for u in range(2*s):
            top = 1
            for v in range(s):
                top *= abs(u-v)+1
            t.require(top*factorial(s) <= factorial(2*s), "node numerators")
            for v in range(s):
                t.require(top <= s*(1 << (3*s))*factorial(v)*factorial(s-1-v),
                          "nodal norm")
        for T in range(1, 14):
            t.require(comb(s*T-2, T-1) <= 1 << (s*T), "reciprocal norm")


def l_depth(d):
    return 8*(b(25*d+330)+3*d+40)


def mean_purity(t):
    # Each row of the two-colour alternation, also valid for C.
    s = [0]
    lengths = []
    for p, q in ((0, 0), (0, 1), (2, 0), (2, 3)):
        D = 88 + 2*((b(s[p]) if p else 0)+(b(s[q]) if q else 0))
        ell = l_depth(D)
        s.append(s[-1]+ell+D+10)
        lengths.append((D.bit_length(), ell.bit_length(), s[-1].bit_length()))
        t.require(ell//8 == b(25*D+330)+3*D+40, "depth inversion")
        t.require(s[-1]-ell >= D+10, "boundary strip scale")
    t.require(lengths == [(7,87,87), (236,544,544),
                          (1150,2373,2373), (4808,9688,9688)],
              "four row bit lengths")
    h = 3*s[-1]+40
    t.require(h.bit_length() == 9690, "triangle bit count")
    # Worst margins normalized by the target factors delta and e_i.
    t.require(12 < 2**4, "cell diameter coefficient")
    t.require((3*tiny(40)+72*tiny(39))*2**12 < tiny(18),
              "mixed failure divided by q^2")
    t.require(3*tiny(18)+8*tiny(6)+8*tiny(10) < F(1, 4),
              "two ends and odd walk")
    t.require(F(1,4)+4*tiny(6) < 1, "majority error")
    t.require((1+1152*2**20)*tiny(64)+8*tiny(74) < 1,
              "all-scale covering")
    t.require(128*tiny(40) < tiny(20) and tiny(14)/3 > 2*tiny(20),
              "common local rotation")
    t.require(2*tiny(4)+tiny(4) < 1 and 2*tiny(5)+tiny(5)<1,
              "inner and outer returns")
    t.require(1-18*tiny(14) > tiny(20), "constant label")
    # Conditional failure identity for a random two-colour triangle.
    for triple in product(range(2), repeat=3):
        agreeing_pairs = sum(a == b0 for a, b0 in combinations(triple, 2))
        t.require(2*int(len(set(triple)) == 1) == agreeing_pairs-1,
                  "two-colour triangle identity")
    for A in combinations(range(4), 2):
        for B in combinations(range(4), 2):
            for z in range(4):
                t.require(any(len({a,b0,z}) < 3 for a in A for b0 in B),
                          "simultaneous impurity")
    print(f"triangle D,l,S bits={lengths} h_triangle bits={h.bit_length()}")
    return h


def transverse(t, cap_extra=224, chain_extra=300):
    # The displayed bounds decrease with N>=40, since omega <=2^(1-N)
    # and p>=omega/2^30.  Use u/p <= 2^-34/(J+1), without forming J.
    N = 40
    c, r, p = tiny(N+60), tiny(10), tiny(N+30)
    t.require(2*F(22,7)*tiny(26) < tiny(20), "azimuth bin")
    t.require(2**10*tiny(20) < F(1,2), "angle map derivative")
    t.require(2/F(3,4) < 4, "transverse multiplicity")
    low = 2*r + 8*tiny(34) + 4*c/(r*p)
    t.require(low < tiny(8), "two rows simultaneously small")
    # b(n)>=n+20>=N+60, so sqrt(16C/c) <=4*u/sqrt(c).
    for n in (5*N+chain_extra,260*N+100):
        t.require(b(n)>=n+20>=N+60, "J dominates c")
    own = 16*tiny(34)
    # Squared multiplier <= 16*R for dR<=1, <=64*R for dR>=1.
    t.require(16 <= 8**2 and 16*4 == 8**2, "cap multiplier")
    t.require(cap_extra%2==0, "square cap radius")
    sqrt_R = tiny(2*N+cap_extra//2)
    each = 4*16*8*sqrt_R/(c*p)
    t.require(each<=tiny(13), "smoothed row error")
    t.require(low + own + 2*each + 4*tiny(34) < F(1,16),
              "smoothed prediction")
    t.require(8*tiny(34) < F(1,16), "proper chain")
    shift=4*tiny(5*N+chain_extra+1)/sqrt_R**2
    t.require(shift<=tiny(N+75)<c/4, "same predicted label")
    t.require(F(1,16)+F(1,8) < 1, "odd contradiction")
    t.require(F(10,16)<2 and 3+F(3,1000)<4,
              "mask oversize and integrated rows")
    # Refining p_i on angular cells.
    t.require(F(1,3)-F(1,32)>F(7,24)>F(1,4)+F(1,32),
              "angular cell flags")
    t.require(6 < 16 and F(1,16) < F(1,3), "six complementary pairs")


def shorter(t, offset=82):
    l0 = l_depth(48)
    t.require(25*48+330 == 1530 and l0 == 13872, "first fixed return")
    n1 = l0+76
    N = n1+40
    n2 = 5*N+300
    t.require(n1 == 13948 and N == 13988 and n2 == 70240,
              "second fixed return")
    d = 2*(b(n2)+N+offset)
    ell = l_depth(d)
    L, h = ell+d+16, 3*(ell+d+16)+40
    t.require(min(h,d-32) >= 2*(N+65+b(n2)), "binary test threshold")
    t.require(d==168660 and h==984051198632425152320769311705140,
              "four-label substitution")
    t.require((d.bit_length(),ell.bit_length(),h.bit_length())==(18,109,110),
              "four-label exponent lengths")
    t.require(h >= ell//8 and h >= l0//8, "both purity hypotheses")
    t.require(1+1152*2**20+8*tiny(16) < 2**32, "one cap exceptions")
    t.require(d-32 >= 64 and tiny(48)+tiny(64)+8*tiny(64) < tiny(47),
              "smoothed majority")
    t.require((F(1,4)-3*tiny(64))/3 > F(1,16), "pair area")
    t.require(F(1,16)/2 >= F(1,32) and F(1,32)-F(1,64)==F(1,64),
              "positive starting angles")
    t.require(4**2*tiny(47)<tiny(42), "two-step row discrepancy")
    t.require(b(n1)-N <= -20 and tiny(20)+4*tiny(12)<tiny(6),
              "odd endpoints survive")
    t.require(2*tiny(9)+4*tiny(n1+1-l0-64)<F(1,128),
              "stable forcing row")
    t.require(L > n1 and 128*tiny(40)+tiny(20)<tiny(14)/4,
              "small ball incompatibility")
    print(f"four-label d bits={d.bit_length()} l bits={ell.bit_length()} "
          f"h4 bits={h.bit_length()}")
    return h


def mask_states(t):
    """Enumerate mask prescriptions before and after adding label 4."""
    labels = frozenset(range(5))
    masks = [frozenset(p) for m in (1,2) for p in combinations(labels,m)]

    def possible(edges):
        return {p for p in masks if all(p-e for e in edges)}

    def forced(p, edges):
        return {i for i in p if any(p-e == {i} for e in edges)}

    triangle = list(map(frozenset, ((0,1),(1,2),(0,2))))
    for p in possible(triangle):
        t.require(any(p-e <= {3,4} for e in triangle), "triangle choice")
    square = list(map(frozenset, ((0,1),(1,2),(2,3),(3,0))))
    diags = {frozenset((0,2)),frozenset((1,3))}
    for p in possible(square):
        t.require((p in diags and forced(p,square)==p) or
                  4 in forced(p,square), "square prescriptions")
    edges = square+[frozenset((4,))]
    groups = [{d, frozenset((i,4)), frozenset((j,4))}
              for d in diags for i,j in [tuple(d)]]
    t.require(possible(edges) == groups[0] | groups[1], "two groups")
    for g,h in (groups, groups[::-1]):
        for p,q in product(g,g):
            t.require(bool(p&q), "successive masks alternate")
        for p,q in product(g,h):
            t.require(forced(p,edges) == p, "every entry forced")
            t.require(bool(p&q) or p in diags or q in diags,
                      "consecutive disjoint masks include a diagonal")


def area_factors(t):
    """Exact rational test directions on the circle, with both orientations."""
    for i,j in product(range(-14,15),range(0,15)):
        if i == j == 0:
            continue
        c, s = F(j*j-i*i,i*i+j*j), F(2*i*j,i*i+j*j)
        den = 5+3*c
        L = 4/den
        cp, sp = (-3-5*c)/den, 4*s/den
        dcp, dsp = 16*s/den**2, 4*(5*c+3)/den**2
        t.require(F(1,2)<=L<=2 and cp*cp+sp*sp==1 and
                  cp*dsp - sp*dcp == -L, "second-neighbour angle")
        t.require(F(1,2) < 12*3/den**2 and 12*F(22,7)/den**2 < 10,
                  "second-neighbour area")
        a = (1+3*c)/4
        t.require(1-1/(2*(1+a)) == 3*(1+c)/den >= 3*s*s/16 and
                  1-a*a == 3*(1-c)*den/16 >= 3*s*s/16, "root margins")
        t.require(4*L-5 == 3*cp, "second-neighbour height")
    p0 = tiny(2048)
    for y in (-F(3,8),1-tiny(12)):
        c = (4/(1+y)-5)/3
        t.require(1-c*c >= tiny(18), "height separation")
    t.require(4*F(22,7)*p0 < tiny(10), "sine variation inside rectangle")
    t.require(40*F(22,7)+1<256, "nominal image cap")
    t.require(3*tiny(10)/8-2*p0 > tiny(12), "actual root regularity")
    t.require(tiny(24)/4 == tiny(26), "multiplicity four")
    t.require((tiny(26)/40**2-tiny(80))/2**14 > tiny(60),
              "missing pair forces three labels")
    t.require(-F(1,3)-tiny(5)-tiny(16) >= -F(3,8) and
              F(1,2)+tiny(5)+tiny(16) <= 1-tiny(12) and
              1-tiny(10)/2+tiny(16) < 1-tiny(12), "spindle heights")
    t.require(tiny(48)/128 == tiny(55) and tiny(18)/128 == tiny(25),
              "rotation probabilities")
    t.require(21*(p0**2+40*tiny(510))<tiny(55+124),
              "spindle contradiction")
    t.require(4*2+4<=16 and 4**2==16, "cap estimate")


def macro_profiles(t, extra=2200):
    m1 = b(2100)+extra
    P = 64*m1
    n0 = P+m1+20
    H = 8*(b(n0)+P+m1+1000)
    t.require(extra>2058, "minor state loss")
    t.require(H//2-b(n0)-8 >= P+m1+4 and n0-1>=P+m1+4,
              "even translate loss")
    t.require(H >= 2*m1+2*P+8, "macroscopic diagonal area")
    t.require(P//4-5 > 4*m1+92 and 188*H-6 > 4*m1+92,
              "macroscopic cap contradiction")
    t.require((m1.bit_length(),P.bit_length(),n0.bit_length(),
               H.bit_length(),(6*H).bit_length()) == (84,90,90,243,245),
              "profile input lengths")
    t.require(6*H < (1 << 252), "number of profile intervals")
    # Closed recurrence and uniform domination by 8^j * 120H.
    t.require(1+F(801,7)+2 < 120 and H>120, "closed profile envelope")
    L = H
    for j in range(1,21):
        ell = 8*(L+100*H)
        L = ell+1
        t.require(L == 8**j*H+(800*H+1)*(8**j-1)//7, "depth formula")
        t.require(ell+2*H < 2**(4*j)*H**2, "profile magnitude")
    # Passing E_2(r) to E_2(r+1) permits a factor 2^128.
    # E_3(r+1) then dominates 2^128 times the square of E_3(r).
    for r in (252,260,265,270,275,280):
        t.require((1<<r)+128 < (1<<(r+1)), "tower margins")
    t.require(4+2*249 < 1<<128 and (1<<61)*(260+122)**2 < 1<<80,
              "n star and b of row count")
    t.require(106+4*(2+65+1) < 1<<128, "log first length")
    print("profile input bits m1,P,n0,H,6H="
          f"{m1.bit_length()},{P.bit_length()},{n0.bit_length()},"
          f"{H.bit_length()},{(6*H).bit_length()} F-index=3")


def micro_profiles(t, shift=20, density_exp=6):
    # Upper envelopes use t_min=w <= p0, delta=d <=2^-128.
    # After cancelling w or d in the comparisons, the errors increase
    # with the remaining positive powers of those two variables.
    p0 = tiny(2048)
    w,d = p0,tiny(128)
    W = w*d**2
    NB, omega = tiny(90)*W**12, tiny(100)*W**9
    t.require(2**60*NB < p0**2 and NB < tiny(10)*d*d, "root displacement")
    # Multiply e_1 by M_*+1. Use M_* >= W^-4 before substitution.
    total = 1000*tiny(100)*W+tiny(80)*W**8
    t.require(total < tiny(80)*W, "total erasure")
    t.require(4*tiny(80)*W**4 + 6*tiny(100)*W < p0/64,
              "corrected odd chain")
    t.require(total+4*tiny(2200)<p0/64, "ordinary odd chain")
    t.require(tiny(80)*W**8 < F(1,2) and
              tiny(80)*W**8+tiny(2100)<p0/8, "endpoint margins")
    t.require(F(3,4)-F(1,64)>F(1,2) and
              F(1,2)*F(1,4)==F(1,8), "two labels in every interval")
    t.require(F(1,8)-tiny(80)>F(1,16), "diagonal sum")
    c,nu = d/64,tiny(shift)*d
    t.require(8*d**6/c**2 < d and 2*c < d/16, "dyadic flags")
    t.require(omega**2+64*omega+4096*NB/d < w**2*d**10, "lost image")
    t.require(2*F(22,7)*4*d**800 < d, "micro sine variation")
    t.require(4*3*4 <= 64 and 2*2*8*10 < 4096, "strips and boundaries")
    t.require(d**(density_exp-6)*d**3 < tiny(32),
              "promoted fraction slack")
    t.require((c*c*d/16-d**10)/2**14 > d**density_exp, "local cap weight")
    # t=s^8 d^800. Divide the bound on C_Q by s^2 d^188.
    t.require(density_exp==6 and d**1400+8*4 < 64, "correlation scale")
    t.require(2*(1+2**10)+1 < 2**12 and
              2*F(22,7)*nu < tiny(20), "nearby circle")
    t.require(2*nu+2**15*nu<d, "boundary drift")
    t.require(F(1,2)*F(1,2)/2 == F(1,8) and
              F(1,2)**2 == F(1,4), "two angular densities")
    t.require(1+4+4*8==37 and 4*8<256, "chord conditioning")
    t.require(37+2**(8+6+shift)*d**184 < 64, "convolution loss")
    t.require(64*(32-3)>128 and 64+4<128,
              "near invariance")
    t.require(tiny(10)/2/2/8/2**14 > tiny(32),
              "macroscopic area fraction")
    t.require(25+32*2==89, "macroscopic rotation")


def five(t):
    mask_states(t)
    area_factors(t)
    macro_profiles(t)
    micro_profiles(t)
    t.reject(lambda: macro_profiles(t,2048), "minor state loss")
    t.reject(lambda: micro_profiles(t,14), "boundary drift")
    t.reject(lambda: micro_profiles(t,20,3), "promoted fraction slack")
    t.require(10*3*tiny(20)+100*tiny(16)+5*tiny(16)/32 < F(1,32),
              "hardening threshold")
    t.require(4*tiny(5)<1, "four energy stages")
    # Simultaneous failures can meet the two budgets on disjoint
    # sets of trial indices. Check the extremal count, and the
    # reservation and depth shifts on small dyadic grids.
    for vm in (2,4,6,8):
        P = 4**vm
        for delta in (F(1,3), F(1,7), F(3,17), F(5,11)):
            trials = 1+5*P+(-(-delta.denominator//delta.numerator))
            t.require(delta*(trials-5*P)>1, "joint trial pigeonhole")
        for a in range(16,33):
            v2 = vm+1
            vstar = max(v2+1,vm+(a+6)//2)
            t.require((tiny(a)*4**(vstar-vm)/32).denominator == 1,
                      "joint trial reservations")
    t.require(64*(21*tiny(20)+tiny(10))<1, "final projected conflict")
    t.require(2*100*100*100 < 1 << 24, "scalar allowance")
    for lgx in (128,129,200,400,4096,65536):
        X = 1 << lgx
        t.require(24+lgx <= X, "two outer iterations")
        for v in (1, X, X*X):
            t.require(8*(18+3*lgx+3*v)+3 < 64*(v+X), "final depth")
            t.require(64*(v+X)+1 < 2**10*(v+X), "affine expansion")


def group_update(d, L, count):
    """Compare all group updates with the closed recurrence."""
    d0 = d
    for _ in range(count):
        b_last = d+99+L
        end = 2*b_last+120
        d = end+1
    closed = (d0+2*L+319)*(1 << count)-(2*L+319)
    if d != closed or b_last != (closed-121)//2:
        raise CheckError("group update")
    return d, b_last


def tent(t, k, K):
    # Natural entropy in this calculation.
    delta = tiny(48)
    kappa = F(9,64) if k == 7 else F(127,1024)
    upper = F(21,5) if k == 7 else F(9,2)
    threshold = F(17,128) if k == 7 else F(29,256)
    cutoff = F(35,256) if k == 7 else F(15,128)
    t.require((2+2*tiny(120))**3 < 9, "enlarged source")
    t.require(9/kappa <= 73 and 9/kappa < exp_lower(upper, 18),
              "source entropy")
    t.require(exp_lower(F(8), 18) > 1024, "tilt denominator")
    loss = (upper+9*K*8*73*delta)/((1-tiny(10))*K)
    t.require(loss < threshold, "entropy loss")
    t.require(64*tiny(60)/kappa < tiny(8), "sphere shells")
    t.require(threshold/cutoff+tiny(8)<1, "simultaneous later blocks")
    t.require(delta*(kappa-cutoff-3*tiny(10)) >= tiny(58), "local lower")
    t.require(2**22*(tiny(3*128)+3*8**3*tiny(120)) < tiny(60),
              "local projection cost")
    t.require(1/F(k)-kappa>=tiny(10), "phase gap")
    t.require(2*tiny(16)*3 < 1/F(k)-kappa, "slice triangulation")
    # Discrete analogue of the common translated-parent kernel.
    for size in (1,2,3,8,16):
        counts = {x:0 for x in range(1-size,size)}
        for offset in range(size):
            for p in range(size):
                counts[p-offset] += 1
        t.require(all(counts[x] == size-abs(x) for x in counts),
                  "difference of independent uniforms")


def cover(t):
    t.require(3*2*tiny(16) < tiny(8), "grid location")
    t.require(F(1,8)-6*tiny(16)-tiny(8) > F(3,32)
              and F(3,32)-tiny(8)>F(1,16), "grid margin")
    t.require(4**3//8 <= 2**4 and 8**3*2 <= 2**10, "tree masses")
    t.require(2**4//4+2**11<=2**16, "two-step shell constant")
    t.require(18+16+8 <= 50, "entropy upper")
    t.require(3*4<=4**2, "masked spherical cap")
    t.require(2*(1+tiny(60))+1<4, "parent containment")
    t.require(F(1,8)*F(1,4)*F(1,16**3*4)==tiny(19),
              "tent to parent factor")
    t.require(F((3*16)**2*8,16) <= 2**11, "residual projection")
    t.require(3*16**2//4 == 192
              and F(192*2**11,16**3)<=2**7, "parent residual averaging")
    t.require(tiny(23)-tiny(120-7-4) > tiny(24), "maximizing residual")
    t.require(F(120-18,2) == 51, "conditional L2 residual")
    t.require(tiny(25)-tiny(50)-tiny(51) > tiny(26), "entropy loss floor")
    t.require(F(110,32*2**30) < tiny(26), "entropy contradiction")
    t.require(72*2*tiny(100) < tiny(90), "ball totals")
    t.require(F(1,32)*F(1,8) == F(1,256), "normalization floor")
    t.require(9*12*256 < 2**16, "normalized Lipschitz bound")
    t.require(4*3**56*2**16+112 < 2**200, "radial Lipschitz bound")
    t.require(2*tiny(10)<F(1,8), "tetrahedra")
    t.require(3*4 < 4**2, "patch containment")
    # Entropy count is explicit for every dyadic origin in a small tree.
    for start in (0,1,3,7):
        for y in range(32):
            t.require(sum(4 <= (y-a-start)%16 < 12
                          for a in range(16)) == 8,
                      "uniform translated face margin")


def templates(t):
    # The 014,015,023 configuration and map to the join.
    palette = set(range(8))
    faces = ({0,1,4},{0,1,5},{0,2,3})
    cycle = ["12","34","25","13","45"]
    images = {"6":"6","7":"7","35":"34","24":"25"}
    images.update({v:v for v in cycle})
    def minimal(S):
        return all(not S<=F0 for F0 in faces)
    choices = {"".join(str(i) for i in sorted(S))
               for size in (1,2,3)
               for U in combinations(palette,size) for S in [set(U)]
               if minimal(S) and all(not minimal(S-{i}) for i in S)}
    t.require(choices == set(images), "join choices")
    for A,B in combinations(choices,2):
        if set(A).isdisjoint(B):
            x,y=images[A],images[B]
            t.require(x!=y and (min(len(x),len(y))==1 or
                       (cycle.index(x)-cycle.index(y))%5 in (1,4)),
                       "join map")
    t.require(4*56+2+4*32*56 == 7394 < 2**14, "exceptional state mass")
    t.require(tiny(100)*(2**10*56**2+2**15+32*56)<F(1,4),
              "two tests")
    t.require(3*12*tiny(20)/2 < tiny(11), "angular cell variation")
    t.require(tiny(34)+tiny(20)+F(36,1024) < 1, "strip comparison")
    t.require(5*2**15*16*tiny(160) < tiny(2), "restriction comparison")


def spatial(t, k, h, e, display=False):
    K = 32 if k == 7 else 40
    m = e+2*h+100
    A = (1 << 80)+m
    L1 = (A*A) << 30
    next_d,r = group_update(64, L1, 8*K)
    z = r
    if k == 8:
        L2 = ((r+A)**2) << 30
        _,z = group_update(next_d,L2,K)
        t.require(z >= (r+A)**2, "second phase lower")
    t.require(A**2 <= r <= (A*A << (8*K+32)), "r bounds")
    t.require(z <= (A**4 << (17*K+100)), "z upper")
    t.require(17*K+102+4*ceil_log(A)<=A and ceil_log(z+64)<=A,
              "depth logarithm")
    for q,base in [(100,A)]+([(4*r+100,r+A)] if k==8 else []):
        H = q+50+ceil_log(z+64)+2*m
        j = H+120
        t.require(H <= (5 if q==100 else 10)*base <= z, "H upper")
        t.require(j*H <= 110*base*base, "entropy overlap")
        t.require(j-7-m-4 > 24 and 6*z-H > 100, "parent errors")
    t.require(9*z-16>=8*z, "initial conflict")
    t.require(4*r+90 > 4*(m+40)+2, "small covering balls")
    v_inv = 3*(z+60)-3
    t.require(8*z-v_inv > m+10, "centre average")
    t.require(8*z-2*v_inv > m+25, "product average")
    t.require(8*z-12*(m+40)>m+1, "patch mean")
    t.require(m>h+4 and 8*z-v_inv>h+4, "merged labels")
    Q = 9*z
    bounds = (292,297,2) if k==7 else (784,789,4)
    t.require(Q <= (A**bounds[2] << bounds[0]), "log u")
    # For B=2^64 * 9 * (u/2)^4, ceil(log2 B) = 4Q+64.
    Bceil = 4*Q+64
    log_Z_upper = 41+4*Bceil+2*ceil_log(Bceil)
    t.require(ceil_log(9)==4 and Q>=100, "reflection parameters")
    t.require(log_Z_upper <= 24*Q <= (A**bounds[2] << bounds[1]),
              "reflection size")
    # The quaternion transfer has power X^53000. Its input is u/2.
    hp = 53000*max(1<<664, Q+9)
    hp_upper = max(1<<680, A**bounds[2] << (bounds[0]+16))
    t.require(53000*(Q+9)<(Q<<16) and hp <= hp_upper, "Hopf size")
    t.require(53000*109<(100<<16), "Hopf crossover")
    if display:
        t.require(k==7 and e==h and A < 1<<112, "seven fixed gap")
        t.require(24*Q < 1<<517, "reflection top argument")
        t.require(hp < 1<<680, "Hopf top argument")
        t.require(14*109 < 16*100 and 14*(Q+9) < 1<<516,
                  "squarefree top argument")
        bits = tuple(x.bit_length() for x in (A,z,Q,14*(Q+9)))
        t.require(bits==(112,509,512,516), "seven bit lengths")
        print(f"seven bits A,z,Q,14(Q+9)={bits} "
              "RF=E4(517) HP=E3(680) LH=E3(516)")


def run():
    t = Audit()
    angular_rows(t)
    propagation(t)
    t.reject(lambda: propagation(t, 1 << 13), "Taylor base")
    htri = mean_purity(t)
    transverse(t)
    t.reject(lambda: transverse(t,222), "smoothed row error")
    t.reject(lambda: transverse(t,224,280), "same predicted label")
    h4 = shorter(t)
    t.reject(lambda: shorter(t,80), "binary test threshold")
    five(t)
    tent(t, 7, 32)
    tent(t, 8, 40)
    t.reject(lambda: tent(t,7,31), "entropy loss")
    t.reject(lambda: tent(t,8,39), "entropy loss")
    cover(t)
    templates(t)
    spatial(t,7,h4,h4,True)
    for k in (7,8):
        for h,e in ((10,10),(10,11),(99,2**128),(h4,h4),
                    (h4,htri+2),(h4,1<<65536)):
            spatial(t,k,h,e)
    print(f"PASS checks={t.count} negative-controls={t.rejections}")


if __name__ == "__main__":
    run()
