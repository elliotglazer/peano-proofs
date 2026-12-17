"""Finite arithmetic for the odd targets from 7 to 2^28-1. Python 3.8+."""
from math import gcd, isqrt, prod

B, X, h = 31000, 2**28 - 1, 30030
bits = bytearray([1]) * (B // 2)
bits[0] = 0
for d in range(3, isqrt(B) + 1, 2):
    for i in range(d * d // 2, len(bits), d):
        bits[i] = 0
A = int(''.join(map(str, reversed(bits))), 2)
primes = [2*i+1 for i, b in enumerate(bits) if b]
D = (1 << len(bits)) - 4
for k, p in enumerate(primes, 1):
    D &= ~(A << (p // 2))
    if D == 0:
        break
if D:
    raise ArithmeticError('missing binary sum')
print('bits, primes, shifts, final prime:', len(bits), len(primes), k, p)

M = prod(p for p in primes if p <= isqrt(X))
offsets = [a for a in range(1, 108) if gcd(a, h) == 1]
attempts, largest = 0, 0
N, r = divmod(X, h)
for j in range(1, N + 1):
    for a in offsets:
        attempts += 1
        if gcd(j*h+a, M) == 1:
            largest = max(largest, a)
            break
    else:
        raise ArithmeticError(('missing prime', j))
print('rows, remainder, offsets, largest, attempts:', N, r, len(offsets), largest, attempts)

