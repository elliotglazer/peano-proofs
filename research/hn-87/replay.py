"""Verify the 87-vertex theorem using only the Python standard library.

The optional --arrays run also repeats the array proof and rational
controls. It requires NumPy. See CHECKS.md for the JavaScript proof.
"""
from argparse import ArgumentParser
import csv
import assemble
import readings
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
LOWER = ROOT/'research/hn-459/lower/eighty-six/five/after466'
SINGLE = ROOT/'research/hn-459/single'
PROOF = LOWER/'eightyseven'
READY = PROOF/'ready'
ARTICLE = assemble.PAPER
PAIRS = assemble.PAIRS


def require(ok, why):
    if not ok:
        raise ValueError(why)


def data(f):
    if f.suffix == '.npz':
        return f.read_bytes()
    return readings.original(f, f.read_text(encoding='utf8').encode())


def sources():
    reviews = [SINGLE/name for name in ('reviewline', 'review469', 'review469full', 'review87')]
    inputs = (LOWER, LOWER/'limit469', LOWER/'limit469', PROOF)
    groups = [(d/'SHA256SUMS', d) for d in (LOWER/'limit469', LOWER/'limit470', READY, *reviews)]
    for d, base in zip(reviews, inputs):
        groups += [(d/'INPUTS.sha256', base), (d/'RELATED.sha256', SINGLE)]
    groups += [(d/'ARCHIVE.sha256', ROOT/'research/hn-85/proof') for d in reviews[-2:]]
    count = 0
    for f, base in groups:
        for line in data(f).decode().splitlines():
            digest, name = line.split('  ')
            path = (base/name).resolve()
            require(path.is_relative_to(ROOT), 'external pathname')
            require(sha256(data(path)).hexdigest() == digest, path.name)
            count += 1
    for a, b in ((PROOF/'witness.txt', READY/'witness.txt'),
                 (PROOF/'SPEC.md', READY/'SPEC.md')):
        require(data(a) == data(b), a.name)
    require(sha256(data(PAIRS)).hexdigest() ==
            'd699d82cb590419c2ebc2a5848df559163ae68a19a7d9bdac3c525162fcde773',
            'preceding five-colouring theorem')
    require(sha256(data(READY/'order87.tex')).hexdigest() ==
            'c9ab7bf1503966cb35844e936979a1560f4363e5fbde367c361e92141ea3afa4',
            'article')
    print(count, 'source and result hashes agreed.')
    with Path(__file__).with_name('citations.tsv').open(encoding='utf8') as f:
        links = list(csv.DictReader(f,delimiter='\t'))
    require({r['path'] for r in links} ==
            {readings.DIR+s for s in readings.PAPERS+readings.NOTES},'link coverage')
    for row in links:
        p = ROOT/row['path']
        raw = p.read_text(encoding='utf8').encode()
        require(sha256(raw).hexdigest() == row['edition_sha256'], p)
        require(sha256(data(p)).hexdigest() == row['reviewed_sha256'], p)
    require(sha256(data(assemble.UPPER)).hexdigest() ==
            '87f2890e12ec035719e9baf12cc610220b374d301720f033c8eb9c0e9b417769', 'upper')
    require(sha256(data(ARTICLE)).hexdigest() ==
            '7a02cba2f619e3e1967c859d2dc78dc20c6543cd7c5e2c71f7e2e712b09d06a8', 'article')
    assemble.main()


def verify(script):
    run = subprocess.run([sys.executable, '-E', '-B', '-X', 'utf8', script.name],
                         cwd=script.parent, check=True, stdout=subprocess.PIPE)
    out = run.stdout.replace(b'\r\n', b'\n')
    require(out == data(script.with_suffix('.txt')) and out.rstrip().endswith(b'PASS'), script.name)
    return out


def main():
    parser = ArgumentParser()
    parser.add_argument('--arrays', action='store_true')
    args = parser.parse_args()
    sources()
    out = verify(PROOF/'integer87.py')
    require(b'Least excess 14137/15000\n' in out, 'crossing gap')
    for line in (b'Paired 16385 ', b'Unit 1024 47 0 ', b'Ordinary 512 76 0 ',
                 b'Rejected negative q.'):
        require(line in out, 'subdivision or control')
    print('All 16385 diagonal pairs passed. Last meshes 512 and 1024. Rejected negative q.')
    print('Least excess 14137/15000. The estimate fails for 467 pairs on 86 points.')
    if args.arrays:
        for name in ('verify87.py', 'controls.py'):
            verify(READY/name)
        print('Array calculation and rational controls agreed.')


if __name__ == '__main__':
    main()
