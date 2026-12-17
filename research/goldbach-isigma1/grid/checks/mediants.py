"""Small exact tests for the optional argument TG-G23, independent of the article.
Run in this folder with python3 -I -B mediants.py.
"""
from fractions import Fraction as F
from math import gcd, isqrt

P, R, M = F('3.14160'), F('3.14159'), F('3.55')


def require(condition, what):
    if not condition:
        raise ArithmeticError(what)


def check(c, n, t, u, prefer_left):
    # Rational t/u, inclusive endpoints, with equality disposed either way.
    m = isqrt(n * c.numerator**2 // c.denominator**2)
    a, k, b, l = 0, 1, 1, 1
    while k+l <= m:
        delta = t*(k+l)-u*(a+b)
        if delta < 0 or delta == 0 and prefer_left:
            b, l = a+b, k+l
        else:
            a, k = a+b, k+l
    require(max(k, l) <= m < k+l, 'bracket')
    require(b*k-a*l == 1 and a*u <= k*t and b*u >= l*t, 'determinant')
    admissible = 0
    for j, (p, q) in enumerate(((a, k), (b, l))):
        require(gcd(p, q) == 1, 'endpoint gcd')
        if 4*P**2*n*F(q*t-p*u, u)**2 < M**2-F(q*q,n):
            admissible += 1 << j
    require(admissible, 'no admissible endpoint')
    return admissible


def samples():
    for c in (F(11,6), F('1.83195')):
        margin = c*c*(M*M-c*c/4)-4*P**2
        require(margin > 0, 'strict margin')
        print('C =', c, 'strict margin =', margin)
        counts = [0]*4
        for n in (1, 2, 3, 4, 7, 14, 35, 88, 167, 320, 1009, 2701):
            for u in (1, 5, 21, 67, 131):
                for t in range(u+1):
                    for prefer_left in (False, True):
                        counts[check(c,n,t,u,prefer_left)] += 1
        require(all(counts[1:]), 'endpoint coverage')
        print('left only, right only, both:', *counts[1:])


def obstruction():
    c = F('1.83193')
    require(c*c*(M*M-c*c/4) < 4*R**2, 'asymptotic obstruction')
    s = 12000007
    n = s*s
    k = 10991586
    require(n >= 132000000000000 and n%2 and 2*k <= c*s < 2*k+1,
            'denominator threshold')
    alpha = F(2,2*k+1)
    require(n < F('2.7')**33 and F('1.02')*33**2 < 1111 and
            2*F('1.005')*33 < 67 and F(67,n) < alpha < F(1,1111)-F(67,n),
            'minor sample')
    lower = min(F(k*k,n) + 4*R**2*n/(2*k+1)**2,
                16*R**2*n/(2*k+1)**2)
    require(lower-M**2 > F(1,10000), 'uniform obstruction')
    print('C =', c, 'fails at N =', n, 'and alpha =', alpha)
    print('uniform excess over M^2 is greater than 1/10000')


if __name__ == '__main__':
    samples()
    obstruction()
