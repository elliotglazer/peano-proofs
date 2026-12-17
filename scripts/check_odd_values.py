"""R32. Replay the revised Schanuel argument and the odd-value diagnostics."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re

from release_text import ROOT, RELEASE, compare, digest, exact, replay, require, run_py

S = ROOT/'releases/v1.23.0/schanuel.tex'
Z = ROOT/'research/odd-zeta'
M = Z/'protocol-energy'
G = Z/'bounds-growth'
O = Z/'proof'
A = Z/'bounds'


def pair(name, base):
    for ext in ('.tex','.pdf'):
        compare((base/(name+ext)).read_bytes(),RELEASE/(name+ext))


def maxwell():
    original = S.read_bytes()
    revised = exact(original,(M/'r27-maxwell.patch').read_bytes())
    compare(revised,RELEASE/'schanuel.tex')
    with TemporaryDirectory() as tmp:
        out = Path(tmp)/'result'
        run_py(M,'checks/revise.py',S,out)
        compare((out/'schanuel.tex').read_bytes(),RELEASE/'schanuel.tex')
        compare((out/'r27-maxwell.patch').read_bytes(),M/'r27-maxwell.patch')
    pair('maxwell-pa',M)
    replay(M/'checks','handoff.py','handoff.txt',ROOT)
    replay(M/'checks','releases.py','releases.txt',ROOT)
    replay(M/'checks','control.py','control.txt')


def odd():
    pair('oddzeta',O)
    report = run_py(O,'checks/verify_package.py')
    expected = (O/'checks/package.txt').read_bytes().split(b'pypdf ')[0]
    require(expected==report,'OZ text checks')
    print(report.decode('utf8'),end='')
    replay(O/'checks','check_moments.py','moments.out')
    replay(A/'checks','finite.py','finite.txt')
    replay(A/'checks','versions.py','versions.txt')


def growth():
    replay(Z/'growth-energy','controls.py','controls.txt')
    for stem in ('coefficients','tower'):
        pair(stem,G)
    out = run_py(G,'checks/archive.py','--ps',S).splitlines()
    expected = (G/'checks/archive.txt').read_bytes().splitlines()
    require(re.fullmatch(rb'Python [0-9.]+',out[0]),'runtime heading')
    require([s for s in expected[1:] if b'pypdf' not in s]==out[1:], 'growth text checks')
    print(b'\n'.join(out[1:]).decode('utf8'))
    proof = run_py(G,'checks/subset.py').splitlines()[1:]
    require(proof==(G/'checks/subset.txt').read_bytes().splitlines()[1:], 'subset tests')
    print('Subset test payload', digest(b'\n'.join(proof)+b'\n'))


if __name__ == '__main__':
    maxwell()
    odd()
    growth()
    print('Five pairs of documents checked. Finite examples are diagnostics only.')
