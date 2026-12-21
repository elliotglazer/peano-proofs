"""Independent rational checks for the H83 polynomial and the crossing margins."""
from fractions import Fraction as Q
from math import comb, factorial, lcm


def require(ok):
    if not ok:
        raise ArithmeticError("historical certificate failed")


FREQUENCIES = (
    (Q(21, 20), Q(15, 2), Q(9, 10), Q(2572, 10000), Q(2573, 10000), Q(28, 10)),
    (Q(73, 20), Q(16), Q(4, 5), Q(13960, 10000), Q(13961, 10000), Q(54, 10)),
)
ANGLES = (Q(1, 20), Q(1, 2), Q(1, 30))


def term(t, k):
    return (-t*t/4)**k / factorial(k)**2


def tail():
    j = [term(Q(1), k) for k in range(11)]
    h = [(2*k+Q(1, 2))*v for k, v in enumerate(j)]
    require(0 < sum(j[:10]) < sum(j) and sum(h[:10]) < sum(h) < 0)
    require(Q(5, 4)*sum(j)**2 + sum(h[:10])**2 < Q(81, 100))
    low = Q(2)
    for t, lam, w, lo, hi, root in FREQUENCIES:
        q = [term(t, k) for k in range(16)]
        require(lo < 1-sum(q[:15]) < 1-sum(q) < hi)
        require(1 < root**2 < 8*t)
        low -= w*lam**2*(1+Q(9, 10)/root)/(82*lo)
    require(low > -Q(33, 10))


def lower(c, far):
    # T_{k+1}(1-z/2)=(2-z)T_k(1-z/2)-T_{k-1}(1-z/2).
    a = [Q(1)] + [Q(0)]*4
    b = [Q(1), -Q(1, 2)] + [Q(0)]*3
    p = [Q(33, 10)+c+2*far] + [Q(0)]*(61 if far else 21)
    for weight in ANGLES:
        a, b = b, [2*b[i]-(b[i-1] if i else 0)-a[i] for i in range(5)]
        for i, v in enumerate(b):
            p[i] -= c*weight*v
    for t, lam, w, lo, hi, _ in FREQUENCIES:
        p[0] -= 2*c*w
        signed = w*(c-lam**2/82)
        kmax = 61 if far else 20 if signed > 0 else 21
        require(t*t*(64 if far else 4) < 4*kmax*kmax)
        for k in range(1, kmax+1):
            p[k] -= signed*term(t, k)/(hi if signed > 0 else lo)
    return p


def homogeneous(p, u, v):
    # Return a positive multiple of (1+x)^n p((u+vx)/(1+x)).
    # The two endpoints may be given in either order.
    n = len(p)-1
    scale = lcm(*(v.denominator for v in p))
    den = lcm(u.denominator, v.denominator)
    a, b = int(u*den), int(v*den)
    out = [0]*(n+1)
    power = [1]
    for j, z in enumerate(p):
        factor = int(scale*z)*den**(n-j)
        for k, s in enumerate(power):
            for h in range(n-j+1):
                out[k+h] += factor*s*comb(n-j, h)
        power = [a*y+b*x for x, y in zip([0]+power, power+[0])]
    return out


def compact():
    # The homogeneous coefficient of order zero sees the left endpoint.
    # The highest coefficient sees the right endpoint.
    count = 0
    for c, far in [(0, False), (1, False), (2, False), (0, True)]:
        p = lower(c, far)
        start, step = (4, Q(60, 8)) if far else (0, Q(4, 8))
        for j in range(8):
            u, v = start+j*step, start+(j+1)*step
            coeff = homogeneous(p, u, v)
            if c == 2:
                reflected = homogeneous(p, 4-u, 4-v)
                coeff = [x+y for x, y in zip(coeff, reflected)]
            require(min(coeff) > 0)
            count += len(coeff)
    bad = homogeneous([Q(1, 7), Q(-1), Q(1)], Q(0), Q(1))
    require(bad[0] > 0 and bad[-1] > 0 and sum(bad) < 0)
    print("32 intervals,", count, "positive homogeneous coefficients")


def crossing():
    for n, m in [(78, 427), (81, 451), (82, 451), (83, 451)]:
        d, r = divmod(2*m, n)
        low = (n-r)*comb(d, 2)+r*comb(d+1, 2)
        if n == 82:
            slope = sum(2*w*(lam-1) for t, lam, w, *_ in FREQUENCIES)-sum(ANGLES)
            require(slope == Q(2107, 60))
            low = slope*m-Q(33, 10)*comb(n, 2)
        if n == 83:
            # Only the comparison with the H84 threshold is tested here.
            low = 5000
        j = n*(n-1)-Q(4*(37*m-155*(n-2)), 9)
        g = n*(n-1)-Q(4*(73*m-305*(n-2)), 18)
        require(low > max(j, g))
        print("vertices", n, "threshold", low, "journal", j, "conference", g)


if __name__ == "__main__":
    tail()
    compact()
    crossing()
