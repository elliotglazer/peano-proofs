"""Finite tests of generator recovery for row and rectangle transporters."""
from collections import defaultdict
from itertools import permutations, product


def times(g, h):
    return tuple(g[i] for i in h)


def inverse(g):
    return tuple(g.index(i) for i in range(len(g)))


def even(g):
    return sum(b < a for i, a in enumerate(g) for b in g[i+1:]) % 2 == 0


def closure(n, generators):
    identity = tuple(range(n))
    known = {identity}
    pending = [identity]
    while pending:
        x = pending.pop()
        for y in generators:
            z = times(x, y)
            if z not in known:
                known.add(z)
                pending.append(z)
    return known


def product_set(xs, ys):
    return {times(x, y) for x in xs for y in ys}


def local_kernel():
    # Two reflections x -> -x and x -> 1-x in the square.
    a = (0, 3, 2, 1)
    b = (1, 0, 3, 2)
    H = closure(4, [a, b])
    derived = closure(4, {times(times(x, y), inverse(times(y, x)))
                          for x, y in product(H, repeat=2)})
    assert len(H) == 8 and len(derived) == 2
    images = {g: (g[0] % 2, int((g[1] - g[0]) % 4 == 3)) for g in H}
    for g, h in product(H, repeat=2):
        assert images[times(g, h)] == tuple(
            (x+y) % 2 for x, y in zip(images[g], images[h]))
    exact = {g for g in H if images[g] == (0, 0)}
    assert exact == derived
    # The two generator images are a basis. The integer kernel is 2 Z^2.
    assert len({images[a], images[b], (0, 0)}) == 3
    exponent_lifts = {times(a, a), times(b, b)}
    incomplete = closure(4, exponent_lifts)
    assert incomplete < exact
    full = closure(4, exponent_lifts | derived)
    assert full == exact
    print("row kernel", len(H), len(incomplete), len(full), len(exact))


def rectangle(q):
    # W = {0,1,2} and R = {3,4}. Try all 64 binary matrices.
    assert q >= 5
    all_maps = [g for g in permutations(range(q))
                if max(g[:3]) < 3 and even(g)]
    permitted = {g for g in all_maps if max(g[3:5]) < 5}
    pointwise = {g for g in all_maps if g[:3] == (0, 1, 2)}
    even_left = {g for g in permitted if even(g[:3])}
    twist = min(permitted - even_left)
    assert permitted == even_left | product_set([twist], even_left)

    def push(m, g):
        # Row i, column j moves to row g(i), column g(3+j)-3.
        return sum(((m >> (2*i+j)) & 1) << (2*g[i]+g[3+j]-3)
                   for i in range(3) for j in range(2))

    nonempty = two = missed = extended = 0
    for m in range(64):
        whole = defaultdict(set)
        pieces = [defaultdict(set), defaultdict(set)]
        for g in permitted:
            whole[push(m, g)].add(g)
        for h in even_left:
            pieces[0][push(m, h)].add(h)
            g = times(twist, h)
            pieces[1][push(m, g)].add(g)
        aut = whole[m]
        H = pieces[0][m]
        all_extensions = closure(q, aut | pointwise)
        for n in range(64):
            answer = whole[n]
            parts = [part[n] for part in pieces if part[n]]
            assert answer == set().union(*parts)
            if not answer:
                continue
            nonempty += 1
            two += int(len(parts) == 2)
            anchors = [min(part) for part in parts]
            a = anchors[0]
            for r, part in zip(anchors, parts):
                assert product_set([r], H) == part
            projected = closure(q, H | product_set([inverse(a)], anchors))
            assert projected == aut
            assert product_set([a], projected) == answer
            missed += int(product_set([a], H) != answer)
            restrictions = {g[:3] for g in answer}
            expected = {g for g in all_maps if g[:3] in restrictions}
            assert expected == product_set([a], all_extensions)
            extended += int(answer < expected)
    assert two == missed > 0
    if q > 5:
        assert extended > 0
    print("rectangle", q, len(permitted), 4096, nonempty, two, missed, extended)


if __name__ == "__main__":
    assert __debug__, "run with assertions enabled"
    local_kernel()
    for q in (5, 6, 7, 8):
        rectangle(q)
