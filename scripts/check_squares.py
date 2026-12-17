"""R34. Rebuild both TeX articles, check archive paths and replay finite examples."""
from collections import Counter
import csv
import json
from pathlib import Path
import re
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory
from release_text import ROOT, digest, require, reject
from check_r32 import destination, text, rows, sha, names, bundle
import check_r32
from check_spheres import within, read_table, run_one, test_record

V = ROOT / 'verification'
E = V / 'evidence/v1.30.0.json'
H = ROOT / 'research/polynomial-density-hales-jewett'
R = ROOT / 'releases/v1.30.0'
PRINT = V / 'r34/print'
J = H / 'join'
TESTS = '''
root/checks/cubes root/checks/orbits root/checks/packing
price/checks/check_binary price/checks/check_hierarchy
pilot-audit/pilot
arithmetic/checks/finite arithmetic/checks/rectangle arithmetic/checks/splice
bridge-energy/obstruction bridge-energy/weyl_controls bridge-join/control
bridge/checks/chart bridge/checks/stars bridge/checks/diffuse bridge/checks/make_short
moments/checks/relations
rank-recurrence/checks/affine rank-recurrence/checks/alternating rank-recurrence/checks/binary
rank-recurrence/joins/count-tests rank-recurrence/joins/mixture-tests
'''.split()

def diagnostics():
    for name in TESTS:
        f = H/(name + '.py')
        if name.startswith(('price/','root/')):
            record = f.with_suffix('.out')
        elif name.startswith('bridge/checks/'):
            record = H/'bridge/results'/(f.stem.removeprefix('make_') + '.txt')
        else:
            record = f.with_suffix('.txt')
        out = run_one(f, isolated=(name != 'bridge-energy/weyl_controls'))
        print(name,digest(out),flush=True)
        test_record(out,record.read_bytes())
    reject('diagnostic output',test_record,out+b'x',record.read_bytes())
    d=H/'loops/checks'
    for mode,name in [([], 'replay.txt'), (['-O'], 'replay-optimized.txt')]:
        both=b''
        for f in ('partial.py','orbits.py','gaussian.py'):
            a=run([sys.executable,'-I','-B','-X','utf8',*mode,f],cwd=d,stdout=PIPE,stderr=PIPE)
            require(not a.returncode and not a.stderr, 'loop replay '+f)
            both+=a.stdout.replace(b'\r\n',b'\n')
        test_record(both,(d/name).read_bytes())
        print('loops/checks/'+name,digest(both))
    certified=text(H/'root/checks/packing.out').splitlines()[1]
    require(certified.startswith('Packing digest ') and
            text(H/'root/checks/digest.out').splitlines()[1]==certified, 'packing mismatch')
    print(len(TESTS)+6,'finite program runs matched. Altered output rejected.')

if __name__=='__main__' and sys.argv[1:]==['--diagnostics']:
    diagnostics()

