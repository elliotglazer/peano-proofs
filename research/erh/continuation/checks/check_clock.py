"""Finite diagnostics for the two clock recurrences. All matrices are 3 by 3 over Z."""

from functools import cache, reduce
from itertools import product
from math import comb, prod

ZERO = (0,) * 9
ONE = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def add(x, y, factor=1):
    return tuple(a + factor*b for a, b in zip(x, y))


def mul(x, y):
    if x == ZERO or y == ZERO:
        return ZERO
    return tuple(sum(x[3*i+k]*y[3*k+j] for k in range(3))
                 for i in range(3) for j in range(3))


def fast(x, t, gap):
    return tuple(v if t[i//3] - t[i % 3] >= gap else 0 for i, v in enumerate(x))


def direct(t, a, b):
    """Reference calculation on distinct slots. Extract the three factors in order."""
    @cache
    def factors(word):
        n = len(word)
        if not n:
            return ONE, ONE, ONE
        rem = reduce(mul, word, ONE)
        for assignment in product(range(3), repeat=n):
            if len(set(assignment)) == 1:
                continue
            blocks = (factors(tuple(x for x, j in zip(word, assignment) if j == i))[i]
                      for i in range(3))
            rem = add(rem, reduce(mul, blocks, ONE), -1)
        high = fast(rem, t, n*b)
        nonlow = fast(rem, t, n*a)
        return high, add(nonlow, high, -1), add(rem, nonlow, -1)

    @cache
    def inverse(word):
        if not word:
            return ONE
        total = ZERO
        for left in product((0, 1), repeat=len(word)):
            if any(left):
                x = tuple(v for v, i in zip(word, left) if i)
                y = tuple(v for v, i in zip(word, left) if not i)
                total = add(total, mul(factors(x)[1], inverse(y)), -1)
        return total

    return inverse


def grouped(t, a, b, letters, wrong_order=False):
    """Coefficient algorithm using count vectors. Return W and U at either cutoff."""
    @cache
    def pairs(n):
        out = []
        for r in product(*(range(i+1) for i in n)):
            s = tuple(i-j for i, j in zip(n, r))
            out.append((r, s, prod(comb(i, j) for i, j in zip(n, r))))
        return out

    @cache
    def inv_exp(r):
        word = tuple(x for x, count in zip(letters, r) for _ in range(count))
        return reduce(mul, word if wrong_order else reversed(word), ONE)

    @cache
    def F(u, n):
        if not any(n):
            return ONE
        z = ZERO
        for r, s, c in pairs(n):
            if any(r):
                z = add(z, mul(inv_exp(r), F(u, s)), -c*(-1)**sum(r))
        return fast(z, t, sum(n)*u)

    @cache
    def U(u, n):
        if not any(n):
            return ONE
        z = ZERO
        for r, s, c in pairs(n):
            if any(r):
                z = add(z, mul(F(u, r), U(u, s)), -c)
        return z

    def W(n):
        z = ZERO
        for r, s, c in pairs(n):
            z = add(z, mul(U(a, r), F(b, s)), c)
        return z

    return W, U


def test_window():
    t, a, b = (0, 1, 5), 2, 4
    S = (0, 0, 0, 1, 1, 0, 0, 0, 0)
    H = (0, 0, 0, 0, 0, 0, 1, 1, 0)
    M = add(S, H)
    check(mul(M, M), M)
    sample = ((M, S, H), ((1, -2, 3, 4, 5, 6, -1, 0, 2), H, M))
    count = 0
    for times in (t, (0, 2, 6), (7, -4, 0)):
        reference = direct(times, a, b)
        for alphabet in sample:
            W, _ = grouped(times, a, b, alphabet)
            for n in product(range(3), repeat=3):
                word = tuple(x for x, r in zip(alphabet, n) for _ in range(r))
                check(W(n), reference(word))
                count += 1
    print(f"Ordered factorization vs grouped recurrence: {count} matches")
    ref = direct(t, a, b)
    check(fast(M, t, a), H)
    check(ref((M, M)), H)
    check(ref((M, H)), H)
    check(ref((H, M)), ZERO)
    check(ref((H, H)), ZERO)
    wrong, _ = grouped(t, a, b, (M, H), wrong_order=True)
    check(wrong((1, 1)), ZERO)
    print("Window on MM and MH: H. On HM, HH and MH with wrong inverse order: 0.")


def test_identity(m, B):
    """Test the signed grouped expansion, including marking one pad per correction."""
    k, D = 4*m*B, 2*m*B
    # Scale times and cutoffs by 10 q k and subtract a common translation.
    t, a, b = (0, 10, 110), 1, 100
    M = (1, 1, -1)*3
    check(mul(M, M), M)
    _, U = grouped(t, a, b, (M,))
    pads = tuple(add(ONE, M, j+1) for j in range(B))
    letters = (M,) + tuple(add(x, M) for x in pads) + pads
    W, _ = grouped(t, a, b, letters)
    Wm = [grouped(t, a, b, letters+(fast(x, t, a),))[0] for x in pads]
    slow = keep = corr = ZERO
    groups = 0
    for i in range(k, 2*k):
        p = sum(comb(2*k-1, j)*comb(2*k-1-j, i-j)*(-1)**(i-j)
                for j in range(k, i+1))
        for h in range(i+1):
            slow = add(slow, mul(U(a, (h,)), ONE if h == i else M), p*comb(i, h))
            if h >= D:
                check(U(b, (h,)), ZERO)
                continue
            right = mul(U(b, (h,)), add(add(ZERO, ONE, -p), M, (1+(-1)**i)*p))
            for counts in product(range(2*m+1), repeat=B):
                r = sum(counts)
                c = (-1)**r*comb(i, h)*prod(comb(2*m, x) for x in counts)
                n = (i-h-D,) + tuple(2*m-x for x in counts) + counts
                if r < m:
                    keep = add(keep, mul(W(n), right), c)
                else:
                    j = next(j for j, x in enumerate(counts) if x)
                    marked = tuple(x-int(i == 1+B+j) for i, x in enumerate(n))
                    projected = Wm[j](marked+(1,))
                    check(projected, W(n))
                    corr = add(corr, mul(projected, right), c)
                groups += 1
    check(add(add(slow, keep), corr), M)
    check(corr != ZERO, True)
    print(f"m={m}, B={B}: {groups} groups, identity exact, correction[2,0]={corr[6]}")


if __name__ == "__main__":
    test_window()
    for case in ((1, 1), (1, 2), (2, 1)):
        test_identity(*case)
