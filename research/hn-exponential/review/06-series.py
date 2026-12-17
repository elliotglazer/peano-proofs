"""Independent integer check of the twenty multipliers in double.tex, §§10.5–6.

Python 3.12, standard library. Run with
    python -I -B -X utf8 06-series.py path/to/coefficients.json
Optional arguments after the filename restrict the dimensions checked.
The SHA-256 hash pins the data for reproduction. The mathematical inputs
are the exact numbers in the file. No author's code or run records are used.
See 06-arithmetic.md for the justification of the estimates.
"""
import json
import sys
from fractions import Fraction as Rat
from hashlib import sha256
from itertools import accumulate
from math import ceil, comb, factorial, isqrt, lcm, prod
from pathlib import Path

DATA = '33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c'
K = [24, 54, 110, 180, 357, 756, 1501, 2819, 5616, 13123,
     24547, 44827, 86558, 180289, 340061, 696407, 1485502, 3042087, 5790982, 10515016]
T = [32, 64, 304, 32, 56, 432, 928, 512, 472, 968,
     704, 672, 1120, 424, 96, 248, 1416, 624, 392, 112]
UNIT = 1 << 288
ORDER = 64
FACT = [factorial(j) for j in range(ORDER+1)]


def descending(t, r):
    return prod(t-i for i in range(r))


def polynomial_basis(d, row):
    """Match polynomial ratios to the coefficient of s^(2i) in phi_d."""
    m = (d-1)//2
    nu = Rat(d-2, 2)
    terms = list(map(Rat, row['coef']))
    assert row['basis'] in ('h', 'phi') and len(terms) <= m+1
    if row['basis'] == 'phi':
        assert d-2*(len(terms)-1) >= 3
    system = []
    for i in range(m+1):
        if row['basis'] == 'h':
            b = sum(v*(-2/nu)**j*descending(i, j) for j, v in enumerate(terms))
        else:
            b = sum(v*descending(nu+i, j)/descending(nu, j) for j, v in enumerate(terms))
        eq = []
        for j in range(m+1):
            r = j//2
            term = Rat((-4)**r*descending(i, r)*descending(nu+i, r))
            eq.append(term if j%2 == 0 else 2*(i-r)*term)
        system.append(eq+[b])
    for i in range(m+1):
        pivot = next(r for r in range(i, m+1) if system[r][i])
        system[i], system[pivot] = system[pivot], system[i]
        system[i] = [x/system[i][i] for x in system[i]]
        for r in range(m+1):
            if r != i:
                v = system[r][i]
                system[r] = [x-v*y for x, y in zip(system[r], system[i], strict=True)]
    return [r[-1] for r in system]


