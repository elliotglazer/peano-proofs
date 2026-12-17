"""Compare finite R35 calculations to the actual archived output files.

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
arity-join/checks replay.txt replay
ramsey/checks replay.txt maps finite
diagonal/checks finite.log finite
matches/results orbits.txt ../checks/orbits
unit-lines/checks identities.txt identities
leaves/checks hamming.txt hamming
leaves/checks projection.txt projection
leaves/checks trials.txt trials
common-group/diagnostics observed.txt check_finite
pair-price/checks check_pair.out check_pair
pair-price/checks check_waves.out check_waves
pair-price/checks check_affine.out check_affine
pair-price/checks check_diagram.out check_diagram
diffuse-pair/results weyl.txt ../checks/weyl
energy-pair/checks observed.txt test_radical
compact-pair/checks coupling.log coupling
compact-pair/checks ghost.log ghost
compact-pair/checks idealizer.log idealizer
compact-pair/checks diagonal.log diagonal
atom-pair/checks atoms.txt atoms
poisson/checks verify.out verify
poisson-energy observed.txt controls
pair-root/checks orbits.txt orbits
finite-field/checks normal.txt matrices interpolation
finite-tail/checks normal.txt tail
field-reduction/checks replay.txt forms affine radicals
field-energy field-output.txt fields
field-energy transition-output.txt transition
lagrange/checks algebra.out algebra
lagrange/checks diagram.out diagram
frames/results densities.txt ../checks/densities
frames/results sampling.txt ../checks/sampling
frames/results mix.txt ../checks/mix
angular/checks angular.txt angular
angular/checks joins.txt joins
lower-pair/checks probes.txt probes
blocks-energy transfer-output.txt transfer
four/checks frequency.txt frequency
coverings/checks parity.out parity
coverings/checks witness.out verify_witness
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
            # Three calculations use supplied sibling modules.
            flags = ['-E','-s'] if name in ('idealizer','transition','diagram') else ['-I']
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
