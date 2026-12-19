"""T01 checks using only Python integer arithmetic.

The five-case replay enumerates signed divisors of products rather than
discriminants. The other tests check polynomial identities over Z and F_3.
Inputs are the formulas and bounds in the named chapters. No file I/O.
"""


def require(condition, label):
    if not condition:
        raise ValueError(label)


def valid_degree(u, j):
    return (u - j) % 8 == 0 and u * (u - j) > 0 and u * (u + 7 * j) >= 0


def pairs(s, m, j):
    """All unordered signed pairs from VI.14.1 at involution value j."""
    require(j in (5, -3), "local trace")
    den = s - 900 + 900 // j
    num = j * j * s * (m - 1)
    if den == 0 or num == 0 or num % den:
        return []
    product = num // den
    out = []
    a = 1
    # At least one of the two nonzero entries has square <= |product|.
    while a * a <= abs(product):
        if product % a == 0:
            for u in [a, -a]:
                v = product // u
                if u + v == m and valid_degree(u, j) and valid_degree(v, j):
                    pair = tuple(sorted((u, v)))
                    if pair not in out:
                        out.append(pair)
        a += 1
    return out


def five():
    hits = []
    # Since M z = s > 0 the signs agree, and 1 <= |M|, |z| <= 8400.
    for m in range(-8400, 8401):
        if m == 2 or m % 8 != 2:
            continue
        for abs_z in range(1, 8400 // abs(m) + 1):
            z = abs_z if m > 0 else -abs_z
            s = m * z
            r = (m - 1) * z
            if s % 30 or r <= 0 or not valid_degree(m - 1, 1):
                continue
            for a in pairs(s, m, 5):
                for b in pairs(s, m, -3):
                    hits.append((s, m, z, r, a, b))
    require(hits == [(1470, -14, -105, 1575, (-35, 21), (-35, 21)),
                     (1470, 210, 7, 1463, (77, 133), (77, 133))],
            "VI.14.1 pre-valuation list")
    kept = [row[3] for row in hits if row[3] % 3 or row[3] % 27 == 0]
    require(kept == [7 * 11 * 19], "VI.12.5 index test")
    require(not pairs(720, 210, 5) and not pairs(1200, 210, -3),
            "zero denominators must fail")
    require(not pairs(1470, 218, 5) and not valid_degree(77 + 1, 5),
            "perturbed degree tests")
    print("VI.14.1 signed-divisor replay", hits)
    print("VI.12.5 surviving index", kept)
    print("negative tests: zero denominators, shifted sum, wrong degree OK")


class P:
    """Sparse polynomial. Each letter names an indeterminate.

    Keys are sorted strings with multiplicity. Coefficients stay integral
    until a comparison modulo 3 is explicitly requested.
    """
    def __init__(self, value):
        if isinstance(value, int):
            self.coeff = {"": value}
        elif isinstance(value, str):
            require(len(value) == 1, "variable names have one letter")
            self.coeff = {value: 1}
        elif isinstance(value, P):
            self.coeff = value.coeff
        else:
            self.coeff = value

    def __neg__(self):
        return P({s: -v for s, v in self.coeff.items()})

    def __add__(self, other):
        out = dict(self.coeff)
        for s, v in P(other).coeff.items():
            out[s] = out.get(s, 0) + v
        return P(out)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return P(other) + (-self)

    def __mul__(self, other):
        out = {}
        for s, v in self.coeff.items():
            for t, w in P(other).coeff.items():
                key = "".join(sorted(s + t))
                out[key] = out.get(key, 0) + v * w
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        out = P(1)
        for _ in range(exponent):
            out = out * self
        return out

    def zero(self, mod=0):
        if mod:
            return all(v % mod == 0 for v in self.coeff.values())
        return all(v == 0 for v in self.coeff.values())


def column():
    q, a, b, y, h, t = map(P, "qabyht")
    # 03-order, signed degrees, index and full involution column
    num = -b * (b - y) + q**2 * y * (b - y) - (q + 1)**2 * y * b
    require((num + (b + q * y)**2).zero(), "square after clearing")
    require(not (num + (b - q * y)**2).zero(), "wrong signed square")
    m = (q + 1) * h - 1
    require((h*m - (q + 1)*m + q**2*h - (q + 1)*(h - 1)**2).zero(),
            "degree difference")
    total2 = (4 * (1 + q**2) + 2 * (q - 1)**2
              + (q - 3) * ((q + 1)**2 + (q - 1)**2))
    require((total2 - 2*q*(q**2 - 1)).zero(), "column norm")
    # 04-action, product count at v
    h = q**2 - q + 1
    require(((q + 1)*h - (q**3 + 1)).zero(), "factorization")
    lhs = q**3 * (q - 1) * (q**3 + 1 + (q + 1)*((1 - q*a)**2 + q*a**2) - 2)
    rhs = q**4 * (q - 1) * (q**2 + ((q + 1)*a - 1)**2)
    require((lhs - rhs).zero(), "translation class product")
    require(not (lhs + 2*q**3*(q - 1) - rhs).zero(), "omitted inverse pairs")
    # 03-order and 04-action, t here stands for 3^((f-1)/2).
    q = 3*t**2
    h = q**2 - q + 1
    A, D = q - 3*t + 1, q + 3*t + 1
    bp2, bm2 = (q - 1)*t*A, -(q - 1)*t*D
    require((A*D - h).zero(), "AD")
    require((bp2 + bm2 - 2*(1 - h)).zero(), "signed pair sum")
    require((3*bp2*bm2 + q*(q - 1)**2*h).zero(), "signed pair product")
    require((bp2 - (t - 1)*q**2 - q + t).zero(), "central residue +")
    require((bm2 + (t + 1)*q**2 - q - t).zero(), "central residue -")
    require(((q - t)*D + (q + t)*A - 2*q**2).zero(), "free count numerator")
    require((h + q - 1 - q**2).zero(), "free count constant")
    print("order, column and two class products over Z OK")
    print("negative tests: wrong square sign, omitted inverse pairs OK")


def mul(a, b, last=-1):
    x, y, z, s = a
    X, Y, w, t = b
    return (x + X + z*Y + z**2*t + z*s*w + last*s*w**2,
            y + Y + s*w - z*t, z + w, s + t)


def inv(a):
    x, y, z, s = a
    return -x + z*y, -y, -z, -s


def scale(a, v, w):
    x, y, z, s = a
    return v**2*w*x, v*w*y, v*z, w*s


def equal(a, b):
    return len(a) == len(b) and all((P(x) - P(y)).zero(3) for x, y in zip(a, b))


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


def law():
    # Each fourth entry stands for the Frobenius image of the third.
    # Treating them independently suffices after using additivity in mul.
    a = tuple(map(P, "xyzs"))
    b = tuple(map(P, "XYZS"))
    c = tuple(map(P, "ijkr"))
    v, w = map(P, "vw")  # scalar and its Frobenius image
    identity = (0, 0, 0, 0)
    require(equal(mul(mul(a, b), c), mul(a, mul(b, c))), "associativity")
    require(equal(mul(a, inv(a)), identity) and equal(mul(inv(a), a), identity),
            "inverse")
    require(equal(mul(mul(a, a), a), (a[2]**2*a[3], 0, 0, 0)), "cube")
    require(equal(scale(mul(a, b), v, w), mul(scale(a, v, w), scale(b, v, w))),
            "scalar action")
    require(equal(comm(a, b)[1:], (2*(a[3]*b[2] - a[2]*b[3]), 0, 0)),
            "alternating map")
    require(equal(comm(a, (0, b[1], 0, 0)), (a[2]*b[1], 0, 0, 0)),
            "central commutator")
    left_bad = mul(mul(a, b, 1), c, 1)
    right_bad = mul(a, mul(b, c, 1), 1)
    require(not equal(left_bad, right_bad), "wrong central sign")
    require(not equal(mul(mul(a, a), a), (-a[2]**2*a[3], 0, 0, 0)),
            "wrong cube sign")
    print("associativity, inverse, cube, torus weights and commutators over F_3 OK")
    print("negative tests: wrong central and cube signs OK")


if __name__ == "__main__":
    five()
    column()
    law()

