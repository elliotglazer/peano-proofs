"""Direct recognition at the literal signed row 5, Part VI, Chapter 16.

Run with Python 3.10+ and pass the catalogue words.json as the only argument.
All matrices act on columns. Matrix entries are ordinary integers modulo 11.
"""
from hashlib import sha256
import json
from pathlib import Path
import sys

DIGEST = '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198'
R = range(7)
I = tuple(bytes(int(i == j) for j in R) for i in R)
D = tuple(bytes(int(i == j) * (1 if i in (1, 2, 4) else 10) for j in R)
          for i in R)
C = tuple(I[(i-1) % 7] for i in R)
T = tuple(I[4*i % 7] for i in R)
B = [9, 1, 1, 3, 1, 3, 3]
Y = tuple(bytes(B[(i+j) % 7] for j in R) for i in R)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def reject(test, *args):
    try:
        test(*args)
    except ValueError:
        return
    raise AssertionError('invalid data accepted')


def dot(r, s):
    return (r[0]*s[0]+r[1]*s[1]+r[2]*s[2]+r[3]*s[3]
            +r[4]*s[4]+r[5]*s[5]+r[6]*s[6]) % 11


def mul(x, y):
    cols = list(zip(*y))
    return tuple(bytes(dot(r, s) for s in cols) for r in x)


def product(seq):
    out = I
    for y in seq:
        out = mul(out, y)
    return out


def perm_inverse(x):
    y = tuple(map(bytes, zip(*x)))
    require(mul(x, y) == I and mul(y, x) == I, 'permutation inverse')
    return y


def word_test(a, b, words):
    letters = (a, a, b, mul(b, b))
    require(a != I and b != I and mul(a, b) != mul(b, a), 'pair')
    require(len(words) == 5, 'word count')
    for j, word in enumerate(words):
        require(word and all(type(v) is int and 0 <= v < 4 for v in word),
                'letter')
        require(product(letters[v] for v in word) == I, 'word '+str(j))


def orbit(seed, moves, bound):
    # Repeat complete sweeps by following the queue, including newly added rows.
    rows = [seed]
    index = {seed: 0}
    for x in rows:
        for f in moves:
            z = f(x)
            if z not in index:
                require(len(rows) < bound, 'orbit bound')
                index[z] = len(rows)
                rows.append(z)
    return rows, index


def closure(gens, bound):
    return orbit(I, [lambda x, u=g: mul(x, u) for g in gens], bound)


def conjugates(x, g):
    return mul(mul(perm_inverse(g), x), g)


def commuting(g):
    return all(g[i][j] == 0 or D[i][i] == D[j][j] for i in R for j in R)


def central_factor(rows, i, j):
    x, y = rows[i], rows[j]
    require(commuting(x) and commuting(y), 'outside centralizer')
    require(mul(x, x) == I and product([y]*3) == I, 'orders')
    f, loc = closure((x, y), 60)
    require(len(f) == 60 and D not in loc, 'factor size or intersection')
    unseen = set(f)
    lens = []
    while unseen:
        z = next(u for u in f if u in unseen)
        cl, _ = orbit(z, [lambda h: product([x, h, x]),
                          lambda h: product([y, y, h, y])], 60)
        require(set(cl) <= unseen, 'class partition')
        lens.append(len(cl))
        unseen.difference_update(cl)
    require(sorted(lens) == [1, 12, 12, 15, 20], 'class sizes')
    return sorted(lens)


def main(file):
    raw = Path(file).read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, 'catalogue digest')
    row = json.loads(raw)['rows'][5]
    require(row['name'] == 'J1' and row['generators'] == 2, 'row')
    words = row['words']
    require(mul(D, D) == mul(Y, Y) == I and product([T]*3) == I, 'seeds')
    require(product([C]*7) == I and mul(T, C) == product([C, C, T]), 'rotation')
    a, b = D, product([Y, D, perm_inverse(C), T, C, D, Y])
    word_test(a, b, words)
    print('index 5 word lengths', *(len(w) for w in words))
    q, idx = closure((a, b), 175560)
    require(len(q) == 175560 and all(x in idx for x in (C, T, Y)), 'generation')
    where = tuple(idx[x] for x in (C, T, Y))
    require(where == (88363, 73475, 95613), 'matrix indices')
    print('order', len(q), 'c tau Y', *where)
    diag, _ = orbit(D, [lambda x: conjugates(x, C)], 7)
    syl, _ = closure(diag, 8)
    require(len(syl) == 8 and set(syl) == {I, *diag}, 'seven signs')
    require(all(mul(h, h) == I for h in syl), 'exponent')
    n = sum(commuting(h) for h in q)
    require(n == 120, 'centralizer size')
    print('diagonal order', len(syl), 'centralizer order', n)
    print('factor classes', *central_factor(q, 75200, 78341))
    reject(word_test, a, b, words[:2] + [[0]] + words[3:])
    reject(word_test, a, T, words)
    reject(central_factor, q, 75200, idx[C])
    reject(central_factor, q, 1, 78341)
    reject(closure, diag, 7)
    print('PASS 5 negative controls')


if __name__ == '__main__':
    require(len(sys.argv) == 2, 'expected words.json')
    main(sys.argv[1])
