"""R35. Reassemble the paper and check research, print and link records.

Use Python 3.11+ with the standard library only. No download or TeX is
needed. Recompilation and comparison of rendered pages are separate.
"""
from collections import Counter
import json
from pathlib import Path
import re
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory
import check_r32
from check_r32 import destination, text, rows, sha, names
from release_text import ROOT, digest, require, reject

V = ROOT / 'verification'
E = V / 'evidence/v1.31.0.json'
H = ROOT / 'research/polynomial-density-hales-jewett'
R = ROOT / 'releases/v1.31.0'
G = V / 'r35'
PRINT = G / 'print'
A = H / 'four'
B = A / 'drafts/06'
SOURCE = '218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6'
PREVIOUS = '5e4f7f9bdbf5e87ada19242731d95a17453db71dea49806a50d61ae87052c7f2'


def inventory(data, selected):
    pairs = [line.split('  ', 1) for line in data.splitlines()]
    require(len(pairs) == len(selected) and {s for h, s in pairs} == selected, 'inventory')
    require(all(sha(H/p) == h for h, p in pairs), 'changed input')


def match(row, selected):
    file = row['located']
    require(file in selected and sha(H/file) == row['sha256'], 'historical binding')


def bindings():
    receipt = V/'evidence/v1.30.0.json'
    require(sha(receipt)==PREVIOUS, 'R34 record')
    prior = json.loads(text(receipt))['files']
    prefix = H.relative_to(ROOT).as_posix() + '/'
    before = {p[len(prefix):]: h for p,h in prior.items() if p.startswith(prefix)}
    actual = names(H)
    require(len(before)==471 and before.keys()<=actual and
            all(sha(H/p)==h for p,h in before.items()), 'R34 archive')
    require((H/'join/build/ordered-squares.tex').read_bytes()==
            (ROOT/'releases/v1.30.0/ordered-squares.tex').read_bytes(), 'working copy of R34')
    selected = actual-before.keys()
    data = text(G/'research.sha256')
    inventory(data,selected)
    reject('inventory',inventory,data+data.splitlines()[0]+'\n',selected)
    reject('changed input',inventory,('a' if data[0]!='a' else '0')+data[1:],selected)
    # The release contains earlier working inputs at a variety of relative
    # locations. Match the recorded name and row before checking actual bytes.
    expected = []
    for f in sorted(selected):
        if f.endswith('.pdf'):
            continue
        for i,line in enumerate(text(H/f).splitlines(),1):
            m = re.fullmatch(r'([0-9a-f]{64})\s+(.+)',line)
            if m:
                expected.append((f,str(i),*m.groups()))
            elif line.strip() and ((H/f).name in ('SHA256SUMS','MANIFEST.txt','checks.txt')
                                   or f.endswith('.sha256')):
                raise ValueError('bad digest row '+f)
    table = rows(G/'bindings.tsv')
    require(Counter(expected)==Counter((r['manifest'],r['row'],r['sha256'],r['name'])
                                      for r in table),'binding coverage')
    external = Counter()
    local = []
    for row in table:
        value = row['located']
        if value.startswith('HJ-H/'):
            name = value[5:]
            require(row['name']=='../arrays/source/'+name,'external source')
            external[(name,row['sha256'])] += 1
        else:
            match(row,actual)
            local.append(row)
    reject('historical binding',match,dict(local[0],located='../README.md'),actual)
    reject('historical binding',match,dict(local[0],sha256='0'*64),actual)
    pages = set(range(48,51))|set(range(56,60))|{61}|set(range(74,85))
    require(len(external)==20 and set(external.values())=={2}
            and {k[0] for k in external}=={'hexagon.pdf'}|{f'{i:03d}.txt' for i in pages}
            and external['hexagon.pdf',SOURCE]==2 and SOURCE in text(A/'PROJECT.md'),
            'preprint record')
    require(len(table)==1542 and len(local)==1502 and
            len({r['manifest'] for r in table})==84,'review scope')
    for doc,source,n in [('2d4a82c0-01-shear','lower-pair/drafts/01-shear',6832),
                         ('51c1aa9b-diagonal','diagonal/diagonal',22345),
                         ('c7962b11-markers','arity/markers',10616)]:
        require((A/'notes/recovered'/(doc+'.tex')).read_bytes()==(H/(source+'.tex')).read_bytes()[:n],
                'reconstruction')
    print(len(before),'earlier files unchanged.',len(selected),'new files.')
    print(len(local),'historical rows matched to files. 40 external records checked as metadata.')
    print('Three prefixes verified. Rejected duplicate, changed input, unsafe binding and wrong hash.')


