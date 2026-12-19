"""Bounded illustrations for T23. Requires only Python 3."""
from itertools import product

p = 11
one = (1, 0, 0, 1)
X, Y, h = (0, 1, 10, 0), (1, 3, 3, 10), (1, 1, 0, 1)


def mul(x, y):
    a, b, c, d = x
    e, f, g, j = y
    return tuple(z % p for z in (a*e+b*g, a*f+b*j, c*e+d*g, c*f+d*j))


def neg(x):
    return tuple(-a % p for a in x)


def proj(x):
    return min(x, neg(x))


def check(x, y, t):
    def det(g):
        a, b, c, d = g
        return (a*d-b*c) % p

    if any(det(g) != 1 for g in (x, y, t)):
        raise ValueError("determinant")
    if mul(x, x) != neg(one) or mul(y, y) != neg(one) or mul(x, y) != neg(mul(y, x)):
        raise ValueError("quaternion relations")
    a, b, c, d = t

    def conj(g):
        return mul(mul(t, g), (d, -b, -c, a))

    z = mul(x, y)
    u = mul(mul(x, conj(x)), mul(z, conj(z)))
    if (u[0]+u[3]) % p != p-2 or proj(u) == proj(one):
        raise ValueError("projective unipotent")
    group = {one}
    work = [one]
    while work:
        v = work.pop()
        for g in (x, y, conj(x), conj(y)):
            w = proj(mul(v, g))
            if w not in group:
                group.add(w)
                work.append(w)
    return u, len(group)


def singular(shift):
    return sum((a*b+c*d+e*f+shift*(a+b)) % 2 == 0
               for a, b, c, d, e, f in product(range(2), repeat=6))


def main():
    result = check(X, Y, h)
    if result != ((5, 6, 5, 4), 660):
        raise AssertionError(result)
    print("p=11 product", result[0], "projective order of generated group", result[1])
    for x, y, t, reason in ((X, (1, 3, 2, 10), h, "determinant"),
                            (X, X, h, "quaternion relations"),
                            (X, Y, one, "projective unipotent")):
        try:
            check(x, y, t)
        except ValueError as err:
            if str(err) != reason:
                raise
            print("rejected", reason)
        else:
            raise AssertionError("accepted invalid test")
    counts = singular(0), singular(1)
    if counts != (36, 28):
        raise AssertionError(counts)
    print("binary six-space zero counts", counts)


if __name__ == "__main__":
    main()

