"""Integral reflection calculations and literal checks of the seven-letter words."""
from hashlib import sha256
from json import loads
from pathlib import Path


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def reject(test, reason):
    try:
        test()
    except ValueError as err:
        check(str(err) == reason, 'wrong failure')
        return
    raise ValueError('negative control accepted')


def literal(row, center, arms, extra, spare):
    vertices = sorted(center + ''.join(arms))
    check(len(set(vertices)) == row['generators'] == len(vertices), 'vertices')
    edges = {''.join(sorted((a, b))) for arm in arms for a, b in zip(center + arm, arm)}
    pairs = [(a + b)*(3 if a + b in edges else 2)
             for i, a in enumerate(vertices) for b in vertices[i+1:]]
    spider = ''.join(center + arm[:2] for arm in arms)
    words = [x*2 for x in vertices] + pairs + [spider*10] + [w*9 for w in extra]
    signed = sorted([2*vertices.index(a) for a in w] for w in words)
    check(row['words'] == signed, 'signed words')
    for w in extra:
        check(len(set(w)) == len(w) == 7, 'odd length')
        check(sum(e[0] in w and e[1] in w for e in edges) == 6, 'tree')
    check(spare in vertices and spare not in extra[0] and
          all(''.join(sorted((spare, a))) not in edges for a in extra[0]), 'spare')
    return len(words), spider


letters = 'ABCDEFG'
edges = 'AB BC AD DE AF FG'.split()
unit = [tuple(int(i == j) for j in range(7)) for i in range(7)]
delta = (3, 2, 1, 2, 1, 2, 1)
word = 'ABCADEAFG'*10


def reflect(w, v):
    x = list(v)
    for a in w:
        i = letters.index(a)
        x[i] = -x[i] + sum(x[letters.index(b if a == c else c)]
                           for c, b in edges if a in (c, b))
    return tuple(x)


def read_translation(w):
    t = []
    for i, v in enumerate(unit):
        y = reflect(w, v)
        a = y[6] - v[6]
        check(y == tuple(v[j] + a*delta[j] for j in range(7)), 'translation')
        t.append(a)
    return t


def triangle(words):
    check(all(reflect(''.join(words), x) == x for x in unit), 'triangle')


def main():
    data = (Path(__file__).resolve().parents[2]/'Shared/catalogue_data/words.json').read_bytes()
    check(sha256(data).hexdigest() ==
          '49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198', 'digest')
    rows = loads(data)['rows']
    cases = [(19, 'd', ['cba', 'efgj', 'hi'], ['abcdefh'], 'j'),
             (24, 'e', ['dcba', 'fgh', 'ijk'], ['edcfghi', 'edcfijk'], 'a'),
             (25, 'a', ['bcde', 'fghi', 'jkl'], ['ajklbcf'], 'e')]
    for i, *spec in cases:
        print(i, *literal(rows[i], *spec))
        reject(lambda: literal(rows[i], *spec[:-1], spec[0]), 'spare')
    words = []
    for u in ('', 'ABAE', 'BFADG'):
        words.append(u[::-1] + word + u)
        print(u or '1', read_translation(words[-1]))
    triangle(words)
    reject(lambda: read_translation(word[:-1]), 'translation')
    reject(lambda: triangle(words[:2]), 'triangle')
    print('triangle identity, negative controls passed 5')


if __name__ == '__main__':
    main()
