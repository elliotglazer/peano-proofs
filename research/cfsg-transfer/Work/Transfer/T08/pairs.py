"""Check the two displacement tables at a41915e. Run with a local git object store."""
import os
import re
import subprocess
import sys

REV = 'a41915e0ff87cecea74bdae2913db9b498a39c90'
CC = 'CFSG/LocalAnalysis/ComponentClassification/'


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def source(name):
    # Only read file contents. Nothing from the object store is executed.
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1')
    spec = REV + ':' + CC + name + '.lean'
    return subprocess.check_output(
        ['git', '-C', sys.argv[1], 'cat-file', 'blob', spec],
        env=env, encoding='utf-8')


def literal(src, name):
    m = re.search(r'\bdef ' + name + r'\s*:[^=]+:=\s*(?:packNat\s*)?'
                  r'\[([\d,\s\[\]]+)\]', src)
    require(m, 'missing ' + name)
    return list(map(int, re.findall(r'\d+', m[1])))


def rows(flat, n):
    require(len(flat) % n == 0, 'ragged')
    return [flat[i:i+n] for i in range(0, len(flat), n)]


def mathieu():
    s = source('M12CoverModelsSylowData')

    def packed(name, width, size):
        u = 0
        for digit in literal(s, name):
            require(digit < 10**90, name)
            u = u * 10**90 + digit
        require(u.bit_length() <= width*size, 'overflow')
        return [(u >> (i*width)) % (1 << width) for i in range(size)]

    d = rows(packed('dTable', 4, 64*12), 12)
    mul = rows(packed('mTable', 6, 64*64), 64)
    f = rows(packed('fTable', 1, 64*64), 64)
    require(len(set(map(tuple, d))) == 64, 'repeated permutation')
    for x, r in enumerate(d):
        require(sorted(r) == list(range(12)), 'permutation')
        for y, t in enumerate(d):
            require(d[mul[x][y]] == [r[v] for v in t], 'product')
        if x and mul[x][x] == 0:
            require(sum(i == j for i, j in enumerate(r)) == 4*(1-f[x][x]),
                    'diagonal')
    return mul, f


def hall_janko():
    s = source('J2CoverModelsData')
    par, gen, left = literal(s, 'parT'), literal(s, 'genT'), rows(literal(s, 'lT'), 128)
    require((len(par), len(gen), len(left)) == (128, 128, 3), 'dimensions')
    mul = [list(range(128))]
    for x in range(1, 128):
        require(par[x] < x and gen[x] < 3, 'tree')
        mul.append([left[gen[x]][b] for b in mul[par[x]]])
    s = source('J2CoverModelsTables')
    chunk = s.split('def fRows : Array Nat := natsOf')[1].split('"')[1]
    masks = list(map(int, re.findall(r'\d+', chunk)))
    require(len(masks) == 128 and max(masks) < 2**128, 'cocycle masks')
    return mul, [[(m >> y) & 1 for y in range(128)] for m in masks]


def check(n, mul, f, a, b):
    elements = list(range(n))
    require(mul[0] == elements, 'identity')
    for x in elements:
        require(mul[x][0] == x and sorted(mul[x]) == elements, 'row')
        require(f[x][0] == f[0][x] == 0, 'normalization')
        for y in elements:
            xy = mul[x][y]
            for z in elements:
                yz = mul[y][z]
                require(mul[xy][z] == mul[x][yz], 'associativity')
                require(f[x][y] ^ f[xy][z] ^ f[y][z] ^ f[x][yz] == 0, 'cocycle')
    require(a and b and mul[a][a] == mul[b][b] == 0, 'involutions')
    require(mul[a][b] == mul[b][a], 'commutation')
    require((f[a][b], f[b][a]) == (0, 1), 'displacement')


if __name__ == '__main__':
    for group, n, a, b, model in [('M12', 64, 8, 20, mathieu),
                                  ('J2', 128, 2, 16, hall_janko)]:
        mul, f = model()
        check(n, mul, f, a, b)
        flipped = [row.copy() for row in f]
        flipped[a][b] ^= 1
        try:
            check(n, mul, flipped, a, b)
        except ValueError as err:
            require(str(err) == 'cocycle', 'unexpected negative test')
        else:
            raise ValueError('accepted altered cocycle')
        print(group, n**3, 'triples, pair', a, b, 'product', mul[a][b],
              'bits', f[a][b], f[b][a], 'alteration rejected')
