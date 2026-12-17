"""Small exact diagnostics for the MX supplement. Python 3 standard library.

All tests below are finite algebra. No test is an oracle for a theorem
about the completed pad. Do not run Python with the -O option.
"""
from fractions import Fraction
from itertools import permutations, product


def check_cold_gate(modulus, pi):
    r = range(modulus)
    delta = [(pi[v] - v) % modulus for v in r]
    for w in r:
        c_values = [(zp - delta[(w - zp) % modulus]) % modulus for zp in r]
        assert sorted(c_values) == list(r)
    for v, z in product(r, repeat=2):
        zp = (z + delta[v]) % modulus
        w = (v + zp) % modulus
        assert (w - zp) % modulus == v
        c = (zp - delta[(w - zp) % modulus]) % modulus
        assert (w, c) == ((pi[v] + z) % modulus, z)
    return modulus**2


def wrap(y, r, b):
    top, low = divmod(y, b)
    return top*b + (low - r) % b


def two_gates(y, x, n, i, *, reverse=False):
    assert n > 4*i >= 4
    m, a, b = 1 << (2*n), 1 << (n+i), 1 << (n+2*i)
    p, r = divmod(x, a)
    if reverse:
        return wrap((y - a*p) % m, r, b)
    return (wrap(y, r, b) - a*p) % m


def all_gates(n, i):
    m, a, b = 1 << (2*n), 1 << (n+i), 1 << (n+2*i)
    hits = 0
    for x, y in product(range(m), repeat=2):
        cy = (two_gates(y, x, n, i) - y + x) % m
        assert cy == b*(y % b < x % a)
        hits += int(cy != 0)
    ratio = Fraction(hits, m**2)
    assert ratio == Fraction(a-1, 2*b)
    assert ratio <= Fraction(1, 1 << i)
    return m**2, hits, ratio


def boundary_cases():
    count = 0
    for i in (1, 2, 3, 7, 21, 250):
        for n in (4*i + 1, 6*i + 2):
            m, a, b = 1 << (2*n), 1 << (n+i), 1 << (n+2*i)
            tests = (0, 1, a-1, a, a+1, b-1, b, b+1, m-a, m-1)
            for x, y in product(tests, repeat=2):
                cy = (two_gates(y, x, n, i) - y + x) % m
                assert cy == b*(y % b < x % a)
                count += 1
    return count


def main():
    if not __debug__:
        raise ValueError("run without optimization")
    cases = sum(check_cold_gate(m, pi) for m in (1, 2, 4)
                for pi in permutations(range(m)))
    print("Lem. 2 cyclic permutation/input cases", cases)
    # Dropping the extraction of the first input in the last gate.
    m, v, z = 4, 1, 1
    delta = [(-2*x) % m for x in range(m)]
    zp = (z + delta[v]) % m
    w = (v + zp) % m
    wrong = (zp - delta[w]) % m
    assert wrong == 3 != z
    print("wrong final gate returns", wrong, "expected", z)
    print("Lem. 3 exhaustive n=5 i=1 count, hits, ratio", *all_gates(5, 1))
    print("Lem. 3 further boundary cases", boundary_cases())
    actual = two_gates(0, 65, 5, 1)
    swapped = two_gates(0, 65, 5, 1, reverse=True)
    assert (actual, swapped) == (63, 959)
    print("noncommutation X=65 Y=0 low-first, high-first", actual, swapped)
    # Anchors with the common log-cardinality divided out.
    x, y, s = 1, Fraction(1, 2), Fraction(1, 4)
    left, right = min(1, y + s), max(y, s)
    direct, wrong = max(0, x-y-s), max(x, s) - max(y, s)
    assert (left, right) == (Fraction(3, 4), Fraction(1, 2))
    assert direct == Fraction(1, 4) < wrong == Fraction(1, 2)
    print("nonpure y clipped shift, join", left, right)
    print("nonpure y defect, wrong upward expression", direct, wrong)
    # The reflection g(z)=-z fixes zero. Average 0 with h(0)=2.
    def disp(z):
        return abs(z - (-z))
    assert disp(0) == 0 < disp(1) == 2
    print("projection without orbit control gives displacement", disp(0), disp(1))
    print("all listed controls passed")


if __name__ == "__main__":
    main()
