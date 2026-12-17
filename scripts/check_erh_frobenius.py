"""R28. Compare Frobenius fixed spaces and ideal-lattice counts.

Python 3.9+, standard library. See verification/erh/frobenius.md for the
proof of the local calculation, the four orders and the intended limits.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
ERH = ROOT / 'research/erh'
LIMIT = 32


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def eye(d):
    return tuple(tuple(int(i == j) for j in range(d)) for i in range(d))


def power_order(f):
    # Successively multiply by t in the power basis of Z[t]/f(t).
    d = len(f) - 1
    require(f[-1] == 1 and d > 0, 'monic polynomial')
    powers = [eye(d)[0]]
    for _ in range(2*d - 2):
        x = powers[-1]
        powers.append(tuple(a - x[-1]*b for a, b in zip((0, *x[:-1]), f)))
    return tuple(tuple(powers[i+j] for j in range(d)) for i in range(d))


def pair(x, y, table):
    d = len(table)
    return tuple(sum(x[i]*y[j]*table[i][j][k] for i in range(d) for j in range(d))
                 for k in range(d))


def power(x, p, table):
    # The first basis vector need not be the identity.
    out = x
    for _ in range(1, p):
        out = tuple(z % p for z in pair(out, x, table))
    return out


def mv_row(x, matrix, p):
    return tuple(sum(a*b for a, b in zip(x, col)) % p for col in zip(*matrix))


def rank(rows, p):
    a = [list(row) for row in rows]
    s = 0
    for col in range(len(a[0])):
        j = next((i for i in range(s, len(a)) if a[i][col] % p), None)
        if j is None:
            continue
        a[s], a[j] = a[j], a[s]
        inv = pow(a[s][col], -1, p)
        for i in range(s+1, len(a)):
            c = a[i][col] * inv % p
            a[i] = [(u-c*v) % p for u, v in zip(a[i], a[s])]
        s += 1
    return s


def fixed_dimensions(table, p):
    d = len(table)
    power_matrix = units = eye(d)
    F = tuple(power(e, p, table) for e in units)
    fixed = []
    for _ in range(d):
        power_matrix = tuple(mv_row(x, F, p) for x in power_matrix)
        diff = tuple(tuple(a-b for a, b in zip(u, v)) for u, v in zip(power_matrix, units))
        fixed.append(d - rank(diff, p))
    return tuple(fixed)


def recover(g):
    d = len(g)
    phi = [sum(gcd(i, m) == 1 for i in range(1, m+1)) for m in range(d+1)]
    H, count = [0]*(d+1), [0]*(d+1)
    for k in range(1, d+1):
        rest = g[k-1] - sum(phi[m]*H[m] for m in range(1, k) if k % m == 0)
        H[k], rem = divmod(rest, phi[k])
        require(rem == 0 and 0 <= H[k] <= d//k, 'fixed-space inversion')
    for k in range(d, 0, -1):
        count[k] = H[k] - sum(count[2*k::k])
        require(count[k] >= 0, 'negative degree count')
    degrees = tuple(k for k in range(1, d+1) for _ in range(count[k]))
    require(0 < sum(degrees) <= d, 'degree budget')
    require(tuple(sum(gcd(k, f) for f in degrees) for k in range(1, d+1)) == g,
            'inversion check')
    return degrees


def coefficients(table, limit):
    out = [1]*(limit+1)
    for p in range(2, limit+1):
        if any(p % b == 0 for b in range(2, p)):
            continue
        degrees = recover(fixed_dimensions(table, p))
        factors = [1]
        while p**len(factors) <= limit:
            factors.append(0)
        # A forward pass per prime ideal multiplies by its geometric series.
        for f in degrees:
            for i in range(f, len(factors)):
                factors[i] += factors[i-f]
        for n in range(p, limit+1, p):
            j, m = 0, n
            while m % p == 0:
                j += 1
                m //= p
            out[n] *= factors[j]
    return tuple(out[1:])


def inversion_test():
    checked = 0
    for d in range(1, 10):
        todo = [()]
        while todo:
            fs = todo.pop()
            if fs:
                g = tuple(sum(gcd(k, f) for f in fs) for k in range(1, d+1))
                require(recover(g) == fs, 'synthetic inversion')
                checked += 1
            todo.extend(fs+(f,) for f in range(fs[-1] if fs else 1, d-sum(fs)+1))
    for g in [(0,), (2,), (1, 2, 2), (1, 2, 3), (2, 1, 3)]:
        try:
            recover(g)
        except ValueError:
            continue
        raise AssertionError('invalid synthetic data accepted')
    print('Degree multisets recovered', checked, 'inconsistent inputs rejected', 5)


def local_cases():
    tests = [
        ((-1, -1, 1), 2, (1, 2), (2,)),
        ((-5, 0, 1), 2, (1, 1), (1,)),
        ((-1, -1, 0, 1), 23, (2, 2, 2), (1, 1)),
        ((-1, -1, 0, 1), 2, (1, 1, 3), (3,)),
    ]
    for f, p, expected, degrees in tests:
        table = power_order(f)
        g = fixed_dimensions(table, p)
        require(g == expected and recover(g) == degrees, 'local example')
        # Check the enumerated fixed sets directly, without matrix elimination.
        counts = [0]*len(g)
        for x in product(range(p), repeat=len(g)):
            y = x
            for k in range(len(g)):
                y = power(y, p, table)
                counts[k] += int(y == x)
        require(tuple(counts) == tuple(p**n for n in g), 'direct fixed sets')
        print('Local', f, p, g, degrees, tuple(counts))


def maximal_cubic(legacy):
    # a^3 = a^2 + 2a + 8, b = (a^2-a)/2. Basis 1,a,b.
    base = eye(3)
    a2, ab, b2 = (0, 1, 2), (4, 1, 0), (-2, 2, 1)
    table = (base, (base[1], a2, ab), (base[2], ab, b2))
    original = power_order((-8, -2, -1, 1))

    def image(x):
        return x[0], x[1]-Q(x[2], 2), Q(x[2], 2)

    for u, v in product(base, repeat=2):
        require(image(pair(u, v, table)) == pair(image(u), image(v), original),
                'cubic basis multiplication')
    tr = [sum(row[i] for i, row in enumerate(matrix)) for matrix in table]
    gram = [[sum(a*b for a, b in zip(x, tr)) for x in row] for row in table]
    require(legacy.determinant(gram) == -503, 'cubic discriminant')
    require(fixed_dimensions(table, 2) == (3, 3, 3), 'three split factors')
    require(fixed_dimensions(original, 2) == (2, 2, 2), 'index-two power order')
    counts = coefficients(table, LIMIT)
    require(counts[1] == 3 and counts[3] == 6 and counts[7] == 10, 'Euler coefficients')

    def stable(rows):
        for x in rows:
            for v in base:
                y = list(pair(x, v, table))
                for i, row in enumerate(rows):
                    q, rem = divmod(y[i], row[i])
                    if rem:
                        return False
                    y = [a-q*b for a, b in zip(y, row)]
        return True

    hnf = tuple(sum(stable(rows) for rows in legacy.index_lattices(3, n))
                for n in range(1, LIMIT+1))
    require(counts == hnf, 'nonmonogenic HNF')
    print('Cubic with index-two power order', counts)


def main():
    old = SimpleNamespace(**run_path(str(ERH/'zero_test.py')))
    new = SimpleNamespace(**run_path(str(ERH/'continuation/checks/check_zero.py')))
    inversion_test()
    local_cases()
    specs = [
        ((1, 0, 1), (1, 0, 1), 4),
        ((-5, 0, 1), (-1, -1, 1), 5),
        ((-1, -1, 0, 1), (-1, -1, 0, 1), 23),
    ]
    for f, maximal, D in specs:
        table = power_order(maximal)
        counts = coefficients(table, LIMIT)
        field = old.Field(list(f))
        require(field.D == D and field.d == len(table), 'field identification')
        require(counts == tuple(field.count(n) for n in range(1, LIMIT+1)), 'HNF comparison')
        require(counts == coefficients(field.maps, LIMIT), 'change of integral basis')
        print('Ideal counts', f, D, counts)
        rec = new.QUADRATIC._replace(f=f)
        probe = SimpleNamespace(d=field.d, D=D, count=lambda n: counts[n-1])
        args = rec.T, rec.a, rec.J, rec.L, rec.U, rec.V
        p, E = old.approximation(probe, *args)
        p0, E0 = old.approximation(field, *args)
        require((p, E) == (p0, E0), 'Taylor comparison')
        if field.d == 2:
            trace = new.calculation(rec)
            require((tuple(p), E) == (trace.p, trace.E), 'new certificate comparison')
        if D == 5:
            wrong = coefficients(power_order(f), LIMIT)
            require(counts[1] == 0 and wrong[1] == 1, 'bad order detection')
            wrong_probe = SimpleNamespace(d=field.d, D=D, count=lambda n: wrong[n-1])
            p1, E1 = old.approximation(wrong_probe, *args)
            require(p != p1 and E != E1, 'bad input escaped comparison')
    maximal_cubic(old)
    print('96 original and 32 additional HNF comparisons passed.')
    print('Taylor data agree in three cases. Both nonmaximal-order controls detected.')
    print('Finite diagnostics only. No universal claim is established by this test.')


if __name__ == '__main__':
    main()
