"""Finite checks for the estimates in marking.tex. No external input.

The enumerations below are examples. The integral bar, stable and filtered
claims are proved in the paper and do not follow from these counts.
"""
from itertools import product
from math import comb, isqrt


def verify(condition, why):
    if not condition:
        raise ValueError(why)


def primes(lo, hi):
    return [n for n in range(lo, hi + 1) if n >= 2 and all(
        n % j for j in range(2, isqrt(n) + 1))]


def check_grading():
    # a, b, y mean z_0, X_0, X_1. Capital T means X_2.
    # k, v, h mean h_0, h_{1,{0}}, h_{1,empty}.
    # e, f, g are the three exterior letters and i,j,l their X analogues.
    q = {letter: degree for degree, labels in enumerate(
        ("uCvS", "abzykhABQRefij", "TZPgl")
    ) for letter in labels}
    core = dict(z="ua", B="Ca", A="Bu Cz", Z="Aa Bz",
                S="C", R="B Sa", Q="A Ru Sz", P="Z T Qa Rz",
                e="a", f="z ue", g="Z Ae Bf Cef")
    rest = dict(k="a b", v="u", h="z va y", i="b", j="y", l="T")
    for table, total in ((core, 23), (rest, 9)):
        terms = [(key, monomial) for key, rhs in table.items() for monomial in rhs.split()]
        verify(len(terms) == total, "grading input count")
        for key, word in terms:
            verify(q[key] == sum(q[c] for c in word), "weight grading")
    # The uniform bound uses only the highest index and the negative subset.
    # This sequence fixes the seed and the generator independent of Python's RNG.
    count, state = 0, 1

    def draw(n):
        nonlocal state
        state = (48271 * state) % 2147483647
        return state % n

    for height in range(1, 9):
        for _ in range(1000):
            delta = [0] * (height + 1)
            length = draw(50)
            for _ in range(length):
                j = 1 + draw(height)
                mask = draw(1 << j)
                delta[j] += 1
                for i in range(j):
                    delta[i] -= (mask >> i) & 1
            bound = sum(2 ** (i-1) * max(delta[i], 0) for i in range(1, height+1))
            verify(length <= bound and -delta[0] <= bound, "non-scalar count")
            count += 1
    return count


def orbit_minimum(p, slots, sign):
    """Minimum total degree, using the multiplier and transposition tests.

    Each block has degree 2i+epsilon and exponent i+epsilon. Two admissible
    exponents suffice here; higher exponents cost more than the best
    unrestricted repeat. Repetitions are allowed if degree and sign agree.
    """
    verify(p in primes(3, p) and 0 < slots < p and sign in (0, 1), "orbit data")
    infinity = 10**8
    best = [0] + [infinity] * slots
    for i in range(2 * p):
        for epsilon in (0, 1):
            degree = 2 * i + epsilon
            if not degree or (i + epsilon) % (p - 1) != sign * ((p - 1) // 2):
                continue
            order = range(1, slots + 1) if epsilon == sign else range(slots, 0, -1)
            for n in order:
                best[n] = min(best[n], best[n-1] + degree)
    return best[slots]


def check_orbits():
    n = 0
    for p in primes(3, 127):
        for slots in range(1, min(p, 32)):
            verify(orbit_minimum(p, slots, 0) == 2 * slots * (p-1) - 1, "even mark")
            verify(orbit_minimum(p, slots, 1) == slots * (p-2), "odd orbit")
            n += 1
    verify(n == 768, "orbit sample size")
    for p, m in product((3, 5, 7), range(1, 251)):
        k = 1
        while m % (k * p) == 0:
            k *= p
        verify(comb(m, k) % p == (m // k) % p != 0, "block index")
    return n


def check_simple():
    total = multiple = 0
    for p in primes(7, 31):
        for x, y, z in product(range(-2, 3), repeat=3):
            if p <= 6 + max(x, 0) + max(y, 0) + 3 * max(z, 0):
                continue
            for m in range(p+z+1):
                for j in range(m+y+1):
                    k = m+j+x
                    if k < p:
                        continue
                    verify(0 < m < p*p and k < p*p, "simple arity")
                    verify(2*m+j < 4*p-6, "simple inequality")
                    total += 1
                    multiple += int(m % p == 0)
    verify((total, multiple) == (118406, 10335), "simple count")
    return total, multiple


def check_signed():
    total = many = improved = 0
    for p in primes(11, 53):
        for level in range(1, 9):
            for x, y, z in product(range(-1, 2), repeat=3):
                if p <= 4*level + 8 + max(x, 0) + max(y, 0) + 2*max(z, 0):
                    continue
                # Skip the C equivalences and the vanishing odd arities.
                for m in range(p, level*p+z+1, p):
                    for base in range(0, m+y+1, p):
                        for residue in (0, 1):
                            j = base + residue
                            k = m+j+x
                            if j > m+y or k < p:
                                continue
                            verify(max(k, m, j) < p*p, "signed arity")
                            even = 2*p-3 + 2*(m//p)*(p-1)-1 - 2*m-j
                            signed = even + (j//p)*(p-2)
                            verify(signed >= 2*p-5-4*level > 0, "signed inequality")
                            total += 1
                            many += int(j >= p)
                            improved += int(even <= 0)
    verify((total, many, improved) == (32088, 22960, 14736), "signed count")
    return total, many, improved


def check_mixed():
    # Counts of C, S, u, A and B in the target of the even marking map.
    # A,B,u have normalized degree -1. Terms with other letters are
    # omitted, so this tests the extremal B_1,B_2 and nonpositive shifts.
    n = 0
    for p in (3, 5, 7, 11, 13, 17):
        blocks = range(min(5, p))
        for c, s, u, a, b in product(blocks, repeat=5):
            if c+s+a+b >= p:
                continue
            for r, t, v in product((0, 1), repeat=3):
                B1, B2 = p*u+r, p*(c+s+a+b)+t+v
                bound = 2*p-7-2*(B1//p+B2//p)
                odd_loss = 2*(s+u+a+b)+r+t+v
                actual = 2*p-3 - odd_loss - (2*c+1 if c else 0)
                verify(actual >= bound, "mixed gap")
                n += 1
    return n


def controls():
    for bad in ((2, 1, 0), (9, 2, 1), (3, 3, 1), (5, 0, 0), (7, 2, 2)):
        try:
            orbit_minimum(*bad)
        except ValueError as error:
            verify(str(error) == "orbit data", "wrong rejection")
        else:
            raise ValueError("inadmissible orbit accepted")
    # Duplicating the lowest odd unshifted block gives a spurious bound.
    verify(orbit_minimum(5, 2, 0) != 2*(2*5-3), "missing transposition sign")
    # A mark of size one can have nonunit index.
    verify(comb(9, 1) % 3 == 0, "bad transfer control")


if __name__ == "__main__":
    controls()
    print("32 homogeneous terms, generated words:", check_grading())
    print("750 block indices, orbit pairs:", check_orbits())
    print("simple window (total, p divides m):", *check_simple())
    print("signed window (total, j >= p, requires odd gap):", *check_signed())
    print("mixed inequalities:", check_mixed())
    print("5 invalid orbit inputs rejected, 2 counterchecks passed")
