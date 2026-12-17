"""Replay the previous article and coverage tests from the exact R27 inputs.

No Git checkout or network access is required. Only the two hard-coded commands
are executed. Changes to the older inputs or evidence are rejected.
"""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory


BASE = Path(__file__).resolve().parents[1]
OLD = BASE / 'verification/erh/previous'
RECORD = 'verification/evidence/v1.23.0.json'
EXPECTED = 'e3cdf1949a2b16a78493215258b876f3b8dd06927a88021e7f76901f3b87db7c'
REPLACEMENTS = frozenset("""
.gitattributes PROJECT.md README.md RESEARCH.md verification/README.md
verification/computations.md verification/guide.md verification/labor.md
verification/origins.md verification/papers.md verification/releases.md
scripts/check_coverage.py scripts/protocol_a.py research/erh/README.md
""".split())


def require(value, why):
    if not value:
        raise ValueError(why)


def checked(path, digest):
    b = path.read_bytes()
    require(sha256(b).hexdigest() == digest, 'R27 integrity ' + path.name)
    return b


def replay(root, rows, name, script):
    args = ['-E', '-B', '-X', 'utf8', 'scripts/' + script]
    t = rows[name]
    require(t['argv'] == ['python', *args] and t['exit'] == 0, 'invocation ' + name)
    raw = subprocess.check_output([sys.executable, *args], cwd=root, stderr=subprocess.STDOUT)
    output = raw.decode('utf8').replace('\r\n', '\n').replace('\\', '/').rstrip() + '\n'
    require(t['output'] == output and t['output_sha256'] == sha256(output.encode()).hexdigest(),
            'output ' + name)
    print('R27', name, 'matched')
    print(output, end='')


def main():
    require(sys.flags.optimize == 0, 'enable assertions')
    b = checked(BASE / RECORD, EXPECTED)
    receipt = json.loads(b)
    inputs = receipt['files']
    require(receipt['version'] == 'v1.23.0' and len(inputs) == 747, 'R27 file count')
    require(REPLACEMENTS <= set(inputs), 'old copies')
    require({p.relative_to(OLD).as_posix() for p in OLD.rglob('*') if p.is_file()}
            == {p + '.txt' for p in REPLACEMENTS}, 'R27 snapshot coverage')
    rows = {row['id']: row for row in receipt['computations']}
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name, digest in inputs.items():
            p = PurePosixPath(name)
            require(not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name,
                    'path')
            src = OLD / (name + '.txt') if name in REPLACEMENTS else BASE / name
            dest = root / p
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('xb') as stream:
                stream.write(checked(src, digest))
        (root / RECORD).write_bytes(b)
        print('R27 inputs:', len(inputs), 'digests verified including', len(REPLACEMENTS),
              'archived paths')
        replay(root, rows, 'QA-COVERAGE', 'check_coverage.py')
        replay(root, rows, 'PS-ARTICLE', 'check_schanuel.py')


if __name__ == '__main__':
    main()
