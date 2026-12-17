"""Exact test of the one-factor lattice decision in dimensions one to four.

This diagnostic uses a direct determinant expansion for small dimensions.
The polynomial-time proof uses elimination. The independent reference for
degrees at most four enumerates integer roots and quadratic factors.
"""
from fractions import Fraction
from itertools import permutations, product
from math import prod
from pathlib import Path
import runpy

tools = runpy.run_path(str(Path(__file__).with_name("msat-orders.py")))
kernel, unit = tools["rref_mod"], tools["unit"]


def determinant(rows):
    d = len(rows)
    ans = 0
    for order in permutations(range(d)):
        parity = sum(order[i] > order[j] for j in range(d) for i in range(j))
        ans += (-1)**parity * prod(rows[i][j] for i,j in enumerate(order))
    return ans


def poly_product(f,g):
    h = [0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j] += a*b
    return tuple(h)


def divide(f,g,p):
    # p=0 denotes exact monic division in Z[X].
    out = list(f)
    q = [0]*max(0,len(f)-len(g)+1)
    for i in range(len(q)-1,-1,-1):
        c = out[i+len(g)-1]
        q[i] = c % p if p else c
        for j,a in enumerate(g):
            out[i+j] -= q[i]*a
    r = [a % p if p else a for a in out[:len(g)-1]]
    while r and not r[-1]:
        r.pop()
    return tuple(q),tuple(r)


def gcd_poly(f,g,p):
    while g:
        g = tuple(x*pow(g[-1],-1,p) % p for x in g)
        f,g = g,divide(f,g,p)[1]
    return f


def discriminant(f):
    d = len(f)-1
    df = tuple(j*f[j] for j in range(1,d+1))
    rows = []
    for j in range(d):
        r = divide((0,)*j+df, f, 0)[1]
        rows.append(r+(0,)*(d-len(r)))
    return abs(determinant(rows))


def factor_mod(f,p):
    u = tuple(x%p for x in f)
    while True:
        d = len(u)-1
        cols = []
        for i in range(d):
            v = divide((0,)*(p*i)+(1,),u,p)[1]
            coords = v+(0,)*(d-len(v))
            cols.append([x-int(i==j) for j,x in enumerate(coords)])
        fixed = kernel(zip(*cols),d,p)[0]
        if len(fixed) == 1:
            return u
        v = list(next(x for x in fixed if any(x[1:])))
        while not v[-1]:
            v.pop()
        for c in range(p):
            w = gcd_poly(u,((v[0]-c)%p,)+tuple(v[1:]),p)
            if 1 < len(w) < len(u):
                u = w
                break
        else:
            raise AssertionError("nonconstant fixed point did not split")


def lift(f,g,p,bound):
    d, r = len(f)-1, len(g)-1
    h, rem = divide(f,g,p)
    assert not rem
    cols = []
    for a,b in [(h,r),(g,d-r)]:
        for i in range(b):
            cols.append((0,)*i+a+(0,)*(d-i-len(a)))
    P = p
    while P <= bound:
        fg = poly_product(g,h)
        assert all((a-b)%P == 0 for a,b in zip(f,fg))
        err = tuple((a-b)//P for a,b in zip(f,fg))[:d]
        ker, _ = kernel(zip(*cols, tuple(-x for x in err)),d+1,p)
        assert len(ker) == 1 and ker[0][-1] == 1
        z = ker[0]
        g = tuple(g[i]+P*z[i] for i in range(r))+(1,)
        h = tuple(h[i]+P*z[i+r] for i in range(d-r))+(1,)
        P *= p
    assert not divide(f,g,P)[1]
    return P,g


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def gram(a,b):
    return determinant([[dot(x,y) for x in a] for y in b])


def reduce_basis(rows,P):
    d = len(rows)
    U = (d*P**2)**(d*(d+1)//2)
    V = (d+1)*U*(1+2*(d+1)*U**2)**d
    previous = None
    for step in range(3*(1+U.bit_length())):
        for i in range(d):
            for j in range(i-1,-1,-1):
                front = rows[:j+1]
                mu = Fraction(gram(front,rows[:j]+[rows[i]]),gram(front,front))
                m = (2*mu.numerator+mu.denominator)//(2*mu.denominator)
                rows[i] = tuple(x-m*y for x,y in zip(rows[i],rows[j]))
                assert dot(rows[i],rows[i]) <= V*V
            assert dot(rows[i],rows[i]) <= ((d+1)*U)**2
        dets = [gram(rows[:i],rows[:i]) for i in range(1,d+1)]
        score = prod(dets)
        assert 1 <= score <= U and (previous is None or 4*score < 3*previous)
        previous = score
        for i in range(d-1):
            new = rows[:i]+[rows[i+1]]
            if 4*gram(new,new) < 3*dets[i]:
                rows[i],rows[i+1] = rows[i+1],rows[i]
                break
        else:
            return rows[0],step
    raise AssertionError("swap bound exceeded")


def decision(f):
    d = len(f)-1
    b = discriminant(f)
    if b == 0:
        return False,0,None
    p = next(x for x in range(2,16*(1+b.bit_length())**2+1)
             if b%x and all(x%j for j in range(2,x)))
    g = factor_mod(f,p)
    r = len(g)-1
    H = max(2,*map(abs,f))
    T = (2**d)*d*(H+2)**d
    P,G = lift(f,g,p,(d*T*(H+1)**(d-1))**d)
    lattice = [tuple(P*x for x in unit(d,i)) for i in range(r)]
    lattice += [(0,)*j+G+(0,)*(d-r-j-1) for j in range(d-r)]
    v,swaps = reduce_basis(lattice,P)
    assert any(v) and not divide(v,G,P)[1]
    return dot(v,v) > T*T,swaps,p


def elementary(f):
    d = len(f)-1
    if d == 1:
        return True
    if not f[0]:
        return False
    for x in range(-abs(f[0]),abs(f[0])+1):
        if sum(a*x**i for i,a in enumerate(f)) == 0:
            return False
    if d == 4:
        h = max(map(abs,f))+1
        for v in range(-abs(f[0]),abs(f[0])+1):
            if v and f[0]%v == 0:
                for u in range(-2*h,2*h+1):
                    if poly_product((v,u,1),(f[0]//v,f[3]-u,1)) == f:
                        return False
    return True


def main():
    cases = {a+(1,) for d in range(1,5)
             for a in product(range(-1,2),repeat=d)}
    cases.update({(-8,-2,-1,1),(25,0,2,0,1),(-5,0,1),
                  (-4,0,0,0,1),(6,0,5,0,1), (1,0,0,0,1),
                  (1,-150,325,-20,1), (12,-4,-5,1)})
    swaps = count = 0
    primes = set()
    for f in sorted(cases):
        ok,t,p = decision(f)
        assert ok == elementary(f), (f,ok,t,p)
        count += ok
        swaps = max(swaps,t)
        if p:
            primes.add(p)
    print(len(cases),"polynomials verified,",count,"irreducible,",
          swaps,"maximum swaps, primes",sorted(primes))


if __name__ == "__main__":
    main()
