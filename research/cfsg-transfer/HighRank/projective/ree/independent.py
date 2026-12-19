"""Independent exact replay of R5. Requires only Python 3.10 or later.

Run with python -B -X utf8 independent.py in this directory.
The witness lists are shared. This implementation computes its own finite
fields, elimination polynomial, candidate set, and field obstruction tests.
"""

from math import gcd
from pathlib import Path
import json


def require(condition):
    if not condition:
        raise ArithmeticError('failed independent exponent check')


def relations():
    # The even numerator relation 2j = +/- 2a is already counted at j = +/- a.
    for length in range(1, 8):
        for a in range(1, 15):
            for sign in (-1, 1):
                if length != 2 or (a % 2 == 1 and sign*a != 1):
                    yield length, a, sign


def distance(j, f):
    r = j % f
    return min(r, f-r)


def width(length, a):
    t = a*(1 + max(1, 3//length))
    bound = (507 << (length+2)) * (3**t) + 2
    n = 0
    while 3**n <= bound:
        n += 1
    return n


def candidates():
    # A least failure restricts to the target on each proper subfield.
    # Test all proper subfields directly, without factoring f.
    for f in range(3, 358, 2):
        d = [h for h in range(2, f) if f % h == 0]
        for j in range(1, f):
            if (2*j-1) % f == 0 or any((2*j-1) % h for h in d):
                continue
            if gcd(f, j) != 1 or gcd(3**j+2, 3**f-1) != 1:
                continue
            if f > 7:
                ds = [distance(l*j, f) for l in range(1, 8)]
                # Ignore even numerators at length two when testing (7).
                tests = [min([f] + ds[:i]) < width(i+1, dist)
                         for i, dist in enumerate(ds)
                         if dist <= 14 and (i != 1 or dist % 2 != 0)]
                if not tests or not all(tests):
                    continue
            yield f, j


BASE = 2**24


class F3Ring:
    """F3[T] / (T^f - a(T)), with 24 bits per ternary coefficient."""

    def __init__(self, f, d):
        require(3 <= f <= 357 and 1 <= len(d) <= 5)
        require(min(d) == 0 and max(d) <= f//2 and set(d.values()) <= {1, 2})
        self.f = f
        self.shift = 24*f
        self.low = (1 << self.shift)-1
        self.repl = sum(v << (24*i) for i, v in d.items())
        self.ones = self.low//(BASE-1)
        self.masks = [(k, ((1 << k)-1) * self.ones, ((1 << (24-k))-1) * self.ones)
                      for k in (12, 6, 4, 2, 2, 2, 2)]

    def reduce(self, x):
        # Before reduction the degree is <= 2f-2. Each pass drops all
        # terms of degree >= f by at least ceil(f/2).
        for _ in range(2):
            if x <= self.low:
                break
            x = (x & self.low) + self.repl * (x >> self.shift)
        require(x <= self.low)
        # Each exponent k is even, so 2^k = 1 mod 3. Add the two pieces
        # of each digit separately. The final digit is between 0 and 3.
        for k, lo, hi in self.masks:
            x = (x & lo) + ((x >> k) & hi)
        return x - 3 * (x & (x >> 1) & self.ones)

    def pw(self, x, n):
        y = 1
        while n:
            if n & 1:
                y = self.reduce(y*x)
            n >>= 1
            if n:
                x = self.reduce(x*x)
        return y

    def valid(self):
        return self.pw(BASE, 3**self.f) == BASE

    def residual(self, j):
        N, s, z = 3**self.f - 1, 3**j, BASE
        e = pow((s+1)//2, -1, N//2)
        e = e if e % 2 == 0 else e + N//2
        require(0 < e < N and e % 2 == 0 and ((s+1)*e-2) % N == 0)
        y = self.pw(self.reduce(1 + self.pw(z, s+2)), pow(s+2, -1, N))
        u = self.reduce(self.pw(z, s+1) + 2*self.pw(y, s+1))
        left = z*self.pw(self.reduce(u+2), e)
        middle = self.reduce(y+2*z+2) * self.pw(u, e)
        right = y*self.pw(self.reduce(u+1), e)
        last = self.pw(self.reduce(u*u + 2), e)
        return self.reduce(left + middle + 2*right + last)


def fields(data):
    pairs = list(candidates())
    require(len(pairs) == 1153 and max(f for f, j in pairs) == 337)
    require({str(f) for f, j in pairs} == set(data))
    rings = {int(m): F3Ring(int(m), {int(i): c for i, c in v.items()})
             for m, v in data.items()}
    require(all(A.valid() for A in rings.values()))
    require(not F3Ring(3, {0: 1}).valid())
    require(all(rings[f].residual((f+1)//2) == 0 for f in (3, 5, 7, 9, 11)))
    for f, j in pairs:
        require(rings[f].residual(j) != 0)
    print('field tests', len(rings), 'exclusions', len(pairs), flush=True)

# All following polynomials are in Y. Lists contain coefficients in
# ascending order. Each coefficient packs the k base-three digits of
# the small field generator. The field is fixed during any one calculation.
def make_field(k):
    global plus, minus, times, recip, size
    size = 3**k
    # Extend the digit addition table one base-three position at a time.
    plus = [[0]]
    for _ in range(k):
        b = len(plus)
        plus = [[z + ((i+j) % 3)*b for j in range(3) for z in row]
                for i in range(3) for row in plus]
    minus = [plus[i][i] for i in range(size)]
    # Multiplication by x in F3[x] / (x^k - a(x)).
    a = {3: 5, 4: 4, 5: 5, 6: 4, 7: 11}[k]
    powers, x = [], 1
    for _ in range(size-1):
        powers.append(x)
        lead, tail = divmod(3*x, size)
        x = plus[tail][(0, a, minus[a])[lead]]
    require(x == 1 and set(powers) == set(range(1, size)))
    # Fill tables by the product law of the powers.
    twice = powers + powers
    times = [[0]*size for _ in range(size)]
    recip = [0]*size
    for i, v in enumerate(powers):
        row = times[v]
        for j, w in enumerate(powers):
            row[w] = twice[i+j]
        recip[v] = twice[size-1-i]


class Poly:
    def __init__(self, *terms):
        self.v = list(terms)
        while self.v and self.v[-1] == 0:
            self.v.pop()

    def __add__(self, other):
        a = self.v
        b = other.v
        if len(a) < len(b):
            a, b = b, a
        return Poly(*(plus[x][y] for x, y in zip(a, b)), *a[len(b):])

    def __neg__(self):
        return Poly(*(minus[x] for x in self.v))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not self.v or not other.v:
            return Poly()
        v = [0]*(len(self.v) + len(other.v)-1)
        use = [(i, x) for i, x in enumerate(self.v) if x]
        for j, y in enumerate(other.v):
            if y:
                row = times[y]
                for i, x in use:
                    v[i+j] = plus[v[i+j]][row[x]]
        return Poly(*v)

    def __mod__(self, other):
        d = len(other.v)
        require(d > 0)
        v = self.v[:]
        a = minus[recip[other.v[-1]]]
        use = [(i, x) for i, x in enumerate(other.v[:-1]) if x]
        for i in range(len(v)-d, -1, -1):
            top = v[i+d-1]
            if top:
                row = times[times[top][a]]
                for j, x in use:
                    v[i+j] = plus[v[i+j]][row[x]]
        return Poly(*v[:d-1])

    def __pow__(self, n, modulus=None):
        require(n >= 0)
        r = Poly(1)
        for bit in bin(n)[2:]:
            r *= r
            if bit == '1':
                r *= self
            if modulus is not None:
                r %= modulus
        return r


def gcd_degree(x, y):
    while y.v:
        x, y = y, x % y
    return len(x.v)-1


def relation_polynomial(z):
    one = Poly(1)
    Y = Poly(0, 1)
    C = [one + v**2*w for v, w in zip(z, z[1:4])]
    # Direct powers of Y and C_i for the four numerator/denominator pairs.
    A = [Y, C[0], C[1]*Y**4, C[2]*C[0]**4]
    B = [one, Y**2, C[0]**2, C[1]**2*Y**8]
    D = [(Z*b, a-(Z+one)*b, -a, b) for Z, a, b in zip(z, A, B)]
    V, R = [], []
    rel = one
    for i in range(3):
        a = A[i]
        n = z[i]*z[i+1]*a-C[i]*B[i]
        rel *= n*(n-a)*(n+a)
        V.append([(a*(n-a))**2, (n*a)**2, (a*(n+a))**2, (n**2-a**2)**2])
        R.append([(n*(n+a))**2, (n**2-a**2)**2, (n*(n-a))**2, (n*a)**2])
    E = (D[1], [x*y*z for x, y, z in zip(D[3], V[2], R[1])])
    O = ([x*y for x, y in zip(D[0], V[0])], [x*y for x, y in zip(D[2], V[1])])

    def det(T, i, j):
        return T[0][i]*T[1][j]-T[1][i]*T[0][j]

    # Coefficients in ascending order.
    def quadratic(i):
        v, w = det(E, i, 2), det(E, i, 3)
        r, s = det(O, i, 2), det(O, i, 3)
        return w*r, v*r+w*s-det(E, 0, 1)*det(O, 0, 1), v*s

    a, b, c = quadratic(0)
    d, h, g = quadratic(1)
    # The determinant of the symmetric Bezout matrix. The sign is immaterial.
    rel *= (a*h-b*d)*(b*g-c*h) - (a*g-c*d)**2
    require(len(rel.v) <= 508)
    return rel


def check_relation(length, a, sign, entries):
    require(len(entries) == length and all(0 < x < size for x in entries))
    z = []
    for i in range(max(length, 3)+1):
        j, r = divmod(i, length)
        if sign < 0:
            j = max(1, 3//length) - j
        z.append(Poly(entries[r])**(3**(a*j)))
    # R is the product of C_i to exponents (-2)^(length-1-i).
    # Exponents on field units can be reduced modulo size-1, including
    # all negative exponents. The leading terms must stay nonzero.
    unit = Poly(1)
    for i in range(length):
        v = Poly(1)+z[i]**2*z[i+1]
        if not v.v:
            return False
        unit *= v**((-2)**(length-1-i) % (size-1))
    power = 3**a - (-2)**length
    if sign < 0:
        unit = unit**(3**a)
        power = 1 - (-2)**length * 3**a
    if power < 0:
        unit = unit**(size-2)
        power = -power
    require(power > 0 and len(unit.v) == 1)
    P = relation_polynomial(z)
    if not P.v:
        return False
    rem = pow(Poly(0, 1), power, P) - unit
    return gcd_degree(P, rem) == 0


def specialized(rows):
    jobs = list(relations())
    require(len(jobs) == 181)
    require(sorted(jobs) == sorted((l, a, d) for k, l, a, d, t in rows))
    previous = 0
    for k, l, a, d, entries in sorted(rows):
        if k != previous:
            make_field(k)
            previous = k
        require(check_relation(l, a, d, entries))
    make_field(3)
    require(not check_relation(2, 1, 1, [3, 4]))
    print('nonvanishing', len(jobs), flush=True)


if __name__ == '__main__':
    file = Path(__file__).with_name("witnesses.json")
    data = json.loads(file.read_text(encoding='utf-8'))
    specialized(data['specializations'])
    fields(data['moduli'])
    print("independent replay OK")
