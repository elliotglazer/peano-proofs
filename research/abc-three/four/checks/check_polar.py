"""Small exact diagnostics for the capped-degree argument. Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from math import factorial


def require(test, explanation):
    if not test:
        raise ArithmeticError(explanation)


def partitions(total, slots, upper):
    """Padded weakly decreasing exponent lists."""
    if slots == 0:
        if total == 0:
            yield ()
        return
    for top in range(min(total, upper), -1, -1):
        if total - top <= (slots - 1) * top:
            for rest in partitions(total - top, slots - 1, top):
                yield (top,) + rest


def solve(rows, n, p):
    """Row echelon elimination modulo a prime, with free variables set to zero."""
    reduced = []
    for values in rows:
        row = [v % p for v in values]
        for pivot, old in reduced:
            a = row[pivot]
            row = [(x - a * y) % p for x, y in zip(row, old)]
        pivot = next((j for j in range(n) if row[j]), n)
        if pivot == n:
            if row[-1]:
                return None
        else:
            inv = pow(row[pivot], -1, p)
            reduced.append((pivot, [x * inv % p for x in row]))
    x = [0] * n
    for j, row in reversed(reduced):
        x[j] = (row[-1] - sum(a * b for a, b in zip(row, x))) % p
    for row in rows:
        require(sum(a * b for a, b in zip(row, x)) % p == row[-1] % p,
                "Linear solver failed")
    return x


def ordinary(n, degree, cap, threshold, p=101):
    """Find symmetric homogeneous H_d with (sum d/dY_i) H_d=d H_{d-1}."""
    require(p > degree, "Derivative test needs characteristic above input degree")
    monomials = [u for d in range(degree + 1)
                 for u in partitions(d, n, cap)
                 if sum(min(1, a) for a in u) >= min(d, threshold)]
    indices = {u: i for i, u in enumerate(monomials)}
    cols = len(indices)
    rows = [[1] + [0] * (cols - 1) + [1]]
    for d in range(1, degree + 1):
        for u in partitions(d - 1, n, cap):
            row = [0] * (cols + 1)
            if u in indices:
                row[indices[u]] = -d
            for i, v in enumerate(u):
                w = list(u)
                w[i] += 1
                w = tuple(sorted(w, reverse=True))
                if w in indices:
                    row[indices[w]] += v + 1
            rows.append(row)
    x = solve(rows, cols, p)
    if x is None:
        return None
    # Evaluate the diagonal identity independently by multinomial orbit sizes.
    diagonals = [0] * (degree + 1)
    for u, value in zip(monomials, x):
        count = factorial(n)
        for a in Counter(u).values():
            count //= factorial(a)
        diagonals[sum(u)] += count * value
    require(all(a % p == 1 for a in diagonals), "Diagonal identity lost")
    return len(rows), cols, sum(a != 0 for a in x)


# Sparse polynomial arithmetic in characteristic three, no evaluation at field points.
# Variable pair (X_i, Y_i) has weights (1,3). There are four data channels and
# one additional pair for a formal translation used in the invariance test.
SLOTS = 10
ZERO = (0,) * SLOTS
ONE = {ZERO: 1}


def variable(i):
    return {tuple(int(i == j) for j in range(SLOTS)): 1}


def add(*ps):
    terms = Counter()
    for f in ps:
        terms.update(f)
    return {m: v % 3 for m, v in terms.items() if v % 3}


def minus(f):
    return {m: -v % 3 for m, v in f.items()}


def mul(*ps):
    f = ONE
    for g in ps:
        terms = Counter()
        for u, a in f.items():
            for v, b in g.items():
                terms[tuple(i + j for i, j in zip(u, v))] += a * b
        f = {m: v % 3 for m, v in terms.items() if v % 3}
    return f


def witt_sum(a, b):
    x, y = a
    u, v = b
    return add(x, u), add(y, v, minus(mul(x, u, add(x, u))))


def witt_difference(a, b):
    # In odd characteristic the negative is slotwise negative.
    return witt_sum(a, tuple(minus(f) for f in b))


def make_polynomial(vectors, concentrated=False, naive=False):
    def slot(i, j, h):
        if naive:
            return add(vectors[i][h], minus(vectors[j][h]))
        return witt_difference(vectors[i], vectors[j])[h]

    a, b = (1, 1) if concentrated else (2, 3)
    tail = slot(1, 2, 1)
    first = mul(slot(0, 1, 1), slot(0, a, 1), slot(0, b, 0))
    last = mul(slot(0, 1, 1), slot(0, 1, 0))
    return mul(tail, first, last)


def clipped(m):
    return sum(min(6, m[i] + 3 * m[i + 1]) for i in range(0, 8, 2))


def witt_check():
    variables = [(variable(2*i), variable(2*i+1)) for i in range(5)]
    data = variables[:4]
    translated = [witt_sum(v, variables[4]) for v in data]
    original = make_polynomial(data)
    require(original == make_polynomial(translated), "Formal invariance failed")
    x, y = data[0]
    main = mul(x, x, y, y, y, witt_difference(data[1], data[2])[1])
    require({u: a for u, a in original.items() if clipped(u) == 9} == main,
            "The principal term must be the entire lowest layer")
    remainder = add(original, minus(main))
    require(min(map(clipped, remainder)) == 10, "No strict increase after lifting")
    require(all(sum(u[::2]) + 3 * sum(u[1::2]) == 14 for u in original),
            "Weighted homogeneity failed")
    wrong = make_polynomial(data, concentrated=True)
    require(min(map(clipped, wrong)) < 9, "Missed a concentrated transfer")
    require(make_polynomial(data, naive=True) != make_polynomial(translated, naive=True),
            "Slotwise subtraction passed an impossible translation test")
    return len(original), len(main), min(map(clipped, remainder)), min(map(clipped, wrong))


def constants():
    s7 = lambda z: sum(z**i / factorial(i) for i in range(8))
    require(s7(F("1.1")) > 3 and F(".174") * s7(F("1.75")) > 1,
            "Auxiliary exponential bound failed")
    require(1/s7(F(1, 6)) + 1/s7(F("1.88")) < 1, "Auxiliary logarithm failed")
    require(s7(F(".7")) > 2 and s7(F(".69")) + 2*F(".69")**8/factorial(8) < 2,
            "log 2 interval failed")
    tau = 600 * 256**2
    cost = F("1.75") + F(".5") - F(".56") + F(4, tau)
    cost += 3 * F(".174") * (F("1.88") + F(6, tau))
    require(cost < F("2.672"), "Strict count margin missing")
    for n in [2, 3, 4, 5, 10, 100]:
        s = 2**(4*n)
        r = 2**80 * s**6
        b = 2**24 * r**6
        require(64*r*b == 2**(590+168*n), "Incorrect tower conversion")
        require(60*r*b + 3*(b.bit_length()-1) < 64*r*b,
                "Height lost in the last power")
        require(24*n*n <= F(".4") * s, "Bad rounding loss")
        require(85*b > 16 * r**2 * 2**18 * r**4, "Rank gap inadequate")
    return cost


def main():
    result = ordinary(8, 10, 4, 3)
    require(result is not None, "Ordinary example failed")
    require(ordinary(8, 10, 4, 10) is None, "Impossible threshold accepted")
    print("Ordinary translation | equations, unknowns, nonzero", *result)
    print("Witt translation | terms, principal, next weight, bad minimum", *witt_check())
    print("Count estimate at smallest length |", constants())
    print("Negative controls | impossible threshold, concentration, missing carry rejected")


if __name__ == "__main__":
    main()
