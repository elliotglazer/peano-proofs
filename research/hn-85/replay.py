"""Replay the H85 estimates, case table and polynomial inequalities."""
from ast import literal_eval
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROOF = ROOT / 'proof'
PAPERS = ROOT.parents[1] / 'releases' / 'v1.46.0'


def read(path):
    return path.read_text(encoding='utf-8')


def calculate(stem):
    out = subprocess.run([sys.executable, '-E', '-B', '-X', 'utf8', stem + '.py'],
                         cwd=PROOF, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         check=True)
    return out.stdout.decode('utf-8').splitlines()


def check_sources():
    for line in read(PROOF/'SHA256SUMS').splitlines():
        digest, key = line.split('  ', 1)
        path = (PROOF/key).resolve()
        assert path.is_relative_to(PROOF)
        assert sha256(path.read_bytes()).hexdigest() == digest, key
    original = read(PROOF/'manuscript.tex')
    assert original.count(r'\centering\small') == 1
    assert original.replace(r'\centering\small', r'\centering') == read(PAPERS/'lower.tex')
    prior = read(PAPERS.parent/'v1.44.0'/'double.tex')
    for a, b, n in [(r'84\le n_6', r'85\le n_6', 2), ('$451$', '$458$', 1),
                    ('public-v1.44.0/releases/v1.44.0/lower.pdf',
                     'public-v1.46.0/releases/v1.46.0/lower.pdf', 1),
                    ('Five-colouring finite point sets with few unit distances',
                     'Five-colourings of planar point sets with few unit distances', 1)]:
        assert prior.count(a) == n
        prior = prior.replace(a, b)
    assert prior == read(PAPERS/'double.tex')
    print('Both sources matched and the upper-bound argument is unchanged.')


def record_lines(lines):
    result = Counter()
    for line in lines:
        i, rest = line.split(' ', 1)
        marking, sites, boxes, depth = rest.rsplit(' ', 3)
        pairs = literal_eval(marking)
        label = ','.join(str(x)+'-'+str(y) for x, y in pairs) or '-'
        result[len(pairs), int(i), label, int(sites), int(boxes), int(depth)] += 1
    return result


def check_geometry(lines):
    assert lines[-1].startswith('passed ')
    assert literal_eval(lines[-1][7:]) == dict(cases=307, sites=228572, boxes=397028, depth=38)
    rows = csv.DictReader(read(PROOF/'cases.tsv').splitlines(), delimiter='\t')
    table = Counter((int(r['B']), int(r['candidate']), r['marked_pairs'],
                     int(r['assignments']), int(r['boxes']), int(r['depth'])) for r in rows)
    assert len(table) == sum(table.values()) == 307
    assert record_lines(lines[:-1]) == table
    assert sum(k[3] for k in table) == 228572
    assert sum(k[4] for k in table) == 397028
    assert max(k[5] for k in table) == 38


def check_dual(lines):
    assert 'controls passed' in lines
    totals = {'triangle check': (35219, 26184, 6),
              'pair check 0 False': (461, 231, 12),
              'pair check 1 False': (8617, 4309, 13),
              'pair check 2 False': (20595, 10298, 21),
              'pair check 0 True': (1197, 599, 12)}
    for line in lines:
        if line.startswith(('triangle check', 'pair check')):
            key, _, record = line.partition(' {')
            b, t, d = totals.pop(key)
            assert literal_eval('{'+record) == dict(boxes=b, leaves=t, max_depth=d)
    assert not totals


def replay(run=calculate):
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    check_sources()
    area = run('area85')
    assert area[0].startswith('nonempty boxes 5356 ') and area[-1] == 'm >= 458'
    alt = run('area_controls')
    assert alt[0].startswith('direct boxes 527 ')
    for line in (area[1], alt[1]):
        assert 0 < Fraction(line.split()[-1]) * 457 < 5
    print('Both rational area bounds require 458 unit pairs.')
    local = run('geometry_controls')
    assert local == ['qualifying tests retained 9600 other tests rejected 14664',
                     'two admissible colours retained and third rejected 12',
                     'marking orbits and recorded totals 307']
    geo = run('geometry85')
    check_geometry(geo)
    print('307 cases, 228572 assignments and 397028 boxes agreed.')
    dual = run('dual85')
    check_dual(dual)
    print('35219 triangle boxes and 30870 pair intervals agreed.')
    assert run('table_controls') == [
        'checked 35 rows and 210 coefficients',
        'checked multiplicities on 1024 labelled graphs',
        'checked integer enclosures against rational formulas at 193 distances']
    print('210 coefficients, 1024 graphs and 193 rational substitutions checked.')
    for test, data in [(check_geometry, geo[1:]),
                       (check_geometry, geo[:1]+geo[:-2]+geo[-1:]),
                       (check_dual, [x for x in dual if not x.startswith('pair check 0 True')])]:
        try:
            test(data)
        except AssertionError:
            continue
        raise AssertionError('An altered input was accepted.')
    print('Rejected a missing case, a duplicated case and a missing far interval.')


if __name__ == '__main__':
    replay()
