"""R39. Reassemble three papers and check research, print and link records.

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
E = V / 'evidence/v1.35.0.json'
H = ROOT / 'research/polynomial-density-hales-jewett'
R = ROOT / 'releases/v1.35.0'
G = V / 'r39'
PRINT = G / 'print'
A = H / 'phase-root/log'
B = A / 'drafts/04'
SOURCE = '218e4f3b1e3e2061108791120321b50e82fab0000ef7cfe90ff3c32fd45db8f6'
PREVIOUS = '54b6a8ec548496d94f6ffc06bee4ff3acf70e58c739419d13457d748da44d7bf'


def inventory(data, selected):
    pairs = [line.split('  ', 1) for line in data.splitlines()]
    require(len(pairs) == len(selected) and {s for h, s in pairs} == selected, 'inventory')
    require(all(sha(H/p) == h for h, p in pairs), 'changed input')


def match(row, selected):
    file = row['located']
    require(file in selected and sha(H/file) == row['sha256'], 'historical binding')


def validate_new(p, prior):
    require(p not in prior and (ROOT/p).is_file(),'earlier collision')


def bindings():
    receipt = V/'evidence/v1.34.0.json'
    require(sha(receipt)==PREVIOUS, 'R38 record')
    prior = json.loads(text(receipt))['files']
    replacements={p.relative_to(G/'previous').as_posix()[:-4]:p for p in (G/'previous').rglob('*.txt')}
    require(len(replacements)==12 and replacements.keys()<=prior.keys() and
            {f for f,h in prior.items() if sha(ROOT/f)!=h}==replacements.keys() and
            all(sha(p)==prior[f] for f,p in replacements.items()),'changes to earlier files')
    reject('earlier collision',validate_new,'verification/scales.md',prior)
    validate_new('verification/phase-tests.md',prior)
    print(len(prior),'earlier inputs checked,',len(replacements),'backups. Rejected a name collision.')
    prefix = H.relative_to(ROOT).as_posix() + '/'
    before = {p[len(prefix):]: h for p,h in prior.items() if p.startswith(prefix)}
    actual = names(H)
    require(len(before)==2394 and before.keys()<=actual and
            all(sha(H/p)==h for p,h in before.items()), 'R38 archive')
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
        if value=='PR-P/Protocol_A.md':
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
    require(external==Counter({('Protocol_A.md',protocol):1,
                                ('hexagon.pdf',SOURCE):0,
                                ('hexagon.txt',extract):0})
            and protocol in text(A/'PROJECT.md') and
            SOURCE in text(H/'phase-root/PROJECT.md'), 'preprint record')
    require(len(table)==805 and len(local)==804 and
            len({r['manifest'] for r in table})==51,'review scope')
    print(len(before),'earlier files unchanged.',len(selected),'new files.')
    print(len(local),'historical rows matched to files.',len(table)-len(local),
          'metadata rows for pinned sources.')
    print('Rejected duplicate, changed input, unsafe binding and wrong hash.')


BOOKS = {'scales': ['scales: 25 modules, 115 labels, 249 references, 28 citations.', 49, 115, 299, 3], 'gaps': ['gaps: 6 modules, 33 labels, 61 references, 18 citations.', 15, 33, 85, 3], 'fifths': ['fifths: 13 modules, 54 labels, 102 references, 24 citations.', 24, 54, 138, 3]}
URLS = {'https://github.com/elliotglazer/peano-proofs/blob/'
        '6eb7cd9a5f182bf86c28088ad51c188f70339b98/releases/v1.33.0/polynomial.pdf',
        'https://github.com/elliotglazer/peano-proofs/blob/'
        '8337e92e7b579d8cc5a0766a9744753b1c2ae2cd/releases/v1.34.0/pairs.pdf'}


def earlier():
    require((A/'pairs.tsv').read_bytes()==(V/'r38/print/labels.tsv').read_bytes(),'prior index')
    ref=ROOT/'releases/v1.34.0/pairs.tex'
    require(ref.read_bytes()==(H/'phase-root/drafts/04/pairs.tex').read_bytes(),'R38 working copy')
    index = {row['label']:row for row in rows(A/'pairs.tsv')}
    source_lines=text(ref).splitlines()
    for key,q in index.items():
        require(q['article']=='pairs' and r'\label{'+key+'}' in source_lines[int(q['line'])-1],
                'prior line')
    p = {i['label']:i for i in rows(V/'r37/print/labels.tsv')}
    book=text(ROOT/'releases/v1.33.0/polynomial.tex').splitlines()
    for key,num in (('hg:15.1','15.1'),('hg:tables','0'),('hg:1.1','1.1'),('hg:frequency','84.2')):
        require(p[key]['print_number']==num and r'\label{'+key+'}' in book[int(p[key]['line'])-1],
                'earlier result')
    print(len(index),'R38 coordinates and four R37 locations checked.')
    require((H/'higher-root/drafts/08/polynomial.tex').read_bytes()==
            (ROOT/'releases/v1.33.0/polynomial.tex').read_bytes(),'R37 working copy')
    return index


def reconstructions():
    q=H/'phase-ordered/log'
    first=(q/'drafts/01/sparse-reconstruction.tex').read_bytes().split(b'\n',1)[1]
    corrected=(q/'drafts/01/sparse-corrected.tex').read_bytes()
    original=(q/'drafts/02/sparse.tex').read_bytes()
    def verify(old,early,current):
        require(old.count(b'\\suM_w')==4 and old.replace(b'\\suM_w',b'\\sum_w')==early and
                current==original and current.replace(b'M',b'm').replace(b'm_w',b'M_w').replace(
                    b'\\suM_w',b'\\sum_w')==early,'reconstruction')
    verify(first,corrected,(q/'sparse.tex').read_bytes())
    reject('reconstruction',verify,first.replace(b'\\suM_w',b'\\sum_w',1),corrected,original)
    require(sha(q/'drafts/01/sparse-corrected.tex').startswith('62bd280a') and
            '62bd280a' in text(q/'checks/sparse.md'),'historical prefix')
    for d,h in [('02a','0b56b7ad27f58f3cf53d6f9b1f6dc30053ddb14be60a311881066d8181d823ed'),
                ('02b','b1a0b29fe4256e2fbe69149987c69181140f122c92c744813edc7cad614c7c81')]:
        require(sha(A/'drafts'/d/'fifths/fifths.tex')==h and
                h in text(H/'phase-walsh/log/LEDGER.md'),'retained assembly digest')
    print('Two full article digests and one reconstructed prefix checked. Rejected a changed substitution.')


def convert(s,first,path,index,refs):
    def fix(m):
        line=str(first+s.count('\n',0,m.start()))
        def code(k):
            label=k.group(0)
            num=index[label]['print_number']
            require(num,'prior number')
            refs.append(dict(line=line,label=label,number=num,page=index[label]['page'],path=path))
            return num
        return re.sub(r'[a-z][a-z0-9]*:[a-z0-9-]+',code,m.group())
    return re.sub(r'\\cite\[[^]]*\]\{R38\}',fix,s)


def mapping(lines,spans,table,located,index,expected):
    check=[]
    end=0
    require(len(spans)==len({r['path'] for r in spans})==len(table)-1,'module ranges')
    require(table['phase-root/log/pairs.tsv']==sha(A/'pairs.tsv'),'numbers')
    for r in spans:
        a,b,path=int(r['first']),int(r['last']),r['path']
        require(path in table and a==(end+2 if end else 1) and a<=b<=len(lines)
                and (not end or lines[end]=='\n'), 'module ranges')
        p=H/located[path]
        require(sha(p)==table[path], 'source snapshot')
        converted=convert(text(p).rstrip(),a,path,index,check)
        require(''.join(lines[a-1:b])==converted+'\n','source content')
        end=b
    require(end==len(lines),'module ranges')
    require(check==expected and check, 'reading locations')


def assembly():
    index=earlier()
    dirs=sorted(p.parent for p in (A/'drafts').glob('*/*/INPUTS.sha256'))
    require(len(dirs)==12 and set(i.name for i in dirs if i.parent==B)==set(BOOKS),
            'draft directories')
    records=rows(G/'bindings.tsv')
    count=0
    for d in dirs:
        name=d.name
        data=(d/(name+'.tex')).read_text(encoding='utf8').splitlines(keepends=True)
        mapping_rows=rows(d/'lines.tsv')
        table={p:h for h,p in (s.split('  ',1) for s in text(d/'INPUTS.sha256').splitlines())}
        source=d.relative_to(H).as_posix()+'/INPUTS.sha256'
        located={r['name']:r['located'] for r in records if r['manifest']==source}
        require(len(mapping_rows)+1==len(table)==len(located),'assembly map')
        expected=rows(d/'readings.tsv')
        mapping(data,mapping_rows,table,located,index,expected)
        count+=len(expected)
        if d.parent!=B:
            continue
        reject('module ranges',mapping,data,mapping_rows[1:],table,located,index,expected)
        reject('source content',mapping,data[:-1]+['changed\n'],mapping_rows,table,located,index,expected)
        reject('reading locations',mapping,data,mapping_rows,table,located,index,expected[1:])
        with TemporaryDirectory() as tmp:
            p=run([sys.executable,'-I','-B','-X','utf8',str(A/'assemble.py'),name,'--check',str(d)],
                  cwd=tmp,stdout=PIPE,stderr=PIPE)
            require(p.returncode==0 and not p.stderr and p.stdout.decode().splitlines()[-1]
                    ==BOOKS[name][0], 'TeX assembly')
            print(p.stdout.decode().splitlines()[-1],len(data),'lines,',len(expected),'number conversions.')
        for ext in ['tex','pdf']:
            q=name+'.'+ext
            require((R/q).read_bytes()==(d/q).read_bytes(),'release copy')
    require((B/'assemble.py').read_bytes()==(A/'assemble.py').read_bytes(),'assembler version')
    print(len(dirs),'drafts,',count,'number conversions matched to source.')
    print('Rejected missing module, incorrect final line and omitted reading in each final article.')


def printing(b,labels,urls,counts):
    a=b['article']
    _,pages,nlab,jumps,nurl=BOOKS[a]
    src,pdf=R/(a+'.tex'),R/(a+'.pdf')
    require(sha(src)==b['tex'] and sha(pdf)==b['pdf'],'print hashes')
    require(counts[pdf]==int(b['pages'])==pages and int(b['jumps'])==jumps and
            min(map(int,b['margins'].split(',')))>=12 and
            re.fullmatch('[a-f0-9]{64}',b['rgb']), 'print dimensions')
    loc=[(key,str(n)) for n,line in enumerate(text(src).splitlines(),1)
         for key in re.findall(r'\\label\{([^{}]+)\}',line)]
    require(len(loc)==len(dict(loc))==int(b['labels'])==nlab,'duplicate label')
    require(Counter(loc)==Counter((r['label'],r['line']) for r in labels),'source labels')
    require(all(r['article']==a and r['target'] and 1<=int(r['page'])<=pages for r in labels),
            'target')
    require(len(urls)==int(b['urls'])==nurl and {r['url'] for r in urls}==URLS and
            all(r['article']==a and pages-2<=int(r['page'])<=pages for r in urls) and
            all(u in text(src) for u in URLS),'web references')


def navigation():
    papers=text(V/'papers.md').split('## Articles\n')[1].split('\n## ')[0]
    counts={}
    for r in papers.splitlines():
        if r.startswith('| ['):
            name=re.search(r'\]\(\.\./(releases/[^)]+\.pdf)\)',r).group(1)
            counts[ROOT/name]=int(r.split('|')[3])
    require((len(counts),sum(counts.values()))==(91,4581),'page counts')
    build=rows(PRINT/'build.tsv')
    require([q['article'] for q in build]==list(BOOKS),'print list')
    for b in build:
        a=b['article']
        labels=rows(PRINT/(a+'.tsv'))
        urls=rows(PRINT/(a+'-urls.tsv'))
        printing(b,labels,urls,counts)
        reject('source labels',printing,b,[dict(labels[0],line='0')]+labels[1:],urls,counts)
        reject('web references',printing,b,labels,urls[:-1],counts)
        print(a,b['pages'],'pages,',len(labels),'labels,',b['jumps'],'internal jumps,',len(urls),'web annotations.')
    print('Rejected changed source line and missing web reference in each article.')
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
    require((math,extra)==(81,6) and local>25001 and docs>1447 and fragments>=1906,'navigation')
    reject('outside repository',destination,ROOT/'README.md','../README.md',counts)
    reject('bad line',destination,ROOT/'README.md','README.md#L0',counts)
    reject('heading',destination,ROOT/'README.md','README.md#missing-heading-r39',counts)
    print(docs,'Markdown documents,',local,'local destinations,',fragments,'fragments.')
    print('Rejected out-of-tree link, invalid line and missing heading.')


if __name__=='__main__':
    require(__debug__ and not sys.argv[1:],'enable assertions and use no arguments')
    bindings()
    assembly()
    reconstructions()
    navigation()