def bindings():
    extra=[H/'arithmetic/ADDITIVE-SHA256SUMS', H/'price-review/01-SHA256SUMS',
           H/'transfer-review/SHA256SUMS.01', *sorted(H.rglob('*.sha256')),
           *sorted(H.rglob('moments/checks/inputs-*.txt')),J/'drafts/02/inputs.txt']
    tables=sorted(H.rglob('SHA256SUMS'))
    old=Counter()
    total=0
    for t in tables+extra:
        d=str(t.relative_to(H).as_posix())
        start=t.parent
        if d=='price-review/01-SHA256SUMS':
            start=H/'price'
        elif d=='arrays/followup/inputs.sha256':
            start=H/'arrays'
        elif d.startswith('moments/checks/'):
            start=H/'moments'
        elif d.startswith('rank-recurrence/drafts/') and t.name.endswith('.sha256'):
            start=H/'rank-recurrence'
        elif t.name=='inputs.txt':
            start=H
        for h,p in read_table(t):
            file=(start/p).resolve()
            within(file,H)
            # Match the source actually used at each older review.
            original=file
            if p=='../root/plateau.tex' and d in (
                'price-review/01-SHA256SUMS','rank-recurrence/drafts/b01/DEPENDENCIES.sha256',
                'rank-recurrence/drafts/b02/first-inputs.sha256',
                'moments/checks/inputs-binary-02.txt','moments/checks/inputs-binary-03.txt',
                'moments/checks/inputs-binary-04.txt'):
                file=H/'root/drafts/03/plateau.tex'
            if p=='read.tex' and d in ('moments/checks/inputs-03.txt','moments/checks/inputs-04.txt'):
                file=H/'moments/drafts/03/read.tex'
            if d in ('moments/checks/inputs-binary-02.txt','moments/checks/inputs-binary-03.txt'):
                if p=='binary.tex':
                    file=H/'moments/drafts'/(t.stem[-2:]+'-binary.tex')
                if p=='../bridge/short.tex':
                    file=H/'bridge/drafts/03-short.tex'
            if file!=original:
                old[file]+=1
            require(sha(file)==h, 'historical row '+d+' '+p)
            total+=1
    require((len(tables),len(extra),len(old),sum(old.values()))==(35,16,5,12),'source lists')
    n=bundle(H,text(H/'SHA256SUMS'))
    reject('inventory',bundle,H,text(H/'SHA256SUMS')+text(H/'SHA256SUMS').splitlines()[0]+'\n')
    reject('unsafe path',within,H.parent,H)
    print(n,'archived files,',len(tables)+len(extra),'lists,',total,'bindings,',
          sum(old.values()),'earlier bindings to',len(old),'distinct files.')
    print('Rejected duplicate row and out-of-tree source.')

def check_map(table,content):
    lines=content.splitlines(keepends=True)
    prev=0
    for row in table:
        n,a,b,h=row.values()
        a=int(a)
        b=int(b)
        require(n and prev<a<=b<=len(lines) and all(x==b'\n' for x in lines[prev:a-1])
                and digest(b''.join(lines[a-1:b]))==h,'section map')
        prev=b
    require(prev==len(lines),'section map')

def assembly():
    with TemporaryDirectory() as temp:
        tmp=Path(temp)
        b=J/'drafts/02'
        for script in ('assemble.py','paired.py'):
            require(run_one(J/script,temp)==b'','unexpected output')
        for x in ('ordered-squares.tex','ordered-squares.tsv','inputs.txt'):
            require((tmp/x).read_bytes()==(b/x).read_bytes(),x)
        for x in ('ordered-squares.tex','paired.tex'):
            require((tmp/x).read_bytes()==(R/x).read_bytes(),x)
        require((b/'ordered-squares.pdf').read_bytes()==(R/'ordered-squares.pdf').read_bytes(),
                'binary edition')
        table=rows(b/'ordered-squares.tsv')
        content=(R/'ordered-squares.tex').read_bytes()
        check_map(table,content)
        reject('section map',check_map,table[1:],content)
        before=(H/'arithmetic/drafts/06/paired.tex').read_bytes().splitlines(keepends=True)
        after=(R/'paired.tex').read_bytes().splitlines(keepends=True)
        changed=[i for i,(a,b) in enumerate(zip(before,after,strict=True),1) if a!=b]
        require(changed==[1031,1032,1981],'additive edition')
        print(len(table),'sourced sections. Rebuilt the square article and the additive article.')
        print('Replayed the three changed lines in additive draft 06. Rejected missing section.')


