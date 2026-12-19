"""Independent checks for T03, chapter 2. Requires Python >= 3.10.

Input: witnesses.json only. Use no code from either existing checker.
See Review-T03.md for method, coefficient bounds, controls and output.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def digits(n):
    out = []
    while n:
        n, d = divmod(n, 3)
        out.append(d)
    return out[::-1]


class Logs:
    """Encode a unit by its log base X and encode zero by N = 3**k-1."""

    def __init__(self, k):
        n = {3: 5, 4: 4, 5: 5, 6: 4, 7: 11}[k]
        N = self.N = 3**k-1
        repl = [(n // 3**i) % 3 for i in range(k)]
        v = [1] + [0]*(k-1)
        self.log = {0: N}
        for j in range(N):
            label = sum(c * 3**i for i, c in enumerate(v))
            require(label not in self.log, "primitive generator")
            self.log[label] = j
            # Multiplication by X modulo X**k - n(X).
            v = [(a + v[-1]*b) % 3 for a, b in zip([0] + v[:-1], repl)]
        require(v == [1] + [0]*(k-1) and self.log[2] == N//2, "cycle")
        self.zech = [None]*N
        for label, j in self.log.items():
            if label:
                self.zech[j] = self.log[label - 2 if label % 3 == 2 else label + 1]

    def add(self, a, b):
        if a == self.N:
            return b
        if b == self.N:
            return a
        h = self.zech[(b-a) % self.N]
        return h if h == self.N else (a+h) % self.N

    def polynomial_class(self):
        N, add = self.N, self.add

        class Poly:
            def __init__(self, coeff):
                c = list(coeff)
                while c and c[-1] == N:
                    c.pop()
                self.c = c  # least power first

            def __bool__(self):
                return bool(self.c)

            def __add__(self, other):
                a, b = self.c, other.c
                return Poly([add(x, y) for x, y in zip(a, b)] +
                            a[len(b):] + b[len(a):])

            def __neg__(self):
                return Poly((x+N//2) % N if x != N else N for x in self.c)

            def __sub__(self, other):
                return self + (-other)

            def __mul__(self, other):
                if not self or not other:
                    return Poly([])
                c = [N]*(len(self.c)+len(other.c)-1)
                b = [(j, v) for j, v in enumerate(other.c) if v != N]
                for i, x in enumerate(self.c):
                    if x != N:
                        for j, v in b:
                            c[i+j] = add(c[i+j], (x+v) % N)
                return Poly(c)

            def sq(self):
                return self*self

            def cube(self):
                c = [N]*(3*len(self.c))
                c[::3] = [(3*x) % N if x != N else N for x in self.c]
                return Poly(c)

            def __mod__(self, divisor):
                require(divisor, "zero divisor")
                b = divisor.c
                low = [(i, (v-b[-1]+N//2) % N)
                       for i, v in enumerate(b[:-1]) if v != N]
                c = self.c.copy()
                while len(c) >= len(b):
                    offset = len(c) - len(b)
                    leading = c.pop()
                    if leading != N:
                        for i, v in low:
                            c[offset+i] = add(c[offset+i], (leading+v) % N)
                return Poly(c)
        return Poly


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    ans = rows[0][0] - rows[0][0]
    for j, x in enumerate(rows[0]):
        if x:
            term = x * det([row[:j] + row[j+1:] for row in rows[1:]])
            ans = ans + term if j % 2 == 0 else ans - term
    return ans


def relation(z, Poly, N):
    """Use evaluations at -1,0,1 and the Sylvester matrix for the quadratics."""
    zero, one = Poly([]), Poly([0])
    y = Poly([N, 0])
    a, b, extra = y, one, one
    H, V, R = [], [], []
    for i in range(4):
        H.append((z[i]*b, a - (z[i]+one)*b, -a, b))
        if i < 3:
            c = one + z[i].sq()*z[i+1]
            n = z[i]*z[i+1]*a - c*b
            extra = extra * (n.cube() - n*a.sq())
            p, q, s, t = (x.sq() for x in (n-a, n, n+a, a))
            V.append((p*t, q*t, s*t, p*s))
            R.append((q*s, p*s, p*q, q*t))
            a, b = c*b.sq(), a.sq()
    E = (H[1], tuple(h*v*r for h, v, r in zip(H[3], V[2], R[1])))
    O = tuple(tuple(x*v for x, v in zip(H[i], V[i//2])) for i in (0, 2))

    def minor(matrix, i, j):
        return det([(line[i], line[j]) for line in matrix])

    const = minor(E, 0, 1)*minor(O, 0, 1)
    rows = []
    for i in (0, 1):
        def value(x):
            return ((minor(E, i, 2)*x + minor(E, i, 3))
                    * (minor(O, i, 2) + minor(O, i, 3)*x) - const*x)
        c0, pos, neg = value(zero), value(one), value(-one)
        c1 = neg - pos
        c2 = pos - c0 - c1
        rows.extend([(c2, c1, c0, zero), (zero, c2, c1, c0)])
    return det(rows) * extra


def specialized(field, length, A, sign, w, output=None):
    """Return the degree of P, or -1 if a coefficient or coprimality test fails."""
    if len(w) != length or not all(1 <= label <= field.N for label in w):
        return -1
    n = field.N
    Poly = field.polynomial_class()
    c = 3**A
    m = max(length, 3)
    z = []
    for i in range(m+1):
        r = i//length if sign == 1 else m//length - i//length
        z.append(field.log[w[i % length]] * c**r % n)
    # Work with the logs of the coefficients in y_i = R_i y^((-2)^i).
    log_R = 0
    for x, y in zip(z[:length], z[1:]):
        log_C = field.zech[(2*x+y) % n]
        if log_C == n:
            return -1
        log_R = (log_C - 2*log_R) % n
    step = (-2)**length
    if sign == 1:
        exponent = c - step
    else:
        exponent = 1 - c*step
        log_R = c*log_R % n
    if exponent < 0:
        exponent = -exponent
        log_R = -log_R % n
    require(0 < exponent <= 2**7 * 3**14 + 1, "binomial exponent")
    p = relation([Poly([a]) for a in z[:4]], Poly, n)
    if not p:
        return -1
    degree = len(p.c)-1
    require(degree <= 507, "degree of P")
    if output is not None:
        labels = {j: label for label, j in field.log.items()}
        output.append(tuple(labels[j] for j in p.c))
    r = Poly([0])
    for digit in digits(exponent):
        r = Poly([n]*digit + r.cube().c) % p
    q = r - Poly([log_R])
    while q:
        p, q = q, p % q
    return degree if len(p.c) == 1 else -1


def first_test(rows):
    required = set(product(range(1, 8), range(1, 15), (-1, 1)))
    required.remove((2, 1, 1))
    required.difference_update((2, a, s) for a in range(2, 15, 2) for s in (-1, 1))
    counts = Counter()
    fields = {k: Logs(k) for k in range(3, 8)}
    degrees, polys = [], []
    for k, length, A, sign, w in rows:
        required.remove((length, A, sign))
        d = specialized(fields[k], length, A, sign, w, polys)
        require(d >= 0, "specialization")
        degrees.append(d)
        counts[k] += 1
    require(not required and len(degrees) == 181, "coverage")
    require([counts[k] for k in range(3, 8)] == [120, 45, 12, 3, 1], "witness counts")
    require(specialized(fields[3], 2, 1, 1, [3, 4]) < 0, "target direction accepted")
    require(specialized(fields[3], 1, 1, 1, [0]) < 0, "zero label accepted")
    require(specialized(fields[3], 1, 1, -1, [2]) < 0, "zero C accepted")
    print("P1 specializations", len(degrees), "by k", [counts[k] for k in range(3, 8)])
    print("P1 surviving degrees", sorted(Counter(degrees).items()), flush=True)
    return polys


def candidates():
    # Enumerate all signed relations with the prescribed range and use the
    # minimum distance in each length. No factorization of f is necessary.
    for f in range(3, 358, 2):
        proper = [d for d in range(3, f) if f % d == 0]
        for j in range(1, f):
            if gcd(j, f) != 1 or gcd(3**j+2, 3**f-1) != 1:
                continue
            if (2*j-1) % f == 0 or any((2*j-1) % d for d in proper):
                continue
            if f > 7:
                used, valid = False, True
                nearest = f
                for length in range(1, 8):
                    r = min(abs(length*j - i*f) for i in range(length+1))
                    require(r > 0, "repeated position")
                    if r <= 14 and not (length == 2 and r % 2 == 0):
                        used = True
                        L = max(length, 3)//length
                        bound = 507 * 2**(length+2) * 3**(r*(L+1)) + 2
                        # Number of ternary digits of B is the least b with 3^b>B.
                        if nearest >= len(digits(bound)):
                            valid = False
                    nearest = min(nearest, r)
                if not used or not valid:
                    continue
            yield f, j


TRIT = bytes(i % 3 for i in range(256))


class Ternary:
    """F3[X]/(X^f-a(X)). One byte per canonical trit, two in convolution."""

    def __init__(self, f, coefficients):
        require(3 <= f <= 357 and 1 <= len(coefficients) <= 5, "modulus size")
        require(min(coefficients) == 0 and max(coefficients) <= f//2, "degree")
        require(set(coefficients.values()) <= {1, 2}, "coefficient")
        self.f = f
        self.bits = 8*f
        self.low = (1 << self.bits) - 1
        self.replace = sum(c << (8*i) for i, c in coefficients.items())
        self.one = bytes([1]) + bytes(f-1)
        self.z = bytes([0, 1]) + bytes(f-2)

    def fold(self, trits):
        # Two whole-tail replacements suffice for inputs of degree <= 2f-2.
        x = int.from_bytes(trits, "little")
        for _ in range(2):
            x = (x & self.low) + self.replace*(x >> self.bits)
        return x.to_bytes(self.f, "little").translate(TRIT)

    def cube(self, x):
        spaced = bytearray(3*self.f)
        spaced[::3] = x
        z = int.from_bytes(spaced, "little")
        for _ in range(2):
            z = (z & self.low) + self.replace*(z >> self.bits)
        return self.fold(z.to_bytes(2*self.f, "little").translate(TRIT))

    def mul(self, x, y):
        # Convolution coefficients <= 4f. Each fits in two bytes.
        buf = bytearray(2*self.f)
        buf[::2] = x
        a = int.from_bytes(buf, "little")
        buf[::2] = y
        b = int.from_bytes(buf, "little")
        coefficients = (a*b).to_bytes(4*self.f, "little")
        # 256 = 1 mod 3, so add the low and high bytes after reducing them.
        u = int.from_bytes(coefficients[::2].translate(TRIT), "little")
        v = int.from_bytes(coefficients[1::2].translate(TRIT), "little")
        return self.fold((u+v).to_bytes(2*self.f, "little").translate(TRIT))

    def add(self, x, y, k=1):
        v = int.from_bytes(x, "little") + k*int.from_bytes(y, "little")
        return v.to_bytes(self.f, "little").translate(TRIT)

    def power(self, x, exponent):
        seq = digits(exponent)
        factors = (self.one, x, self.mul(x, x))
        r = self.one
        for digit in seq:
            r = self.cube(r)
            if digit:
                r = self.mul(r, factors[digit])
        return r

    def frobenius(self, x, j):
        for _ in range(j):
            x = self.cube(x)
        return x

    def passes(self):
        return self.frobenius(self.z, self.f) == self.z

    def obstruction(self, j):
        s, n = 3**j, 3**self.f - 1
        # The alternating geometric sum in s, reduced by the f cyclic positions.
        e = sum((-1)**i * 3**(i*j % self.f) for i in range(self.f)) % n
        if e % 2:
            e = (e+n//2) % n
        require(0 < e < n and e % 2 == 0 and ((1+s)*e-2) % n == 0, "e")
        h = pow(s+2, -1, n)
        require(0 < h < n and h*(s+2) % n == 1, "inverse")
        add, mul = self.add, self.mul
        z, one = self.z, self.one
        zv = mul(z, self.frobenius(z, j))
        V = add(one, mul(zv, z))
        y = self.power(V, h)
        yv = mul(y, self.frobenius(y, j))
        require(mul(yv, y) == V, "pair relation")
        u = add(zv, yv, 2)
        l, m, r = (self.power(add(u, one, i), e) for i in (2, 0, 1))
        # z (l-m) + y (m-r) + l r - m
        residue = add(add(mul(z, add(l, m, 2)), mul(y, add(m, r, 2))),
                      add(mul(l, r), m, 2))
        return y, u, e, residue


def second_test(moduli):
    pairs = list(candidates())
    digest = sha256("".join(f"{f} {j}\n" for f, j in pairs).encode("ascii")).hexdigest()
    require(digest == "25c50f37a3d06614bd7f948de4341001047a890e467c4820fa530e9ad91d0d2b",
            "candidate digest")
    require(len(pairs) == 1153 and len(moduli) == 71, "candidate counts")
    require(set(moduli) == {str(f) for f, j in pairs}, "degrees")
    rings = {int(f): Ternary(int(f), {int(i): v for i, v in a.items()})
             for f, a in moduli.items()}
    require(max(rings) == 337 and all(r.passes() for r in rings.values()), "moduli")
    require(not Ternary(3, {0: 1}).passes(), "repeated roots")
    require(rings[3].obstruction(1) == (bytes([0, 2, 2]), bytes([2, 0, 1]), 20,
                                        bytes([1, 0, 2])), "degree three")
    print("P2 degrees", len(rings), "largest", max(rings), "candidates", len(pairs))
    print("P2 candidate SHA256", digest, flush=True)
    residues = {}
    for f, j in pairs:
        residue = rings[f].obstruction(j)[-1]
        require(any(residue), "unexpected zero at " + str((f, j)))
        residues[f, j] = residue
    print("P2 remainders SHA256", sha256(b"".join(residues.values())).hexdigest(), flush=True)
    for f, r in rings.items():
        require(not any(r.obstruction((f+1)//2)[-1]), "true exponent rejected")
    print("zero controls", len(rings), "at the prescribed exponent")
    print("P1 and P2 OK")
    return residues


def run():
    source = Path(__file__).resolve().parents[2] / "HighRank/projective/ree/witnesses.json"
    raw = source.read_bytes().replace(b"\r\n", b"\n")
    require(sha256(raw).hexdigest() ==
            "552fb0aecd07d4f694f78319fba94b59a66ee218313115aa5cd62885f3bf3b38",
            "witness input")
    data = json.loads(raw)
    polys = first_test(data["specializations"])
    residues = second_test(data["moduli"])
    return polys, residues


if __name__ == "__main__":
    run()
