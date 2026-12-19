"""Finite arithmetic tests for SC, LSg, RP, TT and RW. No external data files."""
from math import factorial, comb
from sys import argv


def check(b):
    if not b:
        raise ValueError("arithmetic check failed")


def val(n):
    check(n > 0)
    return (n & -n).bit_length() - 1


def a(n):
    return factorial(n) // 2


def involutions(n):
    return sum(comb(n, 4*j) * factorial(4*j) // (4**j * factorial(2*j))
               for j in range(n//4+1))


# Literal input positions 0..25, as in Table L. At 19,20,24,25 use just
# the common 4089470473293004800 diagram subgroup lower bound.
large = 4089470473293004800
orders = [7920, 95040, 443520, 10200960, 244823040, 175560, 604800,
          50232960, 86775571046077562880, 44352000, 898128000,
          4030387200, 145926144000, 448345497600, 460815505920,
          4157776806543360000, 42305421312000, 495766656000,
          64561751654400, large, large, 273030912000000,
          51765179004000000, 90745943887872000, large, large]


def interval(n, m, count):
    check(len(orders) == 26 and large > a(m))
    return [(i, 2**val(o)) for i, o in enumerate(orders)
            if o % a(n) == 0 and count*a(n) <= o <= a(m)]


def check_window():
    for n, expected in enumerate([[(2,128), (6,128)], []], 8):
        survivors = interval(n, n+2, 1)
        check(survivors == expected)
        print("singleton", n, survivors)
    for n, count, bound, allowed in [
            (8, 316, 37, [(3,128), (9,512)]),
            (9, 1324, 12, [(10,128)]), (10, 5356, 4, []),
            (11, 18316, 1, [(13,8192), (17,1024)])]:
        check(involutions(n) == count)
        check(a(n+4) // (a(n)*count) == bound)
        survivors = interval(n, n+4, count)
        check(survivors == allowed)
        if n < 11:
            check(all(part < 1024 for i, part in survivors))
        else:
            check(2*count-8*232 == 34776 > a(15)//a(11))
            check(count < a(15)//a(11))
        print("plane", n, count, bound, survivors)
    check(105*comb(12,8) == 51975 > a(16)//a(12))
    check(105*comb(11,8) < a(15)//a(11))
    check(4**6 * 15 * 63 * 255 == 987033600 > a(12))
    g2 = [q**6 * (q**6-1) * (q**2-1) for q in (4,5,7)]
    check(g2 == [251596800,5859000000,664376138496])
    check(all(n > a(12) and n % 81 for n in g2[:2]))
    check(g2[2] > a(14) and 8**12 > a(14) > 7**12)
    print("G2 at 4,5,7", g2)


def check_transfer():
    for k in range(3, 33):
        for l in [4*k, 4*k+1]:
            for j in range(l//2+1):
                b = j + val(factorial(j)) + val(factorial(l-2*j)) - 1
                check(2*b >= 2*(3*k-2) > 1+val(factorial(l+2)))
        for sign_cost in [0, 1, 2]:
            if sign_cost == 2 and k % 2:
                continue
            target = 1+k+val(factorial(k))-(sign_cost == 2)
            for i in range(k//2+1):
                for j in range(k//2+1):
                    extra = sum(val(factorial(k-2*s))+val(factorial(s)) for s in (i,j))
                    lower = 2*k+extra-sign_cost+(i == j and sign_cost < 2)
                    check(lower > target)
    check(2*3-1 == 1+3+val(factorial(3)))
    print("LSg and TT factorial comparisons at k=3..32")
    print("negative controls ok: threshold 11, single orbit, q=7, missing swap at k=3")


if __name__ == "__main__":
    check(len(argv) == 1)
    check_window()
    check_transfer()
