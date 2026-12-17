"""Replay the PL manuscript assembly, working versions, controls and scope.
Only the explicitly listed Python commands are run. No network, Git, TeX,
external source files or nonstandard libraries are required for this check.
"""
from collections import Counter
from pathlib import Path
import csv
from hashlib import sha256
import json
import re
from subprocess import run, PIPE
import sys
from release_text import ROOT, digest, require, reject
from check_r32 import links as old_links, text, rows, sha, names, bundle
import check_r32

V = ROOT / 'verification'
E = V / 'evidence/v1.29.0.json'
H = ROOT / 'research/pl-spheres'
PAIR = ROOT / 'releases/v1.29.0/pl-spheres'
LOG = V / 'r33'
PRINT = LOG / 'print'
J = H / 'join'
VERSION = '02'
TESTS = '''
core/checks/margins
core-second/defect core-second/jets core-second/patch/compare
five-skeptical/controls
high/audit high/audit_blocks high/five-work/audit_models high/five-work/challenge_models
high-fixed-review/diagnostics high-uniform/ambient
low/checks/check_geometry low/checks/check_moves low/checks/check_saddles
low-ricci/controls low-ricci/spacetime low-topology/diamond low-topology/surfaces
predicate-audit/certificates predicate-audit/faces predicate-audit/inventory
predicate-audit/joined predicate-audit/links
width-review/branches width-review/slices width-review/stress_jets width-review/assembly/consumer
'''.split()

def within(p, root):
    require(p.is_relative_to(root), 'unsafe path')

def read_table(table):
    seen = set()
    for s in text(table).splitlines():
        if not s or s.startswith('#'):
            continue
        value, name = s.split(None,1)
        require(name not in seen and re.fullmatch('[a-f0-9]{64}',value), 'bad digest row')
        seen.add(name)
        yield value, name

def bindings():
    # Resolve the relative paths at the stage where each assessment was made.
    early = {('a1','coding.tex'):'01', ('a1','limits.tex'):'01',
             ('a2','limits.tex'):'02', ('a3','transfer.tex'):'03'}
    sources = sorted([*H.rglob('*.sha256'),H/'high-fixed-review/SHA256-review-03'])
    tables = sorted(H.rglob('SHA256SUMS'))
    n = b = changes = 0
    for t in tables+sources:
        for value, name in read_table(t):
            p = t.parent/name
            if t.name=='CORE.sha256':
                p = H/'low'/name
                stage = early.get((t.parent.name,p.name))
                if stage:
                    p = H/'core/drafts'/stage/p.name
                    changes += 1
            elif t.name=='core-at-start.sha256' and p.name=='transfer.tex':
                p = H/'core/drafts/03/transfer.tex'
                changes += 1
            p = p.resolve()
            within(p,ROOT if t in sources else H)
            require(sha(p)==value, 'provenance '+str(t.relative_to(H))+' '+name)
            n+=1
            b+=t in sources
    require(changes==5, 'core historical versions')
    total = bundle(H,text(H/'SHA256SUMS'))
    reject('inventory',bundle,H,text(H/'SHA256SUMS')+text(H/'SHA256SUMS').splitlines()[0]+'\n')
    reject('unsafe path',within,H.parent,H)
    print('PL archive:',total,'files.',len(tables),'lists and',len(sources),'source tables,',
          n,'file uses including',b,'source bindings and',changes,'earlier versions.')
    print('Rejected repeated row and an outside path.')

def run_one(source, *args, isolated=True):
    cmd = [sys.executable, '-I' if isolated else '-E', '-B', '-X', 'utf8',
           source.name,*map(str,args)]
    child = run(cmd,cwd=source.parent,stdout=PIPE,stderr=PIPE)
    require(not child.returncode and not child.stderr,
            source.name+' failed '+child.stderr.decode('utf8',errors='replace')[-500:])
    return child.stdout.replace(b'\r\n', b'\n')

def test_record(actual, expected):
    require(actual == expected, 'diagnostic output')

def checks():
    for name in TESTS:
        f = (H/name).with_suffix('.py')
        result = run_one(f, isolated=(f.name!='challenge_models.py'))
        want = f.with_name(f.name.removeprefix('check_')).with_suffix('.txt').read_bytes()
        if name=='high-fixed-review/diagnostics':
            # A header identifies the interpreter. Check it before comparing the payload.
            first,result = result.split(b'\n',1)
            old,want = want.split(b'\n',1)
            require(old==b'Python 3.9.6' and first==
                    ('Python %d.%d.%d' % sys.version_info[:3]).encode('ascii'), 'runtime')
        test_record(result,want)
        print(name, digest(result))
    reject('diagnostic output',test_record,result+b'!',want)
    print(len(TESTS),'diagnostics reproduced. Rejected altered output.')

