"""Base probabilities and angular profile in Sections 5--9, using only the Python standard library.

The parameter order in a row is tan(theta/2), then delta, then Y.
Each coordinate bound except an angle is in units of 1/S.
"""
from fractions import Fraction as Q
from math import comb, isqrt, floor, ceil, factorial

S = 14500000
W = 14300000
R = isqrt(3*S*S)
H = 100000000
B = 135935
N, M, K = 2048, 64, 60
D, L = 12*N, 360*K
T = (0, 1, 2, 3, 4, 6)
DEG = range(360)


def up(a, b):
    return -((-a)//b)


def constants():
    def a(q, length):
        return sum((-1)**i * Q(1, q**(2*i+1)*(2*i+1)) for i in range(length))

    lower, upper = 16*a(5, 20)-4*a(239, 11), 16*a(5, 21)-4*a(239, 10)
    lo, hi = 2*a(12, 12), 2*a(12, 13)
    r, r1 = Q(R, S), Q(R+1, S)
    assert r*r < 3 < r1*r1
    assert 31415926535 < 10**10*lower < 10**10*upper < 31415926536
    w, u = Q(W, S), Q(24, 145)
    assert w*w+u*u == 1 and u/(1+w) == Q(1, 12)
    # Use tighter square-root bounds in the two integrals.
    a0 = isqrt(3*10**40)
    r, r1 = Q(a0, 10**20), Q(a0+1, 10**20)
    assert r*r < 3 < r1*r1
    i0 = (lo-w*u-r1*(1-w)**2)/2
    i1 = (hi-w*u-r*(1-w)**2)/2
    ia = (Q(7, 4)*w*u+(Q(1, 4)-2*w*w)*lo+(2*w*w+Q(1, 2))*upper/6
          -r*(Q(5, 4)*w*w-Q(3, 2)*w+1))
    assert 0 < i0 < i1 < Q(B, H)
    assert 4*Q(B, H)/(lower*w*w) < Q(1779531, 10**9)
    assert 4*(ia-i0/2)/(lower*w*w) < Q(10270161, 10**9)


def columns():
    one = both = 0
    rows = []
    for i in range(N):
        j = i+1
        c = S*(D*D-j*j)//(D*D+j*j)
        C = up(S*(D*D-i*i), D*D+i*i)
        a = 2*S*D*i//(D*D+i*i)
        A = up(2*S*D*j, D*D+j*j)
        e, E = a*R//S, up(A*(R+1), S)
        h, k = c-W, C-W
        assert 0 <= h <= k
        p = S*(4*D+1100*i)//(100*D)
        P = up(S*(4*D+1100*j), 100*D)
        l, u = 3*h//2, up(3*k, 2)
        w, v = h*(S+c)//S, up(k*(S+C), S)
        boxes = []
        for m in range(-M//2, M//2):
            x = min(h*m, k*m)//M
            y = up(max(h*(m+1), k*(m+1)), M)
            f = W//2-up(E, 2)+x
            g = W//2-e//2+y
            t = W//2-e//2-x
            assert f > 0
            if 2*f >= 3*W-2*S:
                continue
            # Outer bounds for the integration against a ray.
            b = min(P, 3*W-2*S-f)
            low = max(x-up(C-e, 2), -y-up(C+E, 2), -b-u)
            high = min(y+up(C-e, 2), -x+up(C+E, 2), b-l)
            if low < high:
                boxes.append((f, g, low, high))
            # Inner bounds for one or both completions.
            if 2*g >= 3*W-2*S:
                continue
            b = min(p, 3*W-2*S-g)
            lo = max(y-(c-E)//2, -x-(c+e)//2, -b-l)
            hi = min(x+(c-E)//2, -y+(c+e)//2, b-u)
            one += w*max(0, hi-lo)
            if 2*t < 3*W-2*S:
                b = min(p, 3*W-2*S-t)
                both += w*max(0, min(hi, b+l)-max(lo, -b+u))
        if boxes:
            x, y, low, high = zip(*boxes)
            rows.append((c, C, a, A, l, u, v, min(x), max(y), min(low), max(high), boxes))
    d = D*M*S*S*B
    return rows, H-one*H*H//d, H-both*H*H//d


def angles():
    step = Q(31415926535, 10**10*L)
    radius = ceil(step*S)+2
    assert S*Q(4, 5)**16/factorial(16)+S*Q(1, 10**10) < 1
    c, s = [], []
    for i in range(45*K):
        t = (2*i+1)*step
        assert t < Q(4, 5)
        z = -t*t
        c.append(floor(S*sum(z**j/factorial(2*j) for j in range(8))))
        s.append(floor(S*t*sum(z**j/factorial(2*j+1) for j in range(8))))
    c, s = c+s[::-1], s+c[::-1]
    for turn in range(4):
        for x, y in zip(c, s):
            yield x-radius, x+radius, y-radius, y+radius
        c, s = [-b for b in s], c


def integral(rows, x, X, y, Y):
    # In a row both sine and cosine of theta are nonnegative.
    # A row can be removed by a single facet bound for all its columns.
    total = 0
    for c, C, a, A, l, u, v, f, g, low, high, boxes in rows:
        dx = (x*(c if x >= 0 else C))//S + (-Y*(A if Y >= 0 else a))//S
        if f+dx > W//2:
            continue
        ex = up(X*(C if X >= 0 else c), S) - (y*(a if y >= 0 else A))//S
        if g+ex < -W//2:
            continue
        gap = max(f+dx, -g-ex, 0)
        dy = (y*(c if y >= 0 else C))//S + (x*(a if x >= 0 else A))//S
        dy = l+dy*(R if dy >= 0 else R+1)//S
        if low >= W-gap-dy:
            continue
        ey = up(Y*(C if Y >= 0 else c), S) + up(X*(A if X >= 0 else a), S)
        ey = u+up(ey*(R+1 if ey >= 0 else R), S)
        if high <= -W+gap-ey:
            continue
        length = 0
        for b, d, p, q in boxes:
            offset = max(b+dx, -d-ex, 0)
            if offset <= W//2:
                length += max(0, min(q, W-offset-dy)-max(p, -W+offset-ey))
        total += v*length
    return total


def profile(path):
    want = list(map(int, path.read_text(encoding='ascii').split()))
    rows, one, both = columns()
    assert want[:7] == [N, M, K, 4, 11, one, both]
    values = [integral(rows, *a) for a in angles()]
    assert len(values) == L
    z = [up(H*H*(t+values[(L//2-1-i) % L]), 2*D*M*S*S*B) for i, t in enumerate(values)]
    assert want[7:] == z and max(z) == 5560917
    print('Discounts', one, both, 'and all', L, 'angular intervals agreed.', flush=True)
    return one, both, z


def counts(total, i=6):
    if i == 1:
        yield (total,)
    else:
        for n in range(total//i+1):
            for v in counts(total-i*n, i-1):
                yield v+(n,)
