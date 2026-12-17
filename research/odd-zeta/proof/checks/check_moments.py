"""Exact examples for OZ §§2–3. Diagnostic only, no proof uses this run."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial


def words(max_length):
    for length in range(max_length + 1):
        for letters in product("xXyY", repeat=length):
            yield "".join(letters)


def multiply_letters(word):
    """(B22 exponent, coefficients of exp(a s) in B12) by right multiplication."""
    winding, row = 0, Counter()
    for letter in word:
        sign = 1 if letter.islower() else -1
        if letter in "xX":
            winding += sign
            row = Counter({e + sign: t for e, t in row.items()})
        else:
            row[0] += sign
    return winding, row


def walk_sheets(word, modulus):
    """Read the rightmost letter first, following every lift of the base point."""
    offsets = [0] * modulus
    winding = 0
    for letter in reversed(word):
        sign = 1 if letter.islower() else -1
        if letter in "xX":
            winding += sign
        else:
            offsets[-winding % modulus] += sign
    return winding, offsets


def moment(array, n):
    return sum((-2 * j - 1) ** n * a for j, a in enumerate(array))


def conjugate(offsets, wind, u, changes):
    N = len(offsets)
    result = [0] * N
    for j, b in enumerate(offsets):
        target = ((u * (2 * j + 1) - 1) // 2) % N
        result[target] = u * b + changes[(target + u * wind) % N] - changes[target]
    return result


def check_sheets():
    count = transformed = 0
    bad = {}
    for q in range(2, 7):
        N = 2**q
        for word in words(5):
            wind, row = multiply_letters(word)
            m, offsets = walk_sheets(word, N)
            assert wind == m
            for n in (1, 2, 3, 5, 7):
                raw = sum((2 * a - 1) ** n * b for a, b in row.items())
                assert (moment(offsets, n) - raw) % N == 0
                count += 1
            for u in (1, 3, 5, N - 1):
                c = [int(j == 1) for j in range(N)]
                got = conjugate(offsets, m, u, c)
                for n in (1, 2, 3, 5, 7):
                    diagonal = u ** (n + 1) * moment(offsets, n)
                    terms = [comb(n, l) * (2 * u * m)**l * moment(c, n-l)
                             for l in range(1, n+1)]
                    value = moment(got, n)
                    assert (value - diagonal - sum(terms)) % N == 0
                    transformed += 1
                    if n == 3 and (value - diagonal - terms[0]) % N:
                        bad.setdefault("omit_higher_windings", (N, word, u, n))
                    if n == 3 and (value - diagonal + sum(terms)) % N:
                        bad.setdefault("reverse_root_change", (N, word, u, n))
    assert len(bad) == 2
    assert moment(walk_sheets("y", 8)[1], 3) % 8 != 1
    assert moment(walk_sheets("xy", 16)[1], 3) % 16 != moment(walk_sheets("yx", 16)[1], 3) % 16
    print("centered lift tests", count, "conjugation tests", transformed)
    print("negative controls (N, word, u, n)", sorted(bad.items()))
    print("negative controls wrong half-angle and reversed traversal detected")


def check_translation_group():
    for q in range(3, 8):
        N = 2**q
        a = [(j * j + 2*j + 1) % N for j in range(N)]
        b = [int(j in (0, 1)) for j in range(N)]
        assert sum(b) == 2
        assert moment(b, 1) % 4 == 0
        for n in (3, 5, 7, 9, 11, 13):
            assert (2*n*moment(b, n-1)) % 8 == 4
            for u in (1, 3, 5, N-1):
                composed = a[:]
                for j in range(N):
                    target = ((u * (2 * j + 1) - 1) // 2) % N
                    composed[target] += u*b[j]
                assert (moment(composed, n-1) - moment(a, n-1)
                        - u**n * moment(b, n-1)) % N == 0
    print("translation composition and even-weight negative control passed")


def check_logarithm():
    count = 0
    for L in range(1, 13):
        coeff = [Fraction(0)] * (L+1)
        for j in range(1, L+1):
            for r in range(j+1):
                coeff[r] += Fraction((-1)**(j-1+j-r) * comb(j, r), j)
        assert all((t * factorial(L)).denominator == 1 for t in coeff)
        for n in range(L+1):
            assert sum(t*r**n for r, t in enumerate(coeff)) == int(n == 1)
            count += 1
        for n in range(1, L):
            # (y - 1)(x - 1)^n, checked on the first nonzero moment.
            assert sum((-1)**(n-r)*comb(n, r)*(2*r-1)**n
                       for r in range(n+1)) == 2**n*factorial(n)
    print("rational log-x winding tests", count, "and first pure coordinates passed")


def check_power_count():
    count = 0
    for d in range(1, 16):
        for a, b3, b5 in product(range(d+1), repeat=3):
            if a + 3*b3 + 5*b5 > d:
                continue
            pairs = b3 + b5
            tate = a + d - pairs
            units = d - a
            assert min(pairs, tate, units) >= 0 and pairs+tate+units == 2*d
            for j3, j5 in product(range(b3+1), range(b5+1)):
                exponent = a + 3*j3 + 5*j5
                assert pairs + tate + 3*j3 + 5*j5 == d + exponent
            for u in (1, 3, 5):
                T, Z3, Z5, v3, v5 = 2, 5, 9, -7, 4
                raw = (T**a * u**tate * (u*Z3 + u*v3*T**3)**b3
                       * (u*Z5 + u*v5*T**5)**b5)
                assert raw == u**d * (T*u)**a * (Z3 + T**3*v3)**b3 * (Z5 + T**5*v5)**b5
            count += 1
    print("physical tensor and reference length tests", count)


if __name__ == "__main__":
    check_sheets()
    check_translation_group()
    check_logarithm()
    check_power_count()

