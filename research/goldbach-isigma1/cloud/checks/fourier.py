"""TG-C09 and TG-C10. Exact arithmetic cross-checks for large.tex.

Run python3 -I -B checks/fourier.py in the cloud directory.
Only integer and rational arithmetic is used. The finite test families are
examples, not replacements for the variable-index arguments in the paper.
"""

from fractions import Fraction as F
from math import gcd, isqrt


def require(test, label):
    if not test:
        raise AssertionError(label)


def expect_failure(check, label):
    try:
        check()
    except AssertionError:
        return 1
    raise AssertionError("negative case accepted: " + label)


def unit_interval_budget(p, d, gamma=F("1.045")):
    return gamma * p * d + 580 * p**2 / 32768 + 7 * p / 10**5


def large_estimates():
    # Hypotheses for this module, not proved by this program.
    pi_lo, pi_hi = F("3.14159"), F("3.14160")
    e_lo, e_hi = F("2.71828"), F("2.71829")
    n0 = 132000000000000
    a = F("32.5")
    sigma = F(".098")
    checks = []

    def verify(label, predicate):
        require(predicate, label)
        checks.append(label)

    verify("cf:tails/phase", 4 * pi_hi < 13)
    verify("cf:wave/twist", F("3.55")**3 < F("2.7")**4)
    verify("cf:wave/divisor", F(1, 2) + F(4, 3 * 31) < F(".55"))
    verify("cf:wave/prime", F(".55") * F(3, 2) * F(32, 31) < F(".87"))
    verify("cf:wave/total", F("5.25") + 2 * F(".87") < 7)
    verify("cf:log/scale", e_hi < F("2.719") and F("2.719")**65 < n0**2)
    verify("cf:log/quarter", F("1.284")**4 < e_lo)
    verify("cf:log/tangent", a**4 < sigma * e_lo**16 * F("1.284"))
    verify("cf:log/slope", 4 / a < F(1, 2))
    verify("cf:log/L2", sigma / a**2 < F("0.0001"))
    verify("cf:log/L", sigma / a**3 < F("0.00001"))
    verify("cf:log/sqrt", n0 > 10**14 and n0 > 2 * (8 * 10**6)**2)
    verify("cf:budgets/logX", F(1, 2) + (F(4, 3) + 4)/a < F(".665"))
    verify("cf:budgets/logmajor", 6*a**2 < F("2.7")**9 and 13/a == F(".4"))
    verify("cf:budgets/p1", F("2.45")**2 > 6 and F("2.45")*sigma/a < F(".00739"))
    for p, x in [(".1", ".1"), (".59", "3.55")]:
        verify("cf:budgets/p" + p, F(p)**2 >= sigma*F(x))
    verify("cf:budgets/lower cube", a**3 > 32768)
    for p, d, target in [(".00739", ".4", ".003091"),
                         (".1", ".665", ".07"), (".59", ".665", ".42")]:
        upper = unit_interval_budget(F(p), F(d))
        verify("cf:budgets/error" + target, upper < F(target))
        print("normalized error < " + target, "using", upper)
    sqrt_t = 8 * 10**6
    verify("cf:energy/mass", F("4.18")/sqrt_t + F(580, sqrt_t**2)
           + 7*F(".0002")/10**7 < F(".001"))
    verify("cf:energy/point", F(".14")*e_lo**2 > 1)
    verify("cf:energy/total", F("1.001")*(F(1, 2) + F(".14")/a) < F(".505"))
    k, q = F("1.005"), F("1.02")
    verify("cf:arcs/K", 1 + F(1, 16)/a < k)
    verify("cf:arcs/Q", k**2 + 1/a**2 < q)
    verify("cf:arcs/disjoint", 4*k*q**2*sigma/10**5 < 1)
    verify("cf:arcs/length", 4*k*q < F("4.2"))
    verify("cf:totient", F(4, 5)**4 * 5 >= 1 and 8*F(27, 16) < 16)
    verify("cf:minor/Dirichlet", F("2.5")**2 + (2*pi_hi/F("2.5"))**2 < F("3.55")**2)
    verify("cf:minor/low", 4 < F(".36")**2*a and 1 < 4 * pi_lo * F(".36"))
    verify("cf:minor/high", 200 * F(".0001") < F(".1") and 200**3*a**2 > 200**4)
    verify("cf:minor/both", F(".36")+F(".07") == F(".01")+F(".42") == F(".43"))
    verify("cf:minor/total", F(".43")*F(".505") == F(".21715"))
    core = F(3, 4)*F(15, 16)*F(35, 36)
    tail = F(1, 10**2)+F(1, 12**2)+F(1, 16**2)+F(1, 32)
    verify("cf:singular", a**2>210 and core == F(".68359375")
           and tail < F(".053") and core-tail > F(".63"))
    verify("cf:replace/quarter", F("2.02")**4 > 16*q)
    verify("cf:replace/X", F("5.70")**2 < a
           and q + 4*pi_hi*k*F("2.02")/F("5.70") < 6)
    verify("cf:replace/denominator", 6*F(".0001") < F(".5") and e_hi < 3)
    verify("cf:replace/budget", F(".003091")+F(2,10**12) < F(".0031"))
    verify("cf:replace/cubic", F("4.5")*F(".0031")*F(".505")
           + F("2.5")*F(".0031")**3*F("4.2") < F(".0071"))
    verify("cf:model/delta", 2*k/10**12 < F(".1"))
    verify("cf:model/sine-center", 1-F(1,2*n0) > F(".99")
           and 2*F(".99")*pi_lo*(1-pi_hi**2/600)>6)
    verify("cf:model/sine-edge", 1-pi_hi**2/24 > F(".5")
           and 2*F(".99")*pi_lo*F(".1")*F(".5")>F(".25"))
    verify("cf:model/cost", q/864+64*q/10**24 < F(".0012"))
    verify("cf:model/value", F(".63")/e_hi - F(".0012") > F(".2305"))
    verify("cf:large/powers", 3*F(".505")*sigma/a**2 < F(".00015"))
    margin = F(".2305")-F(".0071")-F(".21715")-F(".00015")
    verify("cf:large/margin", margin>F(".006"))
    print(len(checks), "scalar groups, surviving normalized lower bound", margin)
    # Using the rougher principal term error at 1.046 would exceed the
    # stated first comparison, even though this alone says nothing about
    # the solvability of the theorem with changed comparison constants.
    errors = [
        (unit_interval_budget(F(".00739"), F(".4"), F("1.046")) < F(".003091"),
         "increased kernel constant"),
        (F(".36")+F(".42") <= F(".43"), "combined worst allowances"),
        (F(".63")/e_hi - F(".0013") > F(".2305"), "excess model loss"),
        (F(".43")*F(".52") < F(".2305")-F(".0071")-F(".00015"),
         "weaker second moment"),
    ]
    return sum(expect_failure(lambda: require(cond,label), label) for cond,label in errors)


