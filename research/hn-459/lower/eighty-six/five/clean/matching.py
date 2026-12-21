"""The four-edge nonmatching calculation, without angular subdivision."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import sys

root=Path(__file__).resolve().parent
def check(proof):
 s=Path(proof).resolve()/'verify.py'
 b=s.read_bytes().replace(b'\r\n',b'\n')
 if sha256(b).hexdigest()!='6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4':
  raise ArithmeticError('wrong source')
 sys.path.insert(0,str(s.parent))
 import verify as v
 if Path(v.__file__).resolve()!=s:raise ArithmeticError('module path')
 records=[]
 for shape in ((3,2,2),(4,2)):
  bad=v.paths(shape)
  covers=tuple(v.covers(bad))
  count=Counter()
  for a in v.grow(shape):
   e=tuple((i,j)for i,j in v.edges(bad)if a[i]&a[j])
   if len(e)<2:continue
   count['graphs']+=1
   cuts=v.cuts(a,covers)
   if cuts is None:continue
   count['cuts']+=1
   points=v.closure(a)
   if points is None:continue
   count['closure']+=1
   for c in v.colours(a,v.parts(shape)):
    count['colours']+=1
    if any(True for _ in v.restricted_witnesses(a,c,cuts,points)):
     count['survive']+=1
     records.append((shape,a,c,e))
  print(shape,tuple(count[k]for k in ('graphs','cuts','closure','colours','survive')))
 if records!=[((3,2,2),(66,101,34,16,8,70,35),(0,0,0,0,0,1,1),((0,1),(1,2),(5,6)))]:
  raise ArithmeticError(('remaining graphs',records))
 print('survivor',*records[0])
 print('PASS')
if __name__=='__main__':check(sys.argv[1])
