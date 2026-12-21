"""Replay exact checks on the released H85 inputs. Pass the release repository root as argument."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from io import StringIO
from contextlib import redirect_stdout
import sys
import csv
import check_rotations as upper
import refine
import area

need=refine.check
source=Path(__file__).resolve().parent

def reject(f,name):
    try:f()
    except ArithmeticError:
        print("Rejected",name)
        return
    raise ArithmeticError("invalid input accepted: "+name)

def parse(log):
    out={}
    for row in log.splitlines():
        if row.startswith("resolution"):continue
        idx,b,np,nbox,depth=row.split()
        key=idx,b
        need(key not in out,'duplicate row')
        out[key]=tuple(map(int,(np,nbox,depth)))
    return out

def read_table(path):
    with path.open(encoding='ascii') as f:
        return {(r['candidate'],r['marked_pairs']):tuple(int(r[c])for c in ('assignments','boxes','depth'))
                for r in csv.DictReader(f,delimiter='\t') if len(r['marked_pairs'].split(','))>=2}

def matches(table,observed):
    need(table==observed,'mismatched covering rows')

def main(edition):
    print('Python',sys.version.split()[0],flush=True)
    for key,pin in (
        ('v1.16.0/bands.tex','a04378fef4000b38e585b660abbbe5985f517a7585de1c89ccef3ece8ac08f5c'),
        ('v1.46.0/double.tex','d0a13fe58c7021e5973eb1a6b723e50f877d312ae15f333215de27aa5b11952d'),
        ('v1.46.0/lower.tex','e848dfae143495614558d9a3b046be32436d0370e6f69b427b9dd70d46f3c27f')):
        need(sha256((edition/'releases'/key).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==pin,key)
    folder=edition/'research/hn-85/proof'
    print('Three manuscript pins checked.')
    upper.run()
    orig=upper.J0
    try:
        upper.J0=2**62
        reject(upper.run,'the earlier sample count under the new exponent')
    finally:upper.J0=orig
    table=read_table(source/'cases459.tsv')
    old=read_table(folder/'cases.tsv')
    need(len(table)==len(old)==257 and {k:v[0]for k,v in old.items()}=={k:v[0]for k,v in table.items()},'case list')
    truncated=dict(table)
    del truncated[next(iter(truncated))]
    reject(lambda:matches(table,truncated),'missing geometry row')
    reject(lambda:parse('1 0-1,2-3 1 0 0\n1 0-1,2-3 1 0 0'),'duplicate geometry row')
    pin=refine.pins['geometry85']
    try:
        refine.pins['geometry85']='0'*64
        reject(lambda:refine.setup(folder),'altered module digest')
    finally:refine.pins['geometry85']=pin
    log=StringIO()
    with redirect_stdout(log):
        try:area.bounds(folder,4096,512,16)
        except ArithmeticError as exc:
            need(str(exc)=='459-pair comparison','negative control cause')
        else:raise ArithmeticError('old area criterion accepted')
    print('Rejected old mesh for 459-pair comparison.')
    area.bounds(folder,8192,2048,64)
    print('Beginning exact geometry.',flush=True)
    log=StringIO()
    with redirect_stdout(log):
        refine.enumerate_cases(folder,8192,())
    found=parse(log.getvalue())
    matches(table,found)
    for k in (2,3,4,0):
        v=[line for (i,b),line in found.items()if k==0 or b.count(',')+1==k]
        print(k,len(v),sum(n for n,m,d in v),sum(m for n,m,d in v),max(d for n,m,d in v))
    print('All 257 geometry rows agree.')
    print('PASS')

if __name__=='__main__':
    main(Path(sys.argv[1]).resolve())
