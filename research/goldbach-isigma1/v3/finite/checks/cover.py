"""Two sieves and a binary sum check, Python 3.8 or later."""
from math import gcd, isqrt

def primes(h, limit):
    a = bytearray([1]) * ((limit-1)//h + 1)
    a[0] = 0
    for d in range(3, isqrt(limit)+1, 2):
        if gcd(h, d) == 1:
            b = (d*d-2)//h+1
            i = b+(-pow(h, -1, d)-b) % d
            if i < len(a):
                a[i::d] = bytes(1+(len(a)-1-i)//d)
    return a

def check(H=30030, X=2**32-1, B=10**6):
    a = primes(2, B)
    S = int(a[::-1].translate(bytes.maketrans(b'\0\1',b'01')), 2)
    missing = (1 << (B//2))-4  # 4 = 2+2 is separate
    steps = 0
    for j,bit in enumerate(a):
        if bit:
            steps += 1
            missing &= ~(S << j)
            if not missing:
                break
    if missing:
        raise ValueError("binary sum missing")
    b = primes(H,X-4)
    chain = [3]+[1+i*H for i,t in enumerate(b) if t]
    gap = max(q-p for p,q in zip(chain,chain[1:]))
    if gap+2 > B or X-chain[-1] > B:
        raise ValueError("gap in interval cover")
    print(len(a), sum(a), steps, 2*j+1)
    print(len(b), sum(b), chain[1], chain[-1], gap, X-chain[-1])

if __name__ == "__main__":
    check()
