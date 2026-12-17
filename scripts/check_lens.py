"""Exact controls for finite Thom frames and the lens calculation.

Frames use the complete integer seed schedule of the archived bar program.
Chart and coefficient controls use the explicit finite domains below.
These tests are examples.  No test of maps of general spectra is made here.
"""
from fractions import Fraction as Q
from math import factorial


def require(ok, why):
    if not ok:
        raise ValueError(why)


def rotation(t):
    return 2*t/(1+t*t), (1-t*t)/(1+t*t)


def mul(g, h, p):
    return (g[0]*h[0] % p, (g[1]+g[0]*h[1]) % p)


def inverse(g, p):
    a = pow(g[0], -1, p)
    return a, (-a*g[1]) % p


def frame(p, word, weights):
    """A list of (rational amplitude, affine permutation) in column order."""
    gs, ts = [], []
    require(len(word) == len(weights) and sum(weights) == 1, 'weight')
    for g, t in zip(word, weights):
        require(t >= 0 and 0 < g[0] < p and 0 <= g[1] < p, 'letter')
        if t:
            if gs and g == gs[-1]:
                ts[-1] += t
            else:
                gs.append(g)
                ts.append(t)
    n = len(gs)
    m = min(ts)
    w = 1-n*m
    col = []
    if w:
        old = frame(p, gs, [(t-m)/w for t in ts])
        a, b = rotation(w)
        col = [(a*c, g) for c, g in old]
    else:
        b = Q(1)
    col += [(Q(0), (1, 0))]*(n-1-len(col))
    return col + [(b, inverse(gs[0], p))]


def canon(f):
    return [(j, a, g) for j, (a, g) in enumerate(f) if a]


def isometry(f):
    require(sum(a*a for a, g in f) == 1, 'isometry')


def padding(f, z):
    for a in [x for x, g in f] + [z]:
        require(a*z == 0, 'padding')


def frames():
    seed = 43

    def rng(m):
        nonlocal seed
        seed = (1664525*seed+1013904223) % (2**32)
        return seed % m

    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 23, 31, 47):
        def letter():
            return 1+rng(p-1), rng(p)
        for _ in range(1000):
            n = 1+rng(6)
            gs = [letter() for j in range(n)]
            ws = [1+rng(27) for j in range(n)]
            ts = [Q(w, sum(ws)) for w in ws]
            f = frame(p, gs, ts)
            isometry(f)
            h = letter()
            fp = frame(p, [mul(h, g, p) for g in gs], ts)
            equiv = [(a, mul(g, h, p)) for a, g in fp]
            require(canon(equiv) == canon(f), 'action')
            j, split = rng(n), Q(rng(8), 7)
            sd = gs[:j]+[gs[j]]+gs[j:]
            td = ts[:j]+[split*ts[j], (1-split)*ts[j]]+ts[j+1:]
            require(canon(frame(p, sd, td)) == canon(f), 'degeneracy')
            sd = gs[:j]+[letter()]+gs[j:]
            td = ts[:j]+[Q(0)]+ts[j:]
            require(canon(frame(p, sd, td)) == canon(f), 'face')
            a, b = rotation(Q(rng(18), 17))
            isometry([(r*t, g) for r in (a, b) for t, g in f])
            require(rotation(Q(0)) == (0, 1) and rotation(Q(1)) == (1, 0),
                    'endpoints')
            padding(fp, Q(0))
            cases += 1
    return cases, seed


def norm(v):
    return max(map(abs, v))


def opened(v):
    require(norm(v) < 1, 'interior')
    return tuple(x/(1-norm(v)) for x in v)


def closed(v):
    return tuple(x/(1+norm(v)) for x in v)


def evaluate(z, v, w):
    require(len(z) == 2 and len(v) == len(w) and sum(v) == sum(w) == 0, 'plane')
    a, b = opened(z)
    return [(a+x, b+y) for x, y in zip(opened(v), opened(w))]