def primes_of(n):
    factors = []
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors.append(p)
            n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def reduce_polynomial(a, b):
    """Long division over Z by a monic polynomial, constant term first."""
    require(b[-1] == 1, "nonmonic denominator")
    r = list(a)
    d = len(b)-1
    q = [0]*max(0, len(r)-d)
    for j in reversed(range(len(q))):
        scale = r[j+d]
        if scale:
            q[j] = scale
            for h,x in enumerate(b):
                r[j+h] -= scale*x
    return q,r[:d]


def cyclotomic_table(qmax):
    polynomials = {1:[-1,1]}
    for q in range(2,qmax+1):
        f = [-1]+[0]*(q-1)+[1]
        for d in range(1,q):
            if q % d == 0:
                f,r = reduce_polynomial(f, polynomials[d])
                require(not any(r), "cyclotomic division")
        polynomials[q] = f
    return polynomials


def literal_coefficient(q, n, poly):
    residues = [0]*q
    for b in range(q):
        if gcd(b,q) == 1:
            residues[(-n*b)%q] += 1
    _,remainder = reduce_polynomial(residues,poly)
    require(not any(remainder[1:]), "Ramanujan value has imaginary part")
    factors = primes_of(q)
    mu = 0 if len(set(factors))<len(factors) else (-1)**len(factors)
    return F(mu**3 * remainder[0],sum(residues)**3)


