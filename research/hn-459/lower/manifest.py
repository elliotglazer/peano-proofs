"""Read-only verification of source hashes and project link paths."""
from pathlib import Path
from hashlib import sha256
import re
import sys

here=Path(__file__).resolve().parent

def digest(path):
    return sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()

def verify(root,name):
    paths=[]
    for row in (here/name).read_text(encoding='utf8').splitlines():
        pin,rel=row.split('  ',1)
        p=(root/rel).resolve()
        if not p.is_relative_to(root) or digest(p)!=pin or p in paths:
            raise ArithmeticError((name,rel))
        paths.append(p)
    print(name,len(paths),'files passed')
    return paths

def links(root,paths):
    n=0
    prefix='https://github.com/elliotglazer/peano-proofs/'
    for p in paths:
        if p.suffix not in ('.tex','.md'): continue
        pat=r'\]\(([^)]+)\)' if p.suffix=='.md' else r'\\href\{([^}]+)\}'
        for url in re.findall(pat,p.read_text(encoding='utf8')):
            rel=url.split('#')[0]
            if rel.startswith(prefix):
                kind,_,tail=rel[len(prefix):].split('/',2)
                if kind not in ('blob','tree'): raise ArithmeticError(url)
                target=root/tail
            elif rel.startswith('https://'):continue
            elif not rel:continue
            else:target=p.parent/rel
            if not target.exists():
                raise FileNotFoundError((p.name,url))
            n+=1
    print(n,'local or archived project link targets present')

def main(archive):
    verify(archive,'BASE-SHA256SUMS')
    paths=verify(here,'SHA256SUMS')
    links(archive,paths)
    print('PASS')
if __name__=='__main__':
    main(Path(sys.argv[1]).resolve())
