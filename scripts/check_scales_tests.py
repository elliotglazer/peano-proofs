"""Compare finite R39 calculations to the actual archived output files.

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
phase-audit/log/checks chart.txt chart
phase-audit/log/checks density.txt density
phase-audit/log/checks dictionary.txt dictionary
phase-audit/log/checks predict.txt predict
phase-audit/log/checks rounding.txt rounding
phase-audit/log/checks scales.txt scales
phase-audit/log/checks summable.txt summable
phase-bias/log/checks constants.txt constants
phase-bias/log/checks gap.txt gap
phase-bias/log/checks weights.txt weights
phase-audit/fifths/checks binary.txt binary
phase-audit/fifths/checks fifth.txt fifth
phase-audit/fifths/checks weights.txt weights
phase-gram/log/checks chain.out chain
phase-gram/log/checks pins.out pins
phase-gram/log/checks templates.out templates
phase-ordered/log/checks fifth.txt fifth
phase-ordered/log/checks sparse.txt sparse
phase-review/log/results assembly.txt ../checks/assembly
phase-review/log/support/optimal/drafts 01-paths.txt 01-paths
phase-review/log/results ellipse.txt ../checks/ellipse
phase-review/log/results frames.txt ../checks/frames
phase-review/log/support/results selector.txt ../checks/selector
phase-review/log/support/optimal/results paths.txt ../checks/paths
phase-review/log/support/optimal/results torsion.txt ../checks/torsion
phase-root/log/checks sizes.out sizes
phase-root/log/checks extreme.out extreme
phase-symmetric/log/checks frame.txt frame
phase-symmetric/log/checks interpolate.txt interpolate
phase-symmetric/log/checks predict.txt predict
phase-symmetric/log/checks rank.txt rank
phase-symmetric/log/support/checks arity.txt arity
phase-walsh/log/checks wave-check.out wave-check
phase-weighted/log/checks finite.txt finite
phase-weighted/log/checks order.txt order
phase-weighted/log/support/checks support.txt support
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
            here = src.parent.parent if name in ('pins','order') or folder=='phase-audit/fifths/checks' else src.parent
            imports = (folder=='phase-audit/log/checks' or
                       (folder,name) in (('phase-bias/log/checks','gap'),
                                         ('phase-ordered/log/checks','sparse')))
            flags = ['-E','-s'] if imports else ['-I']
            result = run([sys.executable,*flags,'-B','-X','utf8',str(src.relative_to(here))], cwd=here,
                         stdout=PIPE, stderr=PIPE)
            require(result.returncode == 0 and not result.stderr, (name, result.stderr[-250:]))
            parts.append(result.stdout.replace(b'\r\n',b'\n'))
            runs += 1
        data = b''.join(parts)
        expected = dst.read_bytes()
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
    print(runs,'finite runs matched',len(CASES),'records. Rejected three altered outputs.')


if __name__=='__main__':
    check()
