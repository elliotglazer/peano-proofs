"""Construct one representation from the proof of Lemma 2.1.

With no arguments, run endpoint and overlap examples. Otherwise supply
odd decimal integers from 7 to 132216273240065, inclusive. Python 3.8+.
This illustration does not perform the complete finite verification.
"""
from math import isqrt
from sys import argv

W, C = 1 << 21, 1 << 13
ROWS = ((2, 2, 1, 1), (1024, 2048, 1, 20), (131072, 2048, 481, 75))


def prime(n):
    if n < 3 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def triple(n):
    if n == 7:
        return 2, 2, 3
    if n % 2:
        for h, t, blocks, k in ROWS:
            if h*(t+k)+3 <= n <= h*blocks*W+1:
                v, a = divmod(n-2, h)
                s = next(s for s in range(k+1) if prime(a+h*s))
                b, x = divmod(v-s, W)
                for c in range(C):
                    i, j = (x+c, b*W-c) if b else (x-c, c)
                    if i > 0 and prime(1+h*i) and prime(1+h*j):
                        return a+h*s, 1+h*i, 1+h*j
                raise ArithmeticError("missing representation")
    raise ValueError("odd inputs in [7,132216273240065] only")


def main():
    examples = [7, 9, 2117633, 2117635, 4194305, 4194307, 278265857, 278265859,
                2147483649, 2147483651, 131999999999999, 132000000000001,
                132216273240065]
    for n in (map(int, argv[1:]) if len(argv) > 1 else examples):
        p, q, r = triple(n)
        if p+q+r != n or not all(map(prime, (p,q,r))):
            raise ArithmeticError("bad triple")
        print(n, "=", p, "+", q, "+", r)


if __name__ == "__main__":
    main()
