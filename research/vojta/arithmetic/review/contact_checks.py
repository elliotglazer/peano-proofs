"""Adversarial local fixtures for the marked-line proof.

Python standard library only. All arithmetic in the fixtures is exact.
The examples test local algebra, without the obstruction's size hypotheses.
"""

from functools import lru_cache
from itertools import product
from math import comb, gcd, prod


def require(truth, name):
    if not truth:
        raise AssertionError(name)


# Sparse dictionaries of exponent tuples. An optional predicate discards
# monomials in a monomial ideal during multiplication.
def scale(a, k, p):
    return {x: k * y % p for x, y in a.items() if k * y % p}


def add(p, *args):
    out = {}
    for a in args:
        for x, y in a.items():
            out[x] = (out.get(x, 0) + y) % p
    return {x: y for x, y in out.items() if y}


def multiply(a, b, p, admit=None):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            k = tuple(u + v for u, v in zip(i, j))
            if admit is None or admit(k):
                out[k] = (out.get(k, 0) + x*y) % p
    return {i: c for i, c in out.items() if c}


def powers(a, n, unit, p, admit=None):
    result = [unit]
    for _ in range(n):
        result.append(multiply(result[-1], a, p, admit))
    return result


def carry_coeff(p, i):
    return -(comb(p, i) // p) % p


def lower_scale(p):
    # Input length 3, followed by the two-slot calculation after removal.
    # Variables U0, U1, D0, D1, with D0**p and D1**p both zero.
    keep = lambda k: max(k[2:]) < p
    one = {(0, 0, 0, 0): 1}
    tr0 = {(1, 0, 0, 0): 1, (0, 0, 1, 0): 1}
    tr1 = {(0, 1, 0, 0): 1, (0, 0, 0, 1): 1}
    with_carry = dict(tr1)
    for i in range(1, p):
        with_carry[p-i, 0, i, 0] = carry_coeff(p, i)
    keys = [(i, j) for j in range(p) for i in range(p)]
    wt = lambda k: k[0] + p*k[1]
    n = len(keys)
    unit = {(0, 0): 1}

    def expansion(second):
        a = powers(tr0, p-1, one, p, keep)
        b = powers(second, p-1, one, p, keep)
        B = [[{} for _ in keys] for _ in keys]
        for col, (i, j) in enumerate(keys):
            for (u, v, r, s), c in multiply(a[i], b[j], p, keep).items():
                B[keys.index((r, s))][col][u, v] = c
        return B

    def times(A, B):
        return [[add(p, *(multiply(A[i][k], B[k][j], p) for k in range(n)))
                 for j in range(n)] for i in range(n)]

    def solve(B):
        A = [[{} for _ in keys] for _ in keys]
        for i in reversed(range(n)):
            require(B[i][i] == unit and not any(B[i][:i]), "unitriangular basis")
            A[i][i] = unit
            for j in range(i+1, n):
                A[i][j] = scale(add(p, *(multiply(B[i][k], A[k][j], p)
                                       for k in range(i+1, j+1))), -1, p)
        return A

    B = expansion(with_carry)
    A = solve(B)
    identity = [[unit if i == j else {} for j in range(n)] for i in range(n)]
    require(times(A, B) == identity and times(B, A) == identity, "basis inverse")
    for matrix in (B, A):
        for i, row in enumerate(matrix):
            for j, element in enumerate(row):
                require(all(wt(u) == wt(keys[j]) - wt(keys[i]) for u in element),
                        "weight of change of basis entry")
    naive = solve(expansion(tr1))
    require(times(naive, B) != identity, "ordinary instead of Witt translation")
    require(sum(keys[-1]) >= p and wt(keys[-1]) == p*p - 1, "missing mixed top")
    require(B[-1][-1] == unit, "missing top if truncated by total degree")
    print("AC-X1  p=%d  %dx%d basis and inverse exact, wrong carry and cutoff rejected"
          % (p, n, n))


# Exact coefficient arithmetic for the last part of the proof.
P, T, J, J0 = 13, 12, 2, 1
# Here rho=1/5, so J=floor(rho*T), floor(2*rho*T)=4.
WEIGHT = T*P // 5
ONE = {(0, 0): 1}


def keep_jet(k):
    return k[0] + P*k[1] <= WEIGHT


def times_jet(a, b):
    return multiply(a, b, P, keep_jet)


def evaluate2(f, x, y, truncate):
    keep = keep_jet if truncate else None
    px = powers(x, max([i for i, j in f] or [0]), ONE, P, keep)
    py = powers(y, max([j for i, j in f] or [0]), ONE, P, keep)
    return add(P, *(scale(multiply(px[i], py[j], P, keep), c, P)
                    for (i, j), c in f.items()))


def translate_witt(n):
    a, b = n % P, ((n - n**P) // P) % P
    base = add(P, {(1, 0): 1}, scale(ONE, a, P))
    high = add(P, {(0, 1): 1}, scale(ONE, b, P),
               {(i, 0): carry_coeff(P, i) * pow(a, P-i, P)
                for i in range(1, P)})
    return base, high


def split_ordinary(phi, h, cutoff):
    # Separate a monomial Z_0^i Z_1^j into Z_0^r Z_1^j U^a.
    # The result maps ordinary Z' exponents to coefficients in Z_0,Z_1.
    # Division by h_b=Z'**h occurs only after expanding the retained terms.
    out = {}
    for (i, j), c in phi.items():
        a, r = divmod(i, P)
        require(h == 0 or a >= T, "restored factor m_0(U)^T")
        for k in range(min(a, cutoff)+1):
            for d in range(k+1):
                col = a-d-h
                require(col >= 0, "polynomial quotient in ordinary variable")
                x = c * comb(a, k) * comb(k, d) * (-1)**(k-d)
                out[col] = add(P, out.get(col, {}), {(r+P*d, j): x})
    return {k: v for k, v in out.items() if v}


def ordinary_taylor(j, n, r):
    return 0 if r > j else comb(j, r) * n**(j-r)


def pair(polynomial, h, center):
    # Multiply the row of ordinary coefficients by all columns at the label.
    return [add(P, *(scale(coef, ordinary_taylor(j+h, center, r), P)
                     for j, coef in polynomial.items())) for r in range(J+1)]


@lru_cache(None)
def monomial_jet(center, a, b):
    if a == b == 0:
        return ONE
    x, y = translate_witt(center)
    if a:
        return times_jet(x, monomial_jet(center, a-1, b))
    return times_jet(y, monomial_jet(center, 0, b-1))


def local_coeffs(polynomial, center):
    return {i: add(P, *(scale(monomial_jet(center, a, b), c, P)
                        for (a, b), c in coef.items()))
            for i, coef in polynomial.items()}


def certificate():
    # F_b=U(1+Z_1), F_a=F_b+(Z_0^p-Z_0)^7.
    # Integer labels map to W_2(F_p). The added term has index at least 7.
    fa_minus_fb = powers({(P, 0): 1, (1, 0): -1}, 7, ONE, P)[-1]
    fb = {(P, 0): 1, (P, 1): 1}
    fa = add(P, fb, fa_minus_fb)
    a = powers(fa, T, ONE, P)
    delta = powers(scale(fa_minus_fb, -1, P), 2*T//5, ONE, P)
    phi_a = add(P, *(scale(multiply(a[T-j], delta[j], P), comb(T, j), P)
                     for j in range(len(delta))))
    phi_b = powers(fb, T, ONE, P)[-1]
    require(phi_a != phi_b, "nonidentical representatives")
    h = T-2*J
    ratios = [split_ordinary(phi_a, 0, 2*J), split_ordinary(phi_b, h, 2*J)]
    target = 1
    x, y = translate_witt(target)
    omega = evaluate2(phi_b, x, y, True)
    require(omega[0, 0] == 1, "unit at target")
    # A finite geometric series for the inverse of the target jet.
    inv = add(P, *powers(add(P, ONE, scale(omega, -1, P)), WEIGHT,
                         ONE, P, keep_jet))
    require(times_jet(inv, omega) == ONE, "target inverse")
    short = split_ordinary(phi_b, h, 2*J-1)
    correct_jet = [omega, {}, {}]
    require(pair(local_coeffs(short, target), h, target) != correct_jet,
            "omission of bidegree (J,J) should fail")

    # Translate the inverse to a polynomial V_0(Z), using the Witt inverse
    # of the target, then form every formal coefficient row G.
    neg_x, neg_y = translate_witt(-target)
    back = evaluate2(inv, neg_x, neg_y, False)
    require(evaluate2(back, x, y, True) == inv, "Witt translate back")

    def formal_row(polynomial, alpha):
        row = {}
        for j, coefficient in polynomial.items():
            w = multiply(back, coefficient, P)
            for i in range(alpha+1):
                c = comb(alpha, i) * (-target)**(alpha-i)
                row[i+j] = add(P, row.get(i+j, {}), scale(w, c, P))
        return row

    G = [[formal_row(q, alpha) for q in ratios] for alpha in range(J0+1)]
    # Values are checked as full jets, including positive-slot coefficients.
    retained = 0
    zero_helpers = 0
    sign_errors = 0
    without_extra = 0
    for ell in [None, 2, 3, 5, 7, 11, 17]:
        center = target if ell is None else target + ell**2
        x, y = translate_witt(center)
        omega_here = evaluate2(phi_b, x, y, True)
        require(evaluate2(phi_a, x, y, True) == omega_here, "amplification")
        for q, hblock in zip(ratios, [0, h]):
            require(pair(local_coeffs(q, center), hblock, center)
                    == [omega_here, {}, {}], "full product jet restored")
        if not omega_here:
            zero_helpers += 1
        for alpha in range(J0+1):
            a_row = pair(local_coeffs(G[alpha][0], center), 0, center)
            b_row = pair(local_coeffs(G[alpha][1], center), h, center)
            require(a_row == b_row, "equality on every Taylor column")
            if ell is None:
                require(a_row == [ONE if i == alpha else {} for i in range(J+1)],
                        "target left inverse")
                continue
            precision = ell**4
            for i in range(J0+1):
                coeff = [ordinary_taylor(r, target-center, i) % precision
                         for r in range(J+1)]
                def contract(row):
                    return add(P, *(scale(u, v, P) for u, v in zip(row, coeff)))
                require(contract(a_row) == contract(b_row), "G D_ell on full jet")
                retained += 1
                if add(P, contract(a_row), contract(b_row)):
                    sign_errors += 1
                for q, hblock in zip(G[alpha], [0, h]):
                    for j in q:
                        lhs = ordinary_taylor(j+hblock, target, i)
                        summands = [c * ordinary_taylor(j+hblock, center, r)
                                    for r, c in enumerate(coeff)]
                        require((sum(summands) - lhs) % precision == 0,
                                "integer simulation congruence")
                        if (sum(summands[:J0+1]) - lhs) % precision:
                            without_extra += 1
    require(zero_helpers > 0, "fixture with nonunit helper")
    require(sign_errors > 0 and without_extra > 0, "wrong sign or short matrix")
    print("AC-X2  common formal G, %d target rows, %d helper jet entries"
          % (J0+1, retained))
    print("       %d zero helper jets, %d wrong-sign failures, %d missing-column failures"
          % (zero_helpers, sign_errors, without_extra))
    print("       truncation through 2J-1 rejected")


def egcd(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a % b
        x, u = u, x - q*u
        y, v = v, y - q*v
    return a, x, y


def bezout(values):
    g, coefficients = values[0], [1]
    for value in values[1:]:
        g, x, y = egcd(g, value)
        coefficients = [x*c for c in coefficients] + [y]
    require(g == 1 and sum(c*x for c, x in zip(coefficients, values)) == 1,
            "exact Bezout identity")
    return coefficients


def digits(x, theta):
    q, sign = abs(x), (-1 if x < 0 else 1)
    out = []
    while q or not out:
        q, d = divmod(q, theta)
        out.append(sign*d)
    return out


def lift(ell, s, theta, g):
    require(all(gcd(ell, x) == 1 for x in g), "unit divisors")
    require(all(gcd(x, y) == 1 for i, x in enumerate(g) for y in g[:i]),
            "pairwise coprime initial divisors")
    n, r, E, K, M, D = 4, 2, 2, 3, 2, 2
    b = [2, 2, 1, 0]
    B = sum(b)
    W = ell**s
    patterns = [(4, 1), (3, 0), (0, 2), (1, 3)]
    forms = [(1, 1), (1, -1), (-1, 2), (2, 1)]
    beta = [k for k in product(range(D+1), repeat=4) if sum(k) <= D]

    def monomial(x, k):
        return prod(t**power for t, power in zip(x, k))

    def complementary(factors):
        A = [x**e for x, e in zip(factors, b)]
        return [prod(A)//y for y in A]

    def quotients(x, factors):
        out = []
        for j, exponents in enumerate(patterns):
            for i, exponent in enumerate(exponents):
                a, c = forms[(j+i) % len(forms)]
                q, rem = divmod(a*x[2*i] + c*x[2*i+1], factors[j]**exponent)
                require(rem == 0, "exact divisibility of every marked form")
                out.append(q)
        return out

    def row(x, t, u, w):
        return [u*monomial(x, k) + t**(K*M)*c for k, c in zip(beta, w)]

    # Repeated entries have different positions. The row data test
    # lifting a recorded equation, without imposing a shortness condition.
    x = [2*prod(g)**(2*E), 3*prod(g)**(2*E), 2*prod(g)**(2*E), -5*prod(g)**(2*E)]
    u = theta**(K*M) - 1
    w = [(-1)**i * i for i in range(len(beta))]
    y, q = quotients(x, g), bezout(complementary(g))
    old = g + x + y + q + [u] + w + row(x, theta, u, w)
    gh = []
    for a in g:
        A = prod(gh)
        value = 1 + A*((a-1)*pow(A, -1, W) % W)
        require(1 <= value <= A*W and gcd(value, A) == 1 and (value-a) % W == 0,
                "successive lift of divisor")
        gh.append(value)
    G = 2**n*s
    X = s + 2*E*G
    require(prod(gh) <= ell**G, "product size")
    mult = prod(gh)**(2*E)
    xh = [mult*(a*pow(mult, -1, W) % W) for a in x]
    yh = quotients(xh, gh)
    require(max(map(abs, xh)) <= ell**X and max(map(abs, yh)) <= ell**(X+2),
            "coordinate and quotient sizes")
    comps = complementary(gh)
    coeffs = bezout(comps)
    q0 = [a % W for a in q]
    err = 1 - sum(a*c for a, c in zip(q0, comps))
    require(err % W == 0, "Bezout defect has the right residue")
    qh = [a + err*c for a, c in zip(q0, coeffs)]
    require(sum(a*c for a, c in zip(qh, comps)) == 1, "new Bezout equality")
    require(max(map(abs, qh)) <= ell**((n+1)*B*G+s+n+1), "Bezout size")
    th, uh, wh = theta % W, u % W, [c % W for c in w]
    vh = row(xh, th, uh, wh)
    require(max(map(abs, vh)) <= ell**(1+s+max(D*X, K*M*s)), "row size")
    new = gh + xh + yh + qh + [uh] + wh + vh
    require(len(old) == len(new) and all((a-c) % W == 0 for a, c in zip(old, new)),
            "all simultaneous residues")
    width = max(len(digits(a, theta)) for a in old)
    L = width*(s+1)+max(G, X+2, (n+1)*B*G+s+n+1, 1+s+D*X+K*M*s)
    changed = 0
    for a, c in zip(old, new):
        z = digits(a, theta)
        zh = [d % W for d in z]
        difference = c - sum(d*th**j for j, d in enumerate(zh))
        changed += (difference != 0)
        zh[0] += difference
        require(all((i-j) % W == 0 for i, j in zip(z, zh)), "digit residue")
        require(sum(d*th**j for j, d in enumerate(zh)) == c, "exact new entry")
        require(max(map(abs, zh)) <= ell**L, "digit size")
    require(changed > 0, "unit digit correction needed")
    small = [value % W for value in g]
    common = gcd(*complementary(small))
    print("AC-X3  ell=%d  theta residue %d, %d positions, %d changed unit digits"
          % (ell, th, len(old), changed))
    return common > 1, err != 0


if __name__ == "__main__":
    for prime in (2, 3, 5):
        lower_scale(prime)
    certificate()
    flags = [lift(*case) for case in ((2, 2, 12, [3, 7, 11, 17]),
                                      (5, 2, 50, [2, 27, 77, 101]),
                                      (2, 2, 7, [5, 13, 17, 29]))]
    require(any(u for u, v in flags), "naive divisor residues can lose gcd one")
    require(any(v for u, v in flags), "naive coefficient residues can miss equality")
    print("       naive divisor and coefficient lifts rejected")
