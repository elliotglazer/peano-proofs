#!/usr/bin/env python3
"""Check identity and source locations in the reviewed Goldbach text."""
import argparse, hashlib, pathlib, re

here = pathlib.Path(__file__).resolve().parent.parent
def require(ok, desc):
    if not ok:
        raise ValueError(desc)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def run():
    parser=argparse.ArgumentParser()
    parser.add_argument('--tex',type=pathlib.Path,
          default=here/'../../../../releases/v1.28.0/goldbach-isigma1.tex')
    parser.add_argument('--v4',type=pathlib.Path,
          default=here/'../../v4/goldbach-isigma1.tex')
    a=parser.parse_args()
    g=a.tex.read_bytes()
    old=a.v4.read_bytes()
    require(sha(g)=='e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524','fifth source')
    require(sha(old)=='2addd64df5085ad439dbe1dadf8b9e05b09f23cb0dcf291d54a047cb7e9f49cc','fourth source')
    print('fifth',sha(g))
    print('fourth',sha(old))
    rows=g.splitlines(keepends=True)
    for x,y,name in ((189,252,'../protocol-cloud/primary.tex'),
                     (2886,3143,'../protocol-cloud/lower.tex'),
                     (3270,3688,'pra.tex')):
        chunk=b''.join(rows[x-1:y])
        require(chunk==(here/name).read_bytes(),name)
        print('component',x,y,name,sha(chunk))
    chunk=b''.join(rows[253:1626])
    require(chunk==b''.join(old.splitlines(keepends=True)[239:1612]),'analytic comparison')
    print('common calculations 254-1626',sha(chunk))
    s=g.decode('utf-8')
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    refs=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s)
    require(len(labels)==len(set(labels)) and set(refs)<=set(labels),'cross references')
    keys=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',s)
    uses=re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',s)
    require(set(uses)==set(keys)=={'ERH','Palomar','Avigad'},'sources')
    print('labels, references, citations',len(labels),len(refs),len(uses))
    print('bibliography',*sorted(keys))
    for j,line in enumerate(s.splitlines(),1):
        if r'\cite' in line:
            print('cite',j,line.strip())
if __name__=='__main__':
    run()