def mapping(data, spans):
    lines = data.splitlines(keepends=True)
    end = 0
    for r in spans:
        a,b = int(r['first']),int(r['last'])
        path = r['path']
        require(path in names_cached and a==(end+2 if end else 1) and
                (not end or lines[end]==b'\n') and a<=b<=len(lines)
                and b''.join(lines[a-1:b])==(H/path).read_bytes().rstrip()+b'\n','module ranges')
        end = b
    require(end==len(lines) and len(spans)==len({r['path'] for r in spans})==61,'module ranges')


def assembly():
    require((A/'assemble.py').read_bytes()==(B/'assemble.py').read_bytes(),'assembler version')
    with TemporaryDirectory() as tmp:
        proc = run([sys.executable,'-I','-B','-X','utf8',str(A/'assemble.py'),'--check',str(B)],
                   cwd=tmp,stdout=PIPE,stderr=PIPE)
        require(proc.returncode==0 and not proc.stderr and proc.stdout.decode().splitlines()[-1]
                =='61 modules, 391 labels, 1203 references, 55 citations.', 'TeX assembly')
        print(proc.stdout.decode().splitlines()[-1])
    for ext in ['tex','pdf']:
        p = 'four-fillings.'+ext
        require((R/p).read_bytes()==(B/p).read_bytes(),'release copy')
    tex = (R/'four-fillings.tex').read_bytes()
    spans = rows(B/'lines.tsv')
    mapping(tex,spans)
    reject('module ranges',mapping,tex,spans[1:])
    reject('module ranges',mapping,tex[:-1]+b'x',spans)
    print(len(tex.splitlines()),'source lines mapped. Rejected omitted module and altered line.')


def printing(build,labels,urls,counts):
    require(len(build)==1 and build[0]['article']=='four-fillings','print list')
    b = build[0]
    a = b['article']
    src,pdf = R/(a+'.tex'),R/(a+'.pdf')
    require(sha(src)==b['tex'] and sha(pdf)==b['pdf'],'print hashes')
    require(counts[pdf]==int(b['pages'])==222 and int(b['jumps'])==1311 and
            min(map(int,b['margins'].split(',')))>=12 and
            re.fullmatch('[a-f0-9]{64}',b['rgb']), 'print dimensions')
    loc = [(key,str(n)) for n,line in enumerate(text(src).splitlines(),1)
           for key in re.findall(r'\\label\{([^{}]+)\}',line)]
    require(len(loc)==len(dict(loc))==int(b['labels'])==391,'duplicate label')
    require(Counter(loc)==Counter((r['label'],r['line']) for r in labels),'source labels')
    require(all(r['article']==a and r['target'] and 1<=int(r['page'])<=222 for r in labels),
            'target')
    previous = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/research/polynomial-density-hales-jewett/join/drafts/02/ordered-squares.pdf'
    reference = 'https://hexagonmath.org/pdf/2612.02600v1'
    require(len(urls)==int(b['urls'])==3 and
            all(r['article']==a and int(r['page'])==222 for r in urls) and
            Counter(r['url'] for r in urls)==Counter([previous,previous,reference]) and
            previous in text(src) and reference in text(src),'web references')

def navigation():
    papers=text(V/'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    counts={}
    for r in papers.splitlines():
        if r.startswith('| ['):
            name=re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)',r).group(1)
            counts[ROOT/name]=int(r.split('|')[3])
    require((len(counts),sum(counts.values()))==(85,3887),'page counts')
    build,labels,urls=(rows(PRINT/(f+'.tsv')) for f in ('build','labels','urls'))
    printing(build,labels,urls,counts)
    reject('source labels',printing,build,[dict(labels[0],line='0')]+labels[1:],urls,counts)
    reject('web references',printing,build,labels,urls[:-1],counts)
    print('222 pages, 391 labels, 1311 jumps,',len(urls),'URL annotations, two destinations.')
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
    reject('heading',destination,ROOT/'README.md','README.md#missing-heading-r35',counts)
    print(docs,'Markdown documents,',local,'local destinations,',fragments,'fragments.')
    print('Rejected out-of-tree link, invalid line and missing heading.')


if __name__=='__main__':
    require(__debug__ and not sys.argv[1:],'enable assertions and use no arguments')
    names_cached = names(H)
    bindings()
    assembly()
    navigation()