def instance(d, row):
    k = K[d-5]-1
    assert 1 <= k < 2**24
    B = (Rat(row['bound'])+Rat(1, k))/2
    assert Rat(1, k)-B >= Rat(1, 2**52)
    a = polynomial_basis(d, row)
    assert d not in (7, 11) or a[-1] == 0
    assert sum(abs(x)*prod(Rat(d+2*i, 2*i+1) for i in range((j+1)//2))
               for j, x in enumerate(a)) <= 2
    coeff = {Rat(0): B}
    for b, den, pts, weight in row['cuts']:
        w = Rat(weight)
        assert w >= 0 and type(den) is int and den > 0
        assert len(b) == len(pts) and all(type(x) is int for x in b)
        assert all(len(p) <= d and all(type(x) is int for x in p) for p in pts)
        padded = [p+[0]*(d-len(p)) for p in pts]
        coeff[0] += w*sum(b)/2
        for i, p in enumerate(padded):
            for j, v in enumerate(padded):
                q = Rat(sum((x-y)**2 for x, y in zip(p, v, strict=True)), den**2)
                coeff[q] = coeff.get(q, 0)-w*b[i]*b[j]/2
    z = coeff.pop(0)
    coeff = {q:x for q,x in coeff.items() if x}
    assert z >= Rat(1, 2**30) and z+sum(coeff.values())+a[0] >= 1
    assert all(Rat(1, 2**20) <= q <= 4 for q in coeff)
    assert sum(map(abs, coeff.values())) <= 2**10
    scale = lcm(*(x.denominator for x in [z, *a, *coeff.values()]))
    return int(z*scale), [int(x*scale) for x in a], {q:int(x*scale) for q,x in coeff.items()}


def endpoint(d, q, c):
    """Compute UNIT*f(c), UNIT*f'(c) afresh, both within two integer units."""
    if not c:
        return UNIT, 0
    n, b = q.numerator, q.denominator
    H = isqrt(n*c*c//(4*b))+1
    bits = 3*H+24
    scale = UNIT << bits
    arg = n*c*c
    f = g = scale
    for j in range(3*H+176, 0, -1):
        div = b*2*j
        f = scale-arg*f//(div*(2*j+d-2))
        g = scale-arg*g//(div*(2*j+d))
    return f >> bits, (-g*n*c)//((b*d) << bits)


def upwards(x, y):
    return -((-x)//y)


def local_series(d, q, c):
    """Signed derivatives from the differentiated ODE, with absolute errors."""
    n, b = q.numerator, q.denominator
    values = list(endpoint(d, q, c))
    errors = [2, 2]
    for j in range(ORDER-1):
        if c == 0:
            a = n*(j+1)
            den = b*(j+d)
            x, e = -a*values[j], a*errors[j]
        else:
            den = c*b
            a = b*(j+d-1)
            x = -a*values[j+1]-n*(c*values[j]+j*values[j-1])
            e = a*errors[j+1]+n*(c*errors[j]+j*errors[j-1])
        values.append(x//den)
        errors.append(1+upwards(e, den))
    p = [x//a for x,a in zip(values, FACT, strict=True)]
    err = upwards(UNIT << (ORDER+1), FACT[-1])
    err += sum(max(1,j)*(1+upwards(e, FACT[j])) for j,e in enumerate(errors))
    return p, err


def certify(p, depth=0):
    """Use the convex combination of prefix sums with weights t^i(1-t), t^n."""
    if min(accumulate(p)) >= 0:
        return depth
    assert depth < 32 and p[0] >= 0 and sum(p) >= 0
    n = len(p)-1
    left = [x << (n-i) for i, x in enumerate(p)]
    right = left.copy()
    # In-place shift by +1 using the triangular Pascal recursion.
    for i in range(n-1, -1, -1):
        for j in range(i, n):
            right[j] += right[j+1]
    return max(certify(left, depth+1), certify(right, depth+1))


def segment(d, c, z, a, coeff):
    y = [z*UNIT]+[0]*(ORDER+len(a)-1)
    for q in set(coeff)|{Rat(1)}:
        p, e = local_series(d, q, c)
        l = coeff.get(q, 0)
        for i, x in enumerate(p):
            y[i] += l*x
        y[0] -= abs(l)*e
        if q == 1:
            derivative = [j*p[j] for j in range(1, len(p))]
            for j, u in enumerate(a):
                y[0] -= abs(u)*(c+1)**j*e
                for r in range(j+1):
                    v = u*comb(j, r)*c**(j-r)
                    for i, x in enumerate(derivative if j%2 else p):
                        y[i+r] += v*x
    return certify(y)


def tail(d, T0, z, a, coeff):
    beta = Rat(d-1, 2)
    m = (d-1)//2
    u = {}
    for q in set(coeff)|{Rat(1)}:
        x, v = endpoint(d, q, T0)
        lam = q-beta*(beta-1)/T0**2
        assert lam > 0
        w = abs(v+beta*x/T0)+2*(1+beta/T0)
        square = (abs(x)+2)**2+w*w/lam
        u[q] = isqrt(square.numerator//square.denominator)+1
    rem = z*UNIT-sum(abs(l)*u[q] for q,l in coeff.items())
    assert rem > 0
    A, D = [Rat(0)]*(m+1), [Rat(0)]*(m+1)
    for j, b in enumerate(a):
        if j%2:
            D[m-j] += b*T0**j
            A[m-j+1] -= beta*b*T0**(j-1)
        else:
            A[m-j] += b*T0**j
    p = [Rat(rem*rem)]+[Rat(0)]*(d+1)
    for i in range(m+1):
        for j in range(m+1):
            r = i+j+d-1-2*m
            p[r] -= u[1]**2*(A[i]*A[j]+D[i]*D[j])
            p[r+2] += u[1]**2*D[i]*D[j]*beta*(beta-1)/T0**2
    s = lcm(*(x.denominator for x in p))
    return certify([int(s*x) for x in p])


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    raw = Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest() == DATA
    data = json.loads(raw)
    dims = list(map(int, sys.argv[2:])) or list(range(5, 25))
    assert set(data) == set(map(str, range(5, 25)))
    print('Python', sys.version.split()[0], 'data SHA256', DATA)
    print('d K T max_segment_depth tail_depth')
    total = 0
    for d in dims:
        z, a, coeff = instance(d, data[str(d)])
        stop = T[d-5]
        last = tail(d, stop, z, a, coeff)
        depth = max(segment(d, c, z, a, coeff) for c in range(stop))
        print(d, K[d-5], stop, depth, last, flush=True)
        total += stop
    print('PASS', total, 'segments,', len(dims), 'tails')


if __name__ == '__main__':
    main()
