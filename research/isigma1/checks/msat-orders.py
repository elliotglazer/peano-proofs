"""Exact small cases for the prime-by-prime LC computation.

Run with Python 3.10+ and no dependencies. Matrices representing bases
are stored as lists of basis vectors. Polynomials are in ascending order.
Unused primes of a discriminant are never factored in the local algorithm.
"""
from fractions import Fraction as F
from math import gcd, lcm, prod


def unit(d, i):
    return tuple(int(j == i) for j in range(d))


def linear(c, vectors):
    return tuple(sum(a*b for a, b in zip(c, col)) for col in zip(*vectors))


def rref_mod(rows, d, p):
    a = [[int(x) % p for x in row] for row in rows]
    pivots = []
    for i in range(d):
        r = len(pivots)
        k = next((k for k in range(r, len(a)) if a[k][i]), None)
        if k is None:
            continue
        a[k], a[r] = a[r], a[k]
        h = pow(a[r][i], -1, p)
        a[r] = [(h*x) % p for x in a[r]]
        for j in range(len(a)):
            if j != r and a[j][i]:
                a[j] = [(x-a[j][i]*y) % p for x,y in zip(a[j], a[r])]
        pivots.append(i)
    basis = []
    for i in range(d):
        if i not in pivots:
            v = list(unit(d, i))
            for j, k in enumerate(pivots):
                v[k] = -a[j][i] % p
            basis.append(tuple(v))
    return basis, pivots


def inverse(basis):
    d = len(basis)
    m = [[F(x) for x in row + unit(d, i)] for i, row in enumerate(basis)]
    for i in range(d):
        j = next(j for j in range(i, d) if m[j][i])
        m[j], m[i] = m[i], m[j]
        m[i] = [x/m[i][i] for x in m[i]]
        for j in range(d):
            if j != i:
                m[j] = [x-m[j][i]*y for x,y in zip(m[j], m[i])]
    return [row[d:] for row in m]


def integral_coords(v, inv):
    out = linear(v, inv)
    assert all(x.denominator == 1 for x in out)
    return tuple(map(int, out))


