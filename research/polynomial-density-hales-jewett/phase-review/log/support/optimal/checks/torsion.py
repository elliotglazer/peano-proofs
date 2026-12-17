#!/usr/bin/env python3
"""PC-X04. Integer polynomial, relation and grid diagnostics."""
from functools import lru_cache
from itertools import product
from math import comb


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def trim(poly):
    p = list(poly)
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def multiply(a,b):
    c = [0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return trim(c)


def power(a,m):
    b = (1,)
    for _ in range(m):
        b = multiply(b,a)
    return b


def monic(a,b):
    require(b[-1]==1, "monic divisor")
    r = list(trim(a))
    q = [0]*max(0,len(r)-len(b)+1)
    while len(r)>=len(b):
        j = len(r)-len(b)
        q[j] = r[-1]
        for i,z in enumerate(b):
            r[i+j] -= z*q[j]
        r = list(trim(r))
    return trim(q),tuple(r)


def quotient(a,b):
    q,r = monic(a,b)
    require(not r, "nonintegral quotient")
    return q


@lru_cache(None)
def phi(n):
    p = (-1,)+(0,)*(n-1)+(1,)
    for j in range(1,n):
        if not n%j:
            p = quotient(p,phi(j))
    return p


def determinant(A):
    # Bareiss elimination with exact signed pivots.
    n,prev,sign = len(A),1,1
    for i in range(n-1):
        j = next((j for j in range(i,n) if A[j][i]), None)
        if j is None:
            return 0
        if j!=i:
            A[i],A[j] = A[j],A[i]
            sign *= -1
        pivot = A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                quotient,r = divmod(A[j][k]*pivot-A[j][i]*A[i][k], prev)
                require(not r, "Bareiss residue")
                A[j][k] = quotient
        prev = pivot
    return sign*A[-1][-1]


def norm(a,n):
    p = phi(n)
    d = len(p)-1
    mat = []
    for i in range(d):
        _,res = monic((0,)*i+a,p)
        mat.append(list(res)+[0]*(d-len(res)))
    return determinant(mat)


def derivatives():
    cases,terms = 0,0
    for m in range(1,31):
        for p in (2,3,5,7,11,13):
            if m%p==0:
                continue
            n = m*p
            while n<=90:
                # Stronger than the divisibility used in the text.
                require(abs(norm(phi(m), n))==p**(len(phi(m))-1), "norm step")
                if n <= 32:
                    f = multiply(power(phi(m),4), (2,-3,4,6,1))
                    for j in range(4):
                        h = trim(comb(s,j)*f[s] for s in range(j,len(f)))
                        quotient(h, power(phi(m),4-j))
                        require(norm(h,n)%p**(4-j)==0,"Hasse residue")
                        terms += 1
                n *= p
                cases += 1
    for n in (6,10,12,15,18,30):
        require(abs(norm(phi(1),n))==1,"single jump is not obstructed")
    print("norm steps",cases,"Hasse tests",terms,"mixed single-jump norm one",6)


def exponents():
    calls, minimum = 0,None
    for Q in (2,3,4,6,10,12,15,18,24,30,42,90,210,2310):
        r = sum(Q%p==0 for p in (2,3,5,7,11))
        for a,nu in product((1,2,5,12,20,73),(1,4,9,33,1000)):
            l = a+nu
            t = [1, 16*Q*l]
            while len(t)<r+1:
                t.append(4*Q*a*t[-1])
            require(t[-1]==16*Q*l*(4*Q*a)**(r-1),"degree")
            for here,prev in zip(t,t[1:]):
                # Worst derivative index is t_i - 1.
                j = here-1
                gap = prev-j-Q*(9*l+a*j)
                require(gap>0, "chain gap")
                calls += 1
                minimum = gap if minimum is None else min(gap,minimum)
            require(2**l*(8*l+2)+1<4*2**(8*l-2*nu), "kernel gap")
    print("multiplicity comparisons",calls,"least bit margin",minimum)


def relation_grid():
    # Reduced toy kernel radius. For b=3,N=4 the primitive fourth
    # difference (1,-4,6,-4,1) has height six. Radius five admits
    # only the zero frequency; at six two obstructions appear.
    for M in (5,6):
        N,b = 4,3
        D = 1+(N+1)*M*N**b
        survived = 0
        bad = 0
        weight = 0
        for vec in product(range(-M,M+1),repeat=N+1):
            if sum(vec):
                continue
            moments = tuple(sum(v*s**j for s,v in enumerate(vec)) for j in range(1,b+1))
            if any(e%D for e in moments):
                continue
            require(not any(moments),"false grid resonance")
            survived += 1
            bad += bool(monic(vec,phi(6))[1])
            coeff = 1
            for a in vec:
                coeff *= comb(2*M,M+a)
            weight += coeff
        diagonal = comb(2*M,M)**(N+1)
        require(weight>=diagonal,"missing zero vector")
        require((survived,bad)==((1,0) if M==5 else (3,2)), "kernel negative control")
        print("toy M",M,"D",D,"survivors",survived,"nonzero at order six",bad,
              "weight increment",weight-diagonal)
    # Reducing the grid below the frequency radius can alias a nonzero
    # integer moment vector. This example is the ordinary first difference.
    require(all(sum(a*i**j for i,a in enumerate((-1,0,1)))%2==0 for j in range(4))
            and monic((-1,0,1),phi(6))[1], "grid aliasing")


if __name__ == "__main__":
    derivatives()
    exponents()
    relation_grid()
    print("PASS  negative controls: single jump, excess frequencies, undersized grid")
