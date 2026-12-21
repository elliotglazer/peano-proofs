"""Reproduce the bounds of 466 unit pairs and 86 vertices. Run with Python 3.11+ and assertions."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

from article import article
import integer
import pairs

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EARLY = ROOT/'research/hn-459'
BASE = EARLY/'lower'
FIVE = BASE/'eighty-six/five'
REVIEW = EARLY/'single/review86'
PROOF = ROOT/'research/hn-85/proof'
BANDS = FIVE/'bands'
CLEAN = FIVE/'clean'
FULL = CLEAN/'combination'
EDGE = EARLY/'single/review466'
BOTH = EARLY/'single/review466full'
PUBLISHED = ROOT/'releases/v1.48.0/lower.tex'


def read(p):
    return p.read_text(encoding='utf8')


def pins(record, origin):
    seen = set()
    for row in read(record).splitlines():
        digest, name = row.split('  ', 1)
        p = (origin/name).resolve()
        assert p.is_relative_to(ROOT) and p not in seen and p.is_file()
        seen.add(p)
        assert sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest() == digest, name
    assert seen
    return len(seen)


def sources():
    check = [(p/'SHA256SUMS', p) for p in
             (BANDS, FIVE/'active', FIVE/'fivesets', FIVE/'fibres', REVIEW)]
    check.extend([(BANDS/'INPUTS', BANDS), (FIVE/'active/INPUTS', FIVE/'active'),
                  (REVIEW/'INPUTS.sha256', BASE), (REVIEW/'ARCHIVE.sha256', PROOF)])
    check.extend([(p/'SHA256SUMS', p) for p in [CLEAN, FULL, EDGE, BOTH]])
    check.extend([(CLEAN/'PREDECESSORS', ROOT), (CLEAN/'INPUTS', CLEAN),
                  (CLEAN/'CALCULATIONS', CLEAN), (FULL/'INPUTS', FULL),
                  (EDGE/'INPUTS.sha256', CLEAN), (BOTH/'INPUTS.sha256', BASE),
                  (BOTH/'RELATED.sha256', EARLY/'single')])
    print(sum(pins(*row) for row in check), 'source and result hashes agreed.', flush=True)
    assert article(FULL/'lower.tex') == read(PUBLISHED)
    result = execute(BANDS/'assemble.py')
    assert '45 labels 94 references 8 bibliography entries' in result
    assert 'combined paper c637ba91e70c03ce4dd121b64ff216d9c871074102a6773fa38b6b4b84cffced' in result
    assert 'lower.tex 3c5f8aa9fc475db4ce3f361ca3156e0fcb26d922346470b072e8fcce08a8cad7' in execute(FULL/'combine.py')
    print('The reviewed text and the editorial changes reproduced the article.', flush=True)


def execute(path, *args):
    return subprocess.run([sys.executable, '-E', '-B', '-X', 'utf8', str(path), *map(str, args)],
                          input=b'', cwd=path.parent, check=True,
                          stdout=subprocess.PIPE).stdout.decode('utf8').replace('\r\n', '\n')


def geometry():
    folder = FIVE/'active'
    output = execute(folder/'audit.py', PROOF)
    assert output.splitlines() == read(folder/'audit.txt').splitlines()
    assert 'rejected inconsistent path' in output and 'geometry matched checks.txt' in output
    assert "'positions': 111398" in read(folder/'checks.txt')
    assert execute(CLEAN/'matching.py', PROOF).splitlines() == read(CLEAN/'matching.txt').splitlines()
    result = execute(FULL/'allcentres.py', PROOF)
    assert result.splitlines() == read(FULL/'allcentres.txt').splitlines()
    assert all(s in result for s in ["'orbits': 307", "'positions': 112901", "'boxes': 26890"])
    assert execute(FULL/'limits.py').splitlines()[-1] == 'PASS'
    print('307 markings. 112901 placements. 26890 boxes. Orders 83 to 85 excluded.')
    print('111398 placements. Rejected an inconsistent path.', flush=True)


def totals(rows):
    # The independent check retains all reflections on all 307 marked graphs.
    start = rows.index('candidate marked_pairs assignments boxes depth') + 1
    data = rows[start:start+307]
    sums = {i: [0, 0, 0, 0] for i in range(5)}
    used = set()
    for row in data:
        i, marks, a, n, d = row.split()
        assert 0 <= int(i) < 42 and (i, marks) not in used
        used.add((i, marks))
        assert marks == '-' or re.fullmatch(r'[0-7]-[0-7](?:,[0-7]-[0-7])*', marks)
        s = sums[0 if marks == '-' else len(marks.split(','))]
        s[0] += 1
        s[1] += int(a)
        s[2] += int(n)
        s[3] = max(s[3], int(d))
    assert len(used) == 307
    assert list(sums.values()) == [[4, 516, 9940, 8], [46, 2528, 10134, 17],
                                  [110, 20916, 43470, 13], [105, 75178, 74140, 8],
                                   [42, 129434, 73828, 2]]
    assert rows[start+307:start+312] == ['B '+str(i)+' '+' '.join(map(str, v))
                                         for i, v in sums.items()]
    assert rows[start+312] == 'All markings 307 228572 211512 17' and rows[-1] == 'PASS'


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    sources()
    geometry()
    rows = read(BOTH/'check.txt').splitlines()
    totals(rows)
    start = rows.index('candidate marked_pairs assignments boxes depth') + 1
    try:
        totals(rows[:start]+[rows[start+1]]+rows[start+1:])
    except AssertionError:
        pass
    else:
        raise ValueError('duplicate accepted')
    print('228572 placements in the second table. Rejected a duplicate.')
    integer.constants()
    profile = integer.profile(BANDS/'profile.dat')
    pairs.check(CLEAN, profile)
    print('PASS')


if __name__ == '__main__':
    main()