def order_table(f, basis):
    d = len(basis)
    inv = inverse(basis)

    def multiply(a, b):
        c = [F(0)]*(2*d-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        for k in range(2*d-2, d-1, -1):
            for i in range(d):
                c[k-d+i] -= c[k]*f[i]
        return integral_coords(c[:d], inv)

    return [[multiply(x,y) for y in basis] for x in basis]


def frobenius_data(table, p):
    d = len(table)
    identity = [unit(d, j) for j in range(d)]

    def multiply(x, y):
        z = linear(x, [linear(y, row) for row in table])
        return tuple(a % p for a in z)

    def power(x, k):
        if k == 1:
            return x
        z = power(multiply(x,x), k//2)
        return multiply(x,z) if k % 2 else z

    phi = [power(v,p) for v in identity]
    system = identity
    fixed = [0]
    for t in range(1,d+1):
        system = [linear(v, phi) for v in system]
        system = [tuple(x % p for x in col) for col in system]
        diff = [[x-y for x,y in zip(v,w)] for v,w in zip(system, identity)]
        fixed.append(len(rref_mod(zip(*diff),d,p)[0]))

    # Inclusion-exclusion on the divisor lattice.
    totals, degrees = {}, []
    for t in range(1,d+1):
        totient = lambda j: sum(gcd(i,j) == 1 for i in range(1,j+1))
        a = fixed[t]-sum(totient(j)*totals[j] for j in totals if t%j == 0)
        assert a >= 0 and a % totient(t) == 0
        totals[t] = a//totient(t)
    for t in range(d,0,-1):
        count = totals[t]-sum(h%t == 0 for h in degrees)
        assert count >= 0
        degrees.extend([t]*count)
    assert sum(degrees) <= d
    return tuple(sorted(degrees)), rref_mod(zip(*system),d,p)


def update(f, basis, p):
    d = len(basis)
    table = order_table(f, basis)
    degrees, (nil, pivots) = frobenius_data(table, p)
    # J contains pB and lifts the nilradical. Work modulo pJ, not pB.
    radical = nil + [tuple(p*x for x in unit(d,j)) for j in pivots]
    inv = inverse(radical)
    operators = [sum((integral_coords(linear(y, row), inv)
                      for y in radical), ()) for row in table]
    ker, comp = rref_mod(zip(*operators), d, p)
    enlarged = [tuple(F(x,p) for x in linear(v,basis)) for v in ker]
    enlarged.extend(basis[j] for j in comp)
    return enlarged, len(ker), degrees


def saturate(f, disc, primes):
    assert f[-1] == 1 and disc > 0
    d = len(f)-1
    basis = [unit(d,i) for i in range(d)]
    answer, history = {}, {}
    residual = disc
    for p in primes:
        ranks = []
        while True:
            old = max(abs(x) for v in basis for x in v)
            basis, rank, degrees = update(f, basis, p)
            assert max(abs(x) for v in basis for x in v) <= d*old
            assert all((disc*x).denominator == 1 for v in basis for x in v)
            if not rank:
                break
            assert residual % p**(2*rank) == 0
            residual //= p**(2*rank)
            ranks.append(rank)
        answer[p] = degrees
        history[p] = ranks
    return answer, history, residual


def trial_primes(bound):
    return [p for p in range(2,bound+1) if all(p%a for a in range(2,p))]


def local_product(data, n):
    value = 1
    for p, degrees in data.items():
        bound = 0
        while p**(bound+1) <= n:
            bound += 1
        value *= p**sum(h*(bound//h) for h in degrees)
    return value


def direct_product(data, n):
    # Multiply by the norm once per prime ideal power reaching each cutoff.
    increments = [1]*(n+1)
    for p, degrees in data.items():
        for h in degrees:
            a = p**h
            while a <= n:
                increments[a] *= p**h
                a *= p**h
    return prod(increments)


def main():
    primes = trial_primes(31)
    qdata, _, qdisc = saturate((0,1),1,primes)
    assert qdisc == 1
    for n in range(1,32):
        assert local_product(qdata,n) == lcm(*range(1,n+1))

    # Z[(1+sqrt(5))/2] has squarefree discriminant 5.
    # Scale sqrt(5) to force several rounds, also at ramified 5.
    quad = {}
    for p in primes:
        roots = sum((x*x-x-1)%p == 0 for x in range(p))
        quad[p] = (1,)*roots if roots else (2,)
    for k in (1, 360):
        f = (-5*k*k,0,1)
        got,hist,disc = saturate(f,20*k*k,primes)
        assert got == quad and disc == 5
        assert prod(p**sum(hist[p]) for p in hist) == 2*k
        if k == 360:
            assert [len(hist[p]) for p in (2,3,5)] == [4,2,1]
        assert got[2] == (2,) and got[5] == (1,)
        assert all(local_product(got,n) == direct_product(quad,n)
                   for n in range(1,32))

    # t^3=t^2+2t+8 has no rational root. The order generated by
    # 1,t,w=(t^2-t)/2 has tw=t+4, w^2=w+2t-2 and squarefree
    # discriminant -503. Its ring mod 2 is F_2^3, hence nonmonogenic.
    cubic = {2:(1,1,1),503:(1,1)}
    for p in primes[1:]:
        roots = sum((x**3-x*x-2*x-8)%p == 0 for x in range(p))
        cubic[p] = {0:(3,),1:(1,2),3:(1,1,1)}[roots]
    for k in (1,12,503):
        f = (-8*k**3,-2*k*k,-k,1)
        got,hist,disc = saturate(f,2012*k**6,primes+[503])
        assert got == cubic and disc == 503
        assert prod(p**sum(hist[p]) for p in hist) == 2*k**3
        assert local_product(got,2) == 8
        assert all(local_product(got,n) == direct_product(cubic,n)
                   for n in range(1,32))
        if k == 1:
            unsaturated = update(f,[unit(3,j) for j in range(3)],2)[2]
            assert unsaturated == (1,1) and unsaturated != got[2]

    # t=sqrt(2)+sqrt(-3). The order in sqrt(2),(1+sqrt(-3))/2
    # has discriminant 576. Its radicals at 2 and 3 are generated by
    # sqrt(2) and sqrt(-3), with quotients F_4 and F_9. At 5 both
    # quadratic factors are inert, yielding two residue fields F_25.
    f = (25,0,2,0,1)
    for sequence in ([2,3,5],[5,3,2]):
        got,hist,disc = saturate(f,3686400,sequence)
        assert got == {2:(2,),3:(2,),5:(2,2)}
        assert [sum(hist[p]) for p in [2,3,5]] == [4,0,1]
        assert disc == 576
        assert local_product(got,25) == 16*9*25**2
    unsaturated = update(f,[unit(4,j) for j in range(4)],2)[2]
    assert unsaturated == (1,) and unsaturated != got[2]
    print("Passed 8 order runs, 6 norm tables through n=31, two unsaturated controls.")


if __name__ == "__main__":
    main()
