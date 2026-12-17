"""Verify all odd n from 7 through 132,000,000,000,000 by three residue covers.
Only integer arithmetic.  Python 3.8+.  Optional certificate writer for replay.
"""
from math import isqrt

LIMIT = 132_000_000_000_000
W = 1 << 18
C = 1 << 13
LAYERS = ((2, 2, 5), (1 << 10, 2048, 9), (1 << 20, 2048, 481))


def need(test):
    if not test:
        raise ValueError("incomplete or invalid cover")


def representatives(h):
    # Bit j in the byte table denotes 2*j+1.  Sieve the 128 lifts of each
    # odd residue.  There is no requirement to accept every prime.
    n = 64 * h
    sieve = bytearray(b'\1') * n
    sieve[0] = 0
    for d in range(3, isqrt(2*n-1)+1, 2):
        start = d*d//2
        sieve[start::d] = bytes(1 + (n-1-start)//d)
    return bytes(sieve[i::h//2].index(1) for i in range(h//2))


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


def layer(h, start, blocks, out=None):
    need(h >= 2 and h & (h-1) == 0)
    lifts = representatives(h)
    # S[i]=1 certifies 1+h*i.  Each block b>0 has anchor indices b*W-c.
    small = bytes(witness(h, i) for i in range(W+C))
    S = int(''.join('1' if a else '0' for a in reversed(small)), 2)
    if out is not None:
        out.write(lifts)
        out.write(small)
    total, largest, maxc = 0, 0, 0
    for b in range(blocks):
        missing = (1 << W) - (1 << (start if b == 0 else 0))
        count = 0
        for c in range(C):
            a = witness(h, b*W-c) if b else small[c]
            if not a:
                continue
            count += 1
            missing &= ~(S >> c if b else S << c)
            if out is not None:
                out.write(bytes([c & 255, c >> 8, a]))
            if not missing:
                break
        need(missing == 0)
        if out is not None:
            out.write(b'\0\0\0')
        total += count
        largest = max(largest, count)
        maxc = max(maxc, c)
    lo = (start+max(lifts))*h + 3
    hi = blocks*W*h + 1
    print("h", h, "max lift", max(lifts), "table", sum(map(bool, small)),
          "blocks", blocks, "anchors", total, "max per block", largest,
          "max offset", maxc, "interval", lo, hi, flush=True)
    return lo, hi


def run(out=None):
    reached = 7                         # 7 = 2 + 2 + 3
    for args in LAYERS:
        lo, hi = layer(*args, out=out)
        need(lo <= reached+2)
        reached = max(reached, hi)
    need(reached >= LIMIT)
    print("Odd integers from 7 through", reached, "covered.")


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 1:
        run()
    elif len(sys.argv) == 3 and sys.argv[1] == "--write":
        with open(sys.argv[2], "xb") as out:
            run(out)
    else:
        raise SystemExit("Usage: cover.py [--write NEW_FILE]")