def map_rows(data, content):
    body = content.splitlines(keepends=True)
    entries = list(csv.DictReader(data.decode('utf8').splitlines(),delimiter='\t'))
    keys = [t['part'] for t in entries]
    require(len(entries)==len(set(keys))==42, 'part list')
    paths = {'join': J, 'low':H/'low', 'core':H/'core/drafts/04',
             'high':H/'high', 'five':H/'high/five-work'}
    previous = 0
    for t in entries:
        k = t['part']
        d,f=k.split('/')
        a,b=int(t['start']),int(t['stop'])
        require(a>previous+1 and b>=a and body[a-2].strip()==('% ===== '+k+'.tex =====').encode(),
                'source range')
        require(t['original']==sha(paths[d]/(f+'.tex')) and
                t['edited']==digest(b''.join(body[a-1:b])), 'source hash')
        previous=b
    return entries

def article():
    driver = J/'assemble.py'
    table = run_one(driver,'--map')
    content = run_one(driver)
    t = PAIR.with_suffix('.tex')
    p = PAIR.with_suffix('.pdf')
    two=J/'drafts'/VERSION
    require(t.read_bytes()==content==(two/t.name).read_bytes() and
            p.read_bytes()==(two/p.name).read_bytes(), 'assembled pair')
    require((two/'pl-spheres.tsv').read_bytes()==table, 'map')
    for f in ('front.tex','goal.tex','end.tex','methods.tex','assemble.py','revisions.py'):
        require(sha(J/f)==sha(two/f),'assembler input')
    entries = map_rows(table,content)
    first = entries[0]['edited'].encode()
    bad = table.replace(first,b'f'*64,1)
    reject('source hash',map_rows,bad,content)
    print(run_one(driver,'--verify',t).decode().strip())
    print('Source ranges and inputs matched. A modified map digest was rejected.')

def printing(report, counts, labels, urls, sources):
    article = PAIR.name
    tex,pdf = (PAIR.with_suffix(x) for x in ('.tex','.pdf'))
    t = text(tex)
    require(report['article']==article and report['tex']==sha(tex) and report['pdf']==sha(pdf),
            'print files')
    require(int(report['pages'])==counts[pdf] and
            min(map(int,report['margins'].split(',')))>=12 and
            re.fullmatch('[0-9a-f]{64}',report['rgb']), 'printed pages')
    loc = [(key,str(i)) for i,line in enumerate(t.splitlines(),1)
           for key in re.findall(r'\\label\{([^{}]+)\}',line)]
    require(len(loc)==len(dict(loc))==int(report['labels']) and
            Counter(loc)==Counter((x['label'],x['line']) for x in labels), 'label coverage')
    require(all(x['target'] and x['print_number'] for x in labels), 'label destinations')
    require(int(report['urls'])==len(urls) and int(report['jumps'])>=len(labels) and
            all(x['article']==article and 1<=int(x['page'])<=counts[pdf] for x in labels+urls),
            'page records')
    require(len(sources)==len({r['url'] for r in sources}) and
            {x['url'] for x in sources}=={x['url'] for x in urls},'reference inventory')
    prefix='https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0//'
    inputs = json.loads(text(V/'evidence/v1.27.0.json'))['files']
    for entry in sources:
        url=entry['url']
        require(url.startswith('https://') and entry['use'].strip(),'URL')
        if url.startswith(prefix):
            file = url[len(prefix):]
            require(entry['kind']=='project' and file in inputs and
                    sha(ROOT/file)==inputs[file], 'linked input')
        else:
            require(entry['kind'] in ('method','published'), 'source kind')
    for ident in ('lo:goal','lo:predicate','pl:main','lo:through','lo:three','lo:n4',
                  'hi:large','v:five','v:allhigh','pl:conclusion'):
        require(ident in dict(loc), 'missing conclusion')

def navigation():
    current = text(V/'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    counts = {}
    for row in current.splitlines():
        if row.startswith('| ['):
            name = re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)',row).group(1)
            counts[ROOT/name]=int(row.split('|')[3])
    require(len(counts)==82 and sum(counts.values())==3539,'all pages')
    report, = rows(PRINT/'build.tsv')
    lab,urls,sources=(rows(PRINT/f) for f in ('labels.tsv','urls.tsv','sources.tsv'))
    printing(report, counts, lab, urls, sources)
    reject('label coverage',printing,report,counts,lab[1:],urls,sources)
    reject('reference inventory',printing,report,counts,lab,urls,sources[:-1])
    print(report['pages'],'pages,',len(lab),'labels,',report['jumps'],'internal jumps,',
          len(urls),'printed web links,',len(sources),'distinct destinations.')
    print('Rejected incomplete label and reference records.')
    # Allow the new evidence file alone to be absent during initial recording.
    check_r32.THIS = E
    old_links(counts)

if __name__ == '__main__':
    bindings()
    article()
    checks()
    navigation()
