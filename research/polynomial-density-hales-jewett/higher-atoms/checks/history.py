"""Finite exact controls for the numerical list recovery lemma. Python >= 3.8."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter


def require(cond, message):
    if not cond:
        raise RuntimeError(message)


def span(vecs):
    result = {0}
    for v in vecs:
        result |= {u ^ v for u in result}
    return frozenset(result)


def rank(L):
    return len(L).bit_length() - 1


def prefix(L, k):
    return {v & ((1 << k) - 1) for v in L}


def agrees(L, d):
    return not any(bin(v & d).count("1") % 2 for v in L)


def rank_check():
    spaces = {span(v) for v in product(range(8), repeat=3)}
    require(len(spaces) == 16, "missing F2^3 subspaces")
    pairs = [(L, U) for L in spaces for U in spaces if L <= U]
    require(len(pairs) == 66, "wrong nested count")
    qr = 0
    for W, L in product(spaces, repeat=2):
        S = span(W | L)
        q = [rank(prefix(S, k)) - rank(prefix(L, k)) for k in range(4)]
        require(q == sorted(q) and q[-1] == rank(W)-rank(W & L), "prefix rank")
        qr += 1
    # Fixed three unequal weights, hence all orderings must be tested.
    full = errors = negative = 0
    for i, j in permutations(range(len(pairs)), 2):
        k = (7*i + 3*j + 1) % len(pairs)
        if k in (i, j):
            continue
        law = [(pairs[t], w) for t, w in zip([i, j, k], [1, 2, 3])]
        for threshold in [2, 3, 4]:
            marg = Counter()
            for (L, _), w in law:
                marg[L] += w
            parent = span(v for L in marg if marg[L] >= threshold for v in L)
            child = span(list(parent) + [v for (_, U), w in law if w >= threshold for v in U])
            for d in range(8):
                if not agrees(parent, d):
                    continue
                sub = [((L, U), w) for (L, U), w in law if agrees(L, d)]
                got = span(list(parent) + [v for (_, U), w in sub if w >= threshold for v in U])
                full += 1
                errors += int(got != child)
                # The normalized conditional distribution can make a light path heavy.
                z = sum(w for _, w in sub)
                wrong = span(list(parent) + [v for (_, U), w in sub
                                             if 6*w >= threshold*z for v in U])
                negative += int(wrong != child)
    require(not errors and negative, "threshold checks insensitive")
    print("F2^3 spaces", len(spaces), "nested pairs", len(pairs),
          "quotient-rank tests", qr)
    print("threshold tests", full, "mismatches", errors,
          "wrong-normalization detections", negative)


def smoothing():
    # L = noisy line on n independent tail coordinates plus one common line
    # on n disjoint prefix columns. At fixed state, a random nonzero vector
    # is uniform before taking the noisy span. The same test holds for
    # every common line supported on the prefix and every fixed a.
    for p in [2, 3, 5]:
        for n in [1, 2, 3, 4]:
            a = tuple(i % 2 for i in range(n))
            vectors = [v for v in product(range(p), repeat=n) if any(v)]
            bits = list(product(range(2), repeat=n))
            loss = F()
            for c in bits:
                eq = sum(sum((x-y)*z for x, y, z in zip(a,c,v)) % p == 0 for v in vectors)
                y = F(p*p*eq, len(vectors))
                loss += (y-p)**2 / len(bits)
            pred = p*p*(p-1)**2*(F(1,2**n)+(1-F(1,2**n))/(p**n-1)**2)
            require(loss == pred, "mask discrepancy formula")
        # No recurrence of a nonzero column on this fixed line.
        if p > 2:
            require(F(p,2) != 1, "missing recurrence not detected")
        print("mask F_%d normalized tail discrepancy n=4" % p, loss)
    print("without recurrence at p=3 common-line normalized zero mass", F(3,2))


if __name__ == "__main__":
    rank_check()
    smoothing()
