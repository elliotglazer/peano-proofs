"""Additional fixed data for the transfer paper. Run with assertions enabled."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RESULTS = HERE/'supplement'
WORDS = 'Shared/catalogue_data/words.json'
RUNS = {
    'held': ('B6/held.mjs',),
    'janko': ('HighRank/transfer/cosets.mjs', WORDS, '7', 'action'),
    'conway': ('Work/T27/conway.mjs',),
    'even': ('Work/T10/even.mjs',),
    'nine': ('Work/T10/nine.mjs',),
    'order': ('Work/T11/check.py',),
    'simple': ('Work/T11/simple.py',),
    'local': ('Work/T11/local23.py',),
    'coefficients': ('Work/Transfer/T29/edition.mjs',),
}
AUX = ['B6/strong-order.mjs', 'B6/held-data.json',
       'B8/co1.json', 'B8/co1_checks.mjs', 'B8/frame_checks.mjs',
       'B7/data/ThImages.txt', 'B7/data/sporadic.json',
       'B4/data/half-certificate.json', WORDS, 'HighRank/transfer/janko3.mjs',
       'Work/T11/subdiagram.mjs']
SOURCES = sorted(set(AUX + [a[0] for a in RUNS.values()]))


def execute(k, root=ROOT):
    args = RUNS[k]
    prefix = [sys.executable, '-B', '-X', 'utf8'] if args[0].endswith('.py') else ['node']
    return subprocess.run(prefix+list(args), cwd=root, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def inputs():
    return ''.join(sha256((ROOT/p).read_bytes()).hexdigest()+'  '+p+'\n' for p in SOURCES)


def check_negative():
    # Only copies in the new temporary directory are modified.
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for src in ['B6/held.mjs', 'B6/strong-order.mjs', WORDS]:
            target = root/src
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_bytes((ROOT/src).read_bytes())
        path = 'B6/held-data.json'
        obj = json.loads((ROOT/path).read_bytes())
        obj['root'] = '0'*50
        (root/path).write_text(json.dumps(obj), encoding='utf8')
        p = execute('held', root)
        if p.returncode == 0 or b'ERR_ASSERTION' not in p.stderr or b'8330' not in p.stderr:
            raise ValueError('expected the orbit-size test to reject the zero vector')


def equal(ref, result):
    return bool(ref) and result == ref


def check():
    if not __debug__:
        raise ValueError('enable assertions')
    if (RESULTS/'inputs.sha256').read_bytes() != inputs().encode():
        raise ValueError('source bytes differ, check LF line endings')
    check_negative()
    print('Held zero vector rejected by the orbit computation')
    for k in RUNS:
        p = execute(k)
        result = p.stdout.replace(b'\r\n', b'\n')
        ref = (RESULTS/(k+'.txt')).read_bytes()
        if p.returncode or p.stderr or not equal(ref, result):
            raise ValueError((k, p.returncode, p.stderr[:120], sha256(result).hexdigest()))
        if any(equal(ref, bad) for bad in (result[1:], result+b'0', b'!'+result[1:])):
            raise ValueError('altered output accepted for '+k)
        print(k, len(result.splitlines()), sha256(result).hexdigest())


if __name__ == '__main__':
    check()
