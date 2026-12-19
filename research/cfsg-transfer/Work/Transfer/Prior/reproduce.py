"""Reassemble the two interim proofs and the released paper in memory. No TeX commands are executed."""
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
versions = {'T07/section':'T07.tex', 'T16/section':'T16.tex',
            'T22/section':'T22.tex', 'T07/edition-bib':'T07-bib.tex'}

def read(path):
    return path.read_text(encoding='utf-8')

def make(master, substitutions):
    def replacement(m):
        name = m[1]
        path = here/substitutions[name] if name in substitutions else here.parent/(name+'.tex')
        return read(path).rstrip('\n')
    return re.sub(r'(?m)^\\input\{(T\d\d/(?:section|edition-bib))\}%?$', replacement,
                  read(master)).encode()

for master, choices, expected in [
    (here/'transfer.tex', versions,
     '18b363691f252a233de7a4485460aaf022eac77b68d8f93c2fc63098a11d570e'),
    (here.parent/'transfer.tex',
     {'T07/section':'T07-second.tex', 'T07/edition-bib':'T07-bib-second.tex'},
     '2d82a1d3e6cac34cc496b194e369164213c1e7088871a306f512ea63f635feac'),
    (here.parent/'transfer.tex', {},
     '3ef7172c1003a2d816742ae3d1841c7388a89a2cd2603b5ffb276ce99c641df0')]:
    source = make(master, choices)
    d = sha256(source).hexdigest()
    print(len(source), d)
    if d != expected:
        raise SystemExit('Source mismatch')
    if not choices and source != read(here.parents[1]/'Papers'/'transfer.tex').encode():
        raise SystemExit('Reading copy mismatch')
