"""PS-T03. Exact examples of the finite budgets and the binary tail estimate."""
from fractions import Fraction
from math import comb, factorial, isqrt


def check(value, detail):
    if not value:
        raise ValueError(detail)


def ceil_root(a, h):
    lo = 0
    hi = 1 << ((a.bit_length() + h-1)//h)
    while hi-lo > 1:
        b = (hi+lo)//2
        if b**h < a:
            lo = b
        else:
            hi = b
    return hi


def degree(r):
    return r//2 - (1+isqrt(2*r*(r-1).bit_length()-1))


def budgets():
    checks = 0
    for d in (2, 3, 4, 5, 7, 12):
        for j in (96, 192, 512):
            for n in (2**j, 2**(j-1)+1):
                threshold = 3*factorial(d)*j
                K = ceil_root(threshold, d-1)
                check((K-1)**(d-1) < threshold <= K**(d-1), "least K")
                for den in (16, 65536):
                    D = 16 * den  # reciprocal delta
                    k = (2*K*D-1).bit_length()
                    L = 16*K*K*D*D+1
                    check(2**(k-1) < 2*K*D <= 2**k, "selector exponent")
                    check(k*L <= n and 2*D <= 2**j-1, "loops and reading")
                    check(8*K*K*D*D <= L-K+1, "pivotal bound")
                    for N in (comb(n+d-1, d), n**d):
                        T = N >> (k+1)
                        check(2*(k*L+2**k*d*n**(d-1)) <= N, "class bound")
                        check(N-K**d > n+1+2*D.bit_length(), "balance")
                        check(3*degree(T) >= T and (T << (k+3)) >= 3*N, "fraction")
                        check(degree(T)*512*den*factorial(d)*K >= n**d, "main degree")
                        if d == 2:
                            check(degree(T)*6144*den*j >= n*n, "square degree")
                        for r in (T, N//n):
                            # At tolerance delta/2 reserve half the exponential for
                            # each of the terms Z and 2^(r+1)/r^3 in the logarithm.
                            check(2*r >= r+(66*D).bit_length(), "log q")
                            check(r >= (256*D*D*(10+2*n+N)).bit_length(), "prefactor")
                            check(r**3 > 512*D*D, "binomial contribution")
                        checks += 1
    print("symbolic size profiles=%d, loop, load, balance and degree checks passed" % checks)


def tail():
    for r in (128, 255, 256, 511, 512, 1023, 1024, 2048, 4096):
        m = degree(r)
        R = sum(comb(r, i) for i in range(m+1))
        check(R*r**4 <= 1 << r, "half-tail")
        # At the median there are too many coefficients for this net bound.
        median = R + sum(comb(r, i) for i in range(m+1, r//2+1))
        check(2*median >= 1 << r and median*(r-1) > 1 << r, "median control")
        print("r=%d m=%d log2(R) floor=%d, median control separated"
              % (r, m, R.bit_length()-1))


def rebalance():
    # Count all intersection sizes, for every type of eligibility pattern.
    cases = 0
    for a in range(1, 18):
        for flips in range(a+1):
            for hits in range(a+1):
                law = [comb(hits, z)*comb(a-hits, flips-z)
                       for z in range(min(hits, flips)+1)]
                m = Fraction(sum(i*w for i, w in enumerate(law)), comb(a, flips))
                v = Fraction(sum(i*i*w for i, w in enumerate(law)), comb(a, flips))-m*m
                p = Fraction(flips, a)
                check(m == hits*p and v <= hits*p*(1-p), "without replacement")
                cases += 1
    print("hypergeometric cases=%d, no positive covariance" % cases)


if __name__ == "__main__":
    budgets()
    tail()
    rebalance()
