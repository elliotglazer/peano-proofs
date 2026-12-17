"""HJ-R7. Independent finite checks of ordered maps and signed identities.

Python 3.9+, no external packages. Face masks use least significant site first.
Patterns supply integer letters or product letters. The final identity is
tested on every basis vector of the free abelian group, via integer counters.
"""
from collections import Counter
from functools import lru_cache
from itertools import product


def require(x):
    if not x:
        raise ValueError("failed parameter identity")


def size(x):
    return bin(x).count('1')


@lru_cache(None)
def faces(n, d):
    return tuple(i for i in range(1, 2**n) if size(i) <= d)


def change(n, d, z, pattern, T):
    return tuple(pattern[size(I)-1] if I & ~T == 0 else a
                 for I, a in zip(faces(n, d), z))


def certificate(d, patterns):
    """Produce (n,g,coefficient counter). Use a fresh site for each pivot."""
    P, *tail = sorted(set(patterns), key=lambda p: p[::-1])
    if not tail:
        g = (P[0],)
        return 1, g, Counter({(g, 1): 1})
    next_patterns = []
    for Q in tail:
        for V in (P, Q):
            next_patterns.append(tuple((Q[h], V[h+1]) if h+1 < d else Q[h]
                                       for h in range(d)))
    k, common, result = certificate(d, next_patterns)

    def lift(word):
        z = dict(zip(faces(k, d), word))
        return tuple(P[0] if I == 1 else z[I >> 1] if size(I >> 1) == d
                     else z[I >> 1][I & 1] for I in faces(k+1, d))

    g = lift(common)
    answer = Counter({(g, 1): 1})
    for (word, T), c in result.items():
        minus = lift(word)
        plus = tuple(P[size(I)-1] if I & 1 and I & ~((T << 1) | 1) == 0 else x
                     for I, x in zip(faces(k+1, d), minus))
        answer[plus, T << 1] += c
        answer[minus, (T << 1) | 1] -= c
    return k+1, g, answer


def signed(d, patterns):
    n, g, coefficients = certificate(d, patterns)
    require(sum(coefficients.values()) == 1)
    A = Counter()
    bad = Counter()
    for (z, T), c in coefficients.items():
        require(0 < T < 2**n)
        for i, pattern in enumerate(patterns):
            a = change(n, d, z, pattern, T)
            A[i, a] += c
            bad[i, a] += abs(c)
    goal = {(i, g): 1 for i in range(len(patterns))}
    require({k: z for k, z in A.items() if z} == goal)
    require(dict(bad) != goal)
    print("signed degree", d, "patterns", len(patterns), "sites", n,
          "terms", len(coefficients), "tested integer coordinates", len(A))


# First letter 0 maps to 0. Two different singleton letters 1,2 map to 1.
def data(n):
    for values in product(*[range(3 if size(I) == 1 else 2) for I in faces(n, 2)]):
        yield values


def ancestor(x, source, target):
    require(1 <= size(source) <= size(target) <= 2)
    return int(x != 0) if size(source) < size(target) else x


def inner_blocks(n, m, lo=0):
    if not m:
        yield ()
        return
    for B in range(1, 2**n):
        if B % (2**lo) != 0:
            continue
        for U in inner_blocks(n, m-1, B.bit_length()):
            yield (B,)+U


def maps(n, m):
    for B in inner_blocks(n, m):
        outside = [I for I in faces(n, 2) if I & ~sum(B)]
        for z in product(*[range(3 if size(I) == 1 else 2) for I in outside]):
            yield B, dict(zip(outside, z))


def support(I, B):
    return sum(2**j for j, S in enumerate(B) if I & S)


def apply(n, P, z):
    B, ext = P
    src = dict(zip(faces(len(B), 2), z))
    return tuple(ext[I] if I in ext else
                 ancestor(src[support(I, B)], support(I, B), I)
                 for I in faces(n, 2))


def compose(n, P, R, wrong=False):
    B, outer = P
    U, inner = R
    A = tuple(sum(S for j, S in enumerate(B) if T & (1 << j)) for T in U)
    ext = {}
    for I in faces(n, 2):
        if I in outer:
            ext[I] = outer[I]
        elif I & ~sum(A):
            Q = support(I, B)
            ext[I] = 0 if wrong else ancestor(inner[Q], Q, I)
    return A, ext


def chart_test():
    right = wrong = composed = 0
    for n, j, k in ((3, 2, 0), (3, 2, 1), (4, 2, 1), (4, 3, 2)):
        for P in maps(n, j):
            for R in maps(j, k):
                Q = compose(n, P, R)
                corrupt = compose(n, P, R, True)
                require(all(a.bit_length() <= (b & -b).bit_length()-1
                            for a, b in zip(Q[0], Q[0][1:])))
                composed += 1
                for w in data(k):
                    value = apply(n, P, apply(j, R, w))
                    require(value == apply(n, Q, w))
                    wrong += (value != apply(n, corrupt, w))
                    right += 1
    require(wrong)
    print("hierarchical compositions", composed, "word evaluations", right,
          "discarded intermediate exterior rejected", wrong)


if __name__ == "__main__":
    signed(1, [(0,), (1,), (2,), (0,)])
    signed(2, [(0, 0), (1, 1), (2, 1)])
    signed(2, list(product((0, 1), repeat=2)))
    signed(3, [(0, 0, 0), (1, 0, 1)])
    chart_test()
