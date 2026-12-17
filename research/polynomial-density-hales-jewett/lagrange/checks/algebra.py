"""Finite hostile examples. Every test is supplementary, not an input."""
from collections import Counter
from itertools import combinations, product


def divisor_checks():
    checks = 0
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 16, 25):
        factors = {}
        for n in range(1, 81):
            size = q**n-1
            divisors = [j for j in factors if n % j == 0]
            for j in divisors:
                assert size % factors[j] == 0
                size //= factors[j]
            factors[n] = size
            if n > 1:
                assert size > q-1
                for j in divisors:
                    assert (q**n-1)//(q**j-1) % size == 0
                    checks += 1
    print("divisor class sizes", checks)


class Field:
    def __init__(self, q):
        assert q in (2, 3, 4)
        self.q = q
        self.e = range(q)

    def add(self, a, b):
        return a ^ b if self.q == 4 else (a+b) % self.q

    def mul(self, a, b):
        if self.q == 4:
            # 2 is omega and 3 is 1+omega=omega^2
            return 0 if not a*b else 1+(a+b-2) % 3
        return a*b % self.q

    def bar(self, a):
        return self.mul(a, a) if self.q == 4 else a

    def mm(self, a, b):
        return tuple(self.add(self.mul(a[2*i], b[j]),
                              self.mul(a[2*i+1], b[2+j]))
                     for i in range(2) for j in range(2))

    def adj(self, a):
        return tuple(self.bar(a[i]) for i in (0, 2, 1, 3))

    def plus(self, a, b):
        return tuple(self.add(i, j) for i, j in zip(a, b))

    def multiple(self, x, a):
        return tuple(self.mul(x, j) for j in a)


def involutions():
    for q, delta in ((2, (1,1,1,0)), (2, (0,1,1,0)),
                     (3, (1,0,0,2)), (3, (0,1,2,0)),
                     (4, (1,2,3,0))):
        F = Field(q)
        ms = list(product(F.e, repeat=4))
        inv = next(a for a in ms if F.mm(delta, a) == (1,0,0,1))
        sign = 1 if F.adj(delta) == delta else 2
        def star(a):
            return F.mm(inv, F.mm(F.adj(a), delta))
        counts = Counter()
        for a in ms:
            assert star(star(a)) == a
            for b in ms:
                assert star(F.mm(a, b)) == F.mm(star(b), star(a))
            m = F.mm(delta, F.plus(a, star(a)))
            counts[m] += 1
        images = {x for x in ms if F.adj(x) == F.multiple(sign, x)
                  and (q != 2 or (x[0] == x[3] == 0))}
        assert set(counts) == images
        assert len(set(counts.values())) == 1
        if q == 2:
            for a in ms:
                if a == star(a):
                    s = F.mm(delta, a)
                    v, w = s[0], s[3]
                    assert F.plus(s, (v,v*w,v*w,w)) in images
        print("order", q, "D", delta, "images", len(images),
              "multiplicity", min(counts.values()))


def nonunital():
    # strictly upper triangular radical plus independent end idempotents
    # fixed by antidiagonal adjoint as a ring
    ms = list(product((0, 1), repeat=5))
    def mul(a, b):
        r,s,t,u,v = a
        R,S,T,U,V = b
        return r*R, r*S, (r*T+s*U+t*V) % 2, u*V, v*V
    def star(a):
        r,s,t,u,v = a
        return v,u,t,s,r
    def act(a, x):
        r,s,t,u,v = a
        i,j,k = x
        return (r*i+s*j+t*k) % 2, u*k, v*k
    assert not any(all(mul(a,b) == b == mul(b,a) for b in ms) for a in ms)
    for a,b in product(ms, repeat=2):
        assert star(mul(a,b)) == mul(star(b),star(a))
    for x in product((0,1),repeat=3):
        assert not any(x) or any(any(act(a,x)) for a in ms)
    assert set(Counter((a[0],a[-1]) for a in ms).values()) == {8}
    print("nonunital test", len(ms), "elements, paired quotient independent")


def alternating(p):
    # K^3 + K^3. Project all graphs against every maximal singular plane.
    n = 3
    vectors = list(product(range(p),repeat=n))
    mats = list(product(range(p), repeat=3))
    def apply(A, v):
        a,b,c = A
        x,y,z = v
        return ((a*y+b*z)%p,(-a*x+c*z)%p,(-b*x-c*y)%p)
    def dot(x,y):
        return sum(i*j for i,j in zip(x,y)) % p
    def sub(x,y):
        return tuple((i-j)%p for i,j in zip(x,y))
    def singular(a,b):
        return (dot(a[:n],b[n:])+dot(a[n:],b[:n]))%p == 0
    # Every 3-dimensional subspace once in row echelon.
    planes = []
    for piv in combinations(range(n*2), n):
        free = [(i,j) for i in range(n) for j in range(piv[i]+1,n*2)
                if j not in piv]
        for values in product(range(p), repeat=len(free)):
            rows = [[int(j == piv[i]) for j in range(n*2)] for i in range(n)]
            for (i,j), val in zip(free, values):
                rows[i][j] = val
            if any(dot(v[:n],v[n:]) for v in rows):
                continue
            if any(not singular(a,b) for a,b in combinations(rows,2)):
                continue
            cols = tuple(zip(*rows))
            planes.append([(tuple(dot(z,col) for col in cols[:n]),
                            tuple(dot(z,col) for col in cols[n:]))
                           for z in vectors])
    assert len(planes) == 2*(p+1)*(p*p+1)
    log = {p**d:d for d in range(n+1)}
    pairs = 0
    for plane in planes:
        codim = log[sum(not any(x) for x,y in plane)]
        for M in mats:
            codim2 = log[sum(not any(sub(x,apply(M,y))) for x,y in plane)]
            assert (codim2-codim)%2 == 0
            cut = log[sum(apply(M,x) == y for x,y in plane)]
            assert (cut+codim-n)%2 == 0
            pairs += 1
    # Exact simultaneous incidences in each standard quotient.
    cases = 0
    for m in range(n+1):
        for r in range(n-m+1):
            for A in mats:
                cells = Counter()
                for x in vectors:
                    y = apply(A,x)
                    if not any(x[m+r:]) and not any(y[m:m+r]):
                        cells[x[:m],y[:m]] += 1
                assert len(cells) == p**m and len(set(cells.values())) == 1
                j = log[min(cells.values())]
                idx = log[sum(not any(x) for x,y in cells)]
                assert (j+m+n-(n-m-r+idx))%2 == 0
                for plane in planes:
                    # Test only L_i containing the standard U.
                    if not all(not any(x[m+r:]) and not any(y[m:m+r])
                               for x,y in plane):
                        continue
                    slot = {(x[:m],y[:m]) for x,y in plane}
                    assert sum(cells[u] for u in slot) == sum(
                        y == apply(A,x) for x,y in plane)
                    cases += 1
    print("alternating", p, "shear and intersection tests", pairs,
          "quotient slots", cases)


if __name__ == "__main__":
    divisor_checks()
    involutions()
    nonunital()
    for q in (2, 3):
        alternating(q)
