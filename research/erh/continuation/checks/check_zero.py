#!/usr/bin/env python3
"""Exact finite examples of st:bad in the ERH manuscript.

Run this file with Python >= 3.9. Only the standard library is used.
The field and ideal loops are intentionally exhaustive. Use small examples.
This exercise gives no evidence of a uniform zero-free assertion beyond the
records actually computed. The strict comparator has separate synthetic tests.
"""

from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, prod
from typing import NamedTuple


def check(value, message):
    if not value:
        raise AssertionError(message)


class Malformed(ValueError):
    pass


def require(value):
    if not value:
        raise Malformed("invalid record")


# Pairing, signed integers and lists of natural numbers.

def pair(x, y):
    return (x + y) * (x + y + 1) // 2 + y


def unpair(z):
    require(type(z) is int and z >= 0)
    t = (isqrt(8*z + 1) - 1) // 2
    y = z - t*(t + 1)//2
    return t - y, y


def signed(x):
    return 2*x if x >= 0 else -2*x - 1


def unsign(x):
    return x//2 if x % 2 == 0 else -(x + 1)//2


def pack(items):
    a = tuple(items)
    require(all(type(x) is int and x >= 0 for x in a))
    b = factorial(len(a)) * (1 + max(a, default=0))
    c, step = 0, 1
    for i, x in enumerate(a, 1):
        m = 1 + i*b
        c += step * (((x - c) * pow(step, -1, m)) % m)
        step *= m
    return pair(len(a), pair(b, c))


def unpack(z, length=None):
    n, t = unpair(z)
    if length is not None:
        require(n == length)
    b, c = unpair(t)
    require(b > 0 and n <= b)
    a = []
    for i in range(1, n + 1):
        require(b % i == 0)
        x = c % (1 + i*b)
        require(x < b)
        a.append(x)
    return tuple(a)


def rational(x):
    t = Q(x)
    return pair(signed(t.numerator), t.denominator)


def read_rational(z):
    num, den = unpair(z)
    require(den > 0)
    return Q(unsign(num), den)


class Record(NamedTuple):
    f: tuple
    T: Q
    a: Q
    r: Q
    J: int
    k: int
    L: int
    U: int
    V: int


def encode(rec):
    return pack((pack(map(signed, rec.f)), rational(rec.T), rational(rec.a),
                 rational(rec.r), rec.J, rec.k, rec.L, rec.U, rec.V))


# Ascending coefficients. Exact finite interpolation and irreducibility.

def polynomial_value(p, x):
    y = Q(0)
    for a in reversed(p):
        y = x*y + a
    return y


def interpolate(points, values):
    result = [Q(0)] * len(points)
    for x, y in zip(points, values):
        a = [Q(y)]
        for u in points:
            if u == x:
                continue
            new = [Q(0)] * (len(a)+1)
            for i, c in enumerate(a):
                new[i] -= u*c/(x-u)
                new[i+1] += c/(x-u)
            a = new
        result = [b+c for b, c in zip(result, a)]
    return tuple(result)


def divisors(n):
    return [k for k in range(1, n+1) if n % k == 0]


def reduce_poly(p, f):
    a = list(p)
    d = len(f)-1
    for j in reversed(range(d, len(a))):
        for i in range(d):
            a[j-d+i] -= a[j]*f[i]
    return tuple((a + [0]*d)[:d])