def printing(build, labels, urls, counts):
    require(len(build)==2 and {b['article'] for b in build}=={'ordered-squares','paired'},
            'print list')
    cut=['https://hexagonmath.org/pdf/2612.02213v1','https://hexagonmath.org/pdf/2612.02600v1']
    document='research/polynomial-density-hales-jewett/pair-spectral-obstruction-2026-12-17.md'
    prev=json.loads(text(V/'evidence/v1.28.0.json'))['files']
    require(prev[document]==sha(ROOT/document), 'handoff version')
    ref='https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0//'+document
    for b in build:
        a=b['article']
        src,pdf=R/(a+'.tex'),R/(a+'.pdf')
        require(sha(src)==b['tex'] and sha(pdf)==b['pdf'], 'print hashes')
        pages=int(b['pages'])
        require(counts[pdf]==pages and min(map(int,b['margins'].split(',')))>=12 and
                re.fullmatch('[0-9a-f]{64}',b['rgb']), 'print dimensions')
        loc=[(key,str(n)) for n,line in enumerate(text(src).splitlines(),1)
             for key in re.findall(r'\\label\{([^{}]+)\}',line)]
        require(len(loc)==len(dict(loc))==int(b['labels']), 'duplicate label')
        sel=[row for row in labels if row['article']==a]
        require(Counter(loc)==Counter((row['label'],row['line']) for row in sel), 'source labels')
        require(all(row['target'] and 1<=int(row['page'])<=pages for row in sel), 'target')
        for lab in re.findall(r'\\(?:ref|eqref|pageref|autoref)\*?\{([^{}]+)\}',text(src)):
            require(lab in dict(loc), 'broken reference')
        for lab in (('hj:main','hj:end','hj:many','hj:disjoint','hj:two') if a=='ordered-squares'
                    else ('aa:profile','aa:atoms','aa:affine','aa:recurrence','aa:many')):
            require(lab in dict(loc), 'conclusion')
        us=[r for r in urls if r['article']==a]
        expected=cut+[cut[1],ref if a=='ordered-squares' else cut[0]]
        require(len(us)==int(b['urls']) and all(1<=int(r['page'])<=pages for r in us)
                and Counter(r['url'] for r in us)==Counter(expected),'web references')
    require(len(labels)==209 and len(urls)==8 and
            [sum(int(b[f]) for b in build) for f in ('pages','labels','jumps','urls')]==
            [126,209,438,8],'print totals')
    return len(set(row['url'] for row in urls))

def navigation():
    papers=text(V/'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    counts={}
    for r in papers.splitlines():
        if r.startswith('| ['):
            name=re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)',r).group(1)
            counts[ROOT/name]=int(r.split('|')[3])
    require((len(counts),sum(counts.values()))==(84,3665),'page counts')
    build,labels,urls=(rows(PRINT/(f+'.tsv')) for f in ('build','labels','urls'))
    n=printing(build,labels,urls,counts)
    reject('source labels',printing,build,[dict(labels[0],line='0')]+labels[1:],urls,counts)
    reject('web references',printing,build,labels,urls[:-1],counts)
    print('126 pages, 209 labels, 438 jumps,',len(urls),'URLs,',n,'destinations.')
    print('Rejected changed source line and missing web reference.')
    check_r32.THIS=E
    # As in R32, skip variable evaluations in formulas. The six new occurrences
    # are u[j](a) and u[j](a') in bridge-energy/conditioning.md.
    symbols={'-1','5',"E'",'X','Z','n+1','u^{-1}y','v','x','y','z','z-w'}
    docs=local=fragments=math=extra=0
    for doc in sorted(ROOT.rglob('*.md')):
        if '.git' in doc.parts or '__pycache__' in doc.parts:
            continue
        docs+=1
        for i,line in enumerate(text(doc).splitlines(),1):
            for uri in re.findall(r'\]\(([^()\s]+)\)',line):
                if uri.startswith(('https:','http:','mailto:')):
                    continue
                if uri in symbols and not (doc.parent/uri).exists():
                    math+=1
                    continue
                if (doc==H/'bridge-energy/conditioning.md' and
                    uri in ('a',"a'") and ('u[j]('+uri+')') in line):
                    extra+=1
                    continue
                try:
                    destination(doc,uri,counts)
                except (ValueError,KeyError) as e:
                    raise ValueError(f'{doc.relative_to(ROOT)} {i} {uri} {e}') from e
                local+=1
                fragments+='#' in uri
    require((math,extra)==(81,6) and local>18346 and docs>1080 and fragments>=1696,'navigation')
    reject('outside repository',destination,ROOT/'README.md','../README.md',counts)
    reject('bad line',destination,ROOT/'README.md','README.md#L0',counts)
    reject('heading',destination,ROOT/'README.md','README.md#missing-heading-r34',counts)
    print(docs,'Markdown documents,',local,'local destinations,',fragments,'fragments.')
    print('Rejected out-of-tree link, invalid line and missing heading.')

if __name__=='__main__':
    require(sys.argv[1:] in (['--article'],['--diagnostics']), 'mode')
    if sys.argv[1:]==['--article']:
        bindings()
        assembly()
        navigation()
