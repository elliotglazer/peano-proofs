"""HA-05. The prefix and two-part changes of a canonical intensity.

Exact enumeration of all scalar top choices with variable lower terms, followed
by rank tests on higher-dimensional generators. The last column for omission
uses a cut-dependent observable that is deliberately outside the hypothesis.
"""
from fractions import Fraction
from itertools import combinations, product
from masks import span


def triangular(p, n):
    pairs = list(combinations(range(n), 2))
    count = sum_t0 = square_base = cross_base = cross_cut = err = 0
    r = n-1
    for u in product(range(p), repeat=n):
        t0 = p * int(sum(u) % p == 0)
        for y in product(range(p), repeat=len(pairs)):
            ts = []
            for h in range(1, n):
                t = p**3 * int(
                    sum(u[:h]) % p == 0 and
                    sum(u[h:]) % p == 0 and
                    sum((1+(h+i+j) % (p-1))*z + (h+2*i+j)*u[i]*u[j]
                        for (i, j), z in zip(pairs, y)
                        if i < h <= j) % p == 0)
                ts.append(t)
            count += 1
            sum_t0 += t0
            square_base += t0*t0
            cross_base += t0*sum(ts)
            cross_cut += sum(a*b for a, b in combinations(ts, 2))
            err += (sum(ts) - r*t0)**2
    assert sum_t0 == count and square_base == p*count
    assert cross_base == p*r*count
    assert cross_cut == p*r*(r-1)//2*count
    diff = Fraction(err, count*r*r)
    assert diff == Fraction(p**3-p, r)
    print('split', p, n, count, diff)


def omit(p, n):
    wrong = err = 0
    for u in product(range(p), repeat=n):
        test = [p * int(sum(u[:h]) % p == 0) for h in range(1, n+1)]
        err += (sum(test) - n)**2
        wrong += sum(t-1 for t in test if t)
    diff = Fraction(err, n*n*p**n)
    bad = Fraction(wrong, n*p**n)
    assert diff == Fraction(p-1, n)
    assert bad == Fraction(p-1, p)
    print('omit', p, n, p**n, diff, bad)


def linear(p, n, q):
    # Simultaneous rank on vector generators. Each leading matrix is
    # triangular after an arbitrary cyclic permutation depending on the cut.
    pairs = list(combinations(range(n), 2))
    def first(h):
        return [int(i < h) for i in range(n)]
    def second(h, k):
        out = []
        for i, j in pairs:
            row = [int(v == k) + (h*j+i+v)*int(v > k)
                   for v in range(q)]
            a = (i+j+h+k) % (p-1) + 1
            row = [a*x*int(i < h <= j) % p for x in row]
            rot = (i+j+h) % q
            out.extend(row[rot:] + row[:rot])
        return out
    count = 0
    for h, j in combinations(range(1, n), 2):
        assert len(span([first(h), first(j), first(n)], p)) == 3
        assert len(span([second(s, k) for s in (h, j) for k in range(q)], p)) == 2*q
        count += 1
    print('ranks', p, n, q, count)


if __name__ == '__main__':
    for p in (2, 3, 5):
        triangular(p, 3)
        omit(p, 3)
        omit(p, 6)
        linear(p, 11, 5)
    triangular(2, 5)
