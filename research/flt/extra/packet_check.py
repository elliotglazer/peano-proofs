"""Finite diagnostic for the rational single-packet application.

Usage: python3 -I -B packet_check.py [positive height cutoff, default 128]
Only integer operations are used for the bounds. A failed upper enclosure
means that this diagnostic was inconclusive on the returned box.
"""
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
import sys

Q = 1 << 19
S = 1 << 54
TARGET = -((11*S+19)//20)  # outward threshold for the desired upper bound
ROWS = ((1, 0), (0, 1), (1, 1), (-1, 1), (-2, 1), (-1, 2))


def ceil_quotient(a, b):
    assert b > 0
    return -(-a // b)


def ceil_root(a, b):
    assert a > 0 and b > 0
    return isqrt((a - 1)//b) + 1


def log_unit(a, b):
    """Outward bounds on S log(a/b) for 1 <= a/b <= 2."""
    assert b <= a <= 2*b
    c, d = a-b, a+b
    x, y = c, d
    lo = hi = 0
    for i in range(1, 41, 2):
        lo += (2*S*x)//(i*y)
        hi += ceil_quotient(2*S*x, i*y)
        x *= c*c
        y *= d*d
    # 0 <= (a-b)/(a+b) <= 1/3, omitted terms start at 41.
    return lo, hi + ceil_quotient(9*S*x, 4*41*y)


TWO_LO, TWO_HI = log_unit(2, 1)


@lru_cache(maxsize=32768)
def log_bounds(n, d):
    assert n >= d > 0
    k = max(n.bit_length() - d.bit_length(), 0)
    if n < d << k:
        k -= 1
    lo, hi = log_unit(n, d << k)
    return lo+k*TWO_LO, hi+k*TWO_HI


def divisors(limit):
    table = [[] for _ in range(limit+1)]
    for p in range(2, limit+1):
        if table[p]:
            continue
        upper = log_bounds(p, 1)[1]
        for n in range(p, limit+1, p):
            k, m = n, 0
            while k % p == 0:
                m += 1
                k //= p
            h = m if m % p == 0 else m-1
            table[n].append((h, m, m*upper))
    return table


@lru_cache(maxsize=32768)
def envelope(h, m, a):
    """Upper bound on S times the gain per c, t=h/m, norm=max(a/Q,1/2)."""
    assert 0 <= h <= m and m > 0 and a >= Q//2
    if a >= 2*Q:
        return 0
    if a >= Q and (2*m-h)*a >= 2*h*Q:
        return ceil_quotient(S*h*(2*Q-a), 2*m*a)
    if a <= Q and 2*h*a <= (2*m-h)*Q:
        return ceil_quotient(S*((2*m-h)*Q-2*(m-h)*a), 2*m*a)
    return ceil_root(2*h*(2*m-h)*Q*S*S, m*m*a)-S


def norm_lo(a, b, x0, x1, y0, y1):
    """Lower bound on Q sqrt((a+b*x)^2/y+b^2*y) throughout a box."""
    assert b >= 0 and 0 < y0 <= y1 and x0 <= x1
    d = max(0, a*Q+b*x0, -a*Q-b*x1)
    if b*y0 <= d <= b*y1:
        return isqrt(2*Q*b*d)
    y = y0 if d < b*y0 else y1
    return isqrt((Q*(d*d+b*b*y*y))//y)


@lru_cache(maxsize=65536)
def flag_norms(x0, x1, y0, y1):
    # If b >= 1 then y >= 1 or |x+iy| >= 1 proves norm >= 1.
    return tuple(max(Q if b else Q//2, norm_lo(a,b,x0,x1,y0,y1))
                 for a,b in ROWS)


def verify(bound):
    assert bound > 0
    factors = divisors(3*bound)
    start = (0, Q//2, isqrt(3*Q*Q//4), 4*Q)
    visited = leaves = empty = count = depth = 0
    for v in range(1, bound+1):
        for u in range(-bound, bound+1):
            if gcd(u,v) != 1:
                continue
            rows = tuple((i, factors[abs(a*v-b*u)])
                         for i,(a,b) in enumerate(ROWS)
                         if factors[abs(a*v-b*u)])
            count += 1
            stack = [(*start, 0)]
            while stack:
                x0,x1,y0,y1,n = stack.pop()
                visited += 1
                depth = max(depth, n)
                y0 = max(y0,isqrt(Q*Q-x1*x1))
                if y0 >= y1+1 or y1*y1+x1*x1 < Q*Q:
                    empty += 1
                    continue
                L = max(2*Q, norm_lo(u,v,x0,x1,y0,y1))
                upper = -log_bounds(L,Q)[0]
                lengths = flag_norms(x0,x1,y0,y1)
                for i, primes in rows:
                    for h,m,c in primes:
                        upper += ceil_quotient(envelope(h,m,lengths[i])*c,S)
                if upper <= TARGET:
                    leaves += 1
                    continue
                dx,dy = x1-x0,y1-y0
                if dx <= 1 and dy <= 1:
                    print("Unresolved upper enclosure", (u,v), (x0,x1,y0,y1),
                          upper, "in units 1/", S)
                    return False
                if dy >= dx:
                    y = (y0+y1)//2
                    stack.append((x0,x1,y0,y,n+1))
                    stack.append((x0,x1,y,y1,n+1))
                else:
                    x = (x0+x1)//2
                    stack.append((x0,x,y0,y1,n+1))
                    stack.append((x,x1,y0,y1,n+1))
    print("Cutoff",bound,"primitive reduced rows",count)
    print("Interior tests",visited,"upper enclosures",leaves,
          "empty boxes",empty,"maximum depth",depth)
    return True


def controls():
    assert envelope(0, 1, Q) == 0 and envelope(0,1,Q//2) == S
    assert envelope(1, 2, Q) == S//4
    assert envelope(1, 1, Q//2) == S and envelope(1, 1, 2*Q) == 0
    assert 1414*S < 1000*(S+envelope(1, 1, Q)) < 1415*S
    assert norm_lo(1, 0, 0, 0, 4*Q, 4*Q) == Q//2
    assert norm_lo(0, 1, 0, 0, 4*Q, 4*Q) == 2*Q
    H32 = sum(Fraction(1,j) for j in range(1,33))
    assert H32 < Fraction(203,50)
    assert TWO_LO*250 > 173*S and TWO_HI*10 < 7*S
    atan = sum(z-z**3/3+z**5/5 for z in (Fraction(1,2),Fraction(1,3)))
    assert atan < Fraction(4,5)
    assert Fraction(7,135)-Fraction(3,5) > Fraction(-11,20)
    assert 2*TWO_LO > S
    # This invalid gain t=1 even for simple divisors
    # gives a strictly positive excess on the three triangular flags.
    N = 3**20
    assert (N+1) % 4 == 2 and N*(N+1) > 2*N+1
    assert 3*24**4*40**8 > 4*49**4*27**8
    assert 3**5 > 2**3
    # Without stability, lambda=(1,4), alpha=(1,0), y=64 and w=2.
    # I=0 and ||lambda||^2 ||alpha||^4 < 1.
    assert (1 + 16*64**2) < 64**3
    # In the stable orthogonal example c=0, w=1, p=2, the exact
    # rational cost is -log(2). Adding the Gaussian different offsets it.
    # A second copy on the left would demand 0 <= C, contradicted by
    # C <= log(9/4)-1 < 0 using gamma >= 1-log(2), pi>3.
    assert log_bounds(9,4)[1] < S
    assert TWO_LO + TARGET > 0
    print("Envelope endpoints, correction bounds and three negative controls passed")


if __name__ == "__main__":
    controls()
    if not verify(int(sys.argv[1]) if len(sys.argv)>1 else 128):
        raise SystemExit(1)
