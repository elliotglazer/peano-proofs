"""Small exact checks for the regressive truth rule. No claim of quantitative verification."""
from itertools import combinations, product
from math import isqrt


def fourth(x):
    return isqrt(isqrt(x))


def length(x):
    return x.bit_length() - 1


def differing(v, w, cap):
    return min(length(v ^ w), cap) if v != w else cap + 1


def prefix(x, v, w):
    cap = fourth(x)
    return differing(v, w, cap), differing(length(v), length(w), cap)


def prefixes(x, tail):
    return {prefix(x, a, b) for a, b in combinations(tail, 2)}


def check_clipping():
    count = 0
    for a, b, c in combinations(range(80), 3):
        for cap in range(1, 8):
            tests = {differing(i, j, cap) for i, j in ((a, b), (a, c), (b, c))}
            if len(tests) == 1:
                assert tests == {cap}
            count += 1
    print("highest differing bit triples", count)
    # Equal lengths fool the test at the first minimum alone.
    x, y = 2**12, 2**48
    tail = [y + j * 256 for j in range(4)]
    assert prefixes(x, tail) == {(8, 9)}
    assert tail[1] < 2 ** (2**fourth(x))
    assert len(prefixes(y, tail[1:])) >= 2
    print("equal lengths at first minimum", sorted(prefixes(x, tail)),
          "rejected at second", sorted(prefixes(y, tail[1:])))
    # A nearby pair with different lengths defeats a value-only test.
    other = [2**j for j in (48, 64, 80, 96)]
    assert {p[0] for p in prefixes(x, other)} == {8}
    assert other[1] < 2 ** (2**fourth(x))
    assert len(prefixes(x, other)) >= 2
    print("value coordinate alone insufficient", sorted(prefixes(x, other)))
    # The lower estimates at the first four binary lengths advance by doubling.
    for b in (16, 17, 32, 512, 2**40):
        for j in range(64*b, 64*b+4):
            # Avoid expanding 2^(2B+4) for large B. Bound B(j+1)+2 by another copy.
            assert (b*(j+1)+2).bit_length() <= 2*b+4
            assert j//4 >= 2*b+5
            # The linear term increases by 4B at the next step.
            assert 4*b <= b*(j+1)
        t = 2*b+min(512, b)+8
        assert 4*t+2+min(512, b)+3 < 20*b+100
        # Upper bound for log2 of the formula and closure count.
        assert (8*b+32).bit_length() + 1 <= 2**min(b+2, 30)
    for h in range(4, 10000):
        assert h*(h+2)**2 <= h**4
    print("spacing and tail budget controls passed")


def check_interpretation():
    # x<2, with a1=2 and a2=4. This is a negative control for omitting closure.
    a1, a2, a3, a4 = (2, 4, 8, 10)
    proposition = lambda x: x < a1
    assert all(proposition(x) for x in range(a1))
    assert not all(proposition(x) for x in range(a2))
    print("closure detects failure of generalization at a2")
    # A(x) = exists z, z=x. A(x) stable below a1, universal stable, A(6) unstable.
    A = lambda x, y: any(z == x for z in range(y))
    cuts = [a2, a3, a4]
    assert all(A(x, y) for y in cuts for x in range(a1))
    assert all(all(A(x, z) for x in range(y)) for y, z in combinations(cuts, 2))
    assert not A(6, a2) and A(6, a3)
    print("instance bit necessary for universal instantiation at term value 6")
    # Check all truth tables T(i,k) at two later ranges k, i<a2+1.
    # A is stipulated stable below a1. Generalization uses both closure ranges.
    tested = stable = lifted = 0
    for bits in product(range(2), repeat=2*(a2+1)):
        row, later = bits[:a2+1], bits[a2+1:]
        tested += 1
        if row[:a1] != later[:a1]:
            continue
        stable += 1
        if not all(row[:a1]):
            continue
        if all(later[:a1]) != all(later[:a2]):
            continue
        assert all(later[:a2])
        lifted += 1
    print("validity tables", tested, "stable on the old range", stable,
          "base valid and closure stable", lifted)
    assert (tested, stable, lifted) == (1024, 256, 16)
    # Fixed-tail induction at every binary table on the interval.
    cases = 0
    for n in range(1, 13):
        for T in product(range(2), repeat=n+1):
            antecedent = T[0] and all(not T[i] or T[i+1] for i in range(n))
            assert not antecedent or all(T[:n])
            cases += 1
    print("fixed-tail induction cases", cases)


def check_words():
    # Bounded formula P(u,n). Cross-check by direct masks versus integer differences.
    answers = []
    for n in range(1, 4):
        m = n*(n+1)//2
        positions = [(i, j) for i in range(n) for j in range(i+1)]
        assert [i*(i+1)//2+j for i, j in positions] == list(range(m))
        edges = {(x, y) for x in range(2**m) for y in range(2**m)
                 if any(all((y >> k & 1)-(x >> k & 1) == ((mask >> i & 1)*(mask >> j & 1))
                            for k, (i, j) in enumerate(positions))
                        for mask in range(1, 2**n))}
        from_masks = set()
        for mask in range(1, 2**n):
            square = sum(1 << k for k, (i, j) in enumerate(positions)
                         if mask >> i & mask >> j & 1)
            for x in range(2**m):
                if not (x & square):
                    from_masks.add((x, x | square))
        assert edges == from_masks
        if n <= 2:
            avoiding = 0
            for family in range(2**(2**m)):
                values = [0]
                for x in range(2**m):
                    values.append(values[-1]+(family >> x & 1))
                code = sum(v << (k*(m+1)) for k, v in enumerate(values))
                assert code < 2**((m+1)*(2**m+1))
                assert all((code >> (k*(m+1))) % 2**(m+1) == v
                           for k, v in enumerate(values))
                if not any((family >> x) & (family >> y) & 1 for x, y in edges):
                    avoiding = max(avoiding, values[-1])
            assert avoiding == 2**(m-1)
        answers.append((n, len(edges)))
    print("symmetric word edges by dimension", answers)
    assert answers == [(1, 1), (2, 9), (3, 121)]


if __name__ == "__main__":
    check_clipping()
    check_interpretation()
    check_words()

