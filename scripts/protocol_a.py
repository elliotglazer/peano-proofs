"""Verify the independent public edition of the Peano Proofs collection.

The command plan is fixed in this file. The JSON inventory is data only.
All paths are relative to the checkout containing this script.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'verification/public/evidence.json'
VERSION = 'public-v1.49.0'
OPTIONS = ["-E", "-B", "-X", "utf8"]
CHECKS = [
    ('PAPERS', ['scripts/check_coverage.py']),
    ('TRANSFERS', ['scripts/check_transfer.py']),
    ('ABELIAN', ['research/cfsg-abelian/check.py']),
    ('ABC', ['research/abc-isigma1/check.py']),
    ('SIX', ['research/hn-bounds/replay.py']),
    ('BSD', ['research/bsd-rank/check.py']),
    ('H85', ['research/hn-85/replay.py']),
    ('H459', ['research/hn-459/replay.py']),
    ('H86', ['research/hn-86/replay.py']),
    ('H468', ['research/hn-468/replay.py']),
    ('H87', ['research/hn-87/replay.py']),
    ('ARCHIVE', ['scripts/check_history.py']),
    ('RECORDS', ['scripts/check_density_history.py']),
    ('ARTICLE', ['scripts/check_density.py']),
    ('DENSITY', ['scripts/check_density_tests.py']),
    ('SUPPLEMENTS', ['scripts/check_supplements.py']),
    ('EXPONENTIAL', ['research/hn-exponential/check.py']),
    ('D18-REVIEW', ['research/hn-exponential/review/replay.py']),
    ('MATHEMATICS', ['scripts/math_replay.py']),
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return sha256(data).hexdigest()


def normalise(output):
    """Earlier checkers use this convention for captured unittest output."""
    text = output.decode('utf8').replace('\r\n', '\n').replace('\\', '/')
    text = re.sub(r'^Ran (\d+) tests? in [0-9.]+s$', r'Ran \1 tests', text, flags=re.M)
    text = re.sub(r'^(\w+) \(([\w.]+)\.\1\) \.\.\. ', r'\1 (\2) ... ', text, flags=re.M)
    return text.rstrip() + '\n'


def unique(pairs):
    result = {}
    for key, item in pairs:
        require(key not in result, 'duplicate JSON entry ' + key)
        result[key] = item
    return result


def files(root=ROOT):
    for folder, dirs, names in os.walk(root, followlinks=False):
        base = Path(folder)
        for d in list(dirs):
            if (base == root and d == '.git') or d == '__pycache__':
                dirs.remove(d)
            else:
                require(not (base/d).is_symlink(), 'directory symlink ' + d)
        for name in names:
            p = base/name
            key = p.relative_to(root).as_posix()
            if key == '.git':
                continue
            require(p.is_file() and not p.is_symlink(), 'file type ' + key)
            yield key


def inventory():
    result = {}
    for name in sorted(files()):
        if name == MANIFEST:
            continue
        with (ROOT/name).open('rb') as f:
            h = sha256()
            for b in iter(lambda: f.read(2**20), b''):
                h.update(b)
        result[name] = h.hexdigest()
    return result


def compare(known, actual):
    diff = set(known) ^ set(actual)
    require(not diff, 'missing or unlisted files ' + str(sorted(diff)[:8]))
    for path, h in actual.items():
        require(h == known[path], 'changed file ' + path)


def command(args):
    return ['python', *OPTIONS, *args]


def entry(name, args, output):
    return dict(id=name, argv=command(args), exit=0, output=output, output_sha256=sha(output.encode('utf8')))


def validate(data):
    require(data['version'] == VERSION, 'edition')
    items = data['computations']
    require(len(CHECKS) == len(items), 'wrong check count')
    for (name, args), row in zip(CHECKS, items):
        require(row['output'] and row == entry(name, args, row['output']), 'command record ' + name)
    require('43 inventories and 4210 recorded file digests verified.' in items[1]['output'] and
            'Eleven altered output controls rejected.' in items[1]['output'], 'incomplete transfer checks')
    require('31 chapters, 112 headings, 30 reports and four closing readings.' in items[2]['output'] and
            'Altered output rejected.' in items[2]['output'], 'incomplete Part VI checks')
    require('21 release files, 22 inputs, 2 drafts, 12 mathematical records.' in items[3]['output'] and
            'reserve 1/2500.' in items[3]['output'] and
            'Rejected 9 altered inputs.' in items[3]['output'] and
            'Rejected a corrupted TeX revision.' in items[3]['output'], 'incomplete abc checks')
    require('168998 boxes reproduced' in items[4]['output'] and
            '24366 pair intervals and 210 coefficients' in items[4]['output'] and
            'Five altered inputs rejected.' in items[4]['output'], 'incomplete six-colour checks')
    require('28 papers and 6359 pages' in items[5]['output'] and
            'PASS  all listed exact finite checks' in items[5]['output'] and
            'Rejected a repeated row, a reversed determinant sign and an omitted permutation.'
            in items[5]['output'], 'incomplete rank checks')
    require('Both rational area bounds require 458 unit pairs.' in items[6]['output'] and
            '307 cases, 228572 assignments and 397028 boxes agreed.' in items[6]['output'] and
            '35219 triangle boxes and 30870 pair intervals agreed.' in items[6]['output'] and
            '210 coefficients, 1024 graphs and 193 rational substitutions' in items[6]['output'] and
            'Rejected a missing case, a duplicated case and a missing far interval.' in items[6]['output'],
            'incomplete 85-vertex checks')
    require('152 source and result hashes agreed.' in items[7]['output'] and
            'Inner exponent 4366622785540 < 2^42.' in items[7]['output'] and
            '307 cases, 228572 placements and 396398 boxes agreed.' in items[7]['output'] and
            'At order 85 the upper endpoint is 464.' in items[7]['output'] and
            '961 vertices, 902 edges and 48 triangles in the prefix.' in items[7]['output'] and
            'Rejected two altered case lists and an omitted neighbour.' in items[7]['output'],
            'incomplete planar checks')
    require('233 source and result hashes agreed.' in items[8]['output'] and
            '111398 placements. Rejected an inconsistent path.' in items[8]['output'] and
            '228572 placements in the second table. Rejected a duplicate.' in items[8]['output'] and
            'Discounts 35545537 38390315 and all 21600 angular intervals agreed.' in items[8]['output'] and
            '307 markings. 112901 placements. 26890 boxes. Orders 83 to 85 excluded.' in items[8]['output'] and
            '64800 endpoint entries agreed.' in items[8]['output'] and
            '707 signed maxima agreed.' in items[8]['output'] and
            '41011 discounted stars agreed.' in items[8]['output'] and
            'Maximum 250786 at 98. Bound 4998765595683/1000000000000 < 5. Rejected m = 466.' in items[8]['output'],
            'incomplete order 86 checks')
    require('148 source and result hashes agreed.' in items[9]['output'] and
            'Reassembled 2136 lines. Checked 38 prices and 138 angular bounds against the paper.' in items[9]['output'] and
            'Maximum 228807 at 87. Bound 9999499523517/2000000000000 < 5. Rejected m = 468.' in items[9]['output'] and
            'At order 86 the upper endpoint is 472. The same comparison fails at 472.' in items[9]['output'],
            'incomplete 468-pair checks')
    require('90 source and result hashes agreed.' in items[10]['output'] and
            'Reassembled 4747 lines of the joint article.' in items[10]['output'] and
            'All 16385 diagonal pairs passed. Last meshes 512 and 1024. Rejected negative q.' in items[10]['output'] and
            'Least excess 14137/15000. The estimate fails for 467 pairs on 86 points.' in items[10]['output'],
            'incomplete 87-vertex checks')
    require('20 whole half-lines verified' in items[-3]['output'] and
            '9608 unit intervals and 20 tails' in items[-3]['output'], 'incomplete graph checks')
    require('Seven auxiliary checks reproduced' in items[-2]['output'], 'incomplete supplementary checks')
    require('432 outputs matched' in items[-1]['output'], 'incomplete mathematics report')
    require(data['files'] and MANIFEST not in data['files'], 'file table')


def execute(name, args):
    env = dict(os.environ, NO_COLOR='1', TERM='dumb')
    env.pop('FORCE_COLOR', None)
    print(name, *command(args), flush=True)
    proc = subprocess.run([sys.executable, *OPTIONS, *args], cwd=ROOT,
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, env=env)
    out = proc.stdout.decode('utf8').replace('\r\n', '\n')
    require(proc.returncode == 0, name + ' failed\n' + out[-2600:])
    return entry(name, args, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--hashes', action='store_true', help='check all files and stored output digests only')
    mode.add_argument('--quick', action='store_true', help='omit the long mathematical replay')
    args = parser.parse_args()
    require(__debug__ and sys.version_info >= (3, 11), 'run with Python 3.11+ and assertions enabled')
    manifest = ROOT/MANIFEST
    require(manifest.is_file() and not manifest.is_symlink(), 'missing public manifest')
    original = manifest.read_bytes()
    data = json.loads(original, object_pairs_hook=unique)
    validate(data)
    compare(data['files'], inventory())
    print(VERSION, 'matched', len(data['files']), 'distributed input hashes and', len(CHECKS), 'output records.', flush=True)
    if args.hashes:
        return
    tasks = CHECKS[:-1] if args.quick else CHECKS
    for expected, (name, argv) in zip(data['computations'], tasks):
        actual = execute(name, argv)
        require(expected == actual, name + ' output changed\n' + actual['output'][-1800:])
        if name == 'MATHEMATICS':
            print('\n'.join(actual['output'].splitlines()[-2:]))
    require(manifest.read_bytes() == original, 'manifest changed during run')
    compare(data['files'], inventory())
    print(len(tasks), 'public checks reproduced. Files unchanged.')
    print('See verification/public/README.md for mathematical scope, separate computations and limitations.')


if __name__ == '__main__':
    main()
