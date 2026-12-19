"""Integer checks for the GI resource argument. Run with Python 3.10 or newer.

These are finite regression tests of the estimates and two failure examples.
The universal arguments are in the paper. No repository sources are run.
"""

from math import comb, factorial


def require(claim, case):
    if not claim:
        raise ValueError(case)


def L(x):
    return (x + 1).bit_length()


def u(x):
    return x.bit_length() - 1


def log_table(a, b, top):
    # The entry for x>=1 is the largest j with a^j <= x b^j.
    r, s, j, values = 1, 1, 0, [0]
    for x in range(1, top + 1):
        while r * a <= x * s * b:
            r, s, j = r * a, s * b, j + 1
        require(r <= x * s and x * s * b < r * a, (a, b, x, j))
        values.append(j)
    return values


def iroot(x, d):
    lo, hi = 0, 1 << ((x.bit_length() + d - 1) // d)
    while lo + 1 < hi:
        t = (lo + hi) // 2
        if t**d <= x:
            lo = t
        else:
            hi = t
    require(lo**d <= x < (lo + 1)**d, (x, d, lo))
    return lo


def valuation(x, p):
    v = 0
    while x % p == 0:
        x, v = x // p, v + 1
    return v


def check_losses():
    top = 65536
    A, H = log_table(4, 3, top), log_table(10, 9, top)
    missed_s, missed_q = [], []
    for s in range(2, top + 1):
        t = 3 * s // 4
        require(A[s] >= A[t] + 1 and A[s] <= 3 * L(s), ("domain", s))
        if u(t) == u(s):
            missed_s.append(s)
    for q in range(2065, top + 1):
        t = 9 * q // 10
        require(H[q] >= H[t] + 1 and H[q] <= 7 * L(q), ("cap", q))
        if u(q) == u(t):
            missed_q.append(q)
    require(missed_s and missed_q, "dyadic failure cases")
    print(f"Domain drops {top-1}, dyadic misses {len(missed_s)}, first {missed_s[0]}")
    print(f"Cap drops {top-2064}, dyadic misses {len(missed_q)}, first {missed_q[0]}")

    # Each new factor is charged at the largest admissible cap.
    def rho(x):
        return max(0, 2 * u(x) - 1)

    def moment(d, c):
        return u(d) * H[max(2, c)]

    checks = 0
    for d in range(2, 129):
        for a in range(1, d + 1):
            for b in range(1, d // a + 1):
                delta = rho(d) - rho(a) - rho(b)
                require(delta >= int(a > 1 and b > 1), ("rank", d, a, b))
                for c in range(d + 1):
                    ca, cb = min(a, c), min(b, c)
                    require(moment(a, ca) + moment(b, cb) <= moment(d, c),
                            ("moment", d, a, b, c))
                    require(delta or (a > 1) * ca + (b > 1) * cb <= c,
                            ("cap sum", d, a, b, c))
                    checks += 1
    # With equal caps >=2 the real moment compares the products of ratios.
    require(7**2 > 2**5 and 2 * rho(7) > 5 * rho(2)
            and 2 * moment(7, 2) < 5 * moment(2, 2), "weak moment example")
    require(8 * 9**3 > 8**2 * 9**2
            and moment(8, 2) + moment(9, 8) == 75
            and moment(8, 4) + moment(9, 4) == 78, "same ratios example")
    print(f"Binary splits with all old caps {checks}, both weak moment counterexamples confirmed")


def check_phase():
    require(factorial(2064) <= 2**24768 < 2**24953, "bounded enumeration")
    cases = 0
    for k in [*range(128, 257), 511, 512, 513, 1024]:
        for t in range(-3, 4):
            N = 2**k + t
            if N <= 2**128:
                continue
            b, z, M = iroot(N, 5), iroot(N**2, 5), 1 + iroot(N**9 - 1, 10)
            require(b >= 2**25 and z >= b**2 and N < 32 * b**5, ("power", k, t))
            require(L(N) <= 6 + 5 * b and z >= 24 * L(N) + 5 and z > 2064,
                    ("support", k, t))
            require(comb(z, 3) > N and comb(z, 2)**5 > N**3, ("binomial", k, t))
            require(M < N and 20 * L(M) <= 19 * L(N), ("next phase", k, t))
            cases += 1
    print(f"Large phase boundaries {cases}")
    for j in range(1, 65537):
        require(100000 * j - 16 >= 72000 * j + 4, ("branch", j))
        c = 16 * (j + 1)
        require(400 * (j + 1) + 361 * c <= 400 * c, ("phase induction", j))
    for r in range(2, 513):
        # Smallest L allowed by 2^r <= d <= N is r+1.
        l = r + 1
        require(2**r * factorial(r) <= 2**(r * (l + 1)), ("product", r))
        require(r * (l + 1) <= 72000 * (r - 1) * l, ("product loss", r))
    print("Exponent comparisons 65536, product lengths 511")


def check_affine():
    checks = 0
    for k in range(64, 65537):
        require(6 * (k // 5) >= k, ("alternating", k))
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        for a in [3, 5]:
            if a == p:
                continue
            e = next(i for i in range(1, a) if pow(p, i, a) == 1)
            actual = 0
            for d in range(1, 65):
                actual += valuation(p**d - 1, a)
                t = d // e
                estimate = t * valuation(p**e - 1, a) + valuation(factorial(t), a)
                require(actual == estimate <= 2 * u(p**d), ("affine", p, a, d))
                checks += 1
    print(f"Alternating degrees {65537-64}, affine valuations {checks}")


if __name__ == "__main__":
    check_losses()
    check_phase()
    check_affine()
