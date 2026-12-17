"""Integer and rational checks for (AA1)-(AA12) and (X1)-(X8).

No external input. This checks constants and finite implications only.
"""
from fractions import Fraction as F
from itertools import product

indices = range(5)


def p(n):
    return F(2)**n


def edge(x, y):
    return frozenset([x, y])


def rot(word, shift):
    return word[shift:] + word[:shift]


def walks():
    out = []
    for j, steps in product(indices, product((-1, 1), repeat=6)):
        w = [j]
        for d in steps:
            w.append((w[-1]+d) % 5)
        if w.pop() == j:
            assert sum(steps) == 0
            assert all(w[k] != w[(k+3) % 6] for k in range(6))
            out.append(tuple(w))
    assert len(set(out)) == len(out) == 100
    return out


def parity(w):
    marked = [j for j in range(6) if w[j] in (1, 2)]
    assert len(marked) == 3
    values = {(j+w[j]-1) % 2 for j in marked}
    assert len(values) == 1
    return values.pop()


def angular():
    cycle = {edge(i, (i+1) % 5) for i in indices}
    for bits in product((0, 1), repeat=5):
        high = {i for i in indices if bits[i]}
        if not any(a <= high for a in cycle):
            assert any(high <= {j, (j+2) % 5} for j in indices)
    good = []
    for w in walks():
        opposite = {edge(w[k], w[k+3]) for k in range(3)}
        if (opposite & cycle) <= {edge(0, 1), edge(2, 3)}:
            good.append(w)
    seeds = ["010101", "232323", "123432", "401210"]
    assert set(good) == {rot(tuple(map(int, s)), j) for s in seeds for j in range(6)}
    assert len(good) == 16
    for w in good:
        assert sum(edge(w[k], w[k-1]) == edge(1, 2) for k in range(6)) == 2*w.count(4)
        assert parity(w) != parity(rot(w, 1))
    for w, z in product(good, repeat=2):
        if parity(w) != parity(z):
            contact = any(edge(a, b) == edge(1, 2) for a, b in zip(w, z))
            adjacent = any(w[k] in (z[k-1], z[(k+1) % 6]) for k in range(6))
            assert contact or adjacent
    diagonals = [{j, (j+2) % 5} for j in indices]
    for i in indices:
        remaining = [{j for j in indices} - diagonals[l] - diagonals[(l+1) % 5]
                     for l in [i, (i+1) % 5]]
        assert remaining == [{(i+4) % 5}, {i}]
        assert [d for d in diagonals if not d & set.union(*remaining)] == [
            {(i+1) % 5, (i+3) % 5}]
    print("100 words, 16 retained, 256 parity comparisons, 5 forced diagonals")


def angles_and_radii():
    # v' = 2^-26 w, K' >= 2^128 (v')^-16.
    assert p(-32)+18*p(-10) < p(-5)
    assert 32*p(-26) + 2*p(-30-128-26) + 4*p(-32) < p(-10)
    assert p(-30) < F(1, 100)
    assert 2*p(-30-256) < F(1, 4)  # 2d/(v')^3
    assert 16*2*p(-12) < 1
    assert p(-20)+4*p(-128) < 1
    assert 5*p(-36) < 1
    print("AA1-AA12 displacement, angle, inverse and Jacobian inequalities")


def packing():
    # lambda/beta, theta/(a beta^6), r/(a^3 beta^21).
    lam, theta, r = p(-5), p(-100), p(-380)
    assert 3*r < F(1, 4)
    assert 48 < 7**2 and 12 < 4**2 and 7+4 <= 16
    assert 2*(2+4) <= 16
    # beta powers are 3-1 and 21-1-18 in the two terms of X7.
    assert 32*p(-50)/lam <= p(-40)
    assert 16*3*r/(lam*theta**3) <= p(-69)
    assert 3*(p(-40)+p(-69)) < p(-32)
    assert p(26)*4/lam**2 / (F(1, 4)-p(26-32)) < p(41)
    assert 5*p(41) < p(44)
    assert F(13, 16)-F(1, 32)-2*lam > F(1, 2)
    assert 1-F(1, 8)-F(1, 32) > F(13, 16)
    print("X1-X8 cutoff, two-pole, packing and finite net inequalities")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    angular()
    angles_and_radii()
    packing()
