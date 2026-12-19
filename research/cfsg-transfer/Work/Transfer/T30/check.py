"""R1, R3 and R4 checks.  Run with Python 3 without third-party packages."""

from itertools import product


def check(test):
    if not test:
        raise ArithmeticError("comparison failed")


def f4_mul(x, y):
    # 0, 1, w, w^2 with w^2 = 1 + w
    return 1 + (x+y-2) % 3 if x*y else 0


def f4_point(x):
    pivot = next(t for t in x if t)
    return tuple(f4_mul(f4_mul(pivot, pivot), t) for t in x)


def singular_points():
    return [x for x in product(range(4), repeat=4)
            if any(x) and x == f4_point(x) and sum(bool(t) for t in x) % 2 == 0]


def unitary_perm(u, pts):
    out = []
    for v in pts:
        a = 0
        for i, j in zip(u, v):
            a ^= f4_mul(f4_mul(i, i), j)
        out.append(pts.index(f4_point([x ^ f4_mul(a, y) for x, y in zip(v, u)])))
    check(sorted(out) == list(range(45)))
    return tuple(out)


def perm_size(perms):
    identity = tuple(range(45))
    seen = {identity}
    elements = [identity]
    for g in elements:
        for s in perms:
            h = tuple(s[i] for i in g)
            if h not in seen:
                seen.add(h)
                elements.append(h)
                check(len(elements) <= 25920)
    return len(elements)


def mul3(a, b):
    return tuple(sum(a[4*i+k]*b[4*k+j] for k in range(4)) % 3
                 for i in range(4) for j in range(4))


def pm(a):
    return min(a, tuple(-t % 3 for t in a))


def check_small(corrupt=False):
    # The five representatives at indices 0, 1, 3, 9, 16 of
    # GH74/Exceptional/UnitaryFourTwoData, now in row order.
    seeds = {
        0: '0001002002001000',
        1: '0001102002011000',
        3: '1000020001102002',
        9: '1000020002101002',
        16: '0100100000010010',
    }
    if corrupt:
        seeds[0] = '1' + seeds[0][1:]
    pts = singular_points()
    check(len(pts) == 45)
    I = tuple(int(i == j) for i in range(4) for j in range(4))
    J = tuple(map(int, '0010000120000200'))
    matrices = [tuple(map(int, s)) for s in seeds.values()]
    for a in matrices:
        transpose = tuple(a[4*j+i] for i in range(4) for j in range(4))
        check(mul3(a, a) == I)
        check(mul3(mul3(transpose, J), a) == J)

    perms = [unitary_perm(pts[i], pts) for i in seeds]
    pair = {0: pm(matrices[0])}
    queue = [0]
    for i in queue:
        for a, p in zip(matrices, perms):
            k = p[i]
            b = pm(mul3(mul3(a, pair[i]), a))
            if k not in pair:
                pair[k] = b
                queue.append(k)
            check(pair[k] == b)
    check(len(pair) == len(set(pair.values())) == 45)
    check([pair[i] for i in seeds] == list(map(pm, matrices)))
    for i, a in pair.items():
        p = unitary_perm(pts[i], pts)
        for j, b in pair.items():
            check(pm(mul3(mul3(a, b), a)) == pair[p[j]])
    check(perm_size(perms) == 25920)
    print('PSp4(3), PSU4(2) | 45 points, 2025 conjugations, 25920 permutations')


def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det([r[:j] + r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]) if x)


def check_roots(corrupt=False):
    for tag, d, ms, count in [
        ('G2', [3, 1], [6, 3], 12),
        ('F4', [2, 2, 1, 1], [4, 12, 8, 4], 48),
        ('D4', [1]*4, [2, 4, 4, 4], 24),
        ('E6', [1]*6, [2, 4, 6, 5, 4, 3], 72),
        ('E7', [1]*7, [2, 4, 6, 5, 4, 3, 2], 126),
        ('E8', [1]*8, [2, 4, 6, 5, 4, 3, 2, 1], 240)
    ]:
        n = len(d)
        idx = range(n)
        edges = [(i, i+1) for i in range(n-1)]
        if tag[0] in 'DE':
            edges = [(0, 2), (1, 2 if tag == 'D4' else 3)] + edges[2:]
        a = [[2 if i == j else -int((min(i, j), max(i, j)) in edges)
              for j in idx] for i in idx]
        c = [row[:] for row in a]
        p = list(idx)
        if tag == 'G2':
            a[1][0] = c[1][0] = -3
            if corrupt:
                c[1][0] = -2
            p[0], p[1] = 1, 0
        elif tag == 'F4':
            a[2][1] = c[1][2] = -2
        elif tag == 'D4':
            p[0], p[3] = 3, 0
            source = [1, 3, 2, 0]
            target = [3, 0, 2, 1]
            check(all(p[source[i]] == target[p[i]] for i in idx))
        check(all(a[i][j] == c[p[j]][p[i]] for i in idx for j in idx))
        b = [[d[i]*a[i][j] for j in idx] for i in idx]
        check(all(b[i][j] == b[j][i] for i in idx for j in idx))
        check(ms == [det([r[:m] for r in b[:m]]) for m in range(1, n+1)])
        roots = [tuple(int(i == j) for i in idx) for j in idx]
        for v in roots:
            for i in idx:
                w = list(v)
                w[i] -= sum(a[i][j]*v[j] for j in idx)
                if tuple(w) not in roots:
                    roots.append(tuple(w))
                    check(len(roots) <= count)
        check(len(roots) == count)
        for v in roots:
            for i in idx:
                offsets = [w[i]-v[i] for w in roots
                           if w[:i] == v[:i] and w[i+1:] == v[i+1:]]
                if not any(v[:i] + v[i+1:]):
                    check(sorted(s+v[i] for s in offsets) == [-1, 1])
                else:
                    check(max(offsets) - min(offsets) + 1 == len(offsets))
        print(tag, '| roots', count, '| leading minors', ms)


def check_binary(corrupt=False):
    # Paired generators for GL3(2) and PSL2(7), with infinity labelled 7.
    pts = list(product(range(2), repeat=3))[1:]
    a = tuple(pts.index((x ^ y, y, z)) for x, y, z in pts)
    b = tuple(pts.index((z, x, y)) for x, y, z in pts)
    s = (7,) + tuple((-pow(i, 5, 7)) % 7 for i in range(1, 7)) + (0,)
    st = tuple(s[(i+1) % 7] for i in range(7)) + (s[7],)
    if corrupt:
        st = s
    group = [(tuple(range(7)), tuple(range(8)))]
    seen = set(group)
    for u, v in group:
        for p, q in ((a, s), (b, st)):
            g = (tuple(p[i] for i in u), tuple(q[j] for j in v))
            if g not in seen:
                seen.add(g)
                group.append(g)
                check(len(group) <= 168)
    check(len(group) == len({u for u, v in group}) ==
          len({v for u, v in group}) == 168)
    print('GL3(2), PSL2(7) | 168 pairs, both projections 168')


if __name__ == '__main__':
    check_roots()
    check_binary()
    check_small()
    for test in (check_roots, check_binary, check_small):
        try:
            test(corrupt=True)
        except ArithmeticError:
            print(test.__name__, '| negative control rejected')
        else:
            raise ArithmeticError('accepted altered data')
