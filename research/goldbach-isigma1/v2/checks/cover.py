"""Cover 7 through 2^38+1 with three short progressions. Python 3.8+."""
from math import isqrt

def progression(h):
    bits = bytearray([1])*W
    bits[0] = 0
    for d in range(3, isqrt(1+h*(W-1))+1, 2):
        lo = (d*d+h-2)//h
        start = lo+(-pow(h, -1, d)-lo) % d
        if start < W:
            bits[start::d] = bytes(1+(W-1-start)//d)
    return bits

def run():
    odds = progression(2)
    reached = 7
    for h, t in ((2, 2), (1024, 1024), (65536, 1024)):
        step = h//2
        K = max(odds[i:i+128*step:step].index(1) for i in range(step))
        A = odds if h==2 else progression(h)
        S = int(A[::-1].translate(bytes.maketrans(b'\0\1',b'01')),2)
        missing = (1 << W)-(1 << t)
        count = 0
        for c, prime in enumerate(A):
            if prime:
                missing &= ~(S << c)
                count += 1
                if not missing:
                    break
        lo, hi = h*(t+K)+3, h*W+1
        if missing or lo>reached+2:
            raise ValueError((h,missing.bit_length(),lo))
        reached = hi
        print(h,t,K,count,c,lo,hi,flush=True)
    if reached < (1<<38)+1:
        raise ValueError("insufficient coverage")

W = 1 << 22

if __name__ == "__main__":
    run()
