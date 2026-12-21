"""Check the planar estimates in edition 1.47. Python 3.11+."""
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
import re
import subprocess
import sys

import articles
import generate

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LO = HERE/'lower'
PREV = ROOT/'research/hn-85/proof'
BEFORE = HERE/'single/review46'
AFTER = HERE/'single/review42'


def read(path):
    return path.read_text(encoding='utf-8')


def check_pins(p, directory):
    seen = set()
    for row in read(p).splitlines():
        key, relative = row.split('  ', 1)
        loc = (directory/relative).resolve()
        assert loc.is_relative_to(ROOT) and loc not in seen
        seen.add(loc)
        assert sha256(loc.read_bytes()).hexdigest() == key, relative
    assert seen
    return len(seen)


def sources():
    pins = [(d/'SHA256SUMS', d) for d in
            (LO, LO/'moment', LO/'continuation', LO/'eighty-six', BEFORE, AFTER)]
    pins.extend([(LO/'BASE-SHA256SUMS', ROOT), (LO/'eighty-six/FROZEN-SHA256SUMS', LO/'eighty-six'),
                 (BEFORE/'INPUTS.sha256', LO), (BEFORE/'ARCHIVE.sha256', ROOT),
                 (AFTER/'INPUTS.sha256', AFTER)])
    print(sum(check_pins(*p) for p in pins), 'source and result hashes agreed.')
    articles.check()
    print('Both published articles matched the reviewed inputs and the recorded edits.')


def clean(s):
    return [x for x in s.splitlines() if not re.fullmatch(r'Python 3\.\d+\.\d+', x)]


def calculate(key, output, root=False):
    here = LO/key
    argv = [sys.executable, '-E', '-B', '-X', 'utf8', str(here)]
    if root:
        argv.append(str(ROOT))
    c = subprocess.run(argv, cwd=HERE, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       check=True)
    lines = clean(c.stdout.decode('utf8'))
    assert lines == clean(read(here.parent/output)), key
    return lines


def verify_table(rows):
    result = Counter()
    for filename, before in ((PREV/'cases.tsv', True), (LO/'cases459.tsv', False)):
        with filename.open(encoding='ascii') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                if not before or int(r['B']) < 2:
                    result[tuple(r[k] for k in
                                 ('candidate', 'marked_pairs', 'assignments', 'boxes', 'depth'))] += 1
    assert len(result) == sum(result.values()) == 307
    assert sum(int(x[2]) for x in result) == 228572
    assert sum(int(x[3]) for x in result) == 396398
    assert max(int(x[4]) for x in result) == 38
    assert Counter(tuple(x.split()) for x in rows) == result


def distance(x, y):
    # Recompute a whole squared difference in the squarefree basis.
    w = dict(x)
    for key, value in y.items():
        w[key] = w.get(key, 0) - value
    z = {}
    for a, u in w.items():
        for b, v in w.items():
            d = gcd(a, b)
            k = a*b//(d*d)
            z[k] = z.get(k, 0) + d*u*v
    return {k: c for k, c in z.items() if c}


def check_prefix(data):
    xs, points, neighbours = [], [], []
    for rec in data:
        if 'scalar' in rec:
            assert rec['scalar'] == len(xs)
            xs.append({i: Fraction(u, rec['denominator']) for i, u in rec['terms']})
        else:
            assert rec['vertex'] == len(points)
            points.append(tuple(rec['coordinates']))
            neighbours.append(rec['earlier_neighbours'])
    assert len(xs) == 31 and len(points) == 961
    assert len(set(tuple(sorted(v.items())) for v in xs)) == 31
    assert len(set(points)) == 961 and all(0 <= i < 31 for p in points for i in p)
    keys = {}
    D = [[distance(x, y) for y in xs] for x in xs]
    def code(z):
        row = tuple(sorted(z.items()))
        return keys.setdefault(row, len(keys))
    def rest(z):
        w = {k: -v for k, v in z.items()}
        w[1] = w.get(1, 0)+1
        if not w[1]:
            del w[1]
        return w
    X = [[code(z) for z in r] for r in D]
    Y = [[code(rest(z)) for z in r] for r in D]
    edges = triangles = 0
    for i, (x, y) in enumerate(points):
        expected = [j for j, (u, v) in enumerate(points[:i]) if X[x][u] == Y[y][v]]
        assert neighbours[i] == expected
        edges += len(expected)
        triangles += sum(len(set(neighbours[j]) & set(expected)) for j in expected)
    assert (edges, triangles) == (902, 48)