def irreducible(f):
    d = len(f)-1
    grid = [i for i in range(2*d+1) if polynomial_value(f, i)]
    # A proper monic integer factor has degree <= d//2 after
    # interchanging factors, so d//2 + 1 sample values suffice.
    if d == 1:
        return True
    points = grid[:d//2 + 1]
    choices = []
    for x in points:
        v = abs(int(polynomial_value(f, x)))
        choices.append([s*k for k in divisors(v) for s in (-1, 1)])
    for values in product(*choices):
        p = list(interpolate(points, values))
        while p and p[-1] == 0:
            p.pop()
        if len(p) <= 1 or p[-1] != 1 or any(x.denominator != 1 for x in p):
            continue
        if not any(reduce_poly(f, p)):
            return False
    return True


def decode(z):
    f, T, a, r, J, k, L, U, V = unpack(z, 9)
    f = tuple(map(unsign, unpack(f)))
    require(len(f) >= 2 and f[-1] == 1)
    T, a, r = map(read_rational, (T, a, r))
    require(0 < a < 1 and 0 < r < min(a, 1-a, abs(a-Q(1, 2))))
    require(1 <= k <= J and min(L, U, V) >= 1)
    require(irreducible(f))
    return Record(f, T, a, r, J, k, L, U, V)


# Field arithmetic in the power basis before passing to an integral basis.

def unit_rows(d):
    return tuple(tuple(int(i == j) for j in range(d)) for i in range(d))


def multiply(x, y, f):
    a = [0] * (len(x)+len(y)-1)
    for i, u in enumerate(x):
        for j, v in enumerate(y):
            a[i+j] += u*v
    return reduce_poly(a, f)


def determinant(mat):
    d = len(mat)
    total = 0
    for p in permutations(range(d)):
        inversions = sum(p[i] > p[j] for j in range(d) for i in range(j))
        total += (-1)**inversions * prod(mat[i][p[i]] for i in range(d))
    return total


def multiplication_matrix(x, f):
    return tuple(multiply(e, x, f) for e in unit_rows(len(x)))


def trace(x, f):
    m = multiplication_matrix(x, f)
    return sum(m[i][i] for i in range(len(x)))


def gram(basis, f):
    return tuple(tuple(trace(multiply(u, v, f), f) for v in basis) for u in basis)


def characteristic_polynomial(mat):
    d = len(mat)
    points = range(d+1)
    values = []
    for t in points:
        a = [[(t if i == j else 0)-mat[i][j] for j in range(d)] for i in range(d)]
        values.append(determinant(a))
    return interpolate(points, values)


def integral(x):
    q = Q(x)
    check(q.denominator == 1, "integer required")
    return q.numerator


def coordinates(x, basis):
    a = list(x)
    result = []
    for j, row in enumerate(basis):
        c = Q(a[j]) / row[j]
        result.append(c)
        a = [u - c*v for u, v in zip(a, row)]
    check(not any(a), "triangular coordinates")
    return tuple(result)


class Ring(NamedTuple):
    gram_power: tuple
    modulus: int
    dual: tuple
    accepted: tuple
    basis: tuple
    gram_integral: tuple
    D: int
    times_basis: tuple


def integer_ring(f):
    d = len(f)-1
    G = gram(unit_rows(d), f)
    b = abs(integral(determinant(G)))
    check(b > 0, "power-order determinant")
    dual, accepted = [], []
    for v in product(range(b), repeat=d):
        # Every integral element pairs integrally with the power basis.
        if any(sum(a*x for a, x in zip(row, v)) % b for row in G):
            continue
        dual.append(v)
        x = tuple(Q(a, b) for a in v)
        p = characteristic_polynomial(multiplication_matrix(x, f))
        if all(c.denominator == 1 for c in p):
            accepted.append(v)
    check(len(dual) == b, "trace-dual index")
    basis = []
    for j in range(d):
        pivot = tuple(b * int(i == j) for i in range(d))
        choices = [v for v in accepted if not any(v[:j]) and v[j] > 0]
        row = min(choices + [pivot])
        basis.append(tuple(Q(k, b) for k in row))
    basis = tuple(basis)
    for v in accepted:
        x = tuple(Q(a, b) for a in v)
        for c in coordinates(x, basis):
            integral(c)
    for row in unit_rows(d):
        for c in coordinates(row, basis):
            integral(c)
    H = gram(basis, f)
    D = abs(integral(determinant(H)))
    check(b == D * len(accepted)**2, "discriminant and order index")
    tables = tuple(tuple(tuple(integral(c) for c in coordinates(multiply(x, y, f), basis))
                         for y in basis) for x in basis)
    return Ring(G, b, tuple(dual), tuple(accepted), basis, H, D, tables)


# Each finite index-n subgroup of (Z/n)^d lifts to one row triangular
# lattice of determinant n, with entries above each pivot reduced modulo it.

def triangular_lattices(d, n):
    pairs = [(i, j) for i in range(d) for j in range(i+1, d)]
    for diag in product(divisors(n), repeat=d):
        if prod(diag) != n:
            continue
        for upper in product(*(range(diag[j]) for _, j in pairs)):
            rows = [[diag[i] * int(i == j) for j in range(d)] for i in range(d)]
            for (i, j), v in zip(pairs, upper):
                rows[i][j] = v
            yield rows


def member(x, rows):
    a = list(x)
    for j, row in enumerate(rows):
        q, r = divmod(a[j], row[j])
        if r:
            return False
        a = [u - q*v for u, v in zip(a, row)]
    return True


def stable(H, n, tables):
    for mat in tables:
        cols = tuple(zip(*mat))
        for x in H:
            y = tuple(sum(u*v for u, v in zip(x, col)) % n for col in cols)
            if y not in H:
                return False
    return True


def subgroups(d, n):
    all_subgroups = set()
    for rows in triangular_lattices(d, n):
        H = frozenset(x for x in product(range(n), repeat=d) if member(x, rows))
        check(len(H) == n**(d-1) and H not in all_subgroups, "subgroup enumeration")
        all_subgroups.add(H)
    return all_subgroups


def ideals(n, tables):
    return {H for H in subgroups(len(tables), n) if stable(H, n, tables)}


def brute_subgroups(d, n):
    # Independent subset enumeration, used only for the smallest tests.
    nonzero = list(product(range(n), repeat=d))[1:]
    groups = set()
    for entries in combinations(nonzero, n**(d-1)-1):
        H = frozenset(entries + ((0,)*d,))
        if all(tuple((u+v) % n for u, v in zip(x, y)) in H for x in H for y in H):
            groups.add(H)
    return groups


# Complex pairs of exact rationals. No floating-point or complex builtins.

ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def add(z, w):
    return (z[0]+w[0], z[1]+w[1])


def scale(c, z):
    return (c*z[0], c*z[1])


def times(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def conjugate(z):
    return (z[0], -z[1])


def log_phase(n, T, U, V):
    x = Q(n-1, n+1)
    u = 2*sum((x**(2*j+1) / (2*j+1) for j in range(U)), Q(0))
    b = 2*x**(2*U+1) / ((2*U+1)*(1-x*x))
    term, e = ONE, ZERO
    for j in range(V):
        e = add(e, term)
        term = scale(Q(1, j+1), times(term, (0, -T*u)))
    eta = abs(T)*b + (abs(T)*u)**V/factorial(V)
    return u, b, e, eta


def translate(coeff, shift):
    p = [ZERO] * len(coeff)
    for j, z in enumerate(coeff):
        for i in range(j+1):
            p[i] = add(p[i], scale(comb(j, i)*shift**(j-i), z))
    return tuple(p)


def eval_real(coeff, t):
    z = ZERO
    for x in reversed(coeff):
        z = add(scale(t, z), x)
    return z


def sides(p, r, k, E):
    lhs = max(map(abs, p[k])) * r**k
    rhs = E + sum(sum(map(abs, z))*r**j for j, z in enumerate(p) if j != k)
    return lhs, rhs


def strict(lhs, rhs):
    return lhs > rhs


class Trace(NamedTuple):
    ring: Ring
    ideals: tuple
    w: tuple
    coefficient_errors: tuple
    centered: tuple
    p: tuple
    B: Q
    E: Q
    lhs: Q
    rhs: Q


def calculation(rec):
    f, T, a, r, J, k, L, U, V = rec
    ring = integer_ring(f)
    d = len(f)-1
    counts = tuple(len(ideals(n, ring.times_basis)) for n in range(1, L**4+1))
    w = [ZERO] * (J+1)
    errors = [Q(4**j * 3**d, L) for j in range(J+1)]
    for n, count in enumerate(counts, 1):
        u, b, e, eta = log_phase(n, T, U, V)
        for j in range(J+1):
            m = Q(count, n*n*factorial(j))
            w[j] = add(w[j], scale(m*(-u)**j, e))
            errors[j] += m*((u+b)**j - u**j + u**j*eta)
    centered = tuple(add(times((1, T), z), w[j-1] if j else ZERO)
                     for j, z in enumerate(w))
    p = translate(centered, a-2)
    B = ring.D * 3**d * (7+abs(T))**(d+1)
    E = 9*B * Q(8, 9)**(J+1)
    for j, error in enumerate(errors):
        E += 2**j * ((1+abs(T))*error + (errors[j-1] if j else 0))
    lhs, rhs = sides(p, r, k, E)
    return Trace(ring, counts, tuple(w), tuple(errors), centered, p, B, E, lhs, rhs)


def bad(code):
    try:
        rec = decode(code)
    except Malformed:
        return False
    trace = calculation(rec)
    return strict(trace.lhs, trace.rhs)


def checked_example(rec):
    code = encode(rec)
    check(decode(code) == rec, "record round trip")
    t = calculation(decode(code))
    for j in range(rec.J+1):
        check(eval_real(t.p, j) == eval_real(t.centered, j+rec.a-2),
              "re-expansion polynomial identity")
    check(not strict(t.lhs, t.rhs) and not bad(code), "unexpected strict test result")
    return t


QUADRATIC = Record((-5, 0, 1), Q(1, 2), Q(3, 4), Q(1, 8), 2, 1, 2, 2, 3)
RATIONAL = Record((0, 1), Q(0), Q(3, 4), Q(1, 8), 1, 1, 1, 1, 1)


def coding_tests():
    for x, y in product(range(50), repeat=2):
        check(unpair(pair(x, y)) == (x, y), "pair round trip")
    for a in [(), (0,), (1, 0, 7), (123, 42, 901, 0)]:
        code = pack(a)
        check(unpack(code) == a, "list round trip")
        n, t = unpair(code)
        b, c = unpair(t)
        step = prod(1 + i*b for i in range(1, n+1))
        check(unpack(pair(n, pair(b, c+step))) == a, "nonminimal residue")
    items = list(unpack(encode(QUADRATIC)))
    note = items.copy()
    note[1] = pair(signed(3), 6)
    check(decode(pack(note)) == QUADRATIC, "fraction representatives")
    invalid = [-1, pack(items[1:]), pair(9, pair(0, 0)), pair(9, pair(10, 0)),
               pair(9, pair(factorial(9), factorial(9)))]
    for i, x in [(0, pack(())), (0, pack([2])), (1, pair(0, 0)), (2, pair(1, 0))]:
        copy = items.copy()
        copy[i] = x
        invalid.append(pack(copy))
    for changes in [dict(f=(0, 1, 0)), dict(f=(1, 0, 2)), dict(f=(-4, 0, 1)),
                    dict(f=(2, 0, 3, 0, 1)), dict(a=Q(1, 2)), dict(a=Q(1)),
                    dict(a=Q(-1)), dict(r=Q(0)), dict(r=Q(1, 4)),
                    dict(k=0), dict(k=3), dict(J=0), dict(L=0), dict(U=0), dict(V=0)]:
        invalid.append(encode(QUADRATIC._replace(**changes)))
    for code in invalid:
        try:
            decode(code)
        except Malformed:
            pass
        else:
            raise AssertionError("accepted malformed syntax or parameters")
        check(not bad(code), "malformed record")
    return len(invalid)


def field_tests(t):
    ring = t.ring
    check(ring.gram_power == ((2, 0), (0, 10)) and ring.modulus == 20, "trace form")
    check(ring.accepted == ((0, 0), (10, 10)), "integral cosets")
    for a, b in product(range(20), repeat=2):
        # Trace and norm of (a+b sqrt(5))/20 directly.
        integral_pair = (a % 10 == 0 and (a*a - 5*b*b) % 400 == 0)
        check(integral_pair == ((a, b) in ring.accepted), "quadratic characteristic test")
    check(ring.basis == ((Q(1, 2), Q(1, 2)), (0, 1)), "integral basis")
    check(ring.gram_integral == ((3, 5), (5, 10)) and ring.D == 5, "field discriminant")
    check(t.ideals == (1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 1), "ideal counts")
    for d, n_max in [(1, 5), (2, 4), (3, 2)]:
        for n in range(1, n_max+1):
            check(brute_subgroups(d, n) == subgroups(d, n), "subgroup cross-check")
    power_order = tuple(multiplication_matrix(e, QUADRATIC.f) for e in unit_rows(2))
    check(len(ideals(2, power_order)) == 1 and len(ideals(2, ring.times_basis)) == 0,
          "using the wrong order must change the prime of index two")
    check(ideals(5, ring.times_basis) == {frozenset((0, j) for j in range(5))},
          "ramified prime ideal")
    for f, disc, expected in [((1, 0, 1), 4, (1, 1, 0, 1, 2)),
                              ((-1, -1, 0, 1), 23, (1, 0, 0, 0, 1))]:
        check(irreducible(f), "auxiliary field")
        field = integer_ring(f)
        check(field.D == disc, "auxiliary field discriminant")
        check(tuple(len(ideals(n, field.times_basis)) for n in range(1, 6)) == expected,
              "auxiliary ideal counts")
    t2 = checked_example(QUADRATIC._replace(f=(-1, -1, 1)))
    check(t2.ring.D == 5 and t2[1:] == t[1:], "same field, different input order")


def arithmetic_tests(t):
    t1 = checked_example(RATIONAL)
    check((t1.ring.D, t1.ideals, t1.w, t1.coefficient_errors) == (1, (1,), (ONE, ZERO), (3, 12)),
          "degree-one arithmetic")
    check(t1.p == ((Q(-1, 4), 0), ONE), "degree-one recentering")
    check((t1.B, t1.E, t1.lhs, t1.rhs) == (147, Q(3235, 3), Q(1, 8), Q(12943, 12)),
          "degree-one error and comparison")
    rec = QUADRATIC
    check(log_phase(1, rec.T, rec.U, rec.V) == (0, 0, ONE, 0), "zero logarithm")
    check(log_phase(4, rec.T, rec.U, rec.V) ==
          (Q(168, 125), Q(243, 5000), (Q(12097, 15625), Q(-84, 125)),
           Q(243, 10000) + Q(84, 125)**3/6), "nonzero logarithm and phase")
    check(t.B == Q(151875, 8), "analytic bound in the quadratic example")
    tneg = checked_example(rec._replace(T=-rec.T))
    for original, reflected in [(t.w, tneg.w), (t.centered, tneg.centered), (t.p, tneg.p)]:
        check(tuple(map(conjugate, original)) == reflected, "conjugation")
    check(t.coefficient_errors == tneg.coefficient_errors and t[6:] == tneg[6:],
          "height sign must leave real bounds unchanged")
    check(translate(t.centered, 2-rec.a) != t.p, "reversing the center shift")
    # Synthetic data exercise both directions and the exact equality case.
    for x, want in [(5, False), (6, False), (7, True)]:
        lhs, rhs = sides(((1, 1), (x, 4)), Q(1, 2), 1, Q(1))
        check((lhs, rhs) == (Q(x, 2), 3) and strict(lhs, rhs) == want,
              "strict inequality and asymmetric coordinate norms")
    return t1


def main():
    malformed = coding_tests()
    t = checked_example(QUADRATIC)
    field_tests(t)
    t1 = arithmetic_tests(t)
    z = encode(QUADRATIC)
    print("invalid records rejected", malformed)
    print("rational test", t1.lhs, t1.rhs, strict(t1.lhs, t1.rhs))
    print("quadratic code bits", z.bit_length())
    print("quadratic code hex digest", sha256(format(z, 'x').encode('ascii')).hexdigest())
    print("quadratic order discriminant and field discriminant", t.ring.modulus, t.ring.D)
    print("dual and integral coset counts", len(t.ring.dual), len(t.ring.accepted))
    print("ideal counts", *t.ideals)
    for i, (x, y) in enumerate(t.p):
        print("p", i, x, y)
    print("B", t.B)
    print("E", t.E)
    print("quadratic test", t.lhs, t.rhs, strict(t.lhs, t.rhs))
    print("finite example checks passed")


if __name__ == "__main__":
    main()
