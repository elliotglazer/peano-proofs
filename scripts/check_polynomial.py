"""R37. Reassemble the paper and check research, print and link records.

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
E = V / 'evidence/v1.33.0.json'
H = ROOT / 'research/polynomial-density-hales-jewett'
R = ROOT / 'releases/v1.33.0'
G = V / 'r37'
PRINT = G / 'print'
A = H / 'higher-root'
B = A / 'drafts/08'
SOURCE = '218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6'
PREVIOUS = '8abbb8d4523b60bccc97c47263bf3cbfe7567f3668748a69f9b9e6962670661a'


def inventory(data, selected):
    pairs = [line.split('  ', 1) for line in data.splitlines()]
    require(len(pairs) == len(selected) and {s for h, s in pairs} == selected, 'inventory')
    require(all(sha(H/p) == h for h, p in pairs), 'changed input')


def match(row, selected):
    file = row['located']
    require(file in selected and sha(H/file) == row['sha256'], 'historical binding')


def bindings():
    receipt = V/'evidence/v1.32.0.json'
    require(sha(receipt)==PREVIOUS, 'R36 record')
    prior = json.loads(text(receipt))['files']
    prefix = H.relative_to(ROOT).as_posix() + '/'
    before = {p[len(prefix):]: h for p,h in prior.items() if p.startswith(prefix)}
    actual = names(H)
    require(len(before)==1455 and before.keys()<=actual and
            all(sha(H/p)==h for p,h in before.items()), 'R36 archive')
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
        if value=='HA-OLD/readings.tex':
            require(row['manifest']=='higher-polar/notes/input-atoms-01.sha256' and
                    row['row']=='8' and row['name']=='../higher-atoms/readings.tex' and
                    row['sha256']=='1f03f9b4c755a54907d6fdc925005a8ef1d0ba717e285583728f70816a85051b',
                    'missing original')
            external[('readings.tex',row['sha256'])]+=1
        elif value=='HG-P/Protocol_A.md':
            require(row['name'].endswith('pa4/protocol.md'),'protocol origin')
            external[('Protocol_A.md', row['sha256'])] += 1
        elif value.startswith('HJ-H/'):
            name = value[5:]
            require(row['name'].endswith('arrays/source/'+name),'external source')
            external[(name,row['sha256'])] += 1
        else:
            match(row,actual)
            local.append(row)
    reject('historical binding',match,dict(local[0],located='../README.md'),actual)
    reject('historical binding',match,dict(local[0],sha256='0'*64),actual)
    protocol='5171835b01149870c4e49cb547d0f95fb69ad8f4418fd6ff67e971b426f98b75'
    extract='e721127ff02b2b9715eb8ab7effefb049b782c3752494d4efdbb981e5c0a70b5'
    require(external==Counter({('Protocol_A.md',protocol):2,
                                ('hexagon.pdf',SOURCE):4,
                                ('hexagon.txt',extract):4,
                                ('readings.tex','1f03f9b4c755a54907d6fdc925005a8ef1d0ba717e285583728f70816a85051b'):1})
            and protocol in text(A/'PROJECT.md') and
            SOURCE in text(A/'PROJECT.md'), 'preprint record')
    require(len(table)==1434 and len(local)==1423 and
            len({r['manifest'] for r in table})==64,'review scope')
    print(len(before),'earlier files unchanged.',len(selected),'new files.')
    print(len(local),'historical rows matched to files.',len(table)-len(local),
          'metadata rows including 1 unavailable early snapshot(s).')
    print('Rejected duplicate, changed input, unsafe binding and wrong hash.')


def earlier():
    history = H/'higher-alignment/checks/printed.txt'
    labels = {r['label']:r for r in rows(V/'r35/print/labels.tsv')}
    src = text(ROOT/'releases/v1.31.0/four-fillings.tex').splitlines()
    lines = text(history).splitlines()
    require(lines[0]=='label section.theorem-or-subsection tex-line pdf-page',
            'previous label header')
    seen=set()
    for row in lines[1:]:
        name,no,line,page=row.split()
        if name=='subsection':
            j=int(line)
            sec=sum(t.startswith(r'\section{') for t in src[:j])
            start=max(i for i,t in enumerate(src[:j]) if t.startswith(r'\section{'))
            sub=sum(t.startswith(r'\subsection{') for t in src[start:j])
            require(src[j-1].startswith(r'\subsection{') and no==f'{sec}.{sub}', 'prior subsection')
        else:
            t=labels[name]
            # The destination of 41.1 is below the final text on the preceding page.
            page_ok=(t['page'], page)==('167','168') if name=='ff:fields' else t['page']==page
            require(t['line']==line and t['print_number']==no and page_ok,
                    'prior label')
            seen.add(name)
    require(len(seen)==14 and len(lines)==27,'earlier references')
    print('14 named R35 results and 12 subsection lines matched.')
    old=rows(A/'drafts/07/lines.tsv')
    new=rows(B/'lines.tsv')
    require([u['path'] for u in old]==[u['path'] for u in new],
            'earlier draft module order')
    for d in (A/'drafts/07',B):
        lines=(d/'polynomial.tex').read_bytes().splitlines(keepends=True)
        mapping_rows=rows(d/'lines.tsv')
        table={p:h for h,p in (s.split('  ',1) for s in text(d/'INPUTS.sha256').splitlines())}
        source=d.relative_to(H).as_posix()+'/INPUTS.sha256'
        located={r['name']:r['located'] for r in rows(G/'bindings.tsv') if r['manifest']==source}
        require(len(mapping_rows)==len(table)==len(located)==88,'assembly map')
        idx=0
        for r in mapping_rows:
            entry=H/located[r['path']]
            first,last=int(r['first']),int(r['last'])
            require(first==idx+1 and sha(entry)==table[r['path']] and
                    b''.join(lines[first-1:last])==entry.read_bytes().rstrip()+b'\n',
                    'prior ranges')
            if last!=len(lines):
                require(lines[last]==b'\n','blank separator')
            idx=last+1
        require(idx==len(lines)+1,'full text')
    print('Two complete assemblies recovered from 88 inputs each.')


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
    require(end==len(lines) and len(spans)==len({r['path'] for r in spans})==88,'module ranges')


def assembly():
    require((A/'assemble.py').read_bytes()==(B/'assemble.py').read_bytes(),'assembler version')
    with TemporaryDirectory() as tmp:
        proc = run([sys.executable,'-I','-B','-X','utf8',str(A/'assemble.py'),'--check',str(B)],
                   cwd=tmp,stdout=PIPE,stderr=PIPE)
        require(proc.returncode==0 and not proc.stderr and proc.stdout.decode().splitlines()[-1]
                =='88 modules, 709 labels, 2324 references, 129 citations.', 'TeX assembly')
        print(proc.stdout.decode().splitlines()[-1])
    for ext in ['tex','pdf']:
        p = 'polynomial.'+ext
        require((R/p).read_bytes()==(B/p).read_bytes(),'release copy')
    tex = (R/'polynomial.tex').read_bytes()
    spans = rows(B/'lines.tsv')
    mapping(tex,spans)
    reject('module ranges',mapping,tex,spans[1:])
    reject('module ranges',mapping,tex[:-1]+b'x',spans)
    print(len(tex.splitlines()),'source lines mapped. Rejected omitted module and altered line.')


def printing(build,labels,urls,counts):
    require(len(build)==1 and build[0]['article']=='polynomial','print list')
    b = build[0]
    a = b['article']
    src,pdf = R/(a+'.tex'),R/(a+'.pdf')
    require(sha(src)==b['tex'] and sha(pdf)==b['pdf'],'print hashes')
    require(counts[pdf]==int(b['pages'])==358 and int(b['jumps'])==2541 and
            min(map(int,b['margins'].split(',')))>=12 and
            re.fullmatch('[a-f0-9]{64}',b['rgb']), 'print dimensions')
    loc = [(key,str(n)) for n,line in enumerate(text(src).splitlines(),1)
           for key in re.findall(r'\\label\{([^{}]+)\}',line)]
    require(len(loc)==len(dict(loc))==int(b['labels'])==709,'duplicate label')
    require(Counter(loc)==Counter((r['label'],r['line']) for r in labels),'source labels')
    require(all(r['article']==a and r['target'] and 1<=int(r['page'])<=358 for r in labels),
            'target')
    previous = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/research/polynomial-density-hales-jewett/join/drafts/02/ordered-squares.pdf'
    intermediate = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/research/polynomial-density-hales-jewett/four/drafts/06/four-fillings.pdf'
    degree_two = 'https://github.com/elliotglazer/peano-proofs/blob/public-v1.39.0/research/polynomial-density-hales-jewett/letters-root/drafts/03/quadratic.pdf'
    reference = 'https://hexagonmath.org/pdf/2612.02600v1'
    require(len(urls)==int(b['urls'])==5 and
            all(r['article']==a and 358-1<=int(r['page'])<=358 for r in urls) and
            Counter(r['url'] for r in urls)==Counter([degree_two,intermediate,previous,previous,reference]) and
            previous in text(src) and intermediate in text(src) and degree_two in text(src) and
            reference in text(src),'web references')

def navigation():
    papers=text(V/'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    counts={}
    for r in papers.splitlines():
        if r.startswith('| ['):
            name=re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)',r).group(1)
            counts[ROOT/name]=int(r.split('|')[3])
    require((len(counts),sum(counts.values()))==(87,4420),'page counts')
    build,labels,urls=(rows(PRINT/(f+'.tsv')) for f in ('build','labels','urls'))
    printing(build,labels,urls,counts)
    reject('source labels',printing,build,[dict(labels[0],line='0')]+labels[1:],urls,counts)
    reject('web references',printing,build,labels,urls[:-1],counts)
    print('358 pages, 709 labels, 2541 jumps,',len(urls),'URL annotations, four destinations.')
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
    require((math,extra)==(81,6) and local>22589 and docs>1284 and fragments>=1867,'navigation')
    reject('outside repository',destination,ROOT/'README.md','../README.md',counts)
    reject('bad line',destination,ROOT/'README.md','README.md#L0',counts)
    reject('heading',destination,ROOT/'README.md','README.md#missing-heading-r37',counts)
    print(docs,'Markdown documents,',local,'local destinations,',fragments,'fragments.')
    print('Rejected out-of-tree link, invalid line and missing heading.')


if __name__=='__main__':
    require(__debug__ and not sys.argv[1:],'enable assertions and use no arguments')
    names_cached = names(H)
    bindings()
    earlier()
    assembly()
    navigation()
