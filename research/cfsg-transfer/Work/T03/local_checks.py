"""Ree action checks in F8 and F27. Run python -B -X utf8 local_checks.py."""
from itertools import product


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def rejected(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise ValueError("invalid input accepted")


class Cubic:
    """Polynomial quotient in increasing base-p digits. X^3 = X + a."""

    def __init__(self, p, a=1):
        self.p = p
        self.q = p**3
        self.digits = [tuple(n // p**i % p for i in range(3)) for n in range(self.q)]
        self.add = {}
        self.mul = {}
        for i, j in product(range(self.q), repeat=2):
            x, y = self.digits[i], self.digits[j]
            self.add[i, j] = self.pack([u+v for u, v in zip(x, y)])
            coeff = [0]*5
            for h, k in product(range(3), repeat=2):
                coeff[h+k] += x[h]*y[k]
            for h in (4, 3):
                coeff[h-2] += coeff[h]
                coeff[h-3] += a*coeff[h]
            self.mul[i, j] = self.pack(coeff[:3])
        for i in range(1, self.q):
            check(self.power(i, self.q-1) == 1, "nonunit in cubic field")

    def pack(self, coeff):
        return sum((a % self.p)*self.p**i for i, a in enumerate(coeff))

    def plus(self, *args):
        s = 0
        for a in args:
            s = self.add[s, a]
        return s

    def times(self, *args):
        s = 1
        for a in args:
            s = self.mul[s, a]
        return s

    def power(self, x, k):
        check(k >= 0, "negative exponent")
        return self.times(*([x]*k))

    def sub(self, x, y):
        return self.plus(x, self.times(self.p-1, y))


def nine():
    k = Cubic(2)
    alphabet = tuple(range(9))

    def perm(f):
        return tuple(f(x) for x in alphabet)

    def compose(*factors):
        r = alphabet
        for f in reversed(factors):
            r = tuple(f[x] for x in r)
        return r

    def power(f, n):
        return compose(*([f]*n))

    def shift(a):
        return perm(lambda x: k.plus(x, a) if x < 8 else 8)

    def projective(a, b, c, d):
        check(k.times(a, d) != k.times(b, c), "singular matrix")

        def image(x):
            u = k.plus(k.times(a, x), b) if x < 8 else a
            v = k.plus(k.times(c, x), d) if x < 8 else c
            return k.times(u, k.power(v, 6)) if v else 8
        return perm(image)

    c = 2
    t, s = shift(1), shift(c)
    y = perm(lambda x: k.power(x, 2) if x < 8 else 8)
    check(y == (0, 1, 4, 5, 6, 7, 2, 3, 8), "squaring digits")
    eta = projective(k.plus(1, c), 1, 1, c)
    check(eta == (5, 7, 8, 4, 1, 2, 0, 6, 3), "eta")
    ep = [power(eta, i) for i in range(10)]
    check(ep[9] == alphabet and ep[3] != alphabet, "eta order")
    check(power(compose(s, y), 3) == alphabet, "three-cycle")
    check(compose(t, eta, t) == ep[8], "inversion")
    check(compose(y, eta, power(y, 2)) == ep[7], "squaring")
    check(compose(power(y, 2), eta, y) == ep[4], "fourth power")
    check(len({compose(ep[i], power(y, j))
               for i in range(9) for j in range(3)}) == 27, "three-group")
    rows = [
        (compose(ep[3], y), compose(ep[2], s, t, ep[3], y), (4, 1, 8, 2, 6, 5, 0, 7, 3)),
        (ep[3], compose(ep[8], y, y, s, ep[2], y), (6, 5, 8, 2, 0, 7, 4, 1, 3)),
        (compose(ep[5], y), compose(ep[5], y, s, t, eta), (7, 3, 6, 0, 5, 2, 1, 8, 4)),
        (compose(ep[7], y), compose(ep[2], y, s, ep[6]), (8, 4, 5, 1, 2, 0, 3, 6, 7)),
    ]

    def verify(letter):
        for p, rhs, expected in rows:
            check(compose(letter, p, letter) == rhs == expected, "product")

    verify(s)
    for i, row in enumerate(rows, 1):
        print("product", i, "".join(map(str, row[2])))
    rejected(verify, t)
    rejected(projective, 1, c, 1, c)
    print("nine-point checks OK")


def cubic():
    k = Cubic(3)
    z = 3
    plus, times, sub, pw = k.plus, k.times, k.sub, k.power

    def thompson(j, z):
        sigma = 3**j
        e, = [n for n in range(2, 26, 2) if (n*(sigma+1)-2) % 26 == 0]
        y, = [y for y in range(27) if sub(pw(y, sigma+2), pw(z, sigma+2)) == 1]
        u = sub(pw(z, sigma+1), pw(y, sigma+1))
        lhs = plus(times(z, pw(sub(u, 1), e)),
                   times(sub(sub(y, z), 1), pw(u, e)),
                   times(2, y, pw(plus(u, 1), e)),
                   pw(sub(times(u, u), 1), e))
        return y, u, e, lhs

    for j in (1, 2):
        values = [thompson(j, v) for v in range(27)]
        count = sum(x[3] != 0 for x in values)
        check((count == 0) == (j == 2), "wrong exponent test")
        print("degree 3, j", j, "failures", count, "at X (y,u,e,T)", values[z])

    y, u, e, _ = thompson(2, z)
    v = plus(1, pw(z, 11))
    a, b = pw(sub(u, 1), 10), pw(plus(u, 1), 10)
    r = plus(times(sub(v, 1), a), times(2, v, b), times(a, b))
    check(y == sub(z, pw(z, 2)) and u == plus(pw(z, 2), z, 1), "cubic inputs")
    check(a == z and b == u and r == plus(pw(z, 2), 1) != 0, "cubic obstruction")
    print("degree 3, coordinate check (y,u,V,A,B,R)", (y, u, v, a, b, r))
    rejected(Cubic, 3, 0)
    print("three negative tests OK")


if __name__ == "__main__":
    nine()
    cubic()
