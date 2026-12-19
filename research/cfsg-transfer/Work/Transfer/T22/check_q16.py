"""Check five no-Q16 assertions directly on the pinned permutations."""
from collections import defaultdict
import os
import re
import subprocess
import sys

PIN = 'a41915e0ff87cecea74bdae2913db9b498a39c90'


def src(path):
    return subprocess.check_output(
        ['git', '-C', sys.argv[1], 'show', f'{PIN}:CFSG/{path}.lean'],
        env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'},
    ).decode('utf-8')


def body(s, name):
    return s.split(' ' + name + ' :', 1)[1].split(':=', 1)[1].split('\n\n', 1)[0]


def permutation(s, name, n):
    a = list(range(n))
    used = set()
    for part in re.split(r'\s*\*\s*', body(s, name).strip()):
        m = re.fullmatch(r'List\.formPerm \[([0-9,\s]+)\]', part)
        assert m, part
        cyc = list(map(int, m[1].split(',')))
        assert len(set(cyc)) == len(cyc) and not (set(cyc) & used)
        used.update(cyc)
        for x, y in zip(cyc, cyc[1:] + cyc[:1]):
            a[x] = y
    return bytes(a)


def table(g):
    return g + bytes(range(len(g), 256))


def compose(g, h):
    return h.translate(table(g))


def closure(gens, bound):
    e = bytes(range(len(gens[0])))
    assert all(bytes(sorted(g)) == e for g in gens)
    found, queue = {e}, [e]
    gs = list(map(table, gens))
    for h in queue:
        for g in gs:
            y = h.translate(g)
            if y not in found:
                found.add(y)
                queue.append(y)
                assert len(queue) <= bound
    assert len(queue) == bound
    return queue


def inspect(group):
    e = group[0]
    roots = defaultdict(list)
    xs = []
    for x in group:
        x2 = compose(x, x)
        x4 = compose(x2, x2)
        if x2 != e and x4 == e:
            roots[x2].append(x)
        if x4 != e and compose(x4, x4) == e:
            xs.append((x, x4))
    pairs, hits = 0, 0
    for x, t in xs:
        tx = table(x)
        for y in roots[t]:
            pairs += 1
            # x y x = y is equivalent to y x = x^{-1} y.
            hits += x.translate(table(y)).translate(tx) == y
    return len(group), len(xs), pairs, hits


def mathieu():
    u = src('Sporadic/Mathieu/M11')
    yield 'M11', [permutation(u, 'm11g' + c, 11) for c in 'AB'], 7920
    v = src('Sporadic/Mathieu/M12')
    w = src('Sporadic/Schreier/MathieuOddCoreM12ModelData')
    a, b = (permutation(v, 'm12g' + c, 12) for c in 'AB')
    bp = permutation(w, 'm12bp', 12)
    swap = permutation(w, 'm12Sigma', 24)
    assert swap == bytes((i + 12) % 24 for i in range(24))
    ab = a + bytes(i + 12 for i in a)
    bb = b + bytes(i + 12 for i in bp)
    yield 'M12 extended', [ab, bb, swap], 190080


def small():
    for label, names, n, order in [('L33', ('PA', 'PB', 'sg0'), 26, 11232),
                                    ('U33', ('pa', 'pb', 'sg0'), 28, 12096)]:
        u = src(f'GH74/KGroups/{label}Inputs')
        assert '[' + ', '.join(names) + ']' in body(u, 'QA')
        yield label, [permutation(u, c, n) for c in names], order


def mul(a, b):
    x, y, s, t = a % 2, a // 2, b % 2, b // 2
    return (x*s + y*t) % 2 + 2*((x*t + y*s + y*t) % 2)


def psp():
    s = src('Fischer/Classification/PartIII/Beta/Data')
    pts = [tuple(map(int, m)) for m in re.findall(r'u4 (\d) (\d) (\d) (\d)', body(s, 'uPt'))]
    indices = list(map(int, re.findall(r'\d+', body(s, 'uTab'))))
    assert len(pts) == 45 and len(indices) == 256

    def point(v):
        return indices[sum(c * 4**i for i, c in enumerate(v))]

    def tau(i, j):
        a, b = pts[i], pts[j]
        c = 0
        for u, v in zip(a, b):
            c ^= mul(mul(u, u), v)
        return point([v ^ mul(c, u) for u, v in zip(a, b)])

    for i, p in enumerate(pts):
        assert all(point([mul(c, v) for v in p]) == i for c in range(1, 4))
    ts = [bytes(tau(i, j) for j in range(45)) for i in range(45)]
    assert all(compose(t, t) == bytes(range(45)) for t in ts)
    u = src('LocalAnalysis/ComponentClassification/CatFactsSmallPSp43ModelData')
    assert body(u, 'x45').strip() == 'tauPerm 0'
    assert body(u, 'y45').strip() == 'tauPerm 31 * tauPerm 5 * tauPerm 36 * tauPerm 44'
    y = compose(compose(ts[31], ts[5]), compose(ts[36], ts[44]))
    yield 'PSp43', [ts[0], y, permutation(u, 'f45', 45)], 51840


def main():
    # Regular action on a^i b^j with b^2=a^4 and ba=a^-1 b.
    a = bytes((i+1) % 8 + 8*j for j in range(2) for i in range(8))
    b = bytes((4*j-i) % 8 + 8*(1-j) for j in range(2) for i in range(8))
    q = inspect(closure([a, b], 16))
    assert q == (16, 4, 40, 32)
    print('group, order, elements of order 8, pairs, hits')
    print('Q16 control', *q)
    for label, gens, bound in (*mathieu(), *small(), *psp()):
        row = inspect(closure(gens, bound))
        assert row[-1] == 0
        print(label, *row)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use assertions for this check.')
    main()
