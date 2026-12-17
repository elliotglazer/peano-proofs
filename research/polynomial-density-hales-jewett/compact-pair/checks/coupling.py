"""CP-C4. Exact finite controls for sampled matching data."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

if not __debug__:
    raise SystemExit("requires assertions")


def retained_endpoint(n):
    # Retain full graph and first endpoint, average over second endpoint.
    # TV = E|degree/(n-1)-1/2|. Retaining both endpoints costs TV=1/2.
    f = sum(comb(n-1, d)*abs(2*d-n+1) for d in range(n))
    tv = Fraction(f, 2*(n-1)*(1 << (n-1)))
    assert 4*(n-1)*tv*tv <= 1
    return tv


def convolution(states, increments, p):
    result = Counter()
    for state, old in states.items():
        for inc, count in increments.items():
            result[tuple((x+y) % p for x, y in zip(state, inc))] += old*count
    return result


def tv(states, retained, space_size):
    marg = Counter()
    for entry, count in states.items():
        marg[entry[:retained]] += count
    overlap = sum(min(space_size*count, marg[entry[:retained]]) for entry, count in states.items())
    return 1-Fraction(overlap, space_size*sum(states.values()))


def binary(n):
    # Four groups, retain tags xor of the bits in each group, and the two
    # matched dot products. Four other dot products are the replaced entries.
    edges = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]
    increments = Counter(x+tuple(x[i]*x[j] for i, j in edges) for x in product(range(2), repeat=4))
    state = Counter({(0,)*10: 1})
    for _ in range(n):
        state = convolution(state, increments, 2)
    assert sum(state.values()) == 1 << (4*n)
    # Fault injection: report an additional nonlinear tag D_02 itself.
    wrong = Counter({entry[:6]+(entry[6],)+entry[6:]: c for entry, c in state.items()})
    assert tv(wrong, 7, 16) >= Fraction(1, 2)
    return tv(state, 6, 16)


def odd(n):
    # Two groups of 2n candidates each. Within each group the form pairs
    # consecutive candidates. Retain both linear sums and the matched entry.
    increments = Counter((x+y, u+v, x*u+y*v, 2*x*y, 2*u*v)
                         for x, y, u, v in product(range(2), repeat=4))
    state = Counter({(0,)*5: 1})
    for _ in range(n):
        state = convolution(state, increments, 3)
    assert sum(state.values()) == 1 << (4*n)
    return tv(state, 3, 9)


if __name__ == "__main__":
    for title, problem, sizes in (
            ("full graph plus one endpoint", retained_endpoint, (5, 21, 81)),
            ("F2 free four entries with six tags", binary, (1, 5, 12)),
            ("F3 free diagonal with three tags", odd, (1, 8, 20))):
        errors = [problem(k) for k in sizes]
        assert errors[0] > errors[1] > errors[2] > 0
        print("CP-C4", title, "sizes", *sizes, "TV", *(str(x) for x in errors))
    print("Invalid retention of both endpoints gives TV 1/2; nonlinear D_02 tag gives TV at least 1/2")

