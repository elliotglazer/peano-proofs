"""Finite adversarial examples for the determinant argument, using exact rationals.

This checks concrete identities and branch choices independently of the paper.
It does not verify symbolic PA induction or any asymptotic assertion.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def ord_p(value, p):
    x = F(value)
    if not x:
        return float("inf")
    a, b = x.as_integer_ratio()
    n = 0
    while a % p == 0:
        n += 1
        a //= p
    while b % p == 0:
        n -= 1
        b //= p
    return n


def reduce_p(value, p):
    q = F(value)
    return q.numerator * pow(q.denominator, -1, p) % p


def derivative(poly):
    return [i * c for i, c in enumerate(poly) if i]


def evaluate(poly, z):
    value = F(0)
    for c in reversed(poly):
        value = z * value + c
    return value


def critical_values(g):
    """Characteristic polynomial in Q[V] of multiplication by G mod G'."""
    modulus = derivative(g)
    modulus = [c / modulus[-1] for c in modulus]
    n = len(modulus) - 1
    cols = []
    for j in range(n):
        a = [F(0)] * j + g
        while len(a) > n:
            d = len(a) - len(modulus)
            c = a[-1]
            for i, b in enumerate(modulus):
                a[d + i] -= c * b
            assert a.pop() == 0
        cols.append(a)
    # Newton's triangular trace identities, in ascending powers of V.
    a = cols
    traces = [None]
    coeff = [F(1)]
    for k in range(1, n+1):
        traces.append(sum(a[i][i] for i in range(n)))
        coeff.append(-sum(coeff[k-i] * traces[i] for i in range(1, k+1)) / k)
        a = [[sum(a[j][l] * cols[l][i] for l in range(n))
              for i in range(n)] for j in range(n)]
    return list(reversed(coeff))


def parameters(t, endpoint):
    if endpoint:
        return t*t, (2-t)**2, [-8, 12, -2, -1]  # (t-2)(4-4t-t^2)
    return 4*t, (1+t)**2, [1, -5, -5, 1]        # (1+t)(t^2-6t+1)


def affine_test():
    cases = Counter()
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        for endpoint, t, x in product(range(2), range(p), range(p)):
            a, d, q = parameters(t, endpoint)
            l = d-a+a*x
            m = a+(d-a)*x
            r = d-2*a
            assert m+l == d*(1+x)
            assert m-l == r*(x-1)
            if d*r % p == 0:
                assert evaluate(q, t) % p == 0
                assert evaluate(derivative(q), t) % p
                if d % p == 0:
                    assert r % p
                    cases["denominator"] += 1
                else:
                    assert d % p
                    cases["determinant"] += 1
            elif l % p == 0:
                assert m % p
                cases["moving pole"] += 1
            else:
                cases["unit"] += 1
    assert len(cases) == 4
    print("affine residues", dict(sorted(cases.items())))


def monic_test():
    cases = Counter()
    first_usable = Counter()
    for p in [7, 11, 13]:
        for d, endpoint in product(range(2, 7), range(2)):
            for t in list(range(3, p+4)) + [1+p**4]:
                a, denom, _ = parameters(t, endpoint)
                if not denom:
                    continue
                lam = F(a, denom)
                v = ord_p(lam, p)
                for b in [0, 1, -3*p*p]:
                    # Monic F(X) = X^d + bX + 1.
                    g = [lam, 1+(b-1)*lam] + [F(0)]*(d-2) + [lam]
                    crit = None
                    for u in list(range(2, p+3)) + [p*p]:
                        y = evaluate(g, u)
                        delta = evaluate(derivative(g), u)
                        if not delta or not y:
                            continue
                        a0 = ord_p(delta, p)
                        a1 = ord_p(y, p)
                        if v > 0:
                            assert a0 == 0 and a1 >= 0
                            cases["small lambda"] += 1
                            continue
                        assert a0 >= v and a1 >= v
                        if a0 == v:
                            if a1 < 0 or a0:
                                assert v < 0 and a0-a1 <= 0
                                assert (t-2 if endpoint else t+1) % p == 0
                                cases["denominator"] += 1
                            else:
                                cases["unit"] += 1
                            continue
                        if crit is None:
                            crit = critical_values(g)
                        values = []
                        current = crit
                        while current:
                            values.append(evaluate(current, y))
                            current = derivative(current)
                        if not all(values):
                            cases["specialized zero omitted"] += 1
                            continue
                        orders = [ord_p(delta*right/left, p)
                                  for left, right in zip(values, values[1:])]
                        assert min(orders) <= -1, (p, d, endpoint, t, b, u, orders)
                        first_usable[next(i for i, n in enumerate(orders) if n < 0)] += 1
                        cases["critical"] += 1
                        if d == 3 and not endpoint and t == 1+p**4 and b == -3*p*p and u == p*p:
                            assert orders == [0, -2]
    assert first_usable[1] and cases["denominator"] and cases["critical"]
    print("monic cases", dict(sorted(cases.items())))
    print("least usable derivative", dict(sorted(first_usable.items())))


def determinant(a):
    if not a:
        return F(1)
    return sum((-1)**i * c * determinant([r[:i] + r[i+1:] for r in a[1:]])
               for i, c in enumerate(a[0]))


def pivot_rows(a, p):
    d = len(a[0])
    choices = [list(rows) for rows in combinations(a, d)]
    frame = min(choices, key=lambda b: ord_p(determinant(b), p))
    m = determinant(frame)
    assert m
    cramer = [[determinant(frame[:i]+[row]+frame[i+1:])/m
               for i in range(d)] for row in a]
    assert all(ord_p(q, p) >= 0 for row in cramer for q in row)
    return [[reduce_p(q, p) for q in row] for row in cramer]


def quotient_test():
    cases = Counter()
    for p in [2, 3, 5, 7]:
        families = [
            [[p], [p*p], [0]],
            [[1, 1], [p, 0], [0, p], [2, 2]],
            [[F(1,p), 0], [1, p], [2, 2*p], [3, p*p]],
            [[0, 1, p], [p, 0, 1], [p*p, 1, 1], [p, 1, p*p]],
        ]
        for a in families:
            b = pivot_rows(a, p)
            m, d = len(b), len(b[0])
            # Quotient classes in (p^-1 B^0)/B^0 map injectively to F_p^m.
            image = {tuple(sum(c*y for c, y in zip(row, v)) % p for row in b)
                     for v in product(range(p), repeat=d)}
            assert len(image) == p**d
            for order in product(range(p), repeat=m):
                line = {tuple(x*l % p for x in order) for l in range(p)}
                size = len(image & line)
                expected = p if any(order) and order in image else 1
                assert size == expected
                key = "gain" if size == p else "zero order" if not any(order) else "no lift"
                cases[key] += 1
    assert cases["gain"] and cases["zero order"] and cases["no lift"]
    print("finite quotient classes", dict(sorted(cases.items())))


def endpoint_test():
    # R is the (m-1)st second-coordinate derivative of
    # P=(w_2-1-(w_1-1)^2)^m. Its first-coordinate derivative is a nonunit.
    for p in [5, 7, 11]:
        for m in range(1, p//2+1):
            w1 = w2 = 1+p
            r = factorial(m)*(w2-1-(w1-1)**2)
            assert ord_p(r, p) == 1
            assert ord_p(F(w2*factorial(m), r), p) == -1
            assert ord_p(F(-2*w1*(w1-1)*factorial(m), r), p) == 0
    print("supplementary coordinate example passed")


if __name__ == "__main__":
    affine_test()
    monic_test()
    quotient_test()
    endpoint_test()

