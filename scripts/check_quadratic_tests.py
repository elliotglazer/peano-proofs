"""Compare finite R36 calculations to the actual archived output files.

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
letters-activation/checks check_effective.out check_effective
letters-activation/checks check_links.out check_links
letters-activation/checks check_product.out check_product
letters-arity/checks blocks.txt blocks
letters-arity/checks crossings.txt crossings
letters-classes output.txt controls
letters-gauss/results marks.txt ../checks/marks
letters-geometry/checks density.txt density
letters-geometry/checks freeze.txt freeze
letters-geometry/checks mixed.txt mixed
letters-geometry/checks nonextendible.txt nonextendible
letters-geometry/checks prediction.txt prediction
letters-geometry/checks relations.txt relations
letters-orbit/checks ann.log ann
letters-orbit/checks pack.log pack
letters-orbit/checks projection.log projection
letters-poisson/checks counts.txt verify_counts
letters-poisson/checks marked.txt verify_marked
letters-poisson/checks spectral.txt verify_spectral
letters-ray/checks rays.txt rays
letters-ray/checks sections.txt sections
letters-root/checks patterns.txt patterns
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
            flags = ['-E','-s'] if name=='verify_counts' else ['-I']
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