def factor_coefficient(q,n):
    factors = primes_of(q)
    if len(set(factors))<len(factors):
        return F(0)
    answer = F(1)
    for p in factors:
        answer *= -F(1,(p-1)**2) if n%p == 0 else F(1,(p-1)**3)
    return answer


def singular_cases():
    poly = cyclotomic_table(214)
    trials = 0
    for n in [1,2,3,5,9,15,21,35,105,315,2310,15015,255255]:
        value = F(0)
        for q in range(1,215):
            direct = literal_coefficient(q,n,poly[q])
            require(direct == factor_coefficient(q,n), "literal coefficient mismatch")
            value += direct
            trials += 1
            if q >= 210 and n%2:
                require(value>F("1.26"), "small truncated sum")
    print(trials, "coefficients reduced modulo cyclotomic polynomials")
    # Recurrence through every subset of 3,5,7,11,13,17,19 and all
    # assignments on each subset. Test neighboring products explicitly.
    ps = [3,5,7,11,13,17,19]
    trials = 0
    for m in range(1<<len(ps)):
        selected = [p for j,p in enumerate(ps) if m>>j&1]
        rows = []
        for mask in range(1<<len(selected)):
            products = [(1,F(1))]
            for j,p in enumerate(selected):
                x = F(1,(p-1)**3) if mask>>j&1 else -F(1,(p-1)**2)
                products.extend([(u*p,y*x) for u,y in products])
            value = F(0)
            row = [value]
            for y,c in sorted(products):
                value += c
                row.append(value)
                require(value>=F(1,2), "nonempty subset contribution")
                if mask == 0:
                    require(value <= 1, "all-negative summation")
                trials += 1
            for j in range(len(selected)):
                if mask>>j&1:
                    require(all(a>=b for a,b in zip(row,rows[mask^(1<<j)])),
                            "partial sum lost monotonicity")
            rows.append(row)
    print(trials, "subset partial sums at all product changes")
    cases = [(1,1,F(0)),(2,2,F(1)),(3,3,F(1,4)),(9,1,F(1,8))]
    negatives = 0
    for q,n,wrong in cases:
        negatives += expect_failure(
            lambda: require(literal_coefficient(q,n,poly[q]) == wrong,
                            "coefficient mutation"), f"q={q}, n={n}")
    return negatives


def circle_cases():
    trials = 0
    examples = set()
    for m in range(1,44):
        for d in [1,2,7,12,19,30,67]:
            for u in range(d):
                alpha = F(u,d)
                # Break ties at residue 0 by keeping index 0 first and
                # putting the largest remaining index second. This gives
                # a nontrivial reduction test when m >= 2*den(alpha).
                xs = sorted((((j*alpha)%1,j) for j in range(m+1)),
                            key=lambda item: (item[0], -item[1] if item[1] else -m-1))
                gaps = [(y-x,i,j,False) for (x,i),(y,j) in zip(xs,xs[1:])]
                gaps.append((xs[0][0]+1-xs[-1][0],xs[-1][1],xs[0][1],True))
                gap,i,j,wrap = min(gaps)
                beta = gap/(j-i)
                center = alpha-beta
                q = center.denominator
                require(q <= m and q*abs(beta) <= F(1,m+1), "rational approximation")
                trials += 1
                if gap == 0:
                    examples.add("exact")
                if wrap:
                    examples.add("wrap")
                if q < abs(j-i):
                    examples.add("reduce")
    require(len(examples)==3, "Dirichlet examples")
    print(trials, "rational samples, including", ", ".join(sorted(examples)))
    for n in range(1,81):
        for h in (n,n+1):
            count = sum(0<=n-i-j<=h for i in range(h+1) for j in range(h+1))
            require(2*count == (n+1)*(n+2), "geometric cubic coefficient")
    print(160, "finite geometric cubic checks")
    return expect_failure(
        lambda: require(sum(0<=9-i-j<=8 for i in range(9) for j in range(9))==55,
                        "wrong cubic coefficient"), "geometric sum truncated too early")


def main():
    n = large_estimates()+singular_cases()+circle_cases()
    print(n, "mutations rejected")


if __name__ == "__main__":
    main()
