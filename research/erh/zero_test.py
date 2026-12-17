"""Exact reference implementation of the rational test in Section 3.

Standard library only. Polynomial coefficients are in ascending order,
including the leading 1. All rational data are written as integers or
pairs [numerator, positive denominator]. Inputs are JSON objects.
This exhaustive reference calculation is intended for small regressions.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import json
import sys


def vectors(d):
    return [tuple(int(i == j) for i in range(d)) for j in range(d)]


def determinant(rows):
    a = [[Q(x) for x in row] for row in rows]
    ans = Q(1)
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return Q(0)
        if j != k:
            a[k], a[j] = a[j], a[k]
            ans = -ans
        ans *= a[j][j]
        for i in range(j + 1, len(a)):
            c = a[i][j] / a[j][j]
            a[i] = [x - c*y for x, y in zip(a[i], a[j])]
    return ans


def irreducible(f):
    if not isinstance(f, list) or len(f) < 2 or any(type(b) is not int for b in f) or f[-1] != 1:
        return False
    d = len(f) - 1
    root_bound = 1 + max(map(abs, f))
    for m in range(1, d//2 + 1):
        bounds = [comb(m, j) * root_bound**(m-j) for j in range(m)]
        for low in product(*(range(-b, b+1) for b in bounds)):
            g = (*low, 1)
            remainder = f[:]
            for j in range(d, m-1, -1):
                a = remainder[j]
                for i in range(m + 1):
                    remainder[j-m+i] -= a * g[i]
            if not any(remainder):
                return False
    return True


def row_lattice_basis(generators, d):
    """Euclidean unimodular row operations on a full-rank integer lattice."""
    a = [list(row) for row in generators]
    for i in range(d):
        k = next(k for k in range(i, len(a)) if a[k][i])
        a[i], a[k] = a[k], a[i]
        for k in range(i+1, len(a)):
            while a[k][i]:
                q = a[i][i] // a[k][i]
                a[i] = [x-q*y for x, y in zip(a[i], a[k])]
                a[i], a[k] = a[k], a[i]
        if a[i][i] < 0:
            a[i] = [-x for x in a[i]]
        for k in range(i):
            q = a[k][i] // a[i][i]
            a[k] = [x-q*y for x, y in zip(a[k], a[i])]
    return a[:d]


def coordinates(basis, y):
    y = [Q(i) for i in y]
    result = []
    for i, row in enumerate(basis):
        c = y[i] / row[i]
        if c.denominator != 1:
            return None
        result.append(int(c))
        y = [u - c*v for u, v in zip(y, row)]
    return tuple(result)


def positive_diagonals(d, n):
    """Ordered d-tuples with product n, without recursion on d."""
    stack = [((), n)]
    while stack:
        prefix, rem = stack.pop()
        if len(prefix) == d-1:
            yield prefix + (rem,)
        else:
            for a in range(1, rem+1):
                if rem % a == 0:
                    stack.append((prefix + (a,), rem // a))


def index_lattices(d, n):
    for diag in positive_diagonals(d, n):
        positions = [(i,j) for j in range(d) for i in range(j)]
        for upper in product(*(range(diag[j]) for i,j in positions)):
            a = [[diag[i] if i == j else 0 for j in range(d)] for i in range(d)]
            for (i,j), x in zip(positions, upper):
                a[i][j] = x
            yield a


class Field:
    def __init__(self, f):
        if not irreducible(f):
            raise ValueError("a monic irreducible polynomial of positive degree is required")
        self.d = d = len(f)-1
        self.f = tuple(f)
        v = vectors(d)
        self.trace_vector = tuple(sum(self.mul(x,y)[j] for j,y in enumerate(v)) for x in v)
        gram = [[self.trace(self.mul(x,y)) for x in v] for y in v]
        b = abs(int(determinant(gram)))
        gens = [[b*t for t in row] for row in v]
        for row in product(range(b), repeat=d):
            if not any(row):
                continue
            if any(sum(u*a for u,a in zip(row,g)) % b for g in gram):
                continue
            elt = tuple(Q(a,b) for a in row)
            if self.integral(elt):
                gens.append(row)
        self.basis = [[Q(a,b) for a in row] for row in row_lattice_basis(gens,d)]
        disc = abs(determinant([[self.trace(self.mul(x,y)) for x in self.basis] for y in self.basis]))
        if disc.denominator != 1 or disc == 0:
            raise ArithmeticError("inconsistent discriminant")
        self.D = int(disc)
        self.maps = []
        for x in self.basis:
            rows = [coordinates(self.basis,self.mul(x,y)) for y in self.basis]
            if None in rows:
                raise ArithmeticError("basis is not closed")
            self.maps.append(rows)

    def mul(self,x,y):
        d = self.d
        a = [0]*(2*d-1)
        for i, u in enumerate(x):
            for j, v in enumerate(y):
                a[i+j] += u*v
        for j in range(2*d-2, d-1, -1):
            for i in range(d):
                a[j-d+i] -= a[j]*self.f[i]
        return tuple(a[:d])

    def trace(self,x):
        return sum(a*b for a,b in zip(x,self.trace_vector))

    def integral(self,x):
        # Newton identities for the characteristic polynomial of multiplication.
        power = vectors(self.d)[0]
        tr = [0]
        coeff = [Q(1)]
        for k in range(1, self.d+1):
            power = self.mul(power, x)
            tr.append(self.trace(power))
            c = -sum(coeff[k-i]*tr[i] for i in range(1,k+1)) / k
            if c.denominator != 1:
                return False
            coeff.append(c)
        return True

    def stable(self,lat):
        for mat in self.maps:
            for row in lat:
                prod = [sum(a*b for a,b in zip(row,col)) for col in zip(*mat)]
                if coordinates(lat,prod) is None:
                    return False
        return True

    def count(self,n):
        if n <= 0:
            raise ValueError("index must be positive")
        if self.d == 1:
            return 1
        return sum(self.stable(lat) for lat in index_lattices(self.d,n))


def add(z,w):
    return (z[0]+w[0],z[1]+w[1])


def mult(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])


def scale(c,z):
    return (c*z[0],c*z[1])


def translate(q,delta):
    """Coefficients of the polynomial q(X + delta)."""
    result = [(Q(0),Q(0)) for _ in q]
    for i, z in enumerate(q):
        for j in range(i+1):
            result[j] = add(result[j],scale(comb(i,j)*delta**(i-j),z))
    return result


def monomial_dominates(p,r,k,error):
    if not 0 < k < len(p) or r <= 0 or error < 0:
        return False
    other = sum((abs(x)+abs(y))*r**j for j,(x,y) in enumerate(p) if j != k)
    return max(map(abs,p[k]))*r**k > other + error


def approximation(field,T,a,J,L,U,V):
    D,d = field.D,field.d
    B = D*3**d*(7+abs(T))**(d+1)
    w = [(Q(0),Q(0)) for j in range(J+1)]
    errors = [Q(4**j * 3**d,L) for j in range(J+1)]
    for n in range(1,L**4 + 1):
        weight = Q(field.count(n),n*n)
        if not weight:
            continue
        x = Q(n-1,n+1)
        u = 2*sum(x**(2*h+1)/(2*h+1) for h in range(U))
        b = 2*x**(2*U+1)/((2*U+1)*(1-x*x))
        phase = (Q(0),Q(0))
        term = (Q(1),Q(0))
        for h in range(V):
            phase = add(phase,term)
            term = scale(Q(1,h+1),mult(term,(Q(0),-T*u)))
        eta = abs(T)*b + (abs(T)*u)**V/factorial(V)
        for j in range(J+1):
            z = weight/factorial(j)
            w[j] = add(w[j],scale(z*(-u)**j,phase))
            errors[j] += z*((u+b)**j-u**j+u**j*eta)
    q = []
    error = 9*B*Q(8,9)**(J+1)
    for j in range(J+1):
        lower = w[j-1] if j else (Q(0),Q(0))
        q.append(add(mult((Q(1),T),w[j]),lower))
        error += 2**j*((1+abs(T))*errors[j]+(errors[j-1] if j else 0))
    return translate(q,a-2),error


def rational(x):
    if type(x) is int:
        return Q(x)
    if (type(x) is list and len(x)==2 and all(type(i) is int for i in x)
            and x[1]>0):
        return Q(*x)
    raise ValueError("bad rational encoding")


def bad(record):
    if type(record) is not dict or set(record) != set("fTarJkLUV"):
        return False
    if any(type(record[c]) is not int or record[c] <= 0 for c in "JkLUV"):
        return False
    J,k,L,U,V = (record[c] for c in "JkLUV")
    try:
        T,a,r = (rational(record[c]) for c in "Tar")
    except ValueError:
        return False
    if k > J or not 0 < r < min(a,1-a,abs(a-Q(1,2))):
        return False
    try:
        field = Field(record["f"])
    except ValueError:
        return False
    p,error = approximation(field,T,a,J,L,U,V)
    return monomial_dominates(p,r,k,error)


def selftest():
    def check(condition, case):
        if not condition:
            raise AssertionError(case)
        print("ok", case)
    rational_field = Field([0,1])
    check(rational_field.D==1 and all(rational_field.count(n)==1 for n in range(1,11)),
          "Q: discriminant and norms through 10")
    gauss = Field([1,0,1])
    check(gauss.D==4 and [gauss.count(n) for n in range(1,11)]==[1,1,0,1,2,0,0,1,1,2],
          "Q(i): ramification, inert and split primes, indices through 10")
    real = Field([-5,0,1])
    alt = Field([-1,-1,1])
    check(real.D==alt.D==5 and [real.count(n) for n in range(1,11)]==
          [alt.count(n) for n in range(1,11)]==[1,0,0,1,1,0,0,0,1,0],
          "Q(sqrt(5)): compare nonmaximal order and integral generator")
    check(not irreducible([4,0,-5,0,1]) and not irreducible([1,0,2,0,1])
          and not irreducible([1,2]) and not irreducible([1]),
          "reducible polynomials, nonmonic and constant")
    check(translate([(1,0),(2,0),(1,0)],Q(-1))==[(0,0),(0,0),(1,0)],
          "exact change of center for a double zero")
    p = [(Q(0),Q(0)),(Q(0),Q(0)),(Q(3),Q(-4))]
    check(monomial_dominates(p,Q(1,2),2,Q(9,10))
          and not monomial_dominates(p,Q(1,2),2,Q(1))
          and not monomial_dominates(p,Q(1,2),1,Q(0)),
          "synthetic double zero, strict boundary, incorrect multiplicity")
    q,e = approximation(rational_field,Q(1),Q(1,4),1,1,1,1)
    check(q==[(Q(-3,4),1),(1,0)] and e==9*3*8**2*Q(8,9)**2+6+2*(24+3),
          "one-term series, Taylor shift and error bound")
    record = dict(f=[1,0,1],T=[1,3],a=[1,4],r=[1,10],J=3,k=1,L=2,U=4,V=5)
    check(not bad(record),"full finite test on a small Q(i) record")
    check(all(not bad(dict(record,**alteration)) for alteration in
              [dict(a=[1,2]),dict(f=[-1,0,1]),dict(U=0),dict(T=[3,0]),
               dict(J=True),dict(k=4),dict(r=[1,4]),dict(r=-1),dict(junk=0)]),
          "invalid disks, malformed data, invalid field, and truncation bounds")
    print("All checks passed. These are regression tests, not a proof of universal rejection.")


if __name__ == "__main__":
    if sys.argv[1:]==["--self-test"]:
        selftest()
    elif sys.argv[1:]==["--stdin"]:
        print("ACCEPT" if bad(json.load(sys.stdin)) else "REJECT")
    else:
        raise SystemExit("usage: python zero_test.py --self-test | --stdin")
