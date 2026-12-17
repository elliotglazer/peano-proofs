"""Compare finite R38 calculations to the actual archived output files.

The finite cases test proof calculations. They do not establish the general
results. Commands and relative locations are fixed here, independently of
the manifests being checked.
"""
from hashlib import sha256
from fractions import Fraction
import re
from pathlib import Path
from subprocess import run, PIPE
import sys

BASE = Path(__file__).resolve().parents[1] / 'research/polynomial-density-hales-jewett'

# Each row has the relative folder and record, then scripts in output order.
CASES = """
phase-audit/checks averaging.txt averaging
phase-audit/checks linear.txt linear
phase-audit/checks phases.txt phases
phase-bias/checks disk.txt disk
phase-bias/checks kernels.txt kernels
phase-bias/checks moments.txt moments
phase-bias/checks sharp.txt sharp
phase-gram/checks columns.txt columns
phase-gram/checks finite.txt finite
phase-gram/checks gram.txt gram
phase-gram/checks tail.txt tail
phase-ordered/checks cubic.txt cubic
phase-ordered/checks finite.txt finite
phase-ordered/checks fourth.txt fourth
phase-ordered/checks interpolation.txt interpolation
phase-review/results filter.txt ../checks/filter
phase-review/results five.txt ../checks/five
phase-review/results pattern.txt ../checks/pattern
phase-root/checks fifth.txt fifth
phase-root/checks gain.txt gain
phase-root/checks measurement.txt measurement
phase-symmetric/checks budgets.txt budgets
phase-symmetric/checks read_support.txt read_support
phase-symmetric/checks seed.txt seed
phase-symmetric/checks table.txt table
phase-walsh/checks cut.txt cut
phase-walsh/checks density.txt density
phase-walsh/checks phase.txt phase
phase-walsh/checks walsh.txt walsh
phase-weighted/checks control.txt control
phase-weighted/checks locations.txt locations
phase-walsh/notes initial-search.txt initial-search
""".strip().splitlines()


def require(test, what):
    if not test:
        raise ValueError(what)


def compare(actual, expected):
    require(bool(actual.strip()) and actual == expected, 'output did not match')


def search(raw):
    # Unchanged historical diagnostic only. Floating sum changed between
    # Python versions. Bind both to the exact result of checks/fifth.py.
    m = re.fullmatch(rb'\(-1, -1, -1, -1, 0, 1, 1, 1\) (0\.\d{12,20}) 1\.0\nbest \1\n',raw)
    require(m,'unexpected search output')
    x = Fraction(m[1].decode())
    require(abs(x-Fraction(9278640450004207,10**16)) <= Fraction(1,10**14),'wrong optimum')
    return b'first (-1,-1,-1,-1,0,1,1,1), minimum 27/5 - 2 sqrt(5) within 1.01e-14, second form 1\n'


def check(base=BASE):
    runs = 0
    for line in CASES:
        folder, record, *scripts = line.split()
        dst = base/folder/record
        parts = []
        for name in scripts:
            src = (dst.parent/(name+'.py')).resolve()
            require(base.resolve() in src.parents and src.is_file(), name)
            here = src.parent.parent if name=='locations' else src.parent
            imports = (('phase-bias/checks','sharp'), ('phase-gram/checks','finite'),
                       ('phase-gram/checks','tail'), ('phase-ordered/checks','interpolation'),
                       ('phase-ordered/checks','fourth'))
            flags = ['-E','-s'] if (folder,name) in imports else ['-I']
            result = run([sys.executable,*flags,'-B','-X','utf8',str(src.relative_to(here))], cwd=here,
                         stdout=PIPE, stderr=PIPE)
            require(result.returncode == 0 and not result.stderr, (name, result.stderr[-250:]))
            parts.append(result.stdout.replace(b'\r\n',b'\n'))
            runs += 1
        data = b''.join(parts)
        expected = dst.read_bytes()
        if record=='initial-search.txt':
            for change in (data.replace(b'0.9278',b'0.9277'), data.replace(b' 0,',b' 1,'),
                           data.replace(b'1.0\n', b'1.1\n')):
                try:
                    search(change)
                except ValueError:
                    continue
                raise ValueError('altered search passed')
            data,expected=search(data),search(expected)
            print('Exploratory search, normalized after three negative controls.')
        try:
            compare(data,expected)
        except ValueError as exc:
            raise ValueError((folder,record,data[:100],dst.read_bytes()[:100])) from exc
        print(folder+'/'+record,sha256(data).hexdigest(),flush=True)
    for altered in [data+b'0',b'',data[:-1]]:
        try:
            compare(altered,data)
        except ValueError:
            continue
        raise ValueError('incorrect comparison accepted')
    print(runs,'finite runs matched',len(CASES),'records including one normalized search. Rejected three altered outputs.')


if __name__=='__main__':
    check()
