"""Exact finite checks for the arithmetic rank comparison.

Python 3.10 or newer, standard library only. No downloads, input files,
external programs, generated modules, or random choices. See LEDGER.md
for the source lines, the input data and the scope of the checks.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Run without optimization. The checks use assert.")


def primes(limit):
    return [n for n in range(2, limit + 1)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def order(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def eliminate(rows, p):
    """Rank and signed product of the pivots, modulo p."""
    rows = [[x % p for x in row] for row in rows]
    rank, det = 0, 1
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        if rank != pivot:
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            det = -det
        top = rows[rank]
        det = det * top[col] % p
        inv = pow(top[col], -1, p)
        for i in range(rank + 1, len(rows)):
            row = rows[i]
            if row[col]:
                factor = row[col] * inv
                for j in range(col, len(top)):
                    row[j] = (row[j] - factor * top[j]) % p
        rank += 1
    return rank, det


def permutation_columns():
    """ML 23261–23315. Test t in A * bar(t), without dividing."""
    for p, allowed, expected in [(3, [(0, 2)], 1), (5, [(3, 3), (4, 0)], 4)]:
        def mul(x, y):
            a, b = x
            c, d = y
            return (a*c + 2*b*d) % p, (a*d + b*c) % p

        def diff(x, a, b):
            return (1, 0) if x == p else ((x-a) % p, -b % p)

        table = []
        for x, y in permutations(range(p + 1), 2):
            row = [int(u == i) - int(u == p) for u in (x, y) for i in range(p)]
            for a, b in product(range(p), range(1, p)):
                t = mul(diff(x, a, b), diff(y, a, -b))
                assert t != (0, 0)
                row.append(int(any(mul(s, (t[0], -t[1])) == t for s in allowed)))
            table.append(row)
        n = p*(p+1)
        assert len(table) == len(table[0]) == n
        assert eliminate(table, p) == (n, expected)
        print(f"ML permutation columns p={p}  size={n}  determinant={expected} mod {p}")


def additive_cocycles():
    """ML 31074–31144 and 40287–40305. Include coefficients beyond the cutoff."""
    for p in (3, 5):
        q = p*p
        pivots = 0
        for n in range(2, 2*q-1):
            columns = [i for i in range(1, q) if 1 <= n-i < q]
            rows = [[int(i == j) - int(n-i == j) for j in columns] for i in columns]
            for a in range(1, q):
                for b in range(1, q):
                    c = n-a-b
                    if 0 < c < q:
                        rows.append([comb(a+b, a)*(j == a+b) - comb(b+c, b)*(j == a)
                                     for j in columns])
            if n <= q:
                divisor = p if n in (p, q) else 1
                generator = [comb(n, i)//divisor for i in columns]
                assert any(g % p for g in generator)
                assert all(sum(x*y for x, y in zip(row, generator)) % p == 0 for row in rows)
            rank, _ = eliminate(rows, p)
            assert len(columns) == min(n-1, 2*q-1-n)
            assert rank == len(columns) - int(n <= q)
            pivots += rank
        print(f"ML cocycles p={p}  degrees=2..{2*q-2}  total pivots={pivots}")


def projective_five():
    """ML 32870–32880 and 33024–33092. Check the entire operator on pairs."""
    X = range(6)  # 5 denotes infinity
    Y = list(permutations(X, 2))
    identity = tuple(X)
    projective = {}
    for a, b, c, d in product(range(5), repeat=4):
        det = (a*d-b*c) % 5
        if not det or (a or b or c or d) != 1:
            continue
        def image(u):
            x, y = (1, 0) if u == 5 else (u, 1)
            v = (c*x + d*y) % 5
            return 5 if v == 0 else (a*x+b*y)*pow(v, -1, 5) % 5
        g = tuple(map(image, X))
        assert len(set(g)) == 6 and g not in projective
        projective[g] = (1 if det in (1, 4) else -1)
    A = [g for g in projective if projective[g] == 1]
    assert len(projective) == 120 and len(A) == 60

    def compose(g, h):
        return tuple(g[x] for x in h)

    def cycle(g):
        h = g
        for j in range(1, 7):
            if h == identity:
                return j
            h = compose(g, h)
        raise AssertionError("unexpected order")

    # Each four-group gives three disjoint unordered pairs of fixed points.
    involutions = [g for g in A if cycle(g) == 2]
    roots = [g for g in A if cycle(g) == 5]
    assert (len(involutions), len(roots)) == (15, 24)
    triples = {}
    for g in involutions:
        edges = set()
        for h in involutions:
            if compose(g, h) == compose(h, g):
                edges.add(tuple(i for i in X if h[i] == i))
        assert sorted(x for edge in edges for x in edge) == list(X)
        partner = next(i for i, j in edges if j == 5)
        assert triples.setdefault(partner, edges) == edges
    assert set(triples) == set(range(5))

    def move(g, i):
        e = next((a, b) for a, b in triples[i] if 5 in (g[a], g[b]))
        return min(g[x] for x in e)

    # Conjugation acts on each four-group by its image on the three edges.
    P = {}
    for g, sign in projective.items():
        target = g[5], g[0]
        out = [[0]*5 for _ in range(2)]
        for i in range(5):
            j = move(g, i)
            assert {tuple(sorted((g[a], g[b]))) for a, b in triples[i]} == triples[j]
            out[0][j] = (4, -1, -1, -1, -1)[i]
            out[1][j] = sign*(0, 1, -1, -1, 1)[i]
        assert P.setdefault(target, out) == out
    assert set(P) == set(Y)
    for i, j in product(range(5), repeat=2):
        for r, s in product(range(2), repeat=2):
            k = (30 if r == 0 else 6) if r == s else 0
            assert sum(P[y][r][i]*P[y][s][j] for y in Y) == k*(5*(i == j)-1)

    def dot(u, v):
        return sum(a*b for a, b in zip(u, v))

    for z in Y:
        column = {y: int(y == z) for y in Y}
        for shift in (10, 6, 30):
            column = {(a, b): (6-shift)*column[a, b] +
                      sum(column[g[a], g[b]] for g in roots) for a, b in Y}
        if z == (0, 1):
            expected = [-4,1,1,1,1, 0,0,0,0,0, 0,1,2,-2,-1,
                        0,1,-1,2,-2, 0,1,-2,-1,2, 0,1,2,-2,-1]
            assert [column[y] for y in Y] == [120*x for x in expected]
        for y in Y:
            assert column[y] + 12*dot(P[y][0], P[z][0]) + 60*dot(P[y][1], P[z][1]) == 0
    print("ML quintic projectors  120 transformations  900 operator entries")


class Poly(dict):
    """Sparse integer polynomials in two variables, without term truncation."""

    def __add__(self, other):
        ans = self.copy()
        for key, value in other.items():
            ans[key] = ans.get(key, 0) + value
        return Poly((m, t) for m, t in ans.items() if t)

    def __sub__(self, other):
        return self + (-1)*other

    def __rmul__(self, a):
        return Poly((m, a*t) for m, t in self.items() if a*t)

    def __mul__(self, other):
        ans = Counter()
        for (a, b), x in self.items():
            for (c, d), y in other.items():
                ans[a+c, b+d] += x*y
        return Poly((m, t) for m, t in ans.items() if t)

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return Poly({(0, 0): 1})
        t = self**(n//2)
        sq = t*t
        return self*sq if n % 2 else sq

    def section(self, j):
        return Poly(((i, 0), v) for (i, k), v in self.items() if k == j)


def klein():
    """ML 6426 and 54017–54196. Work in Z[X,z], then Z[U,V]."""
    x, z = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    unit = x**0

    def binary(t, u):
        R = (t*u)**5
        B = u**10 - 11*R - t**10
        return t*u*B, B**2 + 250*R*B + 3125*R**2

    F, H = binary(x, unit)
    # ML 6440–6454. Reduce the second transformation at c^2+c=1.
    def quadratic_remainder(p):
        r = Poly(p)
        while r and max(j for _, j in r) >= 2:
            k = max(j for _, j in r)
            r = r - r.section(k)*z**(k-2)*(z**2+z-unit)
        return r

    Fm,Hm = binary(z-x, unit+z*x)
    assert not quadratic_remainder(Fm-(unit+z**2)**6*F)
    assert not quadratic_remainder(Hm-(unit+z**2)**10*H)
    assert all(i % 5 == 1 for i,j in F) and all(i % 5 == 0 for i,j in H)
    assert (x**2+10*x+5*unit)**3-1728*x == (x**2+4*x-unit)**2*(x**2+22*x+125*unit)

    def partial(p, degree, first):
        result = Poly()
        for (i,j), coeff in p.items():
            assert j == 0 and 0 <= i <= degree
            n = i if first else degree-i
            if n:
                result[i-int(first),0] = n*coeff
        return result

    FT, FU = partial(F,12,True), partial(F,12,False)
    assert partial(FT,11,True)*partial(FU,11,False)-partial(FT,11,False)**2 == (-121)*H
    Z, W = x + z*FU, unit - z*FT
    assert Z == x + z*(11*x - 66*x**6 - x**11)
    assert W == unit + z*(11*x**10 + 66*x**5 - unit)
    f, g = binary(Z, W)
    assert not f.section(1)
    T = Poly((m, -v//20) for m, v in g.section(1).items())
    assert (-20)*T == g.section(1) and T[0, 0] == 1
    assert T**2 == H**3 - 1728*F**5

    def extract(poly, n, delta, nu, count):
        entries = []
        for i in range(n+1):
            remainder = poly.section(i)
            e = (i+nu) % 2
            for k in range((i+nu)//6 + 1):
                u = (i+nu-6*k-3*e)//2
                if u < 0:
                    continue
                lead = 5*k + delta
                C = remainder.get((lead, 0), 0)
                if C:
                    assert C % (27**k) == 0
                    entries.append((C, i, k, u, e))
                    remainder = remainder - C*F**lead*H**u*T**e
            assert not remainder
        assert all(i <= n for j, i in poly)
        assert len(entries) == count
        return entries

    fc = extract(f, 12, 1, 0, 19)
    gc = extract(g, 20, 0, 2, 51)
    for d, vh, vt, wanted in ((1,2,2,[(-4,12,2,0,0),(-5,19,3,0,1)]),
                               (5,4,4,[(0,0,0,0,0),(3,1,0,0,1)])):
        for rows, target in zip((fc, gc), wanted):
            weights = sorted((order(C,3) + k*d + u*vh + e*vt - i, i, k, u, e)
                            for C, i, k, u, e in rows)
            assert weights[0] == target and weights[1][0] > target[0]
        assert 3*wanted[1][0] - d - 5*wanted[0][0] == 4

    # ML 54321–54379 and 61923–61964. Check ties as well as unique minima.
    def weights(rows, d, vh, vt, r):
        return sorted((order(C,3)+k*d+u*vh+e*vt-r*i, i,k,u,e) for C,i,k,u,e in rows)

    ff, gg = (weights(rows, 1,2,2,2) for rows in (fc,gc))
    assert ff[0] == (-16,12,2,0,0) and ff[1][0] >= -14
    assert gg[:2] == [(-24,19,3,0,1),(-24,20,3,2,0)] and gg[2][0] >= -22
    ff, gg = (weights(rows, 1,2,2,3) for rows in (fc,gc))
    assert ff[0] == (-28,12,2,0,0) and ff[1][0] > -28
    assert gg[0] == (-44,20,3,2,0) and gg[1][0] > -44
    assert -44*3 - 1 + 5*28 == 7
    ff, gg = (weights(rows, 5,3,4,1) for rows in (fc,gc))
    assert ff[0] == (0,0,0,0,0) and ff[1][0] > 0
    assert gg[:2] == [(3,0,0,1,0),(3,1,0,0,1)] and gg[2][0] > 3
    assert (1,0,0,0,0) in fc and (1,0,0,1,0) in gc and (-20,1,0,0,1) in gc
    for b0,b1 in product((1,2), repeat=2):
        v = b0*pow(b1,-1,3) % 3
        assert (v**19*(b0+b1*v)+b1) % 3 == 0

    pairs = []
    for a, b in product(range(3), range(9)):
        s = (0,-1,1)[b % 3]
        if (4*a**3+b*b) % 3 == 0 or (s**3+3*a*s+b) % 9 == 0:
            continue
        pairs.append((a, b))
        A, B = a*unit+3*x, b*unit+9*z
        D0, H1, T1 = -16*(4*A**3+B**2), -16*A, -32*B
        for entries, n, mod, target in ((fc,12,243,81), (gc,20,2187,729)):
            total = Poly()
            for C, i, k, u, e in entries:
                total = total + (C//27**k)*B**(n-i)*D0**k*H1**u*T1**e
            assert {m: t % mod for m, t in total.items() if t % mod} == {(0,0): target}
    assert pairs == [(a,b) for a, bs in enumerate(((2,4,5,7),(1,2,3,6,7,8),(3,6))) for b in bs]
    assert 3 + 3*order(729, 3) - 5*order(81, 3) == 1
    print("ML Klein forms  19 + 51 nonzero coefficients  4 unique minima  24 polynomial remainders")


def nullspace(size, rows):
    """Sparse rational elimination. Return one integer multiple of each basic solution."""
    pivots = {}
    for values in rows:
        row = {i: Q(v) for i, v in values.items() if v}
        while row:
            k = max(row)
            entry = row.pop(k)
            if k not in pivots:
                pivots[k] = {j: -v/entry for j, v in row.items()}
                break
            for j, v in pivots[k].items():
                t = row.get(j, 0)+entry*v
                if t:
                    row[j] = t
                else:
                    row.pop(j, None)
    result = []
    for free in sorted(set(range(size)) - set(pivots)):
        vector = [Q(0)]*size
        vector[free] = Q(1)
        for k in sorted(pivots):
            vector[k] = sum((v*vector[j] for j, v in pivots[k].items()), Q(0))
        den = lcm(*(v.denominator for v in vector))
        result.append([int(den*v) for v in vector])
    return result


def symbols(level, tests, dimensions):
    """ML 60930–61045. Bottom-row orbits, additive edges and rational kernels."""
    reps = []
    index = {}
    units = [i for i in range(level) if gcd(i, level) == 1]
    for c in range(level):
        for d0 in range(level):
            if (c, d0) in index or gcd(c, d0, level) != 1:
                continue
            if not c:
                a, b, d = 1, 0, 1
            else:
                d = d0
                while gcd(c, d) != 1:
                    d += level
                a = pow(d, -1, c)
                b = (a*d-1)//c
            assert a*d-b*c == 1
            for j in units:
                key = c*j % level, d*j % level
                assert key not in index
                index[key] = len(reps)
            reps.append((a,b,c,d))

    def coord(c, d):
        return index[c % level, d % level]

    def relations():
        for i, (_, _, c, d) in enumerate(reps):
            yield Counter([i, coord(d, -c)])
            yield Counter([i, coord(d, -c-d), coord(-c-d, c)])

    @lru_cache(maxsize=8192)
    def chain(a, c):
        old, new, sign = 1, 0, -1
        path = []
        while c:
            n, r = divmod(a, c)
            a, c = c, r
            new, old = old+n*new, new
            path.append(coord(new, sign*old))
            sign = -sign
        return path

    def hecke(p, rep):
        a, b, c, d = rep
        row = Counter()
        for i in range(p):
            row.update(chain(a+i*c, p*c))
            row.subtract(chain(b+i*d, p*d))
        if level % p:
            row.update(chain(p*a, c))
            row.subtract(chain(p*b, d))
        return row

    def pairing(row, vector):
        return sum(x*vector[i] for i, x in row.items())

    def equations(p, value):
        for i, rep in enumerate(reps):
            row = hecke(p, rep)
            row[i] -= value
            yield {j: pairing(row, v) for j, v in enumerate(basis)}

    basis = nullspace(len(reps), relations())
    observed = [len(reps),len(basis)]
    for p, value in tests:
        solutions = nullspace(len(basis), equations(p, value))
        basis = [[sum(c*v for c, v in zip(sol, row)) for row in zip(*basis)]
                 for sol in solutions]
        observed.append(len(basis))
    assert observed == dimensions
    for row in relations():
        assert all(pairing(row, v) == 0 for v in basis)
    for p, value in tests:
        assert all(not any(eq.values()) for eq in equations(p, value))

    # A simultaneous eigenline and its conjugate have the same rational eigenvalues.
    v = basis[0]
    pos = next(i for i, a in enumerate(v) if a)
    pivots = [next(i for i,a in enumerate(w) if a) for w in basis]

    @lru_cache(maxsize=None)
    def coefficient(p):
        rows = {i: hecke(p, reps[i]) for i in set(pivots)}
        ratio = Q(pairing(rows[pos], v), v[pos])
        assert ratio.denominator == 1
        for i, row in rows.items():
            assert all(pairing(row,w) == ratio*w[i] for w in basis)
        return int(ratio)

    def full_check(p):
        assert all(not any(eq.values()) for eq in equations(p, coefficient(p)))

    print(f"ML additive symbols  L={level}  dimensions={observed}")
    return coefficient, full_check


def legendre(x, p):
    r = pow(x, (p-1)//2, p)
    return -1 if r == p-1 else r


def short_trace(p, A, B):
    return -sum(legendre(x**3 + A*x + B, p) for x in range(p))


def coefficient_list(limit, level, prime_value):
    """Multiplicativity and the weight-two local recurrence."""
    coeff = [0, 1] + [0]*(limit-1)
    divisors = primes(limit)
    for n in range(2, limit+1):
        p = next(q for q in divisors if n % q == 0)
        j = n//p
        coeff[n] = prime_value(p)*coeff[j]
        if j % p == 0 and level % p:
            coeff[n] -= p*coeff[j//p]
    return coeff


def exceptional_curves():
    """ML 60870–61102, 61220–61235, 61334–61341 and 61727–61769."""
    data = [
        (50, -75, -2950, 3, -Q(25,2), 75, 540),
        (50, -435, -4210, -15, -Q(121945,32), 75, 2700),
        (50, 3165, 31070, -15, Q(46969655,32768), -225, 9600),
        (50, -18075, -935350, 3, -Q(349938025,8), -225, 120),
        (338, 429, 10478, -3, Q(11,2)**3, 26, (-39, 1573)),
        (338, -46371, -3907618, -3, -Q(1189,32)**3, 286, (21853, -32799)),
    ]
    models = {50: [], 338: []}
    for level, a, b, d, j, u, pair in data:
        A, B = a*d*d, b*d**3
        models[level].append((A,B))
        disc = -16*(4*A**3 + 27*B**2)
        assert Q((-48*A)**3, disc) == j
        special = j if level == 50 else j-1728
        ell = isqrt(level//2)
        assert special.denominator % ell
        assert order(special.numerator, ell) in ((1,2) if level == 50 else (1,))
        assert (72*(6*disc)**3) % (2**18*3**5*ell**2) == 0
        for q in [2,3,isqrt(level//2)]:
            assert disc % q == 0
            disc //= q**order(disc, q)
        assert abs(disc) == 1
        if level == 50:
            assert 3*u**4 + 6*A*u*u + 12*B*u - A**2 == 0
            assert u**3 + A*u + B == pair**2*(1 if u == 75 else -3)
        else:
            v, w = pair
            assert (v+w-u**2, u*(w-v), 3*v*w) == (2*a,4*b,-a*a)
            ds = (u*u-4*v, u*u-4*w)
            assert all(any(n % q == 0 and n//q > 0 and isqrt(n//q)**2 == n//q
                           for n in ds) for q in [13,-39])

    for level, tests, dimensions, bad, traces in (
        (50, [(7,2)], [90,15,2], (-1,1,0),
         {7:2, 11:-3, 13:-4, 17:-3, 19:5, 23:6, 29:0, 31:2, 37:2, 43:-4}),
        (338, [(5,-3),(7,-3)], [546,91,6,2], (1,-1,0),
         {5:-3, 7:-3, 11:0, 17:-3, 19:-6, 31:0, 43:1, 61:-8}),
    ):
        ap, check_all = symbols(level, tests, dimensions)
        ell = isqrt(level//2)
        assert [ap(p) for p in (2,3,ell)] == list(bad)
        for p in (2,3,ell,*traces):
            check_all(p)
        for p, expected in traces.items():
            assert ap(p) == expected
            assert all(short_trace(p, A, B) == expected for A,B in models[level])
        print(f"ML exceptional comparisons  L={level}  point counts={len(models[level])*len(traces)}")
        if level == 50:
            coeffs = coefficient_list(30, level, ap)
            for n in range(1, 31):
                if gcd(10,n) == 1:
                    assert (coeffs[n] - sum(d for d in range(1,n+1) if n % d == 0)) % 3 == 0
            continue
        chosen = [p for p in primes(2184) if 78 % p and (p % 3 == 2 or pow(p,6,13) != 1)]
        values = [ap(p) for p in chosen]
        result = len(values), sum(a*a for a in values), sum((a % 3)**2 for a in values)
        assert result == (246,237843,0)
        print(f"ML twist comparison  primes, sum of squares, residual squares={result}")


def cubic_coordinates():
    """ML 61161–61171, 61295–61325 and 61398–61488."""
    # ML 61172–61216 and 61258–61265. Norms and splitting for the three bases.
    for d, bound, counts in [
        (-39,12,{2:2,3:1,5:2,7:0,11:2,13:1}),
        (13,5,{2:0,3:2,5:0,13:1}),
        (-3,3,{2:0,3:1,5:0}),
    ]:
        constant = (1-d)//4
        assert 2+abs(constant) == bound
        assert set(primes(bound)) <= set(counts)
        for p,count in counts.items():
            assert sum((x*x-x+constant)%p == 0 for x in range(p)) == count
    assert [(a*a-d)//4 for a,d in ((5,-39),(3,13),(1,13),(1,-39),(7,-39))] == [16,-1,-3,10,22]
    for p,signs in [(43,(-1,-1)),(61,(1,-1))]:
        assert [legendre(d,p) for d in (-3,13)] == [1,1]
        assert (legendre(-1,p),legendre(2,p)) == signs

    def rational(p, a):
        root = next(r for r in range(2,p) if (r*r+r+1) % p == 0)
        return (1,root,p-1-root).index(pow(a, (p-1)//3, p))

    def mul(p, u, v):
        a,b = u
        c,d = v
        return (a*c-b*d) % p, (a*d+b*c-b*d) % p

    def power(p, u, k):
        result = (1,0)
        while k:
            if k & 1:
                result = mul(p, result, u)
            u = mul(p, u, u)
            k //= 2
        return result

    def quadratic(p, t):
        return [(1,0),(0,1),(p-1,p-1)].index(power(p, t, (p*p-1)//3))

    def other(p, d, inputs):
        s = next(r for r in range(1,p) if (3*r*r+d) % p == 0)
        return [quadratic(p, ((a+s)*pow(2,-1,p) % p,s)) for a in inputs]

    def symmetric(p):
        x,y,z = [rational(p,u) for u in (2,3,5)]
        return [v % 3 for v in (x*x,y*y,z*z,x*y,x*z,y*z)]

    def alternating(p):
        result = [(p*p-1)//3 % 3]
        for u,w,j,a,b in [(2,3,1,1,1),(2,5,2,1,1),(3,5,1,2,-1)]:
            assert a**3 + b**3*u**j == w
            r = pow(u, pow(3,-1,p-1), p)
            def alpha(t):
                x,y = power(p,t,j)
                return (a+b*x) % p, b*y % p
            A, B = alpha((0,r)), alpha((-r,-r))
            beta = mul(p,A,mul(p,B,B))
            result.append(2*quadratic(p,beta) % 3)
        return result

    for rows, expected in [
        ([[rational(p,u) for u in (2,3,13)] for p in (7,19,31)], "210 112 021"),
        ([other(17,-39,[5])], "1"),
        ([other(p,13,[3,1]) for p in (5,11)], "22 01"),
        ([symmetric(p) for p in (7,13,19,31,37,43)], "111212 110100 111111 011002 111221 011001"),
        ([alternating(p) for p in (11,17,23,29)], "1202 0122 2111 1211"),
    ]:
        assert rows == [list(map(int,r)) for r in expected.split()]
        assert eliminate(rows,3)[0] == len(rows)
    print("ML cubic coordinates  16 rows  block ranks=3,1,2,6,4")


def rank_bounds():
    """RA 390–465, 477–610. Fixed inequalities plus monomial controls."""
    r = {1:Q(1), 5:Q(45,100), 7:Q(38,100), 11:Q(31,100), 13:Q(28,100)}
    assert all(n*v*v >= 1 for n,v in r.items())
    assert sum(v/n for n,v in r.items()) + (r[11]+r[13])/3 < Q(7,5)
    assert Q(7,5)**2-1 == Q(24,25)
    assert (96**19 << 576).bit_length()+7 == 709
    base = Q(13,12)**16 / Q(4,3)**5
    assert base < 1 and base**704 * 800**16 < 1
    for n, a, power in [(5,134,5),(7,88,5),(8,595,1),(10,563,1)]:
        assert n**power*a**4 > 1000**4
    assert 1+Q(134+88,1000)+Q(2,3)*Q(595+563,1000) == Q(1994,1000)
    assert 25**5 < 56**4 and 49**5 < 130**4
    assert Q(1994,1000)-Q(1,56)-Q(1,130) < Q(197,100)
    V = 2**256
    assert 81**2 * 2**19 < 2**32
    assert 2*V > 64+9*259 and (2*V+1)**9 < 2**(9*259)
    assert Q(81,2**32)+Q(4,2**64)+81*Q(18,19)**710 < Q(1,2**18)
    assert (1-Q(1,2**19))/Q(197,100)**2-Q(1,2**18) > Q(257,1000)
    assert Q(257,1000)-Q(4,800) > Q(1,4)
    assert 800*sum(comb(709,r)*3**(709-r) for r in range(5*709//16+1,710)) < 4**709
    count = 0
    for n in range(1,24):
        for i in range(n+1):
            full = 0
            for m in range(n+1):
                left = (-3)**i * comb(n-i,m)
                right = sum(3**j*comb(n-j,m-j)*comb(i,j)*(-3)**(i-j)
                            for j in range(min(i,m)+1))
                assert left == right
                full += left*3**(n-m)
                count += 1
            assert Q(full,4**n) == Q(-9,4)**i
    print(f"RA majorant, precision four and binomial cutoff  monomial coefficient controls={count}")


def duplication():
    """EQ 5273–5291. Compute both determinants over Z[A,B], with no specialization."""
    one = Poly({(0,0):1})
    zero = Poly()
    a, b = Poly({(1,0):1}), Poly({(0,1):1})

    def sylvester(f, g):
        n = len(f)+len(g)-2
        rows = []
        for p, q in ((f,g), (g,f)):
            for j in range(len(q)-1):
                rows.append([zero]*j+p+[zero]*(n-len(p)-j))
        # Accumulate the signed permutation expansion by subsets of columns.
        layer = {0: one}
        for row in rows:
            next_layer = {}
            for mask, v in layer.items():
                for j, t in enumerate(row):
                    bit = 1 << j
                    if mask & bit or not t:
                        continue
                    key = mask | bit
                    sign = (-1)**((mask >> j).bit_count())
                    next_layer[key] = next_layer.get(key, zero)+sign*v*t
            layer = next_layer
        return layer[(1 << n)-1]

    disc = 4*a**3 + 27*b**2
    assert sylvester([one,zero,a,b], [3*one,zero,a]) == disc
    assert sylvester([one,zero,-2*a,-8*b,a**2], [zero,4*one,zero,4*a,4*b]) == 256*disc**2
    B0, det = 40320*8**7, 40320*8**8
    assert 2*(96*31+det+B0*(1+det)+96+120*3**4) < 2**90
    print("EQ two symbolic Sylvester determinants and common height constant")


def matching():
    """UC 618–677. Reduce all signed matchings by decreasing crossing number."""
    layers = [Counter() for _ in range(29)]

    def crossings(edges):
        return [(i,j) for i,(a,b) in enumerate(edges) for j,(c,d) in enumerate(edges)
                if a < c < b < d]

    for perm in permutations(range(4)):
        sign = (-1)**sum(a > b for i,a in enumerate(perm) for b in perm[i+1:])
        for bits in product((0,1), repeat=4):
            edges = tuple((2*i+k, 8+2*perm[i]+(k+bits[i])%2)
                          for i in range(4) for k in (0,1))
            layers[len(crossings(edges))][edges] += sign*(-1)**sum(bits)
    assert sum(sum(map(abs, layer.values())) for layer in layers) == 384
    weights, count = [], 0
    for depth in range(28,0,-1):
        weights.append(sum(map(abs, layers[depth].values())))
        for edges, v in layers[depth].items():
            if not v:
                continue
            count += 1
            i, j = crossings(edges)[0]
            a,b = edges[i]
            c,d = edges[j]
            keep = [edge for k,edge in enumerate(edges) if k not in (i,j)]
            for extra in ([(a,c),(b,d)], [(a,d),(c,b)]):
                reduced = tuple(sorted(keep+extra))
                new_depth = len(crossings(reduced))
                assert new_depth < depth
                layers[new_depth][reduced] -= v
    assert not any(layers[0].values())
    assert weights == [1,5,11,15,19,31,49,77,93,129,191,219,246,336,
                       502,688,881,1091,1469,1935,2661,3931,5639,7763,
                       10365,15641,22609,25805]
    assert count == 14753 and sum(weights) == 102402
    assert Q(102402,256*1024)+Q(24,64) < 1
    assert Q(3,2)*Q(2**28-1,2**31)+Q(24,64) < 1
    print("UC 384 initial matchings  14753 reductions  absolute weight=102402  residual=0")


def comparison_constants():
    """Checks across SG, SR, CE, EQ, the receiving papers and arithmetic volumes."""
    # SG 1.2 and 8.2. Verify the constant bounds after r/(r+1)^2 <= 1/4.
    tau = Q(1,512)
    e = Q(1,512)
    v = tau + Q(1,128)*(1+e)
    assert v < Q(1,64)
    assert Q(7,8)+Q(3,1024)+Q(1,64) < Q(15,16)
    assert Q(3,256)+Q(1,64)+Q(15,16) == Q(247,256) < Q(31,32)
    assert Q(1,32)+Q(3,1024)+Q(1,128)+Q(15,16) == Q(1003,1024) < Q(127,128)
    assert Q(19,4096) < Q(1,128)
    for k in range(16,1025,16):
        assert 2**(k//16)*(Q(1,2)**k+Q(3,4)**k) <= Q(1,2)**(k//16)

    # SR 2–5 and CE 9.5. Affine bounds compared at constant and basis coefficients.
    assert 64*4*Q(9,8) == 288
    for one, price, var in [(1,0,0),(0,1,0),(0,0,1)]:
        N = 2**16*(one+price+var)
        M = 2**100*(one+price+var)
        assert 288*price+(144+Q(9,2))*var+2*one <= N
        short = 2**20*((2**33+2)*one+24*N)
        assert max(short,32*(short+8*one)+Q(N,2)) <= 2**62*N
        assert 2**70*N <= M
        assert 2**32*one + 16*M*2**20 + 2**21*one + 2*var < 2**32*M
    assert 2+Q(4,64) < 4
    for d in (0,1):  # constant and slope of the affine endpoint bound
        c = 1-d
        P = 2048*(d+16*c)
        d1 = d+P+4*c
        Q0 = 2048*(d1+32*c)
        assert d1+Q0+32*c < 2**25*(d+64*c)

    # EQ 11437–11447. Trace of adj(P) adj(Q).
    trace = Q(-1,20)*Q(1,20)+2-1
    assert trace == Q(399,400)
    assert trace / Q(11,10)**2 == Q(399,484) > Q(3,4)

    # EQ 19159–19207. Both sharp rows with independent rho and eta coefficients.
    for rho, eta in ((1,0),(0,1)):
        for signs, u4, values in [((-1,1,1,-1,1,1),-6*rho-eta,(-eta,8*rho+eta)),
                                   ((1,-1,-1,-1,1,1),10*rho+eta,(4*rho+eta,-eta))]:
            P = {(i,j):rho*s for (i,j),s in zip(((0,0),(0,1),(1,0),(1,1),(1,2),(2,1)),signs)}
            u = {(0,0):Q(u4,4), (0,1):0, (1,0):0}
            for (i,j), t in P.items():
                u[i+1,j+1] = t-u[i,j]
            def second(t):
                return u[t,t+1]+u[t+2,t+1]+u[t+1,t]+u[t+1,t+2]-4*u[t+1,t+1]
            assert tuple(map(second,range(2))) == values

    # XII–XIV and EQ 22504–22542. Use rational numbers for all small fractions.
    z = Q(3,2**40)
    zh, zv = Q("0.00100001"), Q("0.00100005")
    assert Q("0.001000001")+2*z < zh < zh+z < Q("0.00100002") < zv
    t = Q(1,10**300)
    r0 = t-t*t
    big, small = r0+t*t/8, t*t/2
    assert big+small < t and big+20*((1-r0)/20) > 1 and (3*10**600)*small > 1
    assert 100+4000000-2*4000500 == -4000900
    print("SG SR CE EQ signed, two-direction, paired-error and return margins")


def restricted_lines():
    """ML 6007–6077, 6116–6155, 6219–6236, 6284–6354."""
    for p, size in [(7,8),(11,16)]:
        for scalar in (1,5):
            assert 1+sum(1+legendre(x*(x+scalar)*(x+16*scalar),p) for x in range(p)) == size

    def invariant(w):
        return (w*w+10*w+5)**3/w

    values = {invariant(-Q(25,2))}
    for u,V,t0,w0 in ((-2,0,-1,-10),(-1,3,-Q(3,2),-Q(25,8)),(-1,-3,0,None),
                      (-Q(1,2),0,-Q(1,2),0),(Q(1,2),0,Q(3,2),-40),(2,0,-3,0)):
        u = Q(u)
        assert V**2 == (4*u**2-1)*(4-u**2)
        t = (V-3*u)/(2*(u-1))
        assert t == t0
        if t:
            a = -u-2-3*t/(u-1)
            w = (1-a*a-t*t)/t-11
            assert w == w0
            if w:
                values.add(invariant(w))
    assert values == {-Q(25,2),-Q(121945,32),Q(46969655,32768),-Q(349938025,8)}

    def sqrtq(x):
        y = Q(isqrt(x.numerator), isqrt(x.denominator))
        assert y*y == x
        return y

    ts = set()
    for X in (0,-1,-16,4,-4):
        u = Q(X+16,4)
        if u == 3:
            ts.add(u-5)
        else:
            root = sqrtq(u*(4*u-15)*(u-4))
            ts.update((v-u)/(2*(u-3)) for v in (root, -root))
    assert ts == {0,-2,-Q(5,2)}
    assert {invariant(t**3) for t in ts if t} == {Q(11,2)**3,-Q(1189,32)**3}

    # Represent a+b*sqrt(5) by two rational coordinates.
    def add(*values):
        return tuple(map(sum,zip(*values)))

    def mult(l,r):
        a,b = l
        c,d = r
        return a*c+5*b*d, a*d+b*c

    def scale(a,v):
        return a*v[0],a*v[1]

    def div(l,r):
        x,y = r
        return mult(l, scale(Q(1)/(x*x-5*y*y),(x,-y)))

    for sig, tau, w0, mod19 in (
        (-1,1,(-Q(25,2),-Q(5,2)),(15,5)),(-1,-1,(-125,-50),(4,6)),
        (1,1,(-5,-2),(0,0)),(1,-1,(Q(125,2),Q(55,2)),(17,9)),
    ):
        u = (Q(sig,2),Q(1,2))
        u1 = add(u,(-1,0))
        t = div(mult(u,(-3,tau)),scale(2,u1))
        a = add(scale(-1,u),(-2,0),div(scale(-3,t),u1))
        w = add(div(add((1,0),scale(-1,mult(a,a)),scale(-1,mult(t,t))),t),(-11,0))
        assert w == w0
        for b, target in zip((9,-9),mod19):
            y = Q(w[0]+b*w[1])
            r = y.numerator*pow(y.denominator,-1,19) % 19
            assert pow(r*r+10*r+5,3,19)*pow(r,-1,19) % 19 == target
        if mod19 == (0,0):
            assert add(mult(w,w),scale(10,w),(5,0)) == (0,0)
    print("ML restricted lines  4 auxiliary counts  6 rational rows  4 quadratic rows  6 invariants")


def local_tables():
    """ML 3331–3346, 6986–7008, 18488, 50245–50266, 51925–51944, 52493–52501."""
    # In Z[i], (1-i)^3 divides a+bi iff a+b and a-b are multiples of four.
    for p, expected in ((2,4),(3,6)):
        def norm(a,b):
            return a*a+b*b-(a*b if p==3 else 0)
        units = [(x,y) for x,y in product(range(-2,3), repeat=2) if norm(x,y)==1]
        def residue(a,b):
            return ((a+b)%4,(a-b)%4) if p==2 else (a%3,b%3)
        all_units = {residue(a,b) for a,b in product(range(4 if p==2 else 3), repeat=2)
                     if norm(a,b) % p}
        assert len(all_units) == len(units) == expected
        assert {residue(*pair) for pair in units} == all_units

    def mul3(x,y):
        a,b,c,d = x
        e,f,g,h = y
        return tuple(v % 3 for v in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))

    x, y = (0,1,2,0), (1,1,1,2)
    z = mul3(x,y)
    trace_zero = {v for v in product(range(3),repeat=4)
                  if (v[0]+v[3])%3 == 0 and (v[0]*v[3]-v[1]*v[2])%3 == 1}
    assert trace_zero == {tuple(sign*t % 3 for t in v) for sign in (-1,1) for v in (x,y,z)}
    assert all(mul3(v,v)==(2,0,0,2) for v in trace_zero)
    assert eliminate([v[:3] for v in (x,y,z)],3)[0] == 3
    assert eliminate([(2,0,0),(2,1,0),(2,0,1)],5)[0] == 3

    def disc(a,b):
        return -16*(4*a**3+27*b*b)
    smooth = [(a,b) for a,b in product(range(5), repeat=2) if disc(a,b)%5]
    assert len(smooth) == 20
    assert max(abs(short_trace(5,a,b)) for a,b in smooth) == 4
    for r,nu2,A,B,ap in ((1,1,-3,-1,-1),(1,-1,-3,5,4),
                           (2,1,-81,486,-2),(2,-1,81,243,2)):
        assert short_trace(5,A,B) == ap and disc(A,B)%5 and (ap*ap-20)%3 == 2
        assert order(disc(A,B),3) == (4 if r==1 else 12)
        assert (nu2+((B-2)//3 if r==1 else A//81))%3 == 0
    signs = (-1,1)
    units = (-4,-2,-1,1,2,4)
    models = [(3*h,9,3) for h in signs]+[(3*h,3*g,3) for h,g in product(signs,repeat=2)]
    models += [(-3*s*s,2*s**3+3*g,4) for s,g in product(signs,units)]
    models += [(27,3*g,5) for g in units]
    assert len(models) == len(set(models)) == 24
    assert all(order(disc(a,b),3)==d for a,b,d in models)
    def cls(u):
        return min(u%9,(-u)%9)
    expected = set(product((1,2),(1,2,4)))
    assert {((-s)%3,cls(16*g*(4*s+3*g))) for s,g in product(signs,units)} == expected
    assert {((-g)%3,cls(4*g**4)) for g in units} == expected
    for h,g in product(signs,repeat=2):
        assert order(disc(-3,-g*(9+2*h)),3) == 5
    print("ML primary units and small groups  20 smooth models mod 5  24 local equations  2 x 6 unit classes")


def delta_series():
    """ML 15620–15636. Delta from normalized E4 and E6."""
    def sigma(n, k):
        return sum(d**k for d in range(1,n+1) if n%d == 0)
    E4 = [1]+[240*sigma(n,3) for n in range(1,16)]
    E6 = [1]+[-504*sigma(n,5) for n in range(1,16)]
    values = []
    for n in range(16):
        cube = sum(E4[i]*E4[j]*E4[n-i-j] for i in range(n+1) for j in range(n+1-i))
        square = sum(E6[i]*E6[n-i] for i in range(n+1))
        values.append(Q(cube-square,1728))
    assert values == [0,1,-24,252,-1472,4830,-6048,-16744,84480,-113643,-115920,
                      534612,-370944,-577738,401856,1217160]
    assert sum(abs(values[n])/128**(n-1) for n in range(2,16)) < Q(1,4)
    assert 16*2**15*17**14 < 128**15 and Q(18,17)**14/128 < Q(1,2)
    print("ML discriminant series  coefficients 0 through 15 and tail margins")


def eleven_example():
    """ML 2924–2992. Independent example at level 11, outside the concluding route."""
    N = 54

    def series_product(*vectors):
        answer = [1]+[0]*N
        for vector in vectors:
            answer = [sum(answer[n-i]*vector[i] for i in range(n+1))
                      for n in range(N+1)]
        return answer

    def linear(weights, series):
        return [sum(w*a for w,a in zip(weights,coeffs)) for coeffs in zip(*series)]

    @lru_cache(maxsize=None)
    def digit(i):
        out = Counter()
        for b in (1,i,-1-i):
            out[0,0] += 11
            for j in range(11):
                out[0,b*j%11] += 2*j
            for n in range(1,N+1):
                for exponent in range(n,N+1,n):
                    out[exponent,-b*n%11] += 22
                    out[exponent,b*n%11] -= 22
        return {k:t for k,t in out.items() if t}

    def column(digits):
        result = {(0,0):1}
        for i in digits:
            next_result = Counter()
            for (a,b),v in result.items():
                for (h,k),w in digit(int(i)).items():
                    if a+h <= N:
                        next_result[a+h,(b+k)%11] += v*w
            result = {k:t for k,t in next_result.items() if t}
        out = [0]*(N+1)
        for (a,b),v in result.items():
            out[a] += (11*(b==0)-1)*v
        return [Q(110*t,22**len(digits)) for t in out]

    def fricke(i,j):
        def trans(digit_i, u):
            s = [0]*(N+1)
            for r in (1,digit_i,-1-digit_i):
                b = u*r % 11
                s[0] += 2*b-11
                for m in range(1,7):
                    for n in range(m,7,m):
                        s[n] += 22*((m==11-b)-(m==b))
            return s
        ones = [Q(11*110,22**2)]*10
        return linear(ones,[series_product(trans(i,u),trans(j,u)) for u in range(1,11)])

    weights = [Q(5,7260), -Q(1,7260)]
    f = linear(weights,[column("12"),column("11")])
    assert f[:31] == [0,1,-2,-1,2,1,2,-2,0,-2,-2,1,-2,4,4,-1,-4,-2,4,0,2,2,-2,-1,0,-4,-8,5,-4,0,2]
    assert linear(weights,[fricke(1,2),fricke(1,1)])[:7] == [-x for x in f[:7]]
    for p,ap in [(2,-2),(3,-1),(5,1),(11,1)]:
        points = 1+sum((y*y+y-x**3+x*x+10*x+20)%p == 0 for x,y in product(range(p),repeat=2))
        assert p+1-points == ap == f[p]
        if p != 11:
            for n in range(7):
                assert f[n*p] + (p*f[n//p] if n%p==0 else 0) == ap*f[n]

    C = [column(row) for row in ("222233","222255","134555","113335","233334","333355")]
    U = linear([Q(2*k,219615) for k in (695,44,7,-237,-457,-508)],C)
    W = linear([Q(k,605) for k in (-5,-8,-112,87,-98,22)],C)
    V = series_product(f,f,f)
    assert U[:2] == [0,36] and W[0] == -216 and V[:4] == [0,0,0,1]
    A, B = -31*432, -2501*432
    assert series_product(W,W,V) == linear([1,A,B],
        [series_product(U,U,U),series_product(U,V,V),series_product(V,V,V)])
    def deriv(h):
        return [j*t for j,t in enumerate(h)]
    assert linear([3,-3],[series_product(deriv(U),V),series_product(U,deriv(V))]) == series_product(W,V,f)
    print("ML optional level 11 certificate  30 coefficients  Fricke and Hecke  two identities through q^54")


def return_constants():
    """The LW 7.6 and EQ 4–5, 9 height and precision margins."""
    # After m > N >= 64h and N/36 <= d <= N/16.
    assert Q(2,3)**2/16 == Q(1,36)
    assert 1-Q(6,16) == Q(5,8)
    assert 1/(2*Q(5,8)*Q(1,2)) <= 2
    assert Q(3,1)/Q(5,8) == Q(24,5)
    assert 1/(1+Q(2,16)) == Q(8,9)
    assert 4*13**2 == 676 and 24*11 == 264
    assert Q(12,10**6)+Q(792*676,10**11) < Q(2,10**5)
    c = Q(8,9)*(1-Q(2,256))-Q(24,5*256)-Q(2,10**5)
    assert 4*36 < 169*c
    assert Q(8,9)*Q(15,16)**2-Q(1,100) > Q(3,4)
    assert Q(17,16)**2+Q(1,100) < Q(5,4)
    assert Q(14*14,400*10**40) < Q(1,16)**2
    print("W height  two-position loss below 2/10^5  squared distance constant 169  strict frame margins")


def main():
    rank_bounds()
    duplication()
    permutation_columns()
    additive_cocycles()
    projective_five()
    primary = (local_tables, restricted_lines, delta_series, klein)
    for check in primary:
        check()
    exceptional_curves()
    cubic_coordinates()
    eleven_example()
    matching()
    comparison_constants()
    return_constants()
    print("PASS  all listed exact finite checks")


if __name__ == "__main__":
    main()
