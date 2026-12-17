"""Elementary integer check for the three residue covers. Python 3.8+."""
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


def cover(h, start, blocks):
    W, C = 1 << 18, 1 << 13
    # A prime in each odd residue modulo h
    odds = progression(2, 64*h)
    k = max(odds[j::h//2].index(1) for j in range(h//2))
    del odds
    # Two primes congruent to 1 modulo h
    A = progression(h, blocks*W)
    S = int(A[:W+C][::-1].translate(bytes.maketrans(b'\0\1', b'01')), 2)
    shifts = 0
    for b in range(blocks):
        missing = (1 << W) - (1 << (start if b == 0 else 0))
        for c in range(C):
            if A[b*W-c if b else c]:
                missing &= ~(S >> c if b else S << c)
                shifts += 1
                if not missing:
                    break
        if missing:
            raise ValueError((h, b, missing.bit_length()))
    lo, hi = h*(start+k)+3, h*blocks*W+1
    print(h, k, blocks, shifts, lo, hi, flush=True)
    return lo, hi


def main():
    reached = 7   # 2+2+3
    for args in [(2, 2, 5), (1024, 2048, 9), (1048576, 2048, 481)]:
        lo, hi = cover(*args)
        if lo > reached+2:
            raise ValueError("gap")
        reached = max(reached, hi)
    if reached < 132_000_000_000_000:
        raise ValueError("short")


if __name__ == "__main__":
    main()

