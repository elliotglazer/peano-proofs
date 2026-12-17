"""R32. Replay the earlier and amended arithmetic comparisons."""
from release_text import ROOT, RELEASE, apply_changes, compare, digest, exact, replay, require, run_py
from hashlib import sha1
import re
import subprocess
import sys
from protocol_a import normalise

R = ROOT/'research'
V = ROOT/'verification/r32'
I = R/'isigma1'
W = R/'isigma1-review'
C = V/'changes'


def blob(path, expected):
    data = path.read_bytes()
    h = sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()
    require(h == expected, 'earlier project argument ' + path.name)
    print(path.relative_to(ROOT).as_posix(), h, digest(data))


def changes():
    blob(R/'erh/erh.tex', '71150d28b816c1bbf61127aa79af385f6b254f98')
    blob(V/'earlier/schanuel-review.tex.txt', '1e2e689f0c430bf47214cf22000551a3b1c0ade4')
    for name, expected, patches in [
        ('erh-isigma1', 'ce13a26680b44cd44eae7d16a865c06948c688772c2e3b2e803f4574eee7a57d',
         [W/'suggestions/erh-conventions.patch']),
        ('schanuel-isigma1', 'b4a298c3d1ea99ac4a00b6f68ae15c29a1b587456d28c9746b510e8f750c5a23',
         [W/'suggestions/schanuel-constant.patch',W/'schanuel/amend/schanuel-math.patch']),
    ]:
        base = apply_changes(I/(name+'.tex'), *patches)
        require(digest(base)==expected, 'amended text '+name)
        new = exact(base, (C/(name+'.patch')).read_bytes())
        first = base.index(b'\\tableofcontents')
        stop = b'\\begin{thebibliography}'
        require(base[first:base.index(stop)] ==
                new[new.index(b'\\tableofcontents'):new.index(stop)], 'body comparison')
        mark = rb'^% ---- (.+?) ----$'
        original = re.findall(mark, (I/(name+'.tex')).read_bytes(), re.M)
        require(original==re.findall(mark,new,re.M), 'component order')
        print(len(original), 'components, unchanged mathematical body across edition and citation edits')
        if name=='schanuel-isigma1':
            compare(new, V/'earlier/pre-anchors/schanuel-isigma1.tex')
            require(digest(new)=='4d1b069fd38efed88bb70f41bbc74b1bee6513e62ea0bc32c447ee5b7a6b86a5',
                    'copy before anchor clarification')
            patch = (C/'schanuel-anchors.patch').read_bytes()
            require(patch.count(b'\n@@ -')==4, 'four clarifications')
            new = exact(new,patch)
            require(digest(new)=='815357e8e8264cc297b0447136da8e1b6006547c4c6ceb77d43849de43bc93c1'
                    and original==re.findall(mark,new,re.M), 'anchor restrictions')
            compare(new, V/'earlier/pre-height/schanuel-isigma1.tex')
            patch = (C/'schanuel-height.patch').read_bytes()
            require(patch.count(b'\n@@ -')==3, 'three height references')
            new = exact(new,patch)
            require(digest(new)=='7dee7287e6fd9a1d1224681efd139ac89f45952e9872527c2017d67f7a7dcc2f'
                    and original==re.findall(mark,new,re.M), 'primitive minimal polynomials')
        compare(new, RELEASE/(name+'.tex'))


def with_version(data, out):
    # The first line records the interpreter used for the original reading.
    header, payload = out.read_bytes().split(b'\n',1)
    require(header==b'Python 3.12.14', 'historical interpreter')
    require(payload==data, 'different arithmetic output '+out.name)
    print(out.relative_to(ROOT).as_posix(),digest(payload))


def main():
    changes()
    # The original receipts captured stdout only. Check the test stream separately.
    proc = subprocess.run([sys.executable,'-B','-I','-X','utf8','check.py','--examples'],
                          cwd=I, capture_output=True, check=True)
    compare(proc.stdout, W/'diagnostics/diagnostics.log')
    report = normalise(proc.stderr)
    require(report.count(' ... ok\n') == 8 and report.endswith('Ran 8 tests\n\nOK\n'),
            'eight criterion tests')
    print(report,end='')
    replay(W/'diagnostics','maxwell.py','maxwell.txt')
    with_version(run_py(I,'schanuel_trace.py') +
                 run_py(I,'checks/qfinal-controls.py','schanuel_trace.py'),
                 W/'schanuel/replay-controls.txt')
    with_version(run_py(W/'schanuel','test_numerical.py',I/'schanuel_trace.py'),
                 W/'schanuel/test_numerical.txt')
    for script, out in [('graph_instance.py','graph-instance.log'),('cyclotomic.py','cyclotomic.log')]:
        here = W/'erh-extras'
        with_version(run_py(here,script), here/out)
    weak = W/'weak-use'
    replay(weak,'source_map.py','source_map.tsv')
    pins = (weak/'prior.sha256').read_text(encoding='utf8').splitlines()
    deps = dict(row.split('  ',1)[::-1] for row in pins)
    require(len(deps) == len(pins) == 25, 'weak reading inventory')
    for file,h in deps.items():
        require(ROOT in (ROOT/file).resolve().parents and digest((ROOT/file).read_bytes()) == h,
                'earlier weak reading input ' + file)
    print('Matched 25 additional inputs for the Schanuel dependency audit.')
    extra = R/'goldbach-isigma1/extras'
    replay(extra/'erh-qualification','sources.py','sources.txt')
    for name,output in [('compare','compare'),('label-test','labels'),('carry','carry')]:
        replay(extra/'erh-logical/checks',name+'.py',output+'.log')
    for name in ('edition', 'exact', 'phases', 'graph'):
        replay(extra/'erh-central/checks',name+'.py',name+'.out')
    print('Checkpoint examples, joint choices, exact copies, phases, graph, carry, plane and cyclotomic controls matched.')


if __name__ == '__main__':
    main()
