"""Verify the pinned M24 permutation model and the code/Fourier data of Golay.md."""
from collections import Counter, deque
from itertools import combinations
from math import prod

if not __debug__:
    raise RuntimeError("Please leave assertions enabled.")

# CFSG/Blueprint/NativeSporadic.lean, def M24, revision a41915e0.
I = tuple(range(24))


def make(*cycles):
    h = list(I)
    for cyc in cycles:
        for x, y in zip(cyc, cyc[1:]+cyc[:1]):
            assert h[x] == x
            h[x] = y
    assert sorted(h) == list(I)
    return tuple(h)


a = make((0, 3), (1, 6), (2, 16), (4, 12), (5, 8), (7, 14), (9, 18), (10, 17),
         (11, 20), (13, 15), (19, 23), (21, 22))
b = make((0, 3, 5), (1, 20, 13), (2, 8, 14), (4, 17, 9), (12, 16, 15), (18, 23, 22))


def compose(f, g):
    return tuple(f[y] for y in g)


def inverse(g):
    h = list(I)
    for i, j in enumerate(g):
        h[j] = i
    return tuple(h)


def stabilizers(S):
    data = []
    for i in I:
        if not S:
            break
        trans = {i: I}
        todo = deque([i])
        while todo:
            x = todo.popleft()
            for s in S:
                y = s[x]
                if y not in trans:
                    trans[y] = compose(s, trans[x])
                    todo.append(y)
        inv = {y: inverse(h) for y, h in trans.items()}
        S = {compose(inv[s[x]], compose(s, h)) for x, h in trans.items() for s in S} - {I}
        assert all(g[j] == j for g in S for j in range(i+1))
        data.append((len(trans), len(S)))
    assert not S
    return data


data = stabilizers({a, b})
assert data == [(24, 8), (23, 146), (22, 2862), (21, 959), (20, 47), (16, 2), (3, 0)]
assert prod(n for n, _ in data) == 244823040 == 759 * 16 * 20160
print("Pinned action. Orbit and next-generator counts", data)


def octads(seed):
    seen = {seed}
    todo = deque([seed])
    while todo:
        x = todo.popleft()
        for s in (a, b):
            y = tuple(sorted(s[i] for i in x))
            if y not in seen:
                if len(seen) >= 759:
                    return set()
                seen.add(y)
                todo.append(y)
    return seen


seed = (0, 1, 2, 3, 4, 10, 16, 23)
sets = octads(seed)
assert len(sets) == 759
assert not octads(seed[:-1] + (22,))  # altered block


def bits(seq):
    return sum(1 << i for i in seq)


octs = {bits(x) for x in sets}
one = bits(I)
basis = [one]
span = {0, one}
for v in sorted(octs):
    if v not in span:
        basis.append(v)
        span.update({v ^ u for u in span})
assert len(basis) == 12
assert Counter(v.bit_count() for v in span) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
assert all((v & w).bit_count() % 2 == 0 for v in basis for w in basis)
assert all(bits(s[i] for i in I if v >> i & 1) in span for v in basis for s in (a, b))
assert any(bits(1-i if i < 2 else i for i in I if v >> i & 1) not in span for v in basis)
print("Octad orbit and [24,12,8] self-dual code OK. Altered block and coordinate swap rejected")


# Eleven coordinates of the quotient by the constant codeword.
def word(w):
    v = 0
    for i, r in enumerate(basis[1:]):
        if w >> i & 1:
            v ^= r
    return v


J = range(2048)
O = {x for x in J if word(x).bit_count() in (8, 16)}
assert len(O) == 759
count = Counter(x ^ y for x in O for y in O)
assert all(count[x] == (759 if not x else 310 if x in O else 264) for x in J)


def fourier(S):
    vals = [int(i in S) for i in J]
    for i in range(11):
        d = 1 << i
        for j in J:
            if not j & d:
                x, y = vals[j], vals[j+d]
                vals[j], vals[j+d] = x+y, x-y
    return vals


chars = fourier(O)
assert Counter(chars) == {759: 1, 55: 276, -9: 1771}
T = {i for i in J if chars[i] == 55}
F = fourier(T)
assert all(F[x] == (276 if x == 0 else 20 if x in O else -12) for x in J)
labels = [sum(((r >> i) & 1) << j for j, r in enumerate(basis[1:])) for i in I]
pairs = {labels[i] ^ labels[j]: {i, j} for i, j in combinations(I, 2)}
assert set(pairs) == T
assert all(((x ^ y) in T) == bool(pairs[x] & pairs[y]) for x, y in combinations(T, 2))
print("759 and 276 Fourier spectra and all triangular graph incidences OK")
