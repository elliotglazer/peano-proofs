"""The three quotient covers with a sparse final progression. Python 3.8+."""
from math import isqrt


def progression(h, size):
    # The surviving indices i have 1+h*i prime.  Here h is a power of two.
    sieve = bytearray(b'\1') * size
    sieve[0] = 0
    for d in range(3, isqrt(1+h*(size-1))+1, 2):
        lo = (d*d+h-2)//h
        i = lo + (-pow(h, -1, d)-lo) % d
        if i < size:
            sieve[i::d] = bytes(1+(size-1-i)//d)
    return sieve


def witness(h, i):
    # Return 0 for rejection.  For every accepted entry the positive witness
    # and the short divisor test prove primality of 1+h*i.
    if i < 1:
        return 0
    p = 1+h*i
    for d in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if p > d and p % d == 0:
            return 0
    for a in (2, 3, 5, 7, 11, 13, 17, 19):
        b = pow(a, p//2, p)
        if b == p-1:
            if all(p % d for d in range(1+h, isqrt(p)+1, h)):
                return a
            return 0
        if b not in (0, 1):
            return 0
    return 0


def check(h, start, blocks):
    W, C = 1 << 21, 1 << 13
    odds = progression(2, 64*h)
    k = max(odds[j::h//2].index(1) for j in range(h//2))
    del odds
    A = progression(h, W+C)
    S = int(A[::-1].translate(bytes.maketrans(b'\0\1', b'01')), 2)
    shifts = probes = last = 0
    for b in range(blocks):
        missing = (1 << W) - (1 << (start if b == 0 else 0))
        for c in range(C):
            probes += 1
            if (witness(h, b*W-c) if b else A[c]):
                missing &= ~(S >> c if b else S << c)
                shifts += 1
                if not missing:
                    break
        if missing:
            raise ValueError((h, b, missing.bit_length()))
        last = max(c, last)
    lo, hi = h*(start+k)+3, h*blocks*W+1
    print(h, k, blocks, shifts, last, probes, lo, hi, flush=True)
    return lo, hi


def main():
    reached = 7
    for h, start, blocks in [(2, 2, 1), (1024, 2048, 1), (131072, 2048, 481)]:
        lo, hi = check(h, start, blocks)
        if lo > reached+2:
            raise ValueError("gap")
        reached = max(reached, hi)
    if reached < 132_216_273_240_065:
        raise ValueError("short")


if __name__ == "__main__":
    main()
