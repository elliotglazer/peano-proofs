"""TG-EC44. Independent finite checks for E 10228--10316 and 11409--11703."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial


def require(cond, message):
    if not cond:
        raise ValueError(message)


def convolution(A, B):
    out = {}
    for (i, j), ai in A.items():
        for (k, l), bk in B.items():
            key = (i+k, j+l)
            out[key] = out.get(key, 0) + ai*bk
    return out


def exchanges():
    # Remove the same formal power of pi on both sides, retaining its factorial.
    count = 0
    bad_sign = False
    bad_ratio = False
    for x in (-2, 0, 3):
        tap, reverse = {(0, 0): 1}, {(0, 0): 1}
        for d in range(8):
            for i, j in product(range(d+2), repeat=2):
                k = d-i-j
                a = tap.get((i, j), 0)
                b = reverse.get((i, j), 0)
                if k < 0:
                    require(a == b == 0, "private degrees exceed total")
                else:
                    ratio = Q(factorial(i)*factorial(j), factorial(d))
                    left = Q((-1)**(i+j) * x**k, factorial(k))
                    right = Q((-x)**k, factorial(k))
                    require(left == ratio*a, "initial exchange")
                    require(right == ratio*b, "pair exchange")
                    bad_sign |= left != Q(x**k, factorial(k))
                    bad_ratio |= left != a/ratio
                    # Displayed score change on lowering every pair is -n*(d-i-j).
                    n = 2
                    initial = 3*d-5*i+7*j
                    lowered = (3-n)*d-(5-n)*i-(-7-n)*j
                    require(lowered+n*k == initial, "marker charge")
                count += 1
            tap = convolution(tap, {(0, 0): x, (1, 0): -1, (0, 1): -1})
            reverse = convolution(reverse, {(0, 0): -x, (1, 0): 1, (0, 1): 1})
    require(bad_sign and bad_ratio, "missed exchange controls")
    print("TG-EC44 two exchanges, both private degrees", count)
    print("TG-EC44 rejected changes omitted-sign reversed-ratio")


def translation():
    # Dictionary keys are row degree and degree of the common marker.
    T = {(0, 0): 3, (1, 0): -2, (3, 1): 1, (5, 2): 2}
    cases = 0
    found = [False, False]
    for sign, tag in product((-1, 1), (1, 2, 3)):
        u_minus_h = {(1, 0): 1, (0, tag): -sign*2}
        power = {(0, 0): 1}
        shifted = {}
        for j in range(6):
            for (deg, mk), factor in T.items():
                if deg != j:
                    continue
                for (u, k), coeff in power.items():
                    key = u, k+mk
                    shifted[key] = shifted.get(key, 0) + factor*coeff
            power = convolution(power, u_minus_h)
        for n, l in product(range(4), repeat=2):
            # Multiply actual translated weight by unchanged taps u^n u^l.
            lhs = convolution(shifted, {(n+l, 0): 1})
            rhs, no_sign, lost_taps = {}, {}, {}
            for i, j in product(range(n+1), range(l+1)):
                for (deg, mk), value in T.items():
                    for r in range(deg+n+l-i-j+1):
                        d = deg+n+l-i-j-r
                        k = mk+tag*(r+i+j)
                        term = value*comb(d+r, r)*comb(n, i)*comb(l, j)*(sign*2)**(r+i+j)
                        rhs[d, k] = rhs.get((d, k), 0) + (-1)**r*term
                        no_sign[d, k] = no_sign.get((d, k), 0) + term
                        if i == j == 0:
                            lost_taps[d, k] = lost_taps.get((d, k), 0) + (-1)**r*term
            for key in lhs.keys() | rhs.keys():
                truth = lhs.get(key, 0)
                require(truth == rhs.get(key, 0), "translation identity")
                found[0] |= truth != no_sign.get(key, 0)
                found[1] |= truth != lost_taps.get(key, 0)
                cases += 1
    require(all(found), "missed translation controls")
    print("TG-EC44 translated coefficients including both signs", cases)
    print("TG-EC44 rejected changes unsigned-translation omitted-tap-binomial")


def vp(x, p):
    require(x != 0, "zero needs a separate valuation convention")
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def normalized_coeff(p, n, altered=False):
    # Divide [Z^n] exp(pi*(Z - Z^p)) by pi^n, using pi^(p-1)=-p.
    q = -p if altered else p
    return sum(Q(1, q**j * factorial(n-p*j) * factorial(j)) for j in range(n//p+1))


def dwork():
    cases = 0
    for p in (2, 3, 5, 7, 11):
        slope = Q(p-1, p*p)
        for n in range(2*p*p+3):
            a = normalized_coeff(p, n)
            if a:
                order = Q(n, p-1) + vp(a.numerator, p) - vp(a.denominator, p)
                require(order >= n*slope, "terminal order")
            cases += 1
        if p != 2:
            b = normalized_coeff(p, p, altered=True)
            require(b and Q(p, p-1)+vp(b.numerator, p)-vp(b.denominator, p) < p*slope,
                    "opposite p-th sign was not detected")
    print("TG-EC44 terminal coefficients", cases)
    print("TG-EC44 rejected changes wrong-Frobenius-sign for p=3,5,7,11")


def marker():
    A = {(0, 0): 1, (0, 1): 1}
    k1 = convolution(A, A)[0, 1]
    require(k1 == 2 and k1 % 2 == 0 and k1 % 2 != A[0, 1]*A[0, 0], "common marker")
    print("TG-EC44 rejected changes early-marker-extraction in characteristic two")


if __name__ == "__main__":
    exchanges()
    translation()
    dwork()
    marker()

