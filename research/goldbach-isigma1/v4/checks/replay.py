"""Reproduce both finite covers, source assembly, reader and endpoint tests."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
from tempfile import TemporaryDirectory
from json import loads
import sys

v4 = Path(__file__).resolve().parents[1]
base = v4.parent
extra = base / 'extras'

def digest(data):
    return sha256(data).hexdigest()

def check(p, *args, suffix='.out'):
    src = extra / (p + '.py')
    raw = check_output([sys.executable,'-I','-B',src.name,*args],cwd=src.parent)
    ref = src.with_suffix(suffix).read_bytes()
    if raw!=ref:
        raise ValueError((p,digest(raw),digest(ref)))
    print(p, digest(raw))

def checkbuild():
    with TemporaryDirectory() as output:
        check_output([sys.executable,'-I','-B',v4/'combine.py',output])
        for name in ['goldbach-isigma1.tex','components.json']:
            v = (v4/name).read_bytes()
            if v!=(Path(output)/name).read_bytes():
                raise ValueError(name)
            print(name,digest(v))
    s = (v4/'goldbach-isigma1.tex').read_text()
    x = s.index('% ---- alternative_8192')
    y = s.index('% ---- references')
    a = (extra/'odd-finite/smaller/appendix.tex').read_text()
    if s[x:y].rstrip()!=a.rstrip():
        raise ValueError('Appendix source mismatch')
    first = (v4/'drafts/first/goldbach-isigma1.tex').read_text()
    expected = first[:first.index('% ---- references')]
    expected = expected.replace(r' u=1/2+.65r,\qquad c=.595,',r' c=.595,')
    expected = expected.replace('intervals in the integration are rational',
                                'intervals in the Fourier integrals are rational')
    expected = expected.replace('by three. Section~\\ref{tg:cover} gives the calculation.',
              r"""by three. Section~\ref{tg:cover} gives the calculation.
Appendix~\ref{n27:appendix} reduces the sieve to $8192$ bits
and the greatest common divisor count to $29914$. Its weaker
representation bound starts at $2^{27}$.""")
    if expected!=s[:x] or first[first.index('% ---- references'):]!=s[y:]:
        raise ValueError('Unreviewed join difference')
    print('first to fourth, three edits and exact appendix verified')
    entries=loads((v4/'components.json').read_text())
    for p,h in entries['sources'].items():
        if digest((base/p).read_bytes())!=h:
            raise ValueError('source '+p)
    print('source hashes', len(entries['sources']))

check('odd-finite/next/cover28',suffix='.txt')
check('odd-finite/next/verify28',suffix='.txt')
check('odd-finite/smaller/checks/cover')
check('odd-finite/smaller/checks/confirm')
checkbuild()
for folder, checks, suff in [
    ('odd/checks','bounds savings slots','.out'),
    ('odd-finite','cover verify margins','.txt'),
    ('lower/checks','lower','.out'),
    ('odd-finite/next','lower-check','.txt'),
    ('odd-finite/smaller/checks','margins twelve','.out'),
    ('twelve','twelve test','.out')]:
    for q in checks.split():
        check(folder+'/'+q,suffix=suff)
first = v4/'drafts/first/goldbach-isigma1.tex'
check('lower/checks/conductors',extra/'odd/checks/slots.py')
check('four-review/replay',first)
check('four-review/appendix',first,extra/'odd-finite/smaller/appendix.tex')
check('four-review/harmonic',first,extra/'odd-finite/smaller/appendix.tex',
      extra/'odd-finite/smaller/twelve.md')
print('All comparisons passed.')
