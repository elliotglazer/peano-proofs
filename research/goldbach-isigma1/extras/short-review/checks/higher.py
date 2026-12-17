"""TG-SR07. Exact one-sided arithmetic for the 16384-bit lemma."""
from math import gcd, isqrt, prod

def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))

def cover():
    W = 15120
    B = 16 * W
    H = 240240
    X = 2 ** 28 - 1
    assert (isqrt(16383), isqrt(B), isqrt(X)) == (127, 491, 16383)
    primes = [i for i in range(3, 16384, 2) if prime(i)]
    assert len(primes) == 1899
    small = [i for i in primes if i <= 491]
    shift = [i for i in small if i <= 173]
    assert (len(small), len(shift)) == (93, 39)
    A, M = prod(small), prod(primes)
    assert M < 2 ** (14 * 1899)
    # Explicit sums and trial division independent of the bit shifts.
    assert set(range(6, W + 1, 2)) <= {x + y for x in primes for y in shift}
    D = [i for i in range(1, 594) if gcd(i, W) == 1]
    assert len(D) == 136
    orders = []
    tests = turns = 0
    for i in range(1, 16):
        left = set(range(i*W + 2, (i+1)*W + 1, 2))
        for d in D:
            p = i * W - d
            tests += 1
            assert 491 < p < B and prime(p) == (gcd(p,A) == 1)
            if not prime(p):
                continue
            turns += 1
            left.difference_update(p + q for q in primes)
            if not left:
                orders.append(d)
                break
        assert not left
    assert orders == [527,389,521,391,431,481,451,319,509,503,541,593,557,503,517]
    assert (tests, turns) == (1660, 628)
    D = [i for i in range(1, 104) if gcd(i,H) == 1]
    assert len(D) == 22 and X == H*1117 + 87375
    anchor = [3]
    for i in range(1, 1118):
        for d in D:
            p = i*H + d
            tests += 1
            assert 16383 < p < X and prime(p) == (gcd(p,M) == 1)
            if prime(p):
                anchor.append(p)
                break
        assert len(anchor) == i + 1
    assert all(0 < y-x <= B-2 for x,y in zip(anchor, anchor[1:]))
    assert 4 <= X-anchor[-1] <= B and tests == 5652
    print("cover", tests, turns, M.bit_length(), "max gap", max(y-x for x,y in zip(anchor,anchor[1:])), "remainder", X-anchor[-1])

cover()
