"""Additional catalogue calculations from the earlier project papers. No network."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


WORK = Path(__file__).resolve().parents[2]
P = WORK/'T11'
S = WORK/'T29'


def norm(data):
    return data.replace(b'\r\n', b'\n')


def match(data, expected, digest):
    if sha256(expected).hexdigest() != digest:
        raise ValueError('reference digest differs')
    if data != expected:
        raise ValueError('output differs')
    return len(data.splitlines())


def run(cmd, expected, digest):
    print('Running', Path(cmd[0]).name, next(Path(str(arg)).name for arg in cmd if str(arg).endswith(('.mjs', '.py'))), flush=True)
    data = norm(subprocess.check_output(cmd, cwd=WORK.parent, stdin=subprocess.DEVNULL))
    lines = match(data, expected, digest)
    for wrong in [data[:-1], data + b'\n', b'!' + data[1:]]:
        try:
            match(wrong, expected, digest)
        except ValueError:
            continue
        raise ValueError('accepted altered output')
    print('Matched', lines, 'lines', digest, flush=True)


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    a = ArgumentParser(description=__doc__)
    a.add_argument('tau', type=Path, help='TauCeti source at 8da081f, original LF bytes')
    args = a.parse_args()
    tau = args.tau.resolve(strict=True)
    expected = norm((S/'results.txt').read_bytes()) + b'matched results.txt 20 programs\n'
    run([sys.executable, '-B', '-X', 'utf8', S/'replay.py', '--tau', tau],
        expected, 'e980170856feaa49cec96daa5be686ddd25d538be129f116c4e4fc3a26eda130')
    ledger = norm((P/'Checks.md').read_bytes())
    start = ledger.index(b'allocated, merged, action')
    run(['node', P/'paired.mjs'], ledger[start:ledger.index(b'~~~', start)],
        '5b4d8c225b2b7990112940e24e29179a6b4b18b979de735aee5308f5bc078559')
    run(['node', P/'th-cosets.mjs', '--small', '--large'], norm((P/'th-cosets.txt').read_bytes()),
        'c278c8004aa605ffd49e894728858820b58f548bf4bb7cdc1b5b59e3f402e790')
    print('Passed all three replays and nine altered-output tests.')


if __name__ == '__main__':
    main()
