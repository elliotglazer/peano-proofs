"""Offline checks for Corollary 18, Theorem 25 and Proposition 26. Python 3.11+."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = ROOT / 'releases/v1.40.0'
BASE = ROOT / 'releases/v1.28.0/double.tex'
NOTES = HERE / 'notes'
TEX = '9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c'
PDF = '3038d9ca8af848b53def2d68cb3e3c87886d278aae12a27782802331fbe8e7da'
FIRST = 'ceeec05f7a584f5c596c1e2b05573ef60b73f822270f7a88f7cd6522ae3b1b03'
DATA = '33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c'


def run(file, *args):
    p = subprocess.run([sys.executable, '-E', '-B', '-X', 'utf8', file, *args],
                       cwd=HERE, check=True, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    return p.stdout.decode('utf8').replace('\r\n', '\n')


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def hashes():
    covered = set()
    for row in (HERE/'SHA256SUMS').read_text('utf8').splitlines():
        h, name = row.split('  ', 1)
        path = (HERE/name).resolve()
        assert path.is_relative_to(HERE) and name not in covered and path.is_file()
        assert digest(path) == h, name
        covered.add(name)
    present = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*')
               if p.is_file() and '__pycache__' not in p.parts}
    assert covered | {'SHA256SUMS'} == present and 'SHA256SUMS' not in covered
    assert digest(PAPER/'double.pdf') == PDF and digest(PAPER/'double.tex') == TEX
    assert digest(NOTES/'coefficients.json') == DATA
    print('Matched manuscript pair, coefficient data and', len(covered), 'supplement hashes.', flush=True)


def table(path):
    source = path.read_text('utf8')
    text = source.split(r'\label{tab:orders}', 1)[1].split(r'\bottomrule', 1)[0]
    rows = {}
    for line in text.splitlines():
        if not re.match(r'^[0-9]+&', line):
            continue
        row = line.replace(r'\,', '').replace(' ', '').rstrip('\\').split('&')
        assert len(row) == 8
        for i in (0, 4):
            d, k, c, t = row[i:i+4]
            assert int(d) not in rows and c in ('D', 'C', 'T')
            rows[int(d)] = (int(k), c, int(t))
    assert set(rows) == set(range(5, 25))
    return rows


def editions():
    with TemporaryDirectory() as folder:
        temp = Path(folder)
        old = temp/'early'
        shutil.copytree(NOTES/'first-draft', old)
        run(old/'assemble.py', BASE)
        assert digest(old/'build/double.tex') == FIRST
        run(HERE/'sources/assemble.py', BASE, temp/'edition.tex')
        assert (temp/'edition.tex').read_bytes() == (PAPER/'double.tex').read_bytes()
    rows = table(PAPER/'double.tex')
    assert table(HERE/'drafts/d18-2.tex') == rows
    print('First draft and release TeX reconstructed. All 20 D18.2 rows retained.', flush=True)
    return rows


def guards():
    for name in ('profiles', 'controls', 'verify', 'recheck', 'witness', 'rates'):
        p = subprocess.run([sys.executable, '-E', '-B', '-O', '-X', 'utf8', NOTES/(name+'.py')],
                           cwd=HERE, stdin=subprocess.DEVNULL, capture_output=True)
        assert p.returncode != 0 and b'RuntimeError:' in p.stderr and b'assertions' in p.stderr
        if name == 'rates':
            continue
        old = (HERE/'drafts'/(name+'.py.txt')).read_text('utf8')
        new = (NOTES/(name+'.py')).read_text('utf8')
        new = new.replace("if not __debug__:\n    raise RuntimeError('Run with Python assertions enabled')\n", '', 1)
        if name == 'witness':
            new = new.replace('        assert recipe(d)[1].startswith(f"Chromatic number at least 2^{D-6} + 1.")\n', '', 1)
        assert old == new, name
    print('Six runs without assertions rejected. Post-review guard and test changes checked.', flush=True)


def replay(name, *args):
    content = run(NOTES/(name+'.py'), *args)
    assert content == (NOTES/(name+'.txt')).read_text('utf8'), name
    print(name, content.splitlines()[-1], flush=True)
    return content


def main():
    if not __debug__ or sys.version_info < (3, 11):
        raise RuntimeError('Python 3.11+ with assertions required')
    hashes()
    items = editions()
    guards()
    replay('rates')
    replay('controls')
    replay('witness', '--check')
    a = replay('verify')
    b = replay('recheck')
    first, second = {}, {}
    for line in a.splitlines()[1:-1]:
        d, c, k, n, t, depth, tail = line.split()
        assert 0 <= int(depth) <= 9 and int(tail) == 0 and int(d) not in first
        first[int(d)] = (int(k), c, int(t))
    assert items == first and sum(r[2] for r in items.values()) == 9608
    for line in b.splitlines()[1:-1]:
        d, k, t, depth, tail = map(int, line.split())
        assert 0 <= depth <= 12 and 0 <= tail <= 4 and d not in second
        second[d] = (k, t)
    assert second == {d: (k, t) for d, (k, c, t) in items.items()}
    for d, (k, c, t) in items.items():
        info = run(NOTES/'witness.py', str(d), '--table').splitlines()
        cap = '2^(2^(2^10000))' if d in (5, 9, 13, 15, 17, 19, 21, 23) else '2^(2^10000)'
        assert info[1] == f'Chromatic number at least {k}. Order strictly less than {cap}.'
    for d in (16, 17, 18, 19, 20, 100, 103, 1024):
        info = run(NOTES/'witness.py', str(d)).splitlines()
        assert info[1] == f'Chromatic number at least 2^{4*(d//4)-6} + 1. Order strictly less than 2^(2^{7*d*d}).'
    print('Both exact checks and the graph specifications agree with Table 1.')
    print('The uniform estimate is analytic. The graphs have not been expanded.')


if __name__ == '__main__':
    main()
