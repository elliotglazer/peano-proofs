"""Finite counterexamples and identities for the angular count proof."""
from collections import Counter
from itertools import combinations, product


def check(ok):
    if not ok:
        raise ArithmeticError("angular diagnostic failed")


def parity(x):
    return bin(x).count("1") & 1


def linear_binary(rows, x):
    return sum(parity(r & x) << i for i, r in enumerate(rows))


def maps_binary(n):
    for rows in product(range(1 << n), repeat=n):
        yield tuple(linear_binary(rows, x) for x in range(1 << n))


def graph(n):
    # Horizontal and diagonal graphs versus their intersections with
    # an unrestricted kernel on the doubled space. Kernel law factors
    # for these two slots by (A,B) -> (A,A+B).
    N = 1 << n
    count = 0
    m1 = 0
    m2 = 0
    for A in maps_binary(n):
        u = A.count(0)
        v = sum(x == y for x, y in enumerate(A))
        m1 += u
        m2 += u * v
        count += 1
    check(count == N ** n)
    check(m1 * N == (2*N - 1) * count)
    check((m1*m1 - m2*count) * N*N == (N-1)*count*count)
    # Every graph has exactly one point on the whole vertical space.
    # The uniform kernel has mean 2-1/N there.
    check(m1 > count)
    return count


def shifted(n):
    # m=2, labels are first two coordinates of input and output
    # for A. S=Alt + v v^t on these coordinates may be nonalternating.
    N = 1 << n
    edges = list(combinations(range(n), 2))
    total = 0
    failure = 0
    for bits in range(1 << len(edges)):
        rows = [0] * n
        for k, (i, j) in enumerate(edges):
            if bits >> k & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        A = [linear_binary(rows, x) for x in range(N)]
        K = Counter((x & 3, y) for x, y in enumerate(A) if y < 4)
        check(len(K) == 4 and K[0, 0] > 0 and len(set(K.values())) == 1)
        check(all(parity(d & y) == 0 for d, y in K))
        check(sum(K[d, 0] for d in range(4)) == A.count(0))
        for bit, v in product(range(2), range(4)):
            def shift(x):
                off = ((x & 1) << 1) | ((x & 2) >> 1)
                return (off * bit) ^ (v * parity(v & x))
            actual = sum(y == shift(x) for x, y in enumerate(A))
            model = sum(K[d, shift(d)] for d in range(4))
            check(actual == model)
            r = model.bit_length() - 1
            check(1 << r == model)
            if r % 2 != n % 2:
                check(v != 0)
                failure += 1
            total += 1
    check(failure > 0)
    return total, failure


# Integers a+b*z where z^2+z+1=0. This is exact arithmetic.
ZERO = (0, 0)
UNITY = (1, 0)
ROOTS = (UNITY, (0, 1), (-1, -1))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def minus(x, y):
    return tuple((a-b) % 3 for a, b in zip(x, y))


def evaluations(a):
    words = list(product(range(3), repeat=2))
    table = {}
    for d, e in product(words, repeat=2):
        value = ZERO
        for x in words:
            if a(x) == e:
                value = add(value, ROOTS[(d[0]*x[0]+d[1]*x[1]) % 3])
        table[d, e] = value
    return table


def lift(fn, delta, s):
    def out(x):
        return tuple((a+s*b) % 3 for a, b in zip(fn(x), delta(x)))
    return out


def convolve(a, b):
    result = {}
    for d, e in a:
        value = ZERO
        for (f, g), coeff in a.items():
            value = add(value, mul(coeff, b[minus(d, f), minus(e, g)]))
        check(value[0] % 9 == value[1] % 9 == 0)
        result[d, e] = tuple(v//9 for v in value)
    return result


def transitions():
    # B: K^2 -> K^2 is singular; e=all original slack labels.
    words = list(product(range(3), repeat=2))
    A = lambda x: (x[1], 0)
    D = lambda x: ((x[0]+2*x[1]) % 3, x[0])
    B = lambda y: (y[0], 0)
    plain = evaluations(A)
    plus = evaluations(lift(A, D, 1))
    minusD = lambda x: minus((0, 0), D(x))
    check(convolve(evaluations(D), plain) == plus)
    wrong = convolve(evaluations(minusD), plain)
    neg = sum(plus[i] != wrong[i] for i in plus)
    check(neg > 0)
    old = {(d, y): plain[d, minus((0, 0), B(y))]
           for d, y in product(words, repeat=2)}
    newfield = evaluations(lift(A, lambda x: B(D(x)), 1))
    new = {(d, y): newfield[d, minus((0, 0), B(y))]
           for d, y in product(words, repeat=2)}
    check(convolve(evaluations(minusD), old) == new)
    wrong = convolve(evaluations(D), old)
    neg2 = sum(new[i] != wrong[i] for i in new)
    check(neg2 > 0)
    return len(plus) + len(new), neg + neg2


# F4 = F2[t]/(t^2+t+1), coefficient bits in order 1,t.
def times(a, b):
    lo = (b if a & 1 else 0)
    hi = (b << 1 if a & 2 else 0)
    return lo ^ hi ^ (7 if hi & 4 else 0)


def bar(a):
    return times(a, a)


def hermitian():
    count = 0
    nonsingular = 0
    bad_trace = 0
    words = list(product(range(4), repeat=2))
    for u, v, y in product(range(2), range(2), range(4)):
        def h(x):
            a, b = x
            return times(u, a) ^ times(y, b), times(bar(y), a) ^ times(v, b)
        def diagonal(x):
            a, b = h(x)
            return times(bar(x[0]), a) ^ times(bar(x[1]), b)
        values = [diagonal(x) for x in words]
        check(set(values) <= {0, 1})
        if len(set(map(h, words))) == 16:
            nonsingular += 1
            # The fixed-field trace character of h(x,x) has polar
            # of full rank; the full-field absolute trace on it is zero.
            for t in words[1:]:
                p = [diagonal((x[0] ^ t[0], x[1] ^ t[1])) ^
                     diagonal(x) ^ diagonal(t) for x in words]
                check(Counter(p) == {0: 8, 1: 8})
                check(all(a ^ bar(a) == 0 for a in p))
                bad_trace += 1
        count += 1
    check(count == 16 and nonsingular == 10)
    return count, bad_trace


if __name__ == "__main__":
    print("AG-T01", sum(graph(n) for n in range(1, 5)),
          "binary graphs; mixed second-moment deficit (N-1)/N^2;"
          " vertical control 1-1/N")
    shifts = [shifted(n) for n in range(2, 6)]
    print("AG-T02", sum(x for x, _ in shifts), "shifted nullities,",
          sum(y for _, y in shifts), "failures of uncorrected parity")
    nt, ne = transitions()
    print("AG-T03", nt, "ternary convolutions,", ne, "failures with reversed sign")
    nm, nf = hermitian()
    print("AG-T04", nm, "Hermitian matrices over F4,", nf,
          "polar tests lost with wrong trace")
