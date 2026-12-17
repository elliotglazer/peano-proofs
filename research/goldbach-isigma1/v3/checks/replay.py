"""Run the two essential lists and the independent checks of the supplements."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
import sys

base = Path(__file__).resolve().parents[1]
def check(name, expected=None):
    p = base / name
    out = check_output([sys.executable, '-I', '-B', p.name],cwd=p.parent)
    if expected is None:
        expected = sha256(p.with_suffix('.txt').read_bytes()).hexdigest()
    if sha256(out).hexdigest() != expected:
        raise ValueError((name, sha256(out).hexdigest(), expected))
    print(name, expected)

check('finite/checks/cover.py')
check('finite/second/check.py')
for folder, scripts in (('windows/checks','bands bounds independent short printed'),
                        ('window-review','verify margins32 threshold_check'),
                        ('lattice/checks','critical endpoints'),
                        ('finite-review','cross_primes alternate_rows parity costs'),
                        ('finite-review/compact','credits')):
    for name in scripts.split():
        check('../extras/'+folder+'/'+name+'.py')
check('../extras/window-review/assemble.py',
      '6182759d9ca9a1dfac0326b281ffdbf82b5385de48c5bde53e054cd8a6119640')

