"""TG-W02. The eight finite sums, by integer trial division.
Run python3 -I -B bands.py. No external inputs.
"""
from math import isqrt

bounds = (32,128,625,1024,2048,4096,16384,65536)
low = (476,140,160,49,68,69,138,137)
unit = 10**6


def totient_if_squarefree(q):
    left, phi = q, q
    for p in range(2,isqrt(q)+1):
        if left%p:
            continue
        left //= p
        if left%p == 0:
            return 0
        phi = (phi//p)*(p-1)
    if left>1:
        phi = (phi//left)*(left-1)
    return phi


def main():
    last = 0
    print("first last squarefree millionths")
    for q,floor100 in zip(bounds,low):
        count, a = 0,0
        for k in range(last+1,q+1):
            ph = totient_if_squarefree(k)
            if ph:
                if 6*ph<k:
                    raise ValueError("totient",k)
                count += 1
                a += unit//ph
        print(last+1,q,count,a)
        if 100*a < unit*floor100:
            raise ValueError("band",q)
        last = q


if __name__ == '__main__':
    main()

