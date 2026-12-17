"""Exact regression tests of the complete-matrix formula in Section 8.

Represent a sum of p-th roots by its integer vector of coefficients.
Two vectors have equal values precisely when their difference is constant.
Every frequency, coefficient and pair of matrix indices is used at the
five specified primes. This deliberately makes no claim for arbitrary p.
"""
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run the tests without -O")


def equal(left, right):
    return len(set(x-y for x, y in zip(left, right, strict=True))) == 1


def complete(p):
    F = range(p)
    units = range(1,p)
    inv = [0] + [pow(i,-1,p) for i in units]
    # p*K_3(a) for a != 0. The value at zero in the completed formula
    # is 1, not the raw three-variable constraint at a=0.
    raw = [[0]*p for _ in F]
    raw[0][0] = 1
    for u, v, w in product(units,repeat=3):
        raw[u*v*w%p][(u+v+w)%p] += 1
    # Unnormalized K_4 for checking the sign of the Fourier eigenvalue.
    fourth = [[0]*p for _ in F]
    for u, v, w, z in product(units,repeat=4):
        fourth[u*v*w*z%p][(u+v+w+z)%p] += 1
    fourth[0][0] = -1
    for a in units:
        for k in F:
            left = [0]*p
            for y in units:
                for j, count in enumerate(raw[a*inv[y]%p]):
                    left[(j-k*y)%p] += count
            assert equal(left, fourth[-k*a%p])
    total = 0
    mutated = False
    for C in units:
        for b, bp in product(F, repeat=2):
            d = (bp-b)%p
            terms = []
            for E, j in product(F, repeat=2):
                first = (E*j+E*E*b)%p
                second = (E*j+E*E*bp)%p
                if first and second:
                    terms.append((E,j,C*(inv[second]-inv[first])))
            for h, nu in product(F, repeat=2):
                actual = [0]*p
                for E, j, phase in terms:
                    actual[(h*E+nu*j+phase)%p] += 1
                predicted = [0]*p
                if d == 0:
                    predicted[0] = (p*(p*(h==0)-1)*(nu==0)
                                    -p*((h-nu*b)%p==0)+1)
                else:
                    t = C*(h-nu*b)*(h-nu*bp)*inv[d]%p
                    predicted = raw[t][:]
                    for u in units:
                        predicted[(-C*d*inv[u]**2+nu*u)%p] -= 1
                    if h == nu == 0:
                        predicted[0] -= p
                        bad = predicted[:]
                        bad[0] += p
                        assert not equal(actual, bad)
                        mutated = True
                assert equal(actual, predicted), (p,C,b,bp,h,nu)
                total += 1
    assert mutated and total == (p-1)*p**4
    print("p",p,"complete entries",total,"all Fourier eigenvalues passed")


def determinant():
    # No coprimality between n and j*k is imposed in (F.6).
    tested = lifted = 0
    for v in range(1,41):
        pairs = [(a,b) for a,b in product(range(1,11),repeat=2) if gcd(a,b)==1]
        for (a,b),(c,e) in product(pairs, repeat=2):
            j,k = gcd(a,v),gcd(b,v)
            n = v//(j*k)
            assert j*k*n == v and gcd(j,k)==1
            allowed = False
            if c%j == 0 and e%k == 0:
                A,B,C,E = a//j,b//k,c//j,e//k
                allowed = (gcd(A,B)==gcd(C,E)==gcd(A,k*n)==gcd(C,k*n)==
                           gcd(B,j*n)==gcd(E,j*n)==1 and (A*E-C*B)%n == 0)
            assert allowed == ((a*e-c*b)%v == 0)
            tested += 1
            if allowed and gcd(j*k,n)>1:
                lifted += 1
    assert lifted > 0
    print("Determinant classes checked",tested,"noncoprime strata retained",lifted)


if __name__ == "__main__":
    for prime in [2,3,5,7,11]:
        complete(prime)
    print("Rejected omission of the constant-mode correction at each prime")
    determinant()
