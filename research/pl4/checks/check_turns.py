#!/usr/bin/env python3
"""P4-T08. Exact transverse square marks, rational test inputs, Python 3.9+."""

from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise ValueError(message)


def reject(message, test):
    try:
        test()
    except ValueError as e:
        require(str(e) == message, "unexpected control failure")
    else:
        raise ValueError("incorrect control accepted")


def square(r, t):
    # Start at (r,-r) and go counterclockwise.
    if not r:
        return 0, 0
    x = t % (8*r)
    if x < 2*r:
        return r, x-r
    if x < 4*r:
        return 3*r-x, r
    if x < 6*r:
        return -r, 5*r-x
    return x-7*r, -r


def coordinates(point):
    x, y = point
    r = max(abs(x), abs(y))
    if x == r:
        return r, y+r
    if y == r:
        return r, 3*r-x
    if x == -r:
        return r, 5*r-y
    return r, 7*r+x


def rotate(point, amount):
    r, t = coordinates(point)
    return square(r, t + amount)


def displacement(R, r, lifts, s, diagonal):
    # Here s in [0,1] is the affine coordinate between two marks.
    a, b = lifts
    if diagonal:
        a, b, s = b, a, 1-s
    weight = min(r, R*s)
    return 8*((r-weight)*a + weight*b)


def check_terminal(r, t, value):
    target = square(r, 8*r*t)
    require(rotate((r, -r), value) == target, "incorrect terminal mark")


def main():
    marks = tuple(map(F, ["0", "1/6", "1/2", "5/8", "1", "1",
                          "7/8", "1/2", "0", "-1/3", "-1/2", "-1",
                          "-9/7", "-3/2", "-2", "-2"]))
    n = m = count = 0
    for R in (F(1), F(7, 5)):
        for relative in (0, F(1, 1000), F(1, 3), F(1, 2), F(5, 6), 1):
            r = R*relative
            for t in marks:
                check_terminal(r, t, 8*r*t)
                if (2*t).denominator == 1:
                    sign = -1 if int(2*t) % 2 else 1
                    v = (r, r/3)
                    require(rotate(v, 8*r*t) == (sign*r, sign*r/3), "half turns")
                    m += 1
            for a, b in zip(marks, marks[1:]):
                for diagonal in (0, 1):
                    previous = 8*r*a
                    for i in range(7):
                        s = F(i, 6)
                        x = displacement(R, r, (a, b), s, diagonal)
                        require(8*r*min(a,b) <= x <= 8*r*max(a,b), "sector")
                        require((x-previous)*(b-a) >= 0, "orientation")
                        require(abs(x) <= 16*r, "wrap bound")
                        require(r != R or x == 8*R*((1-s)*a+s*b), "outer radius")
                        require(i != 0 or x == 8*r*a, "first endpoint")
                        require(i != 6 or x == 8*r*b, "last endpoint")
                        previous = x
                        count += 1
                        for u in (0, F(1, 4), F(1, 3), F(1, 2), F(3, 4)):
                            p = square(r, 8*r*u)
                            q = rotate(p, x)
                            require(rotate(q, -x) == p, "inverse")
                            n += 1
    R = F(1)
    r = F(1, 7)
    reject("incorrect terminal mark",
           lambda: check_terminal(r, F(1, 2), 8*min(r, R/2)))
    reject("incorrect terminal mark",
           lambda: check_terminal(r, F(1, 6), -8*r/6))
    print("strip samples", count, "half-integral marks", m, "inverses", n)
    print("clipped half turn and reversed sixth turn rejected")


if __name__ == "__main__":
    main()
