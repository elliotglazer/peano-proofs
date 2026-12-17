"""R32. Check the four-level article against the module assembly and run both diagnostics."""
from release_text import ROOT, RELEASE, apply_changes, compare, digest, exact, require, run_py
import re


def notes(area):
    # A reverse patch preserves the original wording of the path-edited sources.
    delta = (area/'original-layout.patch').read_bytes()
    restored = {}
    for change in re.split(br'(?m)(?=^--- a/)', delta):
        if not change:
            continue
        m = re.match(br'--- a/([a-zA-Z0-9._/-]+)\n\+\+\+ b/\1\n', change)
        require(m, 'source header')
        name = m[1].decode('ascii')
        path = (area/name).resolve()
        require(area in path.parents and name not in restored and path.suffix in ('.md','.py'),
                'source destination')
        restored[name] = exact(path.read_bytes(), change)
    ia = (area/'review.md').read_text(encoding='utf8')
    for label, name in [('WT-P','wt-polar'), ('WT-Q','wt-stronger'),
                        ('QS','obstruction-scales'), ('FL','four-level')]:
        loc = 'four/' + name + '.md'
        before = restored.get(loc, (area/loc).read_bytes())
        require(label + ' | ' + chr(96) + digest(before) + chr(96) in ia, 'earlier source')
    print('Recovered', len(restored), 'path-edited sources. Matched all four IA4 inputs.')
    prior = (area/'prior.sha256').read_text(encoding='utf8').splitlines()
    for line in prior:
        h, f = line.split('  ', 1)
        require(ROOT in (ROOT/f).resolve().parents and
                digest((ROOT/f).read_bytes()) == h, 'prior project input ' + f)
    print(len(prior), 'original project inputs matched.')
    # These handoff lists bind files before in-repository changes of paths.
    files = area/'attempt/arrays-next/handoff-sha256.txt'
    price = 'attempt/price/checks/three-route.md'
    require(digest(files.read_bytes())=='54780ac145e9d3a57d194459662fe18f4e048e2df5c5364ca26ff6ab55a88023'
            and digest(restored[price])=='5b6b3cbb653c78c7e4aaf4f824971eb2124ac6c2e9293029c7de33bc02428894',
            'abc handoff versions')
    for sub, number, source in [('arrays-next',20,files.read_text(encoding='utf8').splitlines()),
                                ('price',12,restored[price].decode('utf8').split('```text\n')[1]
                                 .split('```')[0].splitlines())]:
        require(len(source)==number,sub+' list')
        for row in source:
            h, f = row.split('  ',1)
            path = 'attempt/'+sub+'/'+f
            require(area in (area/path).resolve().parents and
                    digest(restored.get(path,(area/path).read_bytes()))==h, 'original '+path)
    print('Matched the last 20 array and 12 price handoff files at their original paths.')
    examples = area/'attempt/arrays-next/notes'
    saved = (examples/'unit-test.log').read_bytes()
    require(saved == b'Python 3.9.6\n' + run_py(examples,'unit-test.py'), 'small units')
    print('Optional small unit examples and corruptions reproduced. Three levels remain open.')


def main():
    area = ROOT / 'research/abc-three'
    notes(area)
    old = area/'four/abc4.tex'
    report = run_py(old.parent, 'combine.py', '--verify', old)
    print(report.decode('utf8'),end='')
    current = apply_changes(old, ROOT/'verification/r32/changes/abc4.patch')
    compare(current, RELEASE/'abc4.tex')
    at = b'\nThird, the geometric comparison'
    require(current.split(at)[-1]==old.read_bytes().split(at)[-1] and at in current,
            'unaffected comparison')
    checks = old.parent/'checks'
    diagnostics = run_py(checks,'check_integer_copy.py') + run_py(checks,'check_polar.py')
    compare(diagnostics,area/'audit/controls.log')
    print(diagnostics.decode('utf8'),end='')
    print('Only the explanation of the scale in the introduction changed. No three-level bound checked.')


if __name__ == '__main__':
    main()
