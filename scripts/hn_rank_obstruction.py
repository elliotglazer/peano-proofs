"""Exact checks for the rank obstruction. Python 3.11+, no arguments or data files.

Scalar inequalities cover the worst endpoint in the proof. Finite examples
exercise the identities proved there for general dimensions and denominators.
"""
from fractions import Fraction as F
from math import gcd, isqrt


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def reject(label, func, *args):
    try:
        func(*args)
    except ArithmeticError as exc:
        if exc.args == (label,):
            return
        raise
    raise ArithmeticError("accepted bad input: " + label)


def check_scalars():
    # The smallest inputs have u=1. Keep the large tower input in log form.
    check(61 + 21*1545 == 32506 and 2*1545 == 3090, "exponent of K")
    check(56 + 10 == 61 + 5, "dyadic size")
    check(8 + 10 + 5 == 23, "delta exponent")
    error = F(2**10, 2**23)
    check(8*F(1, 2**23) < 1 and error == F(1, 2**13), "lift")
    check(1 - 24*error - F(3, 1024) > F(9, 10), "circle lower bound")
    check(2*3*F(1, 4)*F(9, 10)**2 > F(2, 3), "circle upper bound")
    check(3*error < F(1, 4) and 7*error < F(1, 3), "subgroup")
    check(4*16**2 == 2**10, "long difference")
    check(F(64, 32**2) < 1 and 1 + F(3, 32**2) == F(1027, 1024), "density")
    check(1+F(8,32) == F(5,4) and 1+F(24,32) == F(7,4), "unscaled probes")
    check((2**188-13+1)//2-6 == 2**187-12, "gap exponent")
    log_k = 32506 + 3090*(2**187-12)
    # 6K/7 - 2 > K/2 > 2**65536; do not materialize K at this input.
    check(log_k-1 > 65536 and F(6, 7)-F(1, 2) > F(2, 8), "tower")
    for u in (1, 2, 3, 7, 37, 257):
        alpha = 32*(256*u)**2
        k = 2**61 * alpha**1545
        check(k == 2**32506*u**3090, "value of K")
        m = 1 << (32*k-1).bit_length()
        check(32*k <= m < 64*k, "M range")
        check((k-1)*(k+1) < k*k, "pivot count")
        check(8*k*(k+1)-7*k*k < (k+7)*(k+1), "greedy costs")
        check(F(7*(k-1)-(k+7), 7) == F(6*k, 7)-2, "support exponent")


def rotation(m, j):
    q = m*m+j*j
    return F(m*m-j*j, q), F(2*m*j, q)


def coordinate(m, h, j, a, b):
    """Imaginary part of (a+ib)/(U_{j+h}-U_j) by rational division."""
    r, s = rotation(m, j)
    u, v = rotation(m, j+h)
    x, y = u-r, v-s
    return (b*x-a*y)/(x*x+y*y)


def check_second(xs, target):
    check(all(c-2*b+a == target for a, b, c in zip(xs, xs[1:], xs[2:])),
          "quadratic difference")


def check_coordinates():
    count = 0
    for m in (32, 64, 128, 256):
        step = m//16
        for h in range(1, m//8):
            for a, b in ((1, 0), (0, 1), (F(3, 5), F(-4, 5)), (F(-5, 13), F(12, 13))):
                xs = [coordinate(m, h, j, a, b) for j in range(2*step+1)]
                target = F(a, m*h)
                check_second(xs, target)
                check(xs[-1]-2*xs[step]+xs[0] == step**2*target, "long step")
                count += 1
    return count


def diameter(order, subset):
    check(0 in subset and all((-x) % order in subset for x in subset), "symmetric")
    reached, frontier = {0}, {0}
    length = 0
    while frontier:
        new = {(x+y) % order for x in frontier for y in subset} - reached
        if not new:
            break
        reached.update(new)
        frontier = new
        length += 1
    check((length//3+1)*len(subset) <= len(reached), "path packing")
    check(length*len(subset) < 3*order, "diameter bound")


def check_cyclic():
    count = 0
    for order in range(1, 21):
        for mask in range(1 << (order//2)):
            subset = {0}
            for j in range(1, order//2+1):
                if mask >> (j-1) & 1:
                    subset.update((j, order-j))
            diameter(order, subset)
            count += 1
    return count


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))


def val(x, p):
    check(x > 0, "valuation")
    b = 0
    while x % p == 0:
        x //= p
        b += 1
    return b


def phase(x, p):
    """The primary phase of order p at the integers, lifted to [0,1)."""
    x = F(x)
    j = val(x.denominator, p)
    w, q = x.denominator//p**j, p**(j+1)
    return F((x.numerator*pow(w, -1, q)) % q, q)


def polynomial(t):
    return -64*t*t*(1-t*t)*(2*t*t-1)**2


def check_image(p, func):
    check(len({func(t) % p for t in range(p)}) <= (p+1)//2, "image")


def check_primary():
    primes = [p for p in range(2, 258) if prime(p)]
    for p in primes[1:]:
        check_image(p, polynomial)
    count = 0
    for q in range(3, 61):
        for a in range(q//2+1, q):
            if gcd(a, q) > 1:
                continue
            t = F(a, q)
            c = [2, 2*t]
            for j in range(2, 9):
                c.append(2*t*c[-1]-c[-2])
            check(c[8]-2 == polynomial(t), "factorization")
            for j in range(1, 9):
                check(c[j].denominator == c[1].denominator**j, "monic denominator")
            z = q*q-a*a
            if isqrt(z)**2 == z:
                check(phase(polynomial(t), 3) == 0, "trivial class")
            for p in primes:
                if val(z, p) % 2:
                    check(phase(polynomial(t), p) == 0, "prime divisor")
                b = val(c[1].denominator, p)
                if b:
                    check(phase(polynomial(t), p).denominator == p**(8*b+1),
                          "polynomial order")
                    v = 2*b
                    check(phase(c[6]/p**v, p).denominator == p**(6*b+v+1),
                          "probe order")
                    check(6*b+v >= 2*(v+1), "amplification")
            count += 1
    return len(primes)-1, count


def main():
    check_scalars()
    coords = check_coordinates()
    groups = check_cyclic()
    images, cosines = check_primary()
    check((coords, groups, images, cosines) == (224, 3069, 54, 550), "test counts")
    reject("quadratic difference", check_second, [0, 1, 4, 10], 2)
    reject("symmetric", diameter, 7, {0, 1})
    reject("image", check_image, 7, lambda x: x)
    reject("valuation", val, 0, 3)
    print("K exponent 32506, degree in u 3090, scale examples 6, tower bound verified")
    print(f"chord sequences {coords}, cyclic sets {groups}, residue images {images}")
    print(f"reduced cosines {cosines}, negative controls 4")


if __name__ == "__main__":
    main()
