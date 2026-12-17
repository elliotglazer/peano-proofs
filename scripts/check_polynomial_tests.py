"""Compare finite R37 calculations to the actual archived output files.

The finite cases test proof calculations. They do not establish the general
results. Commands and relative locations are fixed here, independently of
the manifests being checked.
"""
from hashlib import sha256
from pathlib import Path
from subprocess import run, PIPE
import sys

BASE = Path(__file__).resolve().parents[1] / 'research/polynomial-density-hales-jewett'

# Each row has the relative folder and record, then scripts in output order.
CASES = """
higher-alignment/checks labels.txt labels
higher-alignment/checks masks.txt masks
higher-alignment/checks orientation.txt orientation
higher-alignment/checks parity.txt parity
higher-alignment/checks rectangle.txt rectangle
higher-arity/checks bias.txt bias
higher-arity/checks replay.txt replay
higher-arity/checks time.txt time
higher-atoms/checks address.txt address
higher-atoms/checks compensate.txt compensate
higher-atoms/checks fourth.txt fourth
higher-atoms/checks history.txt history
higher-atoms/checks lift.txt lift
higher-atoms/checks marks.txt marks
higher-bias/checks bias.txt bias
higher-gauss/results addresses.txt ../checks/addresses
higher-gauss/results balance.txt ../checks/balance
higher-gauss/results codes.txt ../checks/codes
higher-gauss/results transport.txt ../checks/transport
higher-polar/checks cuts.txt cuts
higher-polar/checks frames.txt frames
higher-polar/checks states.txt states
higher-root/checks frames.txt frames
higher-root/checks history.txt history
higher-root/checks orbits.txt orbits
higher-shifts/checks finite.txt finite
higher-shifts-review controls.txt controls
higher-compact/checks expected.txt addresses graphs contacts time
""".strip().splitlines()


def require(test, what):
    if not test:
        raise ValueError(what)


def compare(actual, expected):
    require(bool(actual.strip()) and actual == expected, 'output did not match')


def check(base=BASE):
    runs = 0
    for line in CASES:
        folder, record, *scripts = line.split()
        dst = base/folder/record
        parts = []
        for name in scripts:
            src = (dst.parent/(name+'.py')).resolve()
            require(base.resolve() in src.parents and src.is_file(), name)
            flags = ['-E','-s'] if folder=='higher-alignment/checks' and name in ('labels','parity') else ['-I']
            result = run([sys.executable,*flags,'-B','-X','utf8',src.name], cwd=src.parent,
                         stdout=PIPE, stderr=PIPE)
            require(result.returncode == 0 and not result.stderr, (name, result.stderr[-250:]))
            parts.append(result.stdout.replace(b'\r\n',b'\n'))
            runs += 1
        data = b''.join(parts)
        try:
            compare(data,dst.read_bytes())
        except ValueError as exc:
            raise ValueError((folder,record,data[:100],dst.read_bytes()[:100])) from exc
        print(folder+'/'+record,sha256(data).hexdigest(),flush=True)
    for altered in [data+b'0',b'',data[:-1]]:
        try:
            compare(altered,data)
        except ValueError:
            continue
        raise ValueError('incorrect comparison accepted')
    print(runs,'finite runs matched',len(CASES),'records. Rejected three altered outputs.')


if __name__=='__main__':
    check()
