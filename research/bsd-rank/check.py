"""Recheck the printed BSD rank edition, its catalogues and the exact calculations."""
import csv
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from hashlib import sha256
import io
from pathlib import Path
import re
import runpy
import sys
from unittest.mock import patch

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1] / 'releases/bsd-rank-v1.0.0'
CAT = HERE / 'inventory'


def table(f):
    with f.open(encoding='utf8', newline='') as h:
        return list(csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE))


def check(path, digest):
    assert path.is_file() and sha256(path.read_bytes()).hexdigest() == digest, path


def documents():
    papers = table(CAT / 'papers.tsv')
    paths = {r['stem']: r for r in papers}
    assert len(papers) == len(paths) == 28
    assert {p.stem for p in BOOK.glob('*.tex')} == {p.stem for p in BOOK.glob('*.pdf')} == set(paths)
    for k, row in paths.items():
        for ext in ('tex', 'pdf'):
            check(BOOK / (k + '.' + ext), row[ext + '_sha256'])
        check(HERE / 'versions/original' / (k + '.tex'), row['original_sha256'])
        check(HERE / 'versions' / row['revised_dir'] / (k + '.tex'), row['revised_sha256'])
        assert int(row['annotations']) == int(row['internal']) + int(row['web'])
    print(len(paths), 'papers and', sum(int(r['pages']) for r in papers), 'pages with matching digests.')
    return paths


def registers():
    n = 0
    for folder in [HERE, HERE/'review', HERE/'history', HERE/'further']:
        for r in table(folder/'SHA256.tsv'):
            check(folder/r['path'], r['sha256_lf'])
            n += 1
    for r in table(HERE/'review/PAPERS.tsv'):
        check(HERE/'review'/r['path'], r['sha256_lf'])
    print(n, 'records in the research and review registers.')


def references(papers):
    docs = {p.stem: p for d in (HERE/'drafts', BOOK) for p in d.glob('*.tex')}
    text = {k: re.sub(r'(?<!\\)%[^\n]*', '', p.read_text(encoding='utf8')).splitlines()
            for k, p in docs.items()}
    def at(k, i):
        assert 0 < int(i) <= len(text[k])
        return text[k][int(i) - 1]

    loc = {}
    for row in table(CAT/'locations.tsv'):
        k, i, label = (row[s] for s in ('paper', 'line', 'label'))
        assert '\\label{' + label + '}' in at(k, i)
        if k in papers:
            assert 0 < int(row['page']) <= int(papers[k]['pages'])
        else:
            assert not row['page']
        assert (k, label) not in loc
        loc[k, label] = (i, row['number'], row['page'])
    for r in table(CAT/'bibliography.tsv'):
        k, i, key = r['paper'], r['line'], r['key']
        assert '\\bibitem' in at(k, i) and '{' + key + '}' in at(k, i)
        loc[k, 'bib:' + key] = (i, '', '')
    uses = table(CAT/'uses.tsv')
    seen = Counter()
    local = Counter()
    for row in uses:
        k, i, kind, t, label, z, n, pg = (row[x] for x in
            'paper line kind target label target_line number page'.split())
        assert loc[t, label] == (z, n, pg)
        line = at(k, i)
        if kind == 'outside':
            seen[k, i, n] += 1
        elif kind == 'cross':
            assert n in line and '\\cite' in line, (k, i, label)
        else:
            assert k == t
            local[k, i, kind, label] += 1
    printed = Counter()
    rx = re.compile(r'\\(ref|eqref|autoref|[Cc]ref|cite)\*?(?:\[[^]]*\])?\{([^{}]+)\}')
    from bisect import bisect_right
    for k in papers:
        data = '\n'.join(text[k])
        pos = [m.start() for m in re.finditer('^', data, re.M)]
        for match in rx.finditer(data):
            line = str(bisect_right(pos, match.start()))
            for raw in match[2].split(','):
                label = ('bib:' if match[1] == 'cite' else '') + raw.strip()
                printed[k, line, match[1], label] += 1
    assert printed == local
    expected = Counter((k, str(i), n.strip('()')) for k in papers
                       for i, line in enumerate(text[k], 1)
                       for n in re.findall(r'\\outside\{([^}]+)\}', line))
    assert seen == expected
    print(len(uses), 'reference entries including', sum(seen.values()), 'numbered references across the volumes.')


def calculations():
    d = HERE / 'computations'
    out = io.StringIO()
    with redirect_stdout(out):
        suite = runpy.run_path(str(d/'replay.py'), run_name='__main__')
    assert out.getvalue() == (d/'EXPECTED.txt').read_text(encoding='utf8')
    print(out.getvalue(), end='')

    # Repeat one matrix row, reverse a determinant sign and omit a matching.
    solve = suite['eliminate']

    def singular(a, p):
        return solve([a[1], *a[1:]], p)

    def opposite(a, p):
        r, det = solve(a, p)
        return r, (-det) % p

    def incomplete(*args):
        it = suite['permutations'](*args)
        next(it)
        return it

    def reject(name, **bad):
        f = suite[name]
        try:
            with patch.dict(f.__globals__, bad):
                f()
        except AssertionError:
            return
        raise ValueError('Invalid test accepted by ' + name)
    reject('permutation_columns', eliminate=singular)
    reject('permutation_columns', eliminate=opposite)
    reject('matching', permutations=incomplete)
    print('Rejected a repeated row, a reversed determinant sign and an omitted permutation.')


if __name__ == '__main__':
    references(documents())
    registers()
    calculations()
