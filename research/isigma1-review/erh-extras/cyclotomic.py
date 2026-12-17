"""ER-X2. Small exact tests of the cyclotomic germ and its polynomial.
Requires CPython 3.9+ standard library. Use assertions, integer arithmetic
and fractions throughout. Tests numerical data after format checks only.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd

assert __debug__

# (h,D,t), with x^2=t*x-1 in degree 2.
cases = {1: (1, 1, 1), 2: (1, 1, -1),
         3: (2, 3, -1), 4: (2, 4, 0), 6: (2, 3, 1)}
L = 2
Y = L**4

def basis_check(h, D, t):
    if h == 1:
        assert D == 1 and abs(t) == 1
        return
    b0 = 4 - t*t
    assert b0 == D
    # Integral cosets in b0^{-1} A modulo A, via trace and norm.
    cosets = [(u, v) for u, v in product(range(b0), repeat=2)
              if (2*u+t*v) % b0 == 0 and
              (u*u+t*u*v+v*v) % (b0*b0) == 0]
    assert cosets == [(0, 0)]

def subgroups(n):
    """All subgroups of (Z/n)^2 of order n via growing spans."""
    points = tuple(product(range(n), repeat=2))
    trivial = frozenset([(0, 0)])
    seen = {trivial}
    todo = [trivial]
    while todo:
        H = todo.pop()
        if len(H) == n:
            yield H
            continue
        for x, y in points:
            if (x, y) in H:
                continue
            span = set(H)
            for j in range(1, n):
                if (j*x % n, j*y % n) in H:
                    break
                span.update(((a+j*x) % n, (b+j*y) % n) for a, b in H)
                if len(span) > n:
                    break
            if n % len(span):
                continue
            child = frozenset(span)
            if child not in seen:
                seen.add(child)
                todo.append(child)

def ideal_counts():
    # In degree one the quotient subgroup has order one.
    coefs = {d: [0] for d in cases}
    for n in range(1, Y+1):
        groups = list(subgroups(n))
        # Independent HNF count of index n lattices containing n Z^2.
        assert len(groups) == sum(j for j in range(1,n+1) if n%j == 0)
        for d, (h, D, t) in cases.items():
            a = 1 if h == 1 else sum(
                all((-v % n, (u+t*v) % n) in H for u,v in H)
                for H in groups)
            coefs[d].append(a)
    return coefs

def character_counts(d, missing=False, force_linear=False):
    h, _, t = cases[d]
    principal = [0] + [int(gcd(j,d)==1) for j in range(1,Y+1)]
    coeff = principal
    if h == 2:
        assert all(not principal[j] or j%d in (1,d-1) for j in range(1,Y+1))
        other = [a * (1 if j%d == 1 else -1) for j,a in enumerate(principal)]
        coeff = [0]*(Y+1)
        for i in range(1,Y+1):
            for j in range(1,Y//i+1):
                coeff[i*j] += principal[i]*other[j]
    for p in (2,3):  # all possible divisors of the conductors on this list
        if d % p or missing:
            continue
        f = 1
        if h == 2:
            roots = sum((z*z-t*z+1)%p == 0 for z in range(p))
            assert roots in (0,1)
            if roots == 0 and not force_linear:
                f = 2
        # One prime above p, of degree f. Ascending updates convolve
        # with 1 + [p^f] + [p^(2f)] + ... to all required orders.
        step = p**f
        for j in range(1,Y//step+1):
            coeff[j*step] += coeff[j]
    return coeff

# Exact complex rationals.
Z = Q(0), Q(0)
I = Q(1), Q(0)
def add(z,w):
    return z[0]+w[0], z[1]+w[1]

def scale(z,a):
    return z[0]*a, z[1]*a

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[1]*w[0]+z[0]*w[1]

def total(zs):
    out = Z
    for z in zs:
        out = add(out,z)
    return out

def one(z):
    return abs(z[0])+abs(z[1])

def sup(z):
    return max(abs(z[0]),abs(z[1]))

def direct(C, h, D, T, J, U, V):
    """Truncated polynomial at c and E, item by item as in R."""
    w = [Z]*(J+1)
    delta = [Q(4**j*3**h,L) for j in range(J+1)]
    for n in range(1,Y+1):
        x = Q(n-1,n+1)
        u = sum(2*x**(2*j+1)/(2*j+1) for j in range(U))
        b = 2*x**(2*U+1)/((2*U+1)*(1-x*x))
        e = total(scale((I, (0,-1), (-1,0), (0,1))[j%4],
                        (T*u)**j/factorial(j)) for j in range(V))
        eta = abs(T)*b + (abs(T)*u)**V/factorial(V)
        for j in range(J+1):
            fac = Q(C[n],n*n*factorial(j))
            w[j] = add(w[j],scale(e,fac*(-u)**j))
            delta[j] += fac*((u+b)**j-u**j+u**j*eta)
    B = D*3**h*(7+abs(T))**(h+1)
    E = 9*B*Q(8,9)**(J+1)
    P = []
    for j in range(J+1):
        P.append(add(mul((1,T),w[j]),w[j-1] if j else Z))
        E += 2**j*((1+abs(T))*delta[j]+(delta[j-1] if j else Q(0)))
    return P,E,w[J]

def translate(P,q):
    return [total(scale(P[j],comb(j,k)*q**(j-k))
                  for j in range(k,len(P))) for k in range(len(P))]

def horner(P,q):
    out = []
    for z in reversed(P):
        left = [z]+out
        out = [add(a,scale(b,q)) for a,b in zip(left,out+[Z])]
    return out

def by_term(C,h,D,T,J,U,V):
    """Alternative centered polynomial by truncated multiplication per n.
    Accumulate the error at the radius 2 before recentering."""
    P = [Z]*(J+1)
    E = Q(8**(J+1),9**J)*D*3**h*(7+abs(T))**(h+1)
    E += sum(Q(8**j*3**h,L)*(1+abs(T)+2*(j<J)) for j in range(J+1))
    for n in range(1,Y+1):
        x = Q(n-1,n+1)
        power = 2*x
        u = Q(0)
        for k in range(U):
            u += power/(2*k+1)
            power *= x*x
        b = power/(2*U+1)/(1-x*x)
        phase = I
        for k in range(V-1,0,-1):
            phase = add(I,mul(phase,(0,-T*u/k)))
        err = abs(T)*b
        rem = Q(1)
        for j in range(1,V+1):
            rem *= abs(T)*u/j
        err += rem
        wt = Q(C[n],n*n)
        prev = Z
        for j in range(J+1):
            v = scale(phase,wt)
            P[j] = add(P[j],add(prev,mul((1,T),v)))
            prev = v
            # Difference of powers by the finite telescope.
            gap = b*sum(u**i*(u+b)**(j-1-i) for i in range(j))
            E += 2**j*Q(C[n],n*n*factorial(j))*(gap+err*u**j)*(1+abs(T)+2*(j<J))
            wt *= -u/(j+1)
    return P,E

def margins(P,E,r):
    return [sup(P[k])*r**k - E - sum(one(z)*r**j
            for j,z in enumerate(P) if j!=k) for k in range(1,len(P))]

def run():
    for triple in cases.values():
        basis_check(*triple)
    actual = ideal_counts()
    nrecords = ncenters = tables = 0
    flip_shift = extra_term = swap_degree = wrong_f = remove_p = 0
    for d,(h,D,t) in cases.items():
        C = actual[d]
        inferred = character_counts(d)
        assert inferred == C
        miss = sum(a!=b for a,b in zip(C,character_counts(d,missing=True)))
        wrong = sum(a!=b for a,b in zip(C,character_counts(d,force_linear=True)))
        wrong_f += wrong
        remove_p += miss
        assert bool(miss) == (d>1) and bool(wrong) == (d==6)
        print("d",d,"a[1:17]",C[1:],"missing",miss,"linear",wrong)
        for T,J,U,V in product((Q(-5,3),Q(0),Q(5,3)),(1,5,7),(1,4),(1,4)):
            P,E,last = direct(C,h,D,T,J,U,V)
            p2,e2 = by_term(inferred,h,D,T,J,U,V)
            assert p2 == P and e2 == E
            tables += 1
            if d != h:
                swap_degree += direct(C,d,D,T,J,U,V)[1] != E
            for a in (Q(1,3),Q(2,3)):
                r = Q(1,12)
                assert 0<r<min(a,1-a,abs(a-Q(1,2)))
                rec = translate(P,a-2)
                alt = horner(p2,a-2)
                assert rec == alt
                gaps = margins(rec,E,r)
                assert margins(alt,e2,r) == gaps and max(gaps)<0
                ncenters += 1
                nrecords += len(gaps)
                flip_shift += horner(p2,2-a) != rec
                extra_term += horner(p2+[last],a-2)[:-1] != rec
    print("equal tables",tables,"centers",ncenters,"strict margins",nrecords)
    print("mutations detected", "omitted bad-prime factors",remove_p,
          "wrong f",wrong_f,"degree",swap_degree,"shift",flip_shift,
          "translate before truncating",extra_term)
    assert flip_shift == extra_term == ncenters
    assert swap_degree == tables*4//5
    print("PASS")

if __name__ == "__main__":
    run()
