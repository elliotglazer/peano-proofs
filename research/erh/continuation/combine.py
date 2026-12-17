"""Assemble the ERH paper. Use --draft only while writing."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import sys
import re
draft='--draft' in sys.argv
names=('preamble front statement foundations fields analysis zero '
       'reciprocity primes prices admissible pressure upper assembly '
       'reflection digits conclusion plane envelopes bibliog').split()
base=Path('modules') if Path('modules').is_dir() else Path('.')
chunks=[]
for name in names:
    p=base/(name+'.tex')
    if draft and not p.is_file():
        print('Draft missing',name)
        continue
    if name=='bibliog':
        for extra in sorted(base.glob('*-bib.tex')):
            print('Additional reference',extra)
    s=p.read_text(encoding='utf-8').rstrip()
    chunks.append('% ===== '+p.name+' =====\n'+s+'\n')
    if name=='preamble':
        chunks.append(r'\begin{document}'+'\n')
chunks.append(r'\end{document}'+'\n')
s='\n'.join(chunks)
label=Counter(re.findall(r'\\label\{([^}]+)\}',s))
ref=Counter(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s))
dups=[l for l,q in label.items() if q>1]
missing=set(ref)-set(label)
refs=set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',s))
cites={v.strip() for k in re.findall(r'\\cite(?:\[[^\]]*?\])?\{([^}]+)\}',s) for v in k.split(',')}
print('Words',len(s.split()),'references',sum(ref.values()),'targets',len(label))
print('Duplicates',dups,'missing',sorted(missing))
print('Missing citations',sorted(cites-refs),'unused',sorted(refs-cites))
if (dups or missing or cites-refs) and not draft:
    raise SystemExit('Unresolved references')
payload=s.encode('utf-8')
Path('erh.tex').write_bytes(payload)
print('erh.tex SHA-256',sha256(payload).hexdigest())
