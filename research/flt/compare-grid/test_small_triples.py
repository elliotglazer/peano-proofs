"""Finite diagnostic for WR-01. Universal claims are proved separately."""
from math import gcd


def score(n):
    # Product P_1^40 P_2^36 P_3^26 P_4^19 P_*^15 for one nonzero term.
    value = 1
    p = 2
    while p*p <= n:
        m = 0
        while n % p == 0:
            n //= p
            m += 1
        if m % p:
            value *= p**([0, 40, 36, 26, 19][m] if m <= 4 else 15)
        p += 1
    if n > 1:
        value *= n**40
    return value


def test(limit, null_score=False):
    values = [1]*(limit+1)
    if not null_score:
        for n in range(2, limit+1):
            values[n] = score(n)
    closest = [None, None]
    counts = [0,0]
    for c in range(2,limit+1):
        left0 = c**10
        u0 = 2*c*c
        for a in range(1,c//2+1):
            if gcd(a,c) != 1:
                continue
            b = c-a
            v = 9*a*b
            unbalanced = u0 > v
            left, right = left0, values[a]*values[b]*values[c]
            if unbalanced:
                left *= v**55
                right *= u0**55
            if left >= right:
                raise ValueError((a,b,c))
            j = int(unbalanced)
            counts[j] += 1
            if closest[j] is None or right*closest[j][0] < left*closest[j][1]:
                closest[j] = (left, right, a, b, c)
    print("verified the denominator-cleared inequality for 2 <= C <=",limit)
    for j in [0,1]:
        print(("balanced", "unbalanced")[j],counts[j],
              "smallest ratio RHS/LHS at", closest[j][2:])


if __name__ == "__main__":
    if score(2**2*3**3*5**5) != 1 or score(2**3*3**4*7**6) != 2**26*3**19*7**15:
        raise ValueError("bad multiplicity table")
    try:
        test(10, null_score=True)
    except ValueError as exc:
        if exc.args != ((1,1,2),):
            raise
        print("rejected null multiplicity weights at", exc.args[0])
    else:
        raise ValueError("null-score negative test")
    test(4000)

