"""Re-read the assembled interfaces independently of the assembler. Stdlib."""
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
from sys import argv
import re

base = Path(__file__).resolve().parent.parent
def check(condition, message):
    if not condition:
        raise ValueError(message)

def entry(raw):
    return sha256(raw).hexdigest()

def run(version):
    check(re.fullmatch(r'\d+',version), "version")
    folder = base/'join'/'drafts'/version
    sources = dict(join=folder, low=base/'low'/'drafts'/'a4',
                   core=base/'core'/'drafts'/'04', high=base/'high',
                   five=base/'high'/'five-work')
    document = (folder/'pl-spheres.tex').read_bytes()
    lines = document.splitlines(keepends=True)
    print(version,entry(document),len(lines),"lines")
    manifest = (folder/'pl-spheres.tsv').read_text(encoding='utf-8').splitlines()
    check(manifest[0].split() == ['part','start','stop','original','edited'], "header")
    parts = ['join/front','low/statement','join/goal','high/moves','low/easy',
             'low/four','core/coding','core/smoothing','core/transfer',
             'low/third','high/disks','high/handles','high/five','five/cerf',
             'five/collar','five/fixed','five/level','five/surgery','join/end']
    rows = []
    for raw in manifest[1:]:
        name,a,b,h,k = raw.split('\t')
        if name not in parts:
            continue
        i,j = int(a),int(b)
        check(1 <= i <= j <= len(lines), "interval")
        check(lines[i-2].strip() == ('% ===== '+name+'.tex =====').encode(), "title")
        group,short = name.split('/')
        source = (sources[group]/(short+'.tex')).read_bytes()
        combined = b''.join(lines[i-1:j])
        check(entry(source)==h and entry(combined)==k,name)
        if name=='low/statement':
            check(source==(sources['high']/'common'/'statement.tex').read_bytes(),"common")
        if name=='high/moves':
            check(source==(sources['high']/'history'/'01'/'moves.tex').read_bytes(),"moves")
        left = source.rstrip(b'\n').decode().splitlines()
        right = combined.rstrip(b'\n').decode().splitlines()
        changes = list(unified_diff(left,right,n=0))
        print(name, i,j, 'amended' if changes else 'same ignoring terminal blank lines')
        if changes:
            print('\n'.join(l for l in changes[2:] if not l.startswith('@@')))
        rows.append(name)
    check(rows==parts,"sequence")
    body = document.decode()
    for label in ['lo:predicate','lo:goal','pl:main','hi:moves','lo:n4',
                  'lo:through','hi:product','hi:fill','hi:large','v:five','v:allhigh','pl:conclusion']:
        check(body.count(r'\label{'+label+'}')==1,label)
    print("all joined interfaces checked")

for version in argv[1:] or ['01']:
    run(version)
