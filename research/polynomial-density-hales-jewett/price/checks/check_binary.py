"""Exact finite diagnostics for the common-exterior binary proof. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations, product


def check(condition, label):
    if not condition:
        raise ValueError(label)


def parity(value):
    return bin(value).count("1") % 2


def measurement(h, joint):
    """Local matrices scaled by 8. Gaussian integers of size <100."""
    result = []
    for k in range(4):
        xi = (1j) ** k
        scale = 1 if joint else 2
        amplitude = h * (2 if joint else 1)
        matrix = [0j] * (h*h)
        matrix[0] = matrix[-1] = scale
        matrix[h-1] = scale * xi.conjugate()
        matrix[h*(h-1)] = scale * xi
        result.append((matrix, (0, amplitude*xi, amplitude*xi.conjugate(), 0)))
    if joint:
        for bit in (0, 1):
            matrix = [0j] * (h*h)
            matrix[(h*h-1)*bit] = 4
            readings = [0] * 4
            readings[3*bit] = 2*h
            result.append((matrix, readings))
    matrix = [0j] * (h*h)
    for i in range(1, h-1):
        matrix[h*i+i] = 8
    result.append((matrix, (0, 0, 0, 0)))
    return result


def verify(result, h, joint):
    for i, j in product(range(h), repeat=2):
        z = i*h+j
        if sum(matrix[z] for matrix, _ in result) != 8 * (i == j):
            return False
        for b, c in product((0, 1), repeat=2):
            if b == c and not joint:
                continue
            corrected = sum(matrix[z] * u[2*b+c] for matrix, u in result)
            wanted = 8*h * (i == b*(h-1) and j == c*(h-1))
            if corrected != wanted:
                return False
    return True


def measurements():
    for h, joint in product((2, 4), (False, True)):
        data = measurement(h, joint)
        check(verify(data, h, joint), "measurement")
        wrong = [(m, (a, c, b, d)) for m, (a, b, c, d) in data]
        check(not verify(wrong, h, joint), "transposed sign missed")
        if joint:
            wrong = [(m, (0, b, c, 0)) for m, (a, b, c, d) in data]
            check(not verify(wrong, h, joint), "lost diagonals")
    print("local identities 4, rejected mutations 6")


def cubes():
    minimum = None
    tight = 0
    for f in product(range(2), repeat=8):
        s = sum(f)
        p = sum(f[x] * f[7-x] for x in range(4))
        j = sum(f[x] * f[x ^ v] for x in range(8)
                for v in (1, 2, 4) if x < x ^ v)
        cost = 0
        for x in range(8):
            if f[x]:
                continue
            cost += 2 * (sum(f[x ^ v] for v in (1, 2, 4)) % 2 == 0)
            for v in (1, 2, 4):
                if f[x ^ v]:
                    continue
                cost += any(f[x ^ w] == f[x ^ v ^ w]
                            for w in (1, 2, 4) if w != v)
        slack = 10 * (4-s-2*p) + 26 * j - cost
        if minimum is None or slack < minimum:
            minimum = slack
        check(slack >= 0, "cube fails")
        tight += slack == 0
    print("binary cubes 256, minimum slack", minimum, "tight", tight)


def gram():
    # Diagonal bits, then upper triangular off-diagonal bits in lex order.
    cells = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]

    def rank_one(x):
        return sum(1 << k for k, (i, j) in enumerate(cells)
                   if (x >> i) & (x >> j) & 1)

    def phase(z):
        return sum(1 << k for k, (i, j) in enumerate(cells)
                   if (z[i] != 0 if i == j else z[i] and z[j] and z[i] != z[j]))

    a = [rank_one(x) for x in range(1, 8)]
    c = set(rank_one(x) ^ rank_one(y) ^ rank_one(x ^ y)
            for x, y in combinations(range(1, 8), 2))
    check(len(c) == 7, "alternating count")
    characters = [phase(z) for z in product(range(4), repeat=3)]
    means = [Q(sum((-1)**parity(j & m) for j in characters), 64) for m in range(64)]
    for x, y in product(range(64), repeat=2):
        direct = Q(sum((-1)**(parity(j & x)+parity(j & y))
                       for j in characters), 64)
        check(direct == means[x ^ y], "nonstationary Gram")
    check(all(means[x] == Q(-1, 2) for x in a), "bad b")
    check(all(means[x] == Q(1, 4) for x in c), "bad c")
    print("Gram entries 4096, b = -1/2, c = 1/4")
    worst = None
    for j in range(64):
        c0 = Q(sum((-1)**parity(j & x) for x in c), 7)
        b0 = Q(sum((-1)**parity(j & x) for x in a), 7)
        check(c0 >= 3*b0-2, "PSD bound")
        t = 10*c0-38*b0
        worst = min(t, worst) if worst is not None else t
    check(worst == -28, "PSD minimum")
    print("Fourier signs 64, minimum T =", worst)


def controls():
    delta = Q(333, 1000)
    lhs = 2871*delta**2-931*delta-8
    check(lhs == Q(339319, 10**6) and lhs > Q(18, 100), "strict gain")
    # For H=Z/5 and q(x)=2x^2/5 the Gauss sum is -1/sqrt(5).
    residues = sorted(2*x*x % 5 for x in range(5))
    check(residues == [0, 2, 2, 3, 3], "five")
    check(Q(2, 5)**2 < Q(1, 5) < Q(9, 20)**2, "forbidden shortcut")
    check(Q(-28)-990*Q(9, 20) == Q(43, 2)-495 == -Q(947, 2), "slope")
    print("C5 shortcut rejected, slope 990, quadratic value at 333/1000 =", lhs)


if __name__ == "__main__":
    measurements()
    cubes()
    gram()
    controls()
