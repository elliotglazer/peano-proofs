"""Independent checks of RationalToralSignDiagram and connected sign centralizers.
Data manually transcribed from CFSG/LieType/Chevalley/RationalToralSignDiagram
D4.lean 64–80, E6.lean 139–149, E7.lean 315–335 and CFSG/Blueprint/Chevalley.lean
23–43 at a41915e. No Lean execution.
Run with Python 3, with assertions enabled. No external dependencies or inputs.
"""
import itertools


E7_WORD = (1, 3, 2, 4, 3, 1, 5, 4, 3, 2, 6, 5, 4, 3, 1)
# rows are (mask, orbit size, stabilizer order, nonempty words)
CASES = (
    ("D4", (1, 3, 2, 0), 3, 24,
     [(0, 1, 1, []), (4, 3, 4, [(2, 0, 1, 2), (2, 0, 3, 2), (2, 1, 3, 2)])]),
    ("E6", (5, 1, 4, 3, 2, 0), 2, 72,
     [(0, 1, 1, []), (20, 27, 1, []), (2, 36, 1, [])]),
    ("E7", tuple(range(7)), 2, 126,
     [(0, 1, 1, []), (1, 63, 1, []), (2, 36, 2, [E7_WORD]), (3, 28, 2, [E7_WORD])]),
)


def compose(u, v):
    return tuple(u[i] for i in v)


def inverse(u):
    v = [0] * len(u)
    for i, j in enumerate(u):
        v[j] = i
    return tuple(v)


def image(u, subset):
    return frozenset(u[i] for i in subset)


def orbit(u, i):
    cycle = set()
    while i not in cycle:
        cycle.add(i)
        i = u[i]
    return frozenset(cycle)


def closure(start, generators, act, bound):
    reached = set(start)
    queue = list(reached)
    for x in queue:
        for g in generators:
            y = act(g, x)
            if y not in reached:
                reached.add(y)
                queue.append(y)
                assert len(queue) <= bound
    return reached


def delta(v, w):
    return tuple(a-b for a, b in zip(v, w))


def verify(tag, rho, p, n, rows):
    d = len(rho)
    indices = range(d)
    edges = {(0, 2), (1, 2), (2, 3)} if tag == "D4" else (
        {(0, 2), (1, 3)} | {(i, i+1) for i in range(2, d-1)})
    simple = [tuple(int(i == j) for j in indices) for i in indices]

    def dot(v, w):
        if tag in ("G2", "F4"):
            gram = ((6, -3), (-3, 2)) if tag == "G2" else (
                (4, -2, 0, 0), (-2, 4, -2, 0), (0, -2, 2, -1), (0, 0, -1, 2))
            return sum(v[i]*gram[i][j]*w[j] for i in indices for j in indices)
        return 2 * sum(a*b for a, b in zip(v, w)) - sum(
            v[i]*w[j] + v[j]*w[i] for i, j in edges)

    def reflect(v, w):
        c, rem = divmod(2*dot(v, w), dot(v, v))
        assert rem == 0
        return tuple(a - c*b for a, b in zip(w, v))

    roots = sorted(closure(simple, simple, reflect, n))
    number = {v: i for i, v in enumerate(roots)}
    lengths = {"G2": {2, 6}, "F4": {2, 4}}.get(tag, {2})
    assert len(roots) == n and {dot(v, v) for v in roots} == lengths
    assert all(min(v) >= 0 or max(v) <= 0 for v in roots)
    identity = tuple(range(n))
    reflections = [tuple(number[reflect(v, w)] for w in roots) for v in roots]
    generators = [reflections[number[v]] for v in simple]
    diagram = tuple(number[compose(v, inverse(rho))] for v in roots)

    def value(m, v):
        return sum(v[j] for j in indices if (m >> j) & 1) % 2

    def move(g, m):
        gi = inverse(g)
        return sum(value(m, roots[gi[number[v]]]) << i for i, v in enumerate(simple))

    def word(letters):
        a = identity
        for i in letters:
            a = compose(generators[i], a)
        return a

    if rows is None:
        # Test every sign orbit for trivial chamber stabilizer.
        unseen = set(range(2**d))
        rows = []
        while unseen:
            mask = min(unseen)
            block = closure([mask], generators, move, 2**d)
            rows.append((mask, len(block), 1, []))
            unseen -= block
    covered = set()
    for mask, size, order, words in rows:
        assert 0 <= mask < 2**d and move(diagram, mask) == mask
        transversal = {mask: identity}
        queue = [mask]
        schreier = set()
        for x in queue:
            for s in generators:
                y = move(s, x)
                product = compose(s, transversal[x])
                if y not in transversal:
                    transversal[y] = product
                    queue.append(y)
                    assert len(queue) <= 2**d
                schreier.add(compose(inverse(transversal[y]), product))
        assert len(transversal) == size and covered.isdisjoint(transversal)
        assert {move(diagram, x) for x in transversal} == set(transversal)
        covered.update(transversal)
        kernel = {j for j, v in enumerate(roots) if value(mask, v) == 0}
        pos = {j for j in kernel if sum(roots[j]) > 0}
        base = {i for i in pos if all(number.get(delta(roots[i], roots[j])) not in pos for j in pos)}
        omega = {identity} | {word(w) for w in words}
        assert len(omega) == order
        for a in omega:
            assert move(a, mask) == mask and image(a, pos) == pos
            for b in omega:
                assert compose(a, b) == compose(b, a) and compose(a, b) in omega
        # Reduce each Schreier generator using the positive kernel roots.
        for a in schreier:
            assert move(a, mask) == mask and image(a, kernel) == kernel
            while image(a, pos) != pos:
                i = next(i for i in base if a[i] not in pos)
                b = compose(a, reflections[i])
                assert len(image(a, pos) - pos) == 1 + len(image(b, pos) - pos)
                a = b
            assert a in omega

        for a in omega:
            theta = compose(a, diagram)
            assert image(theta, kernel) == kernel and image(theta, base) == base
            for i in kernel:
                o = orbit(theta, i)
                assert len(o) in (1, p)
                for j, k in itertools.combinations(o, 2):
                    assert dot(roots[j], roots[k]) == 0
                    assert compose(reflections[j], reflections[k]) == compose(reflections[k], reflections[j])
            orbit_generators = []
            for i in base:
                v = identity
                for j in sorted(orbit(theta, i)):
                    v = compose(v, reflections[j])
                assert image(v, kernel) == kernel and compose(theta, v) == compose(v, theta)
                orbit_generators.append(v)
            reached = closure(base, orbit_generators, lambda w, i: w[i], n)
            assert reached == kernel
        print(tag, mask, size, order, len(kernel), len(base), len(schreier))

    for mask in set(range(2**d)) - covered:
        assert move(diagram, mask) not in closure([mask], generators, move, 2**d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for case in CASES:
        verify(*case)
    for tag, d, n in (("G2", 2, 12), ("F4", 4, 48), ("E8", 8, 240)):
        verify(tag, tuple(range(d)), 2, n, None)
