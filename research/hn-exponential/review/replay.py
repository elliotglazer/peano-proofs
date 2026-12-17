"""Replay the seven auxiliary calculations. The eight reports have distinct scopes."""
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
HN = HERE.parent
DATA = HN / 'notes/coefficients.json'
SHELLS = HN.parent / 'hn-dimension/inputs/uyar/harmonics.json'
TESTS = ('01-scalar', '02-check', '04-check', '05-lattice', '06-series', '07-direct', '08-audit')
ORIGINAL = '6a71921dbd605ea93b79f211c231714f20e6c1410329afccd03f13c21e895062'
EDITION = '9557ef23b3fc7bc37b60a0481875fe29c58fc27fe847e11dca5993790bf9256c'


def normalized(raw):
    # Some scripts print the Python release on their first line.
    return re.sub(rb'\b(C?Python) \d+\.\d+\.\d+\b', rb'\1 VERSION', raw.replace(b'\r\n', b'\n'), count=1)


def check(name, frozen):
    args = [frozen] if name in ('05-lattice', '07-direct') else [DATA]
    if name == '08-audit':
        args.append(SHELLS)
    p = subprocess.run([sys.executable, '-I', '-B', '-S', '-X', 'utf8', HERE / (name+'.py'), *args],
                       cwd=frozen, check=True, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    recorded = (HERE / 'outputs' / (name+'.txt')).read_bytes()
    if normalized(p.stdout) != normalized(recorded):
        raise ValueError(name + ' output differs')
    return name + ' matched ' + sha256(recorded).hexdigest()


def main():
    if not __debug__ or sys.version_info < (3, 11):
        raise RuntimeError('Python 3.11+ with assertions required')
    assert sha256(DATA.read_bytes()).hexdigest() == '33eb4c0be7459bb35afc9ca468e7a61f2a7fe88a11bec16fc198f0cf810c349c'
    assert sha256((HN/'drafts/d18-2.tex').read_bytes()).hexdigest() == ORIGINAL
    assert sha256((HN/'../../releases/v1.40.0/double.tex').read_bytes()).hexdigest() == EDITION
    for i in range(1, 9):
        reports = list(HERE.glob(f'{i:02d}-*.md'))
        assert len(reports) == 2 and (HERE/f'{i:02d}-revision.md') in reports
    with TemporaryDirectory() as folder:
        frozen = Path(folder)
        (frozen/'notes').mkdir()
        # Two verifiers bind the first manuscript and its graph specification by digest.
        shutil.copyfile(HN/'drafts/d18-2.tex', frozen/'double.tex')
        shutil.copyfile(HN/'drafts/witness.py', frozen/'notes/witness.py')
        shutil.copyfile(DATA, frozen/'notes/coefficients.json')
        with ThreadPoolExecutor(max_workers=2) as pool:
            for result in pool.map(lambda name: check(name, frozen), TESTS):
                print(result, flush=True)
    print('Seven auxiliary checks reproduced. See the eight reports and addenda for mathematical scope.')


if __name__ == '__main__':
    main()
