"""Finite checks for the angular estimates in the nine-colour draft.

The full argument also uses measure and geometry. This checks mask choices,
selected constants, the mixed derivative identity and tangent sign patterns.
"""
from fractions import Fraction as F
from itertools import combinations, product


def small_masks():
    for count in (1, 2):
        for xs in combinations(range(5), count):
            yield frozenset(xs)


def escapes(mask, forbidden):
    return all(mask - f for f in forbidden)


def forced(mask, forbidden):
    return frozenset(i for i in mask if any(mask-f == {i} for f in forbidden))


def mask_checks():
    tri = [{0, 1}, {1, 2}, {2, 0}]
    sq = [{0, 1}, {1, 2}, {2, 3}, {3, 0}]
    ext = sq + [{4}]
    x, d, e = frozenset({4}), frozenset({0, 2}), frozenset({1, 3})
    square_masks, binary_masks = [], []
    for mask in small_masks():
        if escapes(mask, tri):
            assert any(mask-f <= {3, 4} for f in tri)
        if escapes(mask, sq):
            state = x if 4 in mask else mask
            assert state in (x, d, e) and state <= forced(mask, sq)
            square_masks.append(mask)
        if escapes(mask, ext):
            assert len(mask) == 2 and forced(mask, ext) == mask
            binary_masks.append(mask)
            part = d if mask & d else e
            assert mask <= part | x
    assert len(square_masks) == 7 and len(binary_masks) == 6
    for a, b in product(binary_masks, repeat=2):
        if bool(a & d) == bool(b & d):
            assert a & b
    patterns = {d: (1, -1, -1, 1), e: (1, 1, -1, -1)}
    sides = (-1, 1)
    for diag, pattern in patterns.items():
        for signs in product(sides, repeat=4):
            remaining = []
            for sign in sides:
                removed = set().union(*(f for f, t in zip(sq, signs) if t != sign))
                remaining.append(diag-removed)
            good = signs in (pattern, tuple(-v for v in pattern))
            assert all(remaining) == good
            if not good:
                continue
            for omit in range(4):
                allowed = []
                for sign in sides:
                    removed = set().union(*(f for j, (f, t) in enumerate(zip(sq, signs))
                                            if t != sign and j != omit))
                    allowed.append(set(range(5))-removed)
                assert any(pair == {4, i} for pair in allowed for i in diag)


def scalar_checks():
    # Z8-Z11 and the erasure count in Z13
    assert 24*F(1, 2**20)+14*F(1, 2**16) < 1
    assert 16*F(1, 2**16)+7*F(1, 2**20) < F(1, 1000)
    assert 2*F(1, 2**16)+F(5, 1000) < F(1, 100)
    assert 3*(1+200) < 1000
    # Z14-Z15, uniformly for all possible return lengths
    assert F(1, 14*2**20)-4*F(1, 2**60) > 2*F(1, 2**35)
    assert (6*F(1, 2**80)+12*F(1, 2**60)+2*F(1, 2**70)
            +6*F(1, 2**80)) < F(1, 2**35)
    assert 1000*F(1, 2**20)+F(1, 2**20) < F(1, 4)
    # Z16-Z20. Here pi <= 4 and the image rectangle has area measure
    # at least (1/2)*(l/4)^2*(3l/32)/(4*pi).
    assert 4*F(1, 2**20)*8*4 < F(1, 2)
    assert F(3, 2*16*32*16) > F(1, 2**16)
    assert 2*32*4*(16*F(1, 2**50)+F(1, 2**120))*2**24 < 1
    # Z21-Z22. D0+(v-u/2)^2 = (3/4)*(1-u^2).
    lo, hi = F(49, 100), F(51, 100)
    lower = F(3, 4)-2*hi**2+lo**2
    upper = F(3, 4)-2*lo**2+hi**2
    assert 0 < lower < upper and upper**3 <= F(9, 16) <= 16*lower**3
    assert (hi-lo/2)**2 <= 4*(1-hi**2)**2*lower
    for u, v in product([lo, hi, F(1, 2)], repeat=2):
        D0 = F(3, 4)-u*u-v*v+u*v
        assert D0 + (v-u/2)**2 == F(3, 4)*(1-u*u)
    # Z23-Z24, integration costs and the final area comparison
    assert 2*2*16*2 <= 2**8
    assert 4*4*2**10 <= 2**14
    assert F(1, 8*10) > F(1, 2**10)
    assert 2**14*(2**14)**2 <= 2**44
    assert 2**50*F(1, 2**120) < F(1, 8*2**12*2**20)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('run these assertions without -O')
    mask_checks()
    scalar_checks()
    print("Angular mask, tangent sign and scalar checks passed.")