def reject(f):
    try:
        f()
    except AssertionError:
        return
    raise AssertionError('Altered data accepted.')


def generator():
    p = generate.parameters(259025)
    assert (p['m'], p['J']) == (2097152, 4363686772736)
    assert p['strict_order_bound'] == {'twos': 2, 'top': 4366622785540}
    assert p['H'] == {'twos': 2, 'top': 1400*2097152+1}
    for i in range(22, 65):
        for e in ((2**i-1184)//3, (2**i-1184)//3+1):
            data = generate.parameters(e)
            m = max(2**21, 3*e+1184)
            h = (m-1).bit_length()
            assert 2**(h-1) < m <= 2**h
            assert data['J'] == 2**33*(h+487)
            assert data['strict_order_bound']['top'] == data['J'] + 1400*m + 4
    rows = list(generate.prefix(259025, 961))
    check_prefix(rows)
    for i, w in enumerate(rows):
        if w.get('earlier_neighbours'):
            reject(lambda: check_prefix(rows[:i]+[dict(w, earlier_neighbours=[])]+rows[i+1:]))
            break
    else:
        raise AssertionError('No edge in prefix.')


def main():
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    sources()
    moment = calculate('eighty-six/check.py', 'checks.txt')
    assert moment[-1] == 'PASS' and '2187 weighted window tests passed.' in moment
    assert moment[-2] == 'J 4363686772736 m 2097152 h 21 inner exponent 4366622785540 < 4398046511104'
    print('2187 weighted window tests passed. Inner exponent 4366622785540 < 2^42.')
    audit = calculate('audit.py', 'audit.txt', True)
    assert 'total 307 228572 396398 38' in audit
    refined = calculate('replay.py', 'checks.txt', True)
    assert 'All 257 geometry rows agree.' in refined and 'mesh 8192 subdivision 2048 64 boxes 93588' in refined
    p = Fraction(next(x[5:] for x in refined if x.startswith('p <= ')))
    assert 0 < 458*p < 5
    old = calculate('inherited.py', 'inherited.txt', True)
    assert 'All 50 geometry rows agree. PASS' in old
    print('459 unit pairs required. 307 cases, 228572 placements and 396398 boxes agreed.')
    rows = read(BEFORE/'geometry.txt').splitlines()[1:-6]
    verify_table(rows)
    reject(lambda: verify_table(rows[:-1]))
    reject(lambda: verify_table(rows[:1]+rows[:-1]))
    print('All 307 rows also agreed with the second implementation.')
    narrow = calculate('continuation/cert.py', 'cert.txt', True)
    assert narrow[-1] == 'PASS'
    assert any(x.startswith('465 lower 34632725892877/6640000000 journal 46900/9 ') for x in narrow)
    assert Fraction(34632725892877, 6640000000) > Fraction(46900, 9)
    assert 6-464*Fraction(241, 20000) == Fraction(511, 1250)
    assert any(x.endswith(' < 241/20000 probability > 511/1250') for x in narrow)
    print('At order 85 the upper endpoint is 464. Five-pair probability exceeds 511/1250.')
    generator()
    print('31 coordinates, 961 vertices, 902 edges and 48 triangles in the prefix.')
    print('Rejected two altered case lists and an omitted neighbour.')


if __name__ == '__main__':
    main()
