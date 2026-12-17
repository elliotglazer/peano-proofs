"""HGA-14. Exact annihilator and reversed-normalization checks on finite examples."""
from itertools import product
from math import lcm, prod


def test(S, Q):
    mod = S + Q
    E = lcm(*mod)
    A, B = prod(Q), prod(S)
    I = len(S)
    H = list(product(*(range(n) for n in mod)))
    O = H[0]

    def shift(x, y, t=1):
        return tuple((i + t * j) % n for i, j, n in zip(x, y, mod))

    def angle(x, y):
        # Entries of y indexed by v, a, with v belonging to the dual of S.
        return sum((1 if j >= I else -1) * i * k * (E // n)
                   for j, (i, k, n) in enumerate(zip(x, y, mod))) % E

    zero = frozenset([O])
    seen, stack = {zero}, [zero]
    while stack:
        U = stack.pop()
        for b in H:
            if b not in U:
                V = frozenset(shift(u, b, t) for u in U for t in range(E))
                if V not in seen:
                    seen.add(V)
                    stack.append(V)

    planes = characters = controls = 0
    for U in seen:
        D = [y for y in H if all(angle(x, y) == 0 for x in U)]
        d = B // len({x[:I] for x in U})
        w = sum(x[:I] == O[:I] for x in U)
        assert len(U) * len(D) == A * B
        assert d * len(U) == w * B
        assert A // len({y[I:] for y in D}) == w
        assert sum(y[I:] == O[I:] for y in D) == d
        # A squared unit indicator is B/|U|. A surviving Fourier slot
        # has |U|^2 terms in the squared sum and denominator B^2.
        assert len(U)**2 * B * len(D) == A * B**2 * len(U)
        wrong = len(U)**2 * B * len(D) != A**3 * len(U)
        assert wrong == (A != B)
        marked = set()
        for b in H:
            if b in marked:
                continue
            P = [shift(x, b) for x in U]
            marked.update(P)
            planes += 1
            controls += wrong
            for y in H:
                kernel = {angle(x, y) for x in U}
                counts = [0] * E
                for x in P:
                    counts[(angle(x, y) - angle(b, y)) % E] += 1
                assert len(U) % len(kernel) == 0
                assert all(counts[t] * len(kernel) == len(U) * (t in kernel)
                           for t in range(E))
                assert kernel == {j * (E // len(kernel)) for j in range(len(kernel))}
                assert (len(kernel) == 1) == (y in D)
                characters += 1
    return len(seen), planes, characters, controls


if __name__ == "__main__":
    for S, Q in [((2,), (3,)), ((3,), (2,)), ((2,), (4,)), ((4,), (2,)),
                 ((2, 2), (4,)), ((3,), (2, 2)), ((2, 2), (2, 2))]:
        a, b, c, d = test(S, Q)
        print("S", S, "Q", Q, "directions", a, "affine", b, "frequencies", c,
              "wrong normalizer detected", d)
