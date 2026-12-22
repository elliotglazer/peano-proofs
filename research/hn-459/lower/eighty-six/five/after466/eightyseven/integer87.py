"""Verify a three-point certificate with unbounded integers.

Python 3.11+. See integer.md for the scalings and interpolation.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path

P = 10**17
Q = 10**9
BETA = -39422
ETA = 423526
PIN = '58d08a73215461c86e35fbc51704297349df007e3702f9654f08b6157b2c1bea'
STAR = -1
WIDE = P**2 * 16**20


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(raw):
    rows = iter(raw.splitlines())

    def take(length):
        row = tuple(map(int, next(rows).split()))
        require(len(row) == length, 'row dimension')
        return row

    require(take(4) == (10, 16, 96, P), 'parameters')
    require(take(3) == (10000, BETA, ETA), 'linear form')
    d, *q = take(35)
    require(d == Q and min(q) >= 0, 'nonnegative q')
    table = []
    for k in range(11):
        v, m = take(2)
        require(v == k and 1 <= m <= 5, 'vector dimension')
        special = take(m)
        knots = []
        for i in range(96):
            a = take(6*m)
            require(not i or knots[-1][-1] == a[:m], 'knot mismatch')
            knots.append(tuple(a[j:j+m] for j in range(0, len(a), m)))
        table.append(tuple(knots + [(special,)*6]))
    require(next(rows, None) is None, 'trailing data')
    return tuple(q), tuple(table)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def norm_bound(rows):
    return 1 + isqrt(max(dot(v, v) for v in rows))


def differences(rows):
    return [tuple(x-y for x, y in zip(a, b))
            for a, b in zip(rows, rows[1:])]


def rounded_root(a, b):
    c = isqrt(a//b)
    return c if c*c*b >= a else c+1


high = list(range(1, 97))+[16]
low = list(range(96))+[16]
unrestricted = tuple((k*k, (k**4-k*k)//3) for k in range(11))


def bounds(i, j, l):
    # Chebyshev derivatives using a lower bound for the squared sine.
    x, y, z = high[i], high[j], high[l]
    a, b, c = low[i], low[j], low[l]
    ar = (a+b+c)*max(0, a+b-z)*max(0, b+c-x)*max(0, a+c-y)
    den = (2*x*y)**2
    if not ar:
        return unrestricted
    ar = min(ar, den)
    return tuple((u := min(k*k, rounded_root(k*k*den, ar)),
                  min((k**4-k*k)//3, -(-(k*k+u)*den//ar)))
                 for k in range(11))


def derivative_data(table):
    data = []
    j2 = []
    for i, x in enumerate(high):
        vals = []
        second = 0
        for k, t in enumerate(table):
            row = t[i]
            d = differences(row)
            e = norm_bound(row)
            f = 5*norm_bound(d)
            g = 20*norm_bound(differences(d))
            vals.append((e, f, g))
            if i == 96:
                continue
            t0 = x**(2*k)
            second += (2*t0*(e*g+f*f) + 8*k*t0//x*e*f
                       + 2*k*(2*k-1)*t0//(x*x)*e*e)*16**(20-2*k)
        data.append(vals)
        j2.append(second)

    @lru_cache(None)
    def coefficients(i, j, cut):
        x, y = high[i], high[j]
        p = x*y
        a = 0
        parts = []
        for k in range(11):
            e, f, g = data[i][k]
            E, F, G = data[j][k]
            m = e*E
            d = f*E+e*F
            h = g*E+e*G
            if cut:
                h += 2*f*F
            sc = 16**(20-2*k)
            a += p**k*h*sc
            if k == 0:
                parts.append((0, 0, 0))
            elif k == 1:
                a += ((4*(x+y)*d if cut else 2*(x*f*E+y*e*F)) + 3*m)*sc
                parts.append((0, 0, 0))
            else:
                s = sc*p**(k-2)
                if cut:
                    a += s*(2*k*p*(x+y)*d+
                            k*((k-1)*(x+y)**2+2*p)*m)
                    parts.append((5*s*p*m, 6*s*(p*d+(k+1)*(x+y)*m), 9*s*m))
                else:
                    a += s*(2*k*p*(y*f*E+x*e*F)+k*(k-1)*(x*x+y*y)*m)
                    parts.append((3*s*p*m, 2*s*(p*d+(k+1)*(x+y)*m), 3*s*m))
        return a, parts

    def term(i, j, l, cut):
        z = high[l]
        total, parts = coefficients(min(i, j), max(i, j), cut)
        for (a, b, c), (u, v) in zip(parts, bounds(i, j, l)):
            total += (a+b*z)*u+c*z*z*v
        return total

    @lru_cache(None)
    def error(i, j, l, cut):
        r = term(i,j,l,cut)+term(j,l,i,cut)+term(l,i,j,cut)
        return 84*r+j2[i]+j2[j]+j2[l]
    return error


def mesh(q, table, h):
    # i is the coordinate numerator in denominator D. The dedicated
    # symbol STAR has length 1 and its own coefficient vector.
    D = 16*h
    T = 2*D*D
    Z = (P*h**5)**2 * T**10
    require(Z == 1024*h**30*WIDE, 'scale')
    powers = [T**(10-k) for k in range(11)]
    tensors = {}
    radii = {}
    f = {}
    g = {}
    for i in range(STAR, 6*D+1 if h <= 128 else 2*D+1):
        a = D if i == STAR else i
        radii[i] = a*a
        if i == STAR:
            j, r = 96, 0
            num = h*q[-1]
        else:
            j = min(95, i//h)
            r = i-j*h
            t = min(31,j)
            num = ((h*(1+t)-i)*q[t] + (i-h*t)*q[t+1]) if i<=2*D else 0
        b = [comb(5,k)*r**k*(h-r)**(5-k) for k in range(6)]
        w = [tuple(dot(b,col) for col in zip(*v[j])) for v in table]
        tensors[i] = w
        square = sum(dot(v,v)*(2*a*a)**k*powers[k] for k,v in enumerate(w))
        g[i] = num*(Z//(Q*h))
        f[i] = ((BETA + ETA*(i==STAR))*(Z//10000)
                - 2*Z*(a>2*D) + g[i] + square)

    @lru_cache(44000)
    def product(i, j):
        return tuple(dot(a,b)*c for a,b,c in zip(tensors[i],tensors[j],powers))

    def term(i, j, k):
        coeff = product(i,j)
        x = radii[i]+radii[j]-radii[k]
        y = 4*radii[i]*radii[j]
        a, b = 1, x
        s = coeff[0]+coeff[1]*b
        for t in coeff[2:]:
            a, b = b, 2*x*b-y*a
            s += t*b
        return s

    @lru_cache(160000)
    def D84(i, j, k):
        return (84*(term(i,j,k)+term(j,k,i)+term(i,k,j)) + f[i]+f[j]+f[k])
    return 84*Z, D84, g, f


def triangle(q, table, error, unit):
    case = 'Unit' if unit else 'Ordinary'
    boxes = [(i,j,STAR) for i in range(96) for j in range(i,96)
             if j-i<=17 and i+j>=14] if unit else [
             (i,j,k) for i in range(96) for j in range(i,96)
             for k in range(j,min(96,i+j+3))]
    h = 1
    while boxes:
        D = 16*h
        require(D<=2048, 'triangle subdivision limit')
        scale, value, _, _f = mesh(q, table, h)
        todo = []
        top = -scale*1000
        failed = 0
        for i,j,k in boxes:
            if unit:
                clipped = i+j<D or j+1>i+D
                B = error(i//h,j//h,96,clipped)
                v = max(value(x,y,STAR) for x in (i,i+1) for y in (j,j+1)
                        if abs(x-y)<=D<=x+y)
            else:
                clipped = i+j<=k
                B = error(i//h,j//h,k//h,clipped)
                if clipped:
                    v = max(value(x,y,z) for x in (i,i+1) for y in (j,j+1)
                            for z in (k,k+1) if abs(x-y)<=z<=x+y)
                else:
                    v = max(value(i,j,k), value(i,j,k+1), value(i,j+1,k),
                            value(i,j+1,k+1), value(i+1,j,k), value(i+1,j,k+1),
                            value(i+1,j+1,k), value(i+1,j+1,k+1))
            if v>top:
                top = v
            if v+B*128*h**28<=0:
                continue
            require(v<=0, 'counterexample at feasible vertex')
            failed += 1
            for a in (2*i,2*i+1):
                for b in (2*j,2*j+1):
                    if a>b:
                        continue
                    if unit:
                        if abs(a-b)<=2*D+1 and a+b+2>=2*D:
                            todo.append((a,b,STAR))
                    else:
                        for c in (2*k,2*k+1):
                            if b<=c and c<=a+b+2:
                                todo.append((a,b,c))
        print(case, D, len(boxes), failed, -top*10**9//scale, flush=True)
        require(not failed or todo, 'missing subdivision')
        value.cache_clear()
        boxes = todo
        h *= 2


def diagonal(q, table, error):
    h = 512
    D = 16*h
    scale, value, g, f = mesh(q, table, h)
    indices = range(2*D+1)
    unit = value(STAR,STAR,STAR)
    require(3*(scale+84*g[STAR]) >= unit, 'one neighbour at unit')
    H = [scale-value(i,STAR,STAR) for i in indices]
    u = [a+84*g[i] for i,a in enumerate(H)]
    v = [2*a+84*g[i] for i,a in enumerate(H)]
    e = [128*h**28*error(i//h,96,96,False) for i in range(2*D)]
    mn = min(min(u[i],u[i+1])-e[i] for i in range(2*D))
    require(mn>=0, 'one neighbour')
    print('Single', D, mn*10**9//scale)
    count = 0
    bound = 10*scale
    for i in range(isqrt(2*D**2)+1):
        lo = isqrt(4*D**2-(i+1)**2)
        hi = min(2*D-1, isqrt(4*D**2-i*i))
        for j in range(lo,hi+1):
            r = 2*j+1
            d = v[j+1]-v[j]
            def aff(a):
                return r*(v[a]+v[j]) + d*(4*D**2-a*a-j*j)
            b = 2*min(aff(i),aff(i+1))-abs(d)-4*r*(e[i]+e[j])
            bound = min(bound,b//(2*r))
            count += 1
    require(bound>=0, 'two neighbours')
    j = isqrt(3*D**2)
    r = 2*j+1
    d = v[j+1]-v[j]
    ast = (4*r*(3*(84*g[STAR]+2*scale+v[j]-2*e[j])-2*unit)
           + 12*d*(3*D*D-j*j)-3*abs(d))
    require(ast>=0, 'complement of a unit')
    print('Paired', count, bound*10**9//scale, ast*10**9//(12*r*scale))
    a0 = Fraction(dot(table[0][0][0],table[0][0][0]), P**2)
    require(0 < a0 - Fraction(f[0],scale) < Fraction(1,500), 'origin test')
    require(0 < Fraction(f[STAR],scale) < Fraction(11,20), 'unit test')


def margins():
    def upper(n,m):
        return n*(n-1)-Fraction(2*(73*m-305*(n-2)),9)

    def gap(n,m):
        t = n*(n-1)//2
        lb = Fraction(BETA*t+ETA*m,10000) - (86-n)*Fraction(550*m+t-m,1000)
        return lb-upper(n,m)

    gaps = []
    for n in range(3,87):
        m = 5*n+38
        basic = 20*m-55*n-upper(n,m)
        if n<79:
            require(basic>0, 'small orders')
        else:
            require(basic+14*(n-7)>0, 'large diameter')
            require(gap(n,m+1)>gap(n,m)>0, 'small diameter')
            gaps.append(gap(n,m))
    require(gap(86,467)<0, 'test at 467')
    print('Least excess', min(gaps))


def main():
    raw = Path(__file__).with_name('witness.txt').read_bytes().replace(b'\r\n',b'\n')
    require(sha256(raw).hexdigest() == PIN, 'witness digest')
    q, table = read(raw)
    bad = raw.splitlines()
    bad[2] = b'1000000000 -1 ' + b' '.join(bad[2].split()[2:])
    try:
        read(b'\n'.join(bad))
    except ValueError as exc:
        require(str(exc)=='nonnegative q', 'unexpected rejection')
    else:
        raise ValueError('accepted negative q')
    print('Rejected negative q.')
    error = derivative_data(table)
    margins()
    diagonal(q, table, error)
    triangle(q, table, error, True)
    triangle(q, table, error, False)
    print('PASS')


if __name__=='__main__':
    main()
