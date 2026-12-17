"""Finite exact examples for the affine time comparison.

Only integers, fractions, and pairs of Eisenstein coordinates are used.
No assertion for arbitrary input sizes is inferred from these examples.
"""
from collections import defaultdict
from fractions import Fraction as Rat
from itertools import product
from math import lcm


def require(ok, cause):
    if not ok:
        raise ValueError(cause)


class Direct:
    def __init__(self, orders):
        self.orders = tuple(orders)
        self.z = tuple(0 for d in orders)
        self.exp = lcm(*self.orders)
        self.all = tuple(product(*(range(d) for d in orders)))

    def add(self, x, y, c=1):
        return tuple((i+c*j) % d for i,j,d in zip(x, y, self.orders))

    def cosets(self, H, ambient=None):
        remain = set(self.all if ambient is None else ambient)
        while remain:
            x = min(remain)
            y = frozenset(self.add(x, h) for h in H)
            require(y <= remain, 'invalid coset')
            remain -= y
            yield y

    def subgroups(self):
        small = frozenset([self.z])
        out = {small}
        todo = [small]
        while todo:
            H = todo.pop()
            for C in self.cosets(H):
                if self.z in C:
                    continue
                x = min(C)
                D = frozenset(self.add(y, x, c)
                              for c in range(self.exp) for y in H)
                if D not in out:
                    todo.append(D)
                    out.add(D)
        return out


def roots(a):
    # (u,v) denotes u+v*omega, with omega a primitive cube root.
    z = [(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
    return z[a % 6]


def total(pair_iterable):
    u = 0
    v = 0
    for a,b in pair_iterable:
        u += a
        v += b
    return u,v


def reverse():
    # Original time order 6 and frequency order 3.
    G = Direct((6,3))
    dual = Direct((3,6))
    n = 0
    signs = 0
    for H in G.subgroups():
        perp = {(a,v) for a,v in dual.all
                if all((2*l*a-v*t) % 6 == 0 for t,l in H)}
        wrong = {(a,v) for a,v in dual.all
                 if all((2*l*a+v*t) % 6 == 0 for t,l in H)}
        if perp != wrong:
            signs += 1
        d = 6//len({t for t,l in H})
        w = sum(t == 0 for t,l in H)
        d2 = 3//len({a for a,v in perp})
        w2 = sum(a == 0 for a,v in perp)
        require((d,w) == (w2,d2), 'time index exchange')
        require(len(H)*len(perp) == 18, 'Fourier norm')
        for X in G.cosets(H):
            t0,l0 = min(X)
            for a,v in dual.all:
                r = roots(2*l0*a-v*t0)
                c = total(roots(2*l*a-v*t) for t,l in X)
                expected = tuple(x*len(H) for x in r) if (a,v) in perp else (0,0)
                require(c == expected, 'annihilator or coset phase')
                n += 1
    require(signs > 0, 'the wrong pairing sign must be detectable')
    print('axis reversal', n, 'wrong-sign subgroups detected', signs)


def additive_fourth(G, vals, norm):
    counts = defaultdict(int)
    for x,y in product(vals, repeat=2):
        counts[G.add(x,y)] += vals[x]*vals[y]
    return Rat(sum(v*v for v in counts.values()),norm**3)


def masks(t, q):
    # Two sites, one mask, time cyclic of order t and labels cyclic q.
    G = Direct((t,t,q,q))
    groups = G.subgroups()
    num = 0
    negative = 0
    check_core = 0
    check_composite = 0
    residual_tests = 0
    for h in [(1,0),(0,1),(1,1)]:
        i = h.index(1)
        j = 1-i

        def charge(z):
            return (z[2]+z[3]) % q if h == (1,1) else z[2+i]

        def read(z):
            return (z[j]-h[j]*z[i]) % t,z[2+j]

        def comp(P, y):
            return frozenset(read(x) for x in P if charge(x) == y)

        D = Direct((t,q))
        good = {}
        for H in groups:
            onto = len({charge(x) for x in H}) == q
            inject = len({read(x) for x in H if charge(x)==0}) == len(H)//q
            if not (onto and inject):
                if any(Rat(len(comp(H,y)),t) != Rat(t,q)*Rat(len(H),t*t)
                       for y in range(q)):
                    negative += 1
                continue
            core = comp(H,0)
            good[H] = core
            for B in G.cosets(H):
                images = []
                for y in range(q):
                    c = comp(B,y)
                    require(len(c)*q == len(B), 'compressed size')
                    a = min(c)
                    require(c == {D.add(a,x) for x in core}, 'affine direction')
                    images.append(a)
                    num += 1
                if q == 4:
                    for a,b in zip(images[:2],images[2:]):
                        delta = D.add(a,b,-1)
                        require(D.add(delta,delta) in core,
                                'doubling offsets at charges differing by two')
                        check_composite += 1
        for H in good:
            for L in good:
                if L <= H:
                    for y in range(q):
                        images = {comp(X,y) for X in G.cosets(L,H)}
                        require(len(images)*len(L)==len(H), 'quotient size')
                        require(set().union(*images)==comp(H,y), 'quotient coverage')
                        require(sum(map(len,images))==len(comp(H,y)), 'quotient overlap')
                        check_core += 1
        for seed in range(7):
            vals = {x: ((sum((i+seed+2)*(z+1)**2 for i,z in enumerate(x))
                         +3*seed)%11)-5 for x in G.all}
            initial = additive_fourth(G,vals,t*t)
            for y in range(q):
                x = defaultdict(int)
                for a in G.all:
                    if charge(a)==y:
                        x[read(a)] += vals[a]
                require(additive_fourth(D,x,t) <= t**4*initial, 'fourth residual')
                residual_tests += 1
    require(negative > 0 and num > 0, 'nonvacuity')
    print('orders', t,q,'subgroups',len(groups),'slices',num,
          'invalid size controls detected',negative)
    print('core tests',check_core,'doubled offsets',check_composite,
          'residual tests',residual_tests)


def threshold():
    G = Direct((2,2,2,2))
    N = len(G.all)
    vals = [Rat(len(H),N) for H in G.subgroups() for C in G.cosets(H)]
    require(vals.count(1)==1 and vals.count(Rat(1,2))==2*(N-1),
            'strict near-maximum factor')
    print('one full maximizer and',2*(N-1),'ties at factor 1/sqrt(2)')


def section():
    sections = list(product((0,2),(1,3)))
    best = max(sum((f[x]+f[y]-g[(x+y)%2]) % 4 == 0
                   for x,y in product(range(2), repeat=2))
               for f,g in product(sections, repeat=2))
    require(best==3,'nonsplit control')
    print('nonsplit Z/4 over Z/2 best agreement',Rat(best,4))


if __name__ == '__main__':
    threshold()
    section()
    reverse()
    masks(2,4)
    masks(4,2)
