"""Check the two single and four double quaternion exclusions at the R4 twin calls."""
import ast
from collections import defaultdict
import os
import re
import subprocess
import sys

from check_q16 import PIN, closure, inspect, src

R = 'CGT/PushingUpLit/SolKNA/R4/'


def binary(n):
    """Act on pairs of binary vectors by upper triangular and shear generators."""
    generators = []

    def add(*entries):
        perm = []
        for v in range(1 << (2*n)):
            w = v
            for i, j in entries:
                w ^= ((v >> j) & 1) << i
            perm.append(w)
        generators.append(bytes(perm))

    for i in range(n):
        if n == 3:
            add((i, n+i))
        for j in range(i+1, n):
            add((i, j), (n+j, n+i))
            add((i, n+j), (j, n+i))
    return generators


def perms(s, n, count):
    result = []
    for m in re.finditer(r'#\[([0-9,\s]+)\]', s):
        a = tuple(map(int, re.findall(r'\d+', m[1])))
        if len(a) == n:
            result.append(a)
        if len(result) == count:
            return result
    raise ValueError('Incomplete permutation list')


def times(x, y):
    return tuple(x[i] for i in y)


def marked(label):
    s = src(R + 'TwinLeafQ16' + label + 'Data')
    n = int(re.search(r'\bn := (\d+)', s)[1])
    assert 'qOrd := 256' in s
    keys = ast.literal_eval(re.search(r'qKeys := (\[.*\])', s)[1])
    words = ast.literal_eval(re.search(r'qW := #(\[.*\])', s)[1])
    if label == 'J2':
        u = src('LocalAnalysis/ComponentClassification/J2CoverAutData')
        pg = perms(u.split('def sylowStrong :', 1)[1], n, 3)
    elif label == 'M22':
        pg = perms(s, n, 4)
    elif label == 'L34':
        path = 'Certificates/Data/CFSGNative/PSL3Four/Certificate.lean'
        u = subprocess.check_output(
            ['git', '-C', sys.argv[1], 'show', f'{PIN}:{path}'],
            env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'},
        ).decode('utf-8')
        assert 'gTabs : Array Tab := #[g₁T, g₂T, g₃T, g₄T, g₅T, g₆T]' in u
        pg = perms(u, n, 6)
    else:
        assert label == 'J3' and n == 6156
        path = 'CFSG/Sporadic/SmallOddCore/J3Cent.txt'
        data = subprocess.check_output(
            ['git', '-C', sys.argv[1], 'show', f'{PIN}:{path}'],
            env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'},
        )
        pg = [tuple(int(data[4*i:4*i+4], 16) for i in range(k*n, (k+1)*n))
              for k in range(1, 9)]

    one = tuple(range(n))
    assert all(tuple(sorted(g)) == one for g in pg)
    generators = []
    for word in words:
        x = one
        for letter in word:
            assert 0 <= letter < len(pg)
            x = times(x, pg[letter])
        generators.append(x)

    def key(x):
        return tuple(x[i] for i in keys)

    rows, ids = [one], {key(one): 0}
    for x in rows:
        for g in generators:
            y = times(x, g)
            k = key(y)
            if k not in ids:
                ids[k] = len(rows)
                rows.append(y)
                assert len(rows) <= 256
            assert rows[ids[k]] == y
    assert len(rows) == 256
    return [[ids[tuple(x[y[i]] for i in keys)] for y in rows] for x in rows]


def central_product():
    def q(x, y):
        i, j = x % 8, x // 8
        k, l = y % 8, y // 8
        return (i + (-1)**j*k + 4*j*l) % 8 + 8*(j ^ l)

    def product(g, h):
        x, y = q(g % 16, h % 16), q(g // 16, h // 16)
        return (x ^ (y & 4)) + 16*(y & ~4)

    elts = [x for x in range(256) if x & 64 == 0]
    ids = {x: i for i, x in enumerate(elts)}
    return [[ids[product(g, h)] for h in elts] for g in elts]


def check_double(t):
    n = len(t)
    sq = [t[i][i] for i in range(n)]
    fourth = [sq[s] for s in sq]
    pairs = defaultdict(list)
    for i, z in enumerate(fourth):
        if z and sq[z] == 0:
            for j in range(n):
                if sq[j] == z and t[t[i][j]][i] == j:
                    pairs[z].append((i, j))
    singles = sum(map(len, pairs.values()))
    for ps in pairs.values():
        for i, j in ps:
            for k, l in ps:
                if (t[i][k] == t[k][i] and t[j][k] == t[k][j] and
                        t[i][l] == t[l][i] and t[j][l] == t[l][j]):
                    return n, singles, True
    return n, singles, False


def main():
    for name, n, size in [('Sp6(2)', 3, 512), ('Omega8+(2)', 4, 4096)]:
        result = inspect(closure(binary(n), size))
        assert result[-1] == 0
        print(name, *result)

    ctrl = check_double(central_product())
    assert ctrl[-1]
    print('Q16 central product control', *ctrl)
    names = ['J2', 'M22', 'L34']
    if '--lean-only' not in sys.argv[2:]:
        names.append('J3')
    else:
        print('Skipping J3Cent.txt in Lean-only mode')
    for name in names:
        result = check_double(marked(name))
        assert not result[-1]
        print(name, *result)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use assertions for this check.')
    main()