def charts():
    count = actions = 0
    for p in (3, 5, 7, 11, 13):
        zero = (Q(0),)*p
        for t in range(120):
            def vector(k):
                xs = [Q((t+i*i+k*i) % (2*p+1)-p, 3*p) for i in range(p)]
                return tuple(x-sum(xs)/p for x in xs)
            v, w = vector(1), vector(3)
            z = Q(t % 13-6, 7), Q((t//13) % 11-5, 6)
            u = evaluate(z, v, w)
            m = tuple(sum(col)/p for col in zip(*u))
            require(closed(m) == z and closed(tuple(x-m[0] for x, y in u)) == v
                    and closed(tuple(y-m[1] for x, y in u)) == w, 'inverse')
            B = max(map(norm, u))
            require(B/2 <= max(map(norm, map(opened, (z, v, w)))) <= 2*B,
                    'escape')
            require(evaluate(z, zero, zero) == [opened(z)]*p, 'section')
            other = evaluate(z, w, v)
            # In the swapped block extract the diagonal and both V-coordinates.
            for j, part in enumerate((other, u)):
                first, second = ((w, v), (v, w))[j]
                sub = [u0 for i, u0 in enumerate(u+other) if i//p == 1-j]
                real, imag = zip(*sub)
                require(closed(tuple(x-sum(real)/p for x in real)) == first
                        and closed(tuple(y-sum(imag)/p for y in imag)) == second
                        and sub == part, 'two blocks')
            if t % 5 == 0:
                for a in range(1, p):
                    for b in range(p):
                        def relabel(x):
                            return tuple(x[(a*j+b) % p] for j in range(p))
                        require(tuple(evaluate(z, relabel(v), relabel(w))) ==
                                relabel(u), 'equivariance')
                        actions += 1
            count += 1
    return count, actions


def coefficient(p, a, g):
    """Expand (Z^p + e*g)^u in (F_p[e]/e^2)[Z]/Z^(p^(a+1)+1)."""
    s, r = p**a, p**(a+1)
    require(g.get(0, 0) == 0 and g.get(1) == 1, 'normalization')
    power = {0: (1, 0)}
    for u in range(1, r+1):
        out = {}
        for i, (x, y) in power.items():
            if i+p <= r:
                A, B = out.get(i+p, (0, 0))
                out[i+p] = ((A+x) % p, (B+y) % p)
            if x:
                for j, c in g.items():
                    if i+j <= r:
                        A, B = out.get(i+j, (0, 0))
                        out[i+j] = (A, (B+x*c) % p)
        power = out
        if u >= s:
            expected = (1, s*g.get(p, 0) % p) if u == s else (0, 0)
            require(power.get(r, (0, 0)) == expected, 'coefficient')
    return r-s+1


def layers(p, m):
    require(p <= m <= 2*(p-1), 'window')
    fixed = [i for i in range(1, m) if
             all(pow(b, i, p) == 1 for b in range(1, p))]
    require(fixed == [p-1] and factorial(p-1) % p != 0, 'layers')


def main():
    n, seed = frames()
    print(f'bar tests each={n} final_seed={seed}')
    c, h = charts()
    print(f'charts={c} affine_tests={h}')
    tests = windows = 0
    for p in (3, 5, 7, 11, 13):
        for m in range(p, 2*p-1):
            layers(p, m)
            windows += 1
        for a in range(3):
            for t in range(p):
                tests += coefficient(p, a, {1: 1, 2: 2, p: t, p+1: -1})
    print(f'invariant_windows={windows} coefficient_tests={tests}')
    f = [(Q(1), (1, 0))]
    bad = (
        lambda: frame(3, [(1, 0)], [Q(2)]),
        lambda: frame(3, [(0, 0)], [Q(1)]),
        lambda: isometry([(Q(2), (1, 0))]),
        lambda: padding(f, Q(1)),
        lambda: opened((Q(1),)),
        lambda: evaluate((0, 0), (Q(1, 2),), (Q(0),)),
        lambda: layers(5, 9),
        lambda: coefficient(3, 0, {0: 1, 1: 1}),
        lambda: coefficient(3, 1, {1: 2}),
    )
    for test in bad:
        try:
            test()
        except ValueError:
            continue
        raise AssertionError('invalid control accepted')
    print(f'negative_controls={len(bad)}')


if __name__ == '__main__':
    main()
