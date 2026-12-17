#!/usr/bin/env python3
"""Finite stress tests of the projection/tail interface, d=2, exact arithmetic."""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations, product
from gram import signs, faces
from finite import canonical_lists


def parity(x):
    return bin(x).count("1") % 2


def planes(k):
    return {
        sum(b << i for i, b in enumerate(signs(v, 2)))
        for v, r in canonical_lists(k, 2) if r == 2
    }


def mask_to_values(k):
    return [sum(1 << i for i, b in enumerate(faces(k, 2)) if b & x == b)
            for x in range(1 << k)]


def prediction():
    # At fixed pair bits and ordered suffix, changing a loop cannot change
    # any later prediction. Compare to the predictions using the actual
    # radical, with all ranks obtained by literal image enumeration.
    k = 5
    full = planes(k)
    sums = {x ^ y for x in full for y in full}
    assert 0 in sums and not sums & full
    I = list(combinations(range(k), 2))
    V = mask_to_values(k)
    ranks = Counter()
    tested = 0
    rankdrop = None
    nonvanishing = None
    accuracy = Counter()
    for pair in range(1 << len(I)):
        col = [0]*k
        for j, (a, b) in enumerate(I):
            if (pair >> j) & 1:
                col[a] |= 1 << b
                col[b] |= 1 << a
        masks = [((1 << k) - (1 << j)) for j in range(k+1)]
        images = []
        for j in range(k+1):
            image = {}
            for t in range(1 << (k-j)):
                y = t << j
                z = 0
                for i in range(j, k):
                    if y & (1 << i):
                        z ^= col[i]
                image.setdefault(z & masks[j], []).append(y)
            images.append(image)
        rank = [len(d).bit_length()-1 for d in images]
        assert rank[0] <= 4 and rank == sorted(rank, reverse=True)
        predictions = []
        for j in range(k):
            ys = images[j+1].get(col[j] & masks[j+1], [0])
            predictions.append((1 << j) ^ V[ys[0]])
        counts = Counter()
        for loop in range(1 << k):
            q = loop | (pair << k)
            err = [parity(m & q) for m in predictions]
            radical = all(not parity(V[y] & q) for y in images[0][0])
            bias_numerator = sum(1-2*parity(m & q) for m in V)
            assert radical == (bias_numerator != 0)
            if q in sums:
                assert bias_numerator in (8, 16, 32)
                ranks[rank[0]] += 1
            for l in range(1, k+1):
                success = not any(err[:l])
                counts[l] += int(success)
                accuracy[l] += int(success)
                if rank[0] == rank[l]:
                    if radical:
                        assert success
                        tested += 1
                    elif not success and nonvanishing is None:
                        nonvanishing = (q, l)
                elif q in sums and not success and rankdrop is None:
                    rankdrop = (q, l)
        assert all(counts[l] == 1 << (k-l) for l in range(1, k+1))
    assert rankdrop is not None and nonvanishing is not None
    print("M9 quadratic masks", 1 << (k+len(I)), "planes", len(full),
          "sums", sorted(ranks.items()), "valid tests", tested)
    print("M9 fair loops", sorted(accuracy.items()),
          "missing rank", rankdrop, "missing radical", nonvanishing)


def twist():
    # A perfect label pairing on the unmarked indices. Exactly the characters
    # on those labels lift along each marked column. Repeat each label twice.
    k = 2
    H = tuple(range(1 << k))
    u = H + H
    relations = [v for v in range(1 << len(u))
                 if all(not parity(sum(parity(x & h) << j for j, x in enumerate(u)) & v)
                        for h in H)]
    good = {c for c in range(1 << len(u)) if all(not parity(c & v) for v in relations)}
    assert good == {sum(parity(x & h) << j for j, x in enumerate(u)) for h in H}
    assert 1 not in good
    # For characters on Z/3, exact cancellation means the three root counts agree.
    # Noncharacters can introduce a new mean or kill one, hence pair constraints matter.
    # Here bad single-site phases are produced by an extra independent alphabet Z/3.
    m = 3
    means = Counter()
    for b in range(m):
        for sign in (-1, 1):
            counts = Counter((sign*x*x+b*x) % m for x in range(m))
            assert len(set(counts[i] for i in range(m))) > 1
            counts2 = Counter((sign*x*x+b*x+sign*y) % m
                              for x, y in product(range(m), repeat=2))
            assert all(counts2[i] == m for i in range(m))
            means[tuple(counts[i] for i in range(m))] += 1
    # Deliberately nonexchangeable marked column cancels the extra phase.
    counts3 = Counter((x*x+y-y) % m for x, y in product(range(m), repeat=2))
    assert len(set(counts3[i] for i in range(m))) > 1
    print("M10 lifted columns", sorted(good), "relations", len(relations),
          "character twists", sum(means.values()), "bad column", [counts3[i] for i in range(m)])


def constants():
    a = R(81, 250)
    u = 1 - 2*a
    v = 1 - u*u
    p = R(52, 1000)
    q = R(66, 1000)
    assert R(6)+R(2,3)-3*v/5 <= R(25,4)
    assert 2*u - (1+u)*R(2,5) > 0
    assert R(69,100)*R(12,125) > q
    lower = 2*u*p/(1+u)-p*p/(4*q*(1+u)**2)
    gain = R(213,10000)
    assert min(lower,R(11,200)*R(2,5)) > gain
    count = a*a+a*(1-a)*(-R(1,2)+gain)
    assert count == R(1292112,10**10) and count > R(1,10000)
    print("M11 lower", lower, "margin", lower-gain, "count", count)


if __name__ == "__main__":
    prediction()
    twist()
    constants()
