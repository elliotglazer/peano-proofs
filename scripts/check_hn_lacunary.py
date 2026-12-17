"""Rational verification of the lacunary-distance estimates.

Checks all scale counts at once. See research/hadwiger-nelson-lacunary.md.
Python 3.9 or later, standard library only.
"""
from fractions import Fraction as F


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def series(x, n):
    """J_0 and its derivative, through the term in x^(2n)."""
    term, value, derivative = F(1), F(1), F(0)
    for j in range(1, n+1):
        term *= -x*x/(4*j*j)
        value += term
        derivative += (2*j/x)*term
    return value, derivative


def energy(x, n, cap):
    """The next even term sandwiches both alternating tails."""
    require(x > 0 and n % 2 and x*x < 4*n*(n+1), "series range")
    a, b = series(x, n)
    c, d = series(x, n+1)
    require(a <= c and b <= d, "endpoint order")
    u = max(abs(a), abs(c))
    v = max(abs(b + a/(2*x)), abs(d + c/(2*x)))
    bound = x*v*v + (x + 1/(4*x))*u*u
    require(bound < cap*cap, "energy cap")
    print("energy at", x, "is below", cap, "squared")


def sinc_lower(x):
    # Through (-x^2)^23/47!, then a nonnegative alternating tail.
    term, value = F(1), F(1)
    for j in range(1, 24):
        term *= -x*x/(2*j*(2*j+1))
        value += term
    return value


def main():
    energy(F(6), 23, F(4, 5))
    energy(F(32), 79, F(399, 500))
    # Rigorous lower bounds at every node on [2,8].
    nodes = [(F(j, 64), series(F(j, 64), 23)[0]) for j in range(128, 513)]
    margin = F(1, 20000)
    print("dimension 2")
    for q, sqrt_lower, w in [
            (244, F(156204, 10000), F(3)),
            (256, F(16), F(301, 100)),
            (4096, F(64), F(67, 20)),
            (10**8, F(10**4), F(87, 25))]:
        require(q >= 244 and 3 <= w <= F(7, 2), "table range")
        require(w < sqrt_lower and sqrt_lower**2 <= q, "square root")
        tail = F(399, 500)*w/(sqrt_lower-w)
        require(tail <= F(9, 40), "tail coefficient")
        # Concavity of the corrections leaves only J_0 interpolation error.
        for x, lower in nodes:
            correction = x*x/(4*(w*q*q-1))
            a = lower + 1/(w-1) - correction - margin - F(1, 65536)
            require(a > 0 and x*a*a >= tail*tail, (q, x))
        print("ratio", q, "base", w, "nodes", len(nodes), "margin", margin)

    print("dimension 3")
    nodes = [(x, sinc_lower(x)) for x, _ in nodes]
    for q, w in [(40, F(5)), (64, F(26, 5)), (256, F(11, 2)),
                 (4096, F(559, 100)), (20000, F(28, 5))]:
        require(q >= 40 and 5 <= w <= F(28, 5), "table range")
        tail = w/(q-w)
        require(tail <= F(1, 7), "tail coefficient")
        for x, lower in nodes:
            correction = x*x/(6*(w*q*q-1))
            a = lower + 1/(w-1) - correction - tail/x
            require(a >= margin + F(1, 98304), (q, x))
        print("ratio", q, "base", w, "nodes", len(nodes), "margin", margin)


if __name__ == "__main__":
    main()
