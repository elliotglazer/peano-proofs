"""Exact tests for the incidence and moment bounds in moments.tex. Python 3.11+."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def require(valid, message):
    if not valid:
        raise ArithmeticError(message)


def powers():
    a, b = F(4, 5)+F(1, 2**14), F(3, 5)
    for c in (a, b):
        require(F(1)/(1-c)+F(1)/(2*c-1) <= 8, "layer integral")
    require(16-3*2**19*(a-F(4, 5)) <= -2, "partition contraction")
    require(32+2*2**19 < 2**26-1, "surface and linear terms")
    require((7+2**26)*F(5, 2) <= 2**30, "constant in the moment")
    require(3*2**4 <= 2*2**8, "exponent of v")
    require(F(5, 2)*(a+b-1) >= 1, "power of the induction constant")
    t = F(2)
    for _ in range(13):
        t = (1+(1-b)*t)/a
    fixed = 1/(a+b-1)
    require(F(2499, 1000) < fixed-(fixed-2)/2**13 < t < F(5, 2),
            "energy exponent")
    require(640+8+16 == 664 and F(9, 1280)+F(10, 2**16) < F(3, 400),
            "large-radius substitution")
    require(8*27*16**3*2**32 < 2**60, "boxes")
    require(3+F(3, 400)-F(2499, 1000) == F(1017, 2000), "box exponent")
    require(3*3**2 == 27 and 4*27 == 108, "short perpendicular")
    require(F(1, 2)+F(1, 10) == F(3, 5) == 1-F(2, 5), "cap exponents")
    # A smaller cap power does not absorb L n at m^2/n = L.
    m, n, cap = 32, 32, 32
    require((cap*n)**10 > cap**5 * m**8 * n**6, "cap control")
    # An R^6 circle estimate would invalidate this substitution.
    require(F(9, 640) > F(3, 400), "radius control")


def arithmetic(bound):
    tau, omega = [0]*(bound+1), [0]*(bound+1)
    for p in range(1, bound+1):
        prime = p > 1 and not omega[p]
        for n in range(p, bound+1, p):
            tau[n] += 1
            omega[n] += int(prime)
    sums = [0]*(bound+1)
    for g in range(1, isqrt(bound)+1):
        for n in range(g*g, bound+1, g*g):
            sums[n] += 1 << omega[n//(g*g)]
    require(sums == tau, "square divisors")
    forms = 0
    for d in range(1, 90):
        if any(d % (j*j) == 0 for j in range(2, isqrt(d)+1)):
            continue
        counts = [0]*(bound+1)
        for b in range(isqrt(bound//d)+1):
            for a in range(isqrt(bound-d*b*b)+1):
                counts[a*a+d*b*b] += (2 if a else 1)*(2 if b else 1)
        require(all(counts[n] <= 8*tau[n] for n in range(1, bound+1)),
                "binary norm")
        forms += 1
    return forms, bound


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(x, y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def perpendicular(h, r2):
    # q = ceil(2 sqrt R) with R^2 = r2.
    q = 1
    while q**4 < 16*r2:
        q += 1
    seen = {}
    for v in product(range(q+1), repeat=3):
        key = dot(h, v)
        if key in seen:
            return tuple(a-b for a, b in zip(v, seen[key]))
        seen[key] = v
    raise ArithmeticError("no collision")


def circle_tests():
    count, fibres = 0, 0
    for r2 in (4, 5, 6, 9, 13, 14, 18, 25, 26, 41):
        radius = isqrt(r2)
        shell = [x for x in product(range(-radius, radius+1), repeat=3)
                 if dot(x, x) == r2]
        circles = {}
        for x, z in product(shell, repeat=2):
            h = tuple(u+v for u, v in zip(x, z))
            if any(h):
                circles.setdefault(h, []).append(x)
        for h, points in circles.items():
            big_h = dot(h, h)
            e = perpendicular(h, r2)
            e2 = dot(e, e)
            require(dot(h, e) == 0 and 0 < e2**2 <= 27**2*r2, "perpendicular")
            j = max(t for t in range(1, isqrt(big_h)+1) if big_h % (t*t) == 0)
            d = big_h//(j*j)
            n = e2*(4*r2-big_h)
            require(n**2 <= 108**2*r2**3, "circle radius")
            pairs = set()
            for x in points:
                y = tuple(2*t-v for t, v in zip(x, h))
                a, b = dot(e, y), dot(cross(h, e), y)
                require(dot(h, y) == 0 and dot(y, y) == 4*r2-big_h, "chord")
                require(b % (d*j) == 0, "integral simplification")
                new_b = b//(d*j)
                require(a*a+d*new_b*new_b == n, "reduced norm")
                pairs.add((a, new_b))
                count += 1
            require(len(pairs) == len(points), "injection")
            fibres += 1
    return fibres, count


def energy():
    # This nonsymmetric example tests both the sign and the extra N in §5.
    sphere = ((2, 0, 0), (-2, 0, 0), (0, 2, 0), (0, 0, 2))
    size = len(sphere)
    law = Counter({(0, 0, 0): 1})
    old = F(1)
    bad_sign = False
    for s in range(1, 17):
        prev = law
        law = Counter()
        for x, mass in prev.items():
            for a in sphere:
                law[tuple(t+u for t, u in zip(x, a))] += mass
        numerator = sum(v*v for v in law.values())
        moment = F(numerator, size**(2*s))
        require(sum(law.values()) == size**s and moment <= old, "contraction")
        old = moment
        direct = reverse = 0
        for x, mass in law.items():
            for a in sphere:
                direct += mass*prev[tuple(t-u for t, u in zip(x, a))]
                reverse += mass*prev[tuple(t+u for t, u in zip(x, a))]
        require(F(direct, size**(2*s-1)) == size*moment, "incidence")
        bad_sign |= reverse != direct
    require(bad_sign, "direction control")
    return numerator, size**32


if __name__ == "__main__":
    powers()
    print("Exponent bounds and two controls: passed")
    print("Square-free forms and divisor range:", *arithmetic(4096))
    print("Circle fibres and point tests:", *circle_tests())
    print("Order-16 energy and normalizing denominator:", *energy())
    print("Incidence direction control: passed")
