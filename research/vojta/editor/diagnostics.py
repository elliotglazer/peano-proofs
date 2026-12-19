"""Small exact checks for specific transitions. No numerical premise of the paper."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def need(cond, what):
    if not cond:
        raise ValueError(what)


def prime_divisors(n):
    need(n > 0, "positive argument")
    out = set()
    for p in range(2, n + 1):
        if p * p > n:
            break
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
    if n > 1:
        out.add(n)
    return out


def vp(x, p):
    x = Q(x)
    need(x != 0, "nonzero rational required")
    a, b, v = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def support():
    # The elementary ordinary example and the witness list semantics.
    def certified(primes, a, c):
        return (len(primes) == len(set(primes))
                and all(p in prime_divisors(a * (c - a) * c) for p in primes))

    cases = 0
    for c in range(2, 71):
        for a in range(1, c):
            if gcd(a, c) != 1:
                continue
            marks = [prime_divisors(t) for t in (a, c - a, c)]
            need(sum(map(len, marks)) == len(set.union(*marks)), "three marks")
            need(set.union(*marks) == prime_divisors(a * (c - a) * c), "radical")
            cases += 1
    need(certified([2, 3], 1, 9), "valid contacts")
    need(not certified([2, 2], 1, 9), "duplicate accepted")
    need(not certified([5], 1, 9), "foreign prime accepted")
    print("VE-X01", cases, "primitive fractions, duplicate and foreign place rejected")


def primitive_scaling():
    # F(T)=T^2+(a/b) T + c/d. Compare the adjusted potential
    # divided by log p with the primitive order on (x:1).
    tests = hits = negative = 0
    for p, a, b, c, d, x in product((2, 3, 5, 7), (1, 3, 5), range(1, 9),
                                      (1, 2, 3), range(1, 9), range(-3, 4)):
        h = (b * d, a * d, c * b)
        common = gcd(*h)
        u, v, w = (n // common for n in h)
        val = x*x + Q(a, b)*x + Q(c, d)
        if not val:
            continue
        norm_correction = -min(0, vp(Q(a, b), p), vp(Q(c, d), p))
        e = vp(val, p) + norm_correction
        t = u*x*x + v*x + w
        need(e == vp(t, p) and e >= int(t % p == 0), "local normalization")
        tests += 1
        hits += int(e > 0)
        negative += int(vp(val, p) < 0)
    need(negative and hits, "missing controls")
    print("VE-X02", tests, "local comparisons,", hits, "contacts,",
          negative, "negative potentials before adjustment")


def extra_slot():
    # Use w=(f,u) unit, b=u^2-3 with a prime factor.
    # At primes p>3 where u^2=3 mod p only the auxiliary slot works.
    checked = 0
    for u in range(2, 55):
        b = u*u - 3
        for p in prime_divisors(b):
            if p <= 3:
                continue
            need((2*u*u) % p != 0, "derivative in auxiliary slot")
            need(vp(Q(2*u*u, b), p) <= -1, "failed to pick up p")
            checked += 1
    need(checked > 0, "no example")
    # P(T)=(T-1)^3, R=P'', so R'/R=1/(T-1) after a repeated root.
    for p in (5, 7, 11):
        t = 1 + p*p
        need((3*(t-1)**2) % p == 0, "multiple root")
        need(vp(Q(t*6, 6*(t-1)), p) == -2, "predecessor derivative")
        need(vp(p**p, p) == p and (vp(p**p, p) % p) == 0, "order residue")
    print("VE-X03", checked, "extra primes, 3 repeated roots and 3 lost directions")


def tower():
    # Remove a common log(q_w) / [J:Q] from the comparison.
    pairs = tuple(product(range(1, 5), range(1, 5)))
    count = strict = 0
    for length in (1, 2, 3):
        for fibre in product(pairs, repeat=length):
            degree = sum(e*f for e, f in fibre)
            loss = degree - sum(f for _, f in fibre)
            charge = sum((e-1)*f for e, f in fibre)
            need(charge == loss and loss >= 0, "tower weights")
            strict += int(loss > 0)
            count += 1
    # Basis 1, (1+sqrt(5))/2. Reduction at 5 has one double root.
    need(2*3 - 1 == 5 and (3*3-3-1) % 5 == 0 and (2*3-1) % 5 == 0,
         "quadratic trace determinant")
    print("VE-X04", count, "ramification profiles,", strict, "strict count losses, discriminant 5")


def truth_tables():
    # Literal i+1 refers to bit i. Negative means negation.
    def solutions(n, clauses):
        need(all(1 <= abs(t) <= n for row in clauses for t in row), "missing atom")
        return [bits for bits in product((False, True), repeat=n)
                if all(any(bits[abs(t)-1] == (t > 0) for t in row) for row in clauses)]

    # One witness is < m, and every proper index c_i has its test.
    # Malformed (even) indices impose no restriction.
    # This uses only the displayed ground clauses, not a decision procedure for PA.
    for m in range(10):
        n = m + 1
        end = (-1, *range(2, n+1))
        common = [(1,), end]
        all_tests = [()] if not m else [(-(i+2),) for i in range(m)]
        if not m:
            need(not solutions(n, common), "empty disjunction")
            continue
        first = [(1,)]
        need(solutions(n, first + all_tests), "missing end clause")
        for b in range(2*m):
            cuts = [(-(j//2+2),) for j in range(b+1) if j % 2]
            need(bool(solutions(n, common + cuts)) == (b < 2*m-1), "wrong cut bound")
        need(not solutions(n, common + [()]), "malformed false antecedent treated as failure")
        for i in range(m):
            need(solutions(n, common + all_tests[:i] + all_tests[i+1:]), "deleted cut")
        # If each cut has its own witness, all tests can be met separately.
        if m > 1:
            need(all(solutions(n, common + [c]) for c in all_tests), "separate witnesses")
        need(not solutions(n, common + all_tests), "common witness")
    print("VE-X05 end clauses at 0 through 9 and missing, separate and malformed controls")


def critical_direction():
    # e=2. Represent a+b*pi in Q[pi]/(pi^2-p), p odd.
    def mul(x, y, p):
        a, b = x
        c, d = y
        return a*c + p*b*d, a*d + b*c

    def sub(x, y):
        return tuple(a-b for a, b in zip(x, y))

    def order(x, p):
        return min(2*vp(a, p) + i for i, a in enumerate(x) if a)

    cases = 0
    for p in (3, 5, 7):
        # Columns of pT proportional in the residue field only.
        need(order(mul((1, 0), (0, 1), p), p) - 4 == -3, "weak congruence")
        # Integral lifts of the same theta modulo p. Equal multipliers one.
        for a, b, c, d in product(range(-2, 3), repeat=4):
            for unit in (0, 1):
                t11 = (unit + p*a, 1)
                t12 = (unit + p*c, 1)
                t21 = (p*b, 1)
                t22 = (p*d, 1)
                det = sub(mul(t11, t22, p), mul(t12, t21, p))
                if det != (0, 0):
                    need(order(det, p) - 4 >= (-2 if unit else -1), "shared direction")
                    cases += 1
    print("VE-X06", cases, "nonzero determinants, weaker residue condition fails at 3 primes")


if __name__ == "__main__":
    support()
    primitive_scaling()
    extra_slot()
    tower()
    truth_tables()
    critical_direction()
