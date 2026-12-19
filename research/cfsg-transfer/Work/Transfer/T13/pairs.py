"""Check the two small actions from Embedding §2 with rightmost map first."""

from itertools import permutations


def verify(n, a, b):
    identity = tuple(range(n))

    def multiply(x, y):
        return tuple(x[t] for t in y)

    def inverse(x):
        return tuple(x.index(t) for t in identity)

    def commutator(x, y):
        return multiply(multiply(x, y), multiply(inverse(x), inverse(y)))

    def closure(generators):
        found = {identity}
        queue = [identity]
        for x in queue:
            for y in generators:
                g = multiply(x, y)
                if g not in found:
                    found.add(g)
                    queue.append(g)
        return found

    def even(x):
        return sum(x[j] > x[k] for j in identity for k in range(j + 1, n)) % 2 == 0

    alternating = {x for x in permutations(identity) if even(x)}

    def test(group):
        fixed = [{p for p in alternating if multiply(p, x) == multiply(x, p)}
                 for x in group if x != identity]
        gamma = closure({commutator(p, q) for c in fixed for p in c for q in c})
        derived = closure({commutator(t, y) for t in group for y in gamma})
        return len(gamma), len(derived), derived == alternating

    four = closure({a, b})
    assert len(four) == 4
    positive = test(four)
    negative = test(closure({a}))
    print(n, positive, negative)
    assert positive[2] and not negative[2]


if __name__ == "__main__":
    verify(6, (1, 0, 3, 2, 5, 4), (0, 1, 4, 5, 2, 3))
    verify(5, (0, 2, 1, 3, 4), (0, 1, 2, 4, 3))
