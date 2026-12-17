"""Calculation at 2^26. The same 4096-bit sieve is used on every piece."""
from math import gcd, prod

X, W, B, H = (1 << 26)-1, 7560, 120960, 120120


def require(b):
    if not b:
        raise ArithmeticError("Failed check of an integer identity")


P = (1 << 4096)-2
for d in range(3, 91, 2):
    for n in range(d*d,8192,2*d):
        P &= ~(1 << (n//2))
primes = [2*j+1 for j in range(4096) if (P >> j) & 1]
small = [p for p in primes if p <= 347]
require(len(primes)==1027 and len(small)==68)
A, M = prod(small), prod(primes)
require(347**2<=B<348**2 and 8191**2<=X<8192**2)

V = 0
for i,p in enumerate(primes,1):
    V |= P << (p//2)
    if V & ((1 << 3780)-4) == (1 << 3780)-4:
        break
require(i==39 and p==173)
print("binary base", i, p)

pool = [a for a in range(1,464) if gcd(a,W)==1]
require(len(pool)==107)
hits = (1 << 3780)-1
count = shifts = 0
ends, lengths = [], []
for i in range(1,16):
    V = l = 0
    for a in pool:
        count += 1
        if gcd(i*W-a,A)==1:
            shifts += 1
            l += 1
            V |= P >> ((a+1)//2)
            if V & hits == hits:
                break
    require(V & hits == hits)
    ends.append(a)
    lengths.append(l)
require(count==1321 and shifts==526 and max(ends)==463 and max(lengths)==46)
print("extending", count, shifts)
print("last offsets", *ends)
print("shifts", *lengths)

pool = [a for a in range(1,104) if gcd(a,H)==1]
require(len(pool)==22 and X==558*H+81903 and B==16*W)
count = 0
rows = [3]
for i in range(1,559):
    for a in pool:
        count += 1
        if gcd(i*H+a,M)==1:
            rows.append(i*H+a)
            break
    require(len(rows)==i+1)
require(count==1831 and max(q-i*H for i,q in enumerate(rows))==103)
require(max(y-x for x,y in zip(rows,rows[1:]))<=H+102<=B-2 and 4<=X-rows[-1]<=B)
print("rows", len(rows)-1, count, rows[1], rows[-1], X-rows[-1])
