"""Enumerate active graphs with five within-cell pairs, except a matching."""
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
from hashlib import sha256
import sys
pins={
 "verify":"6e00a1beb72bacd496ce992125b742c53fd2ecc996e7497e24e70b4e311df3a4",
 "mixed":"632d27c039499ac898d7127b1270f7a467fa534324ba97aa0d2387656f7a49ba",
 "geometry85":"cf5318c86c9ccb1518788d1c64f095d2df34c7f6bb93d4681b96903a73e4a7fa"}
def require(x,msg):
 if not x:raise ArithmeticError(msg)
def load(folder,scale=8192):
 global v,g,m
 folder=Path(folder).resolve()
 for name,pin in pins.items():
  data=(folder/(name+'.py')).read_bytes().replace(b'\r\n',b'\n')
  require(sha256(data).hexdigest()==pin,'wrong source '+name)
 sys.path.insert(0,str(folder))
 import verify as v,mixed as m,geometry85 as g
 for name in pins:
  mod=sys.modules[name]
  require(Path(mod.__file__).resolve()==folder/(name+'.py'),'module path')
  mod.S=scale
shapes={"star":(4,2,2),"two":(3,3,2),"long":(4,2,2),"short":(3,2,2,2)}
def bad(name):
 if name=='star':return (14,1,1,1,32,16,128,64)
 return v.paths(shapes[name])
def group(name):
 if name!='star':
  yield from v.automorphisms(shapes[name])
 else:
  for p in permutations(range(1,4)):
   for q in v.automorphisms((2,2)):
    yield (0,)+p+tuple(i+4 for i in q)
def blocks(F,A,B):
 es=list(product(A,B))
 for s in range(1<<len(es)):
  use=tuple(es[k]for k in v.bits(s))
  if all((x!=u or not(F[y]>>w&1))and(y!=w or not(F[x]>>u&1))for (x,y),(u,w)in combinations(use,2)):
   yield use
def assignments(name,count):
 F=bad(name);groups=v.parts(shapes[name])
 pairs=list(combinations(groups,2))
 autos=list(group(name))
 edg={z:k for k,z in enumerate(e for i,j in pairs for e in product(i,j))}
 flips=[tuple(1<<edg[tuple(sorted((p[i],p[j])))]for i,j in edg)for p in autos]
 seen=set()
 choices=[tuple(sum(1<<edg[e]for e in row)for row in blocks(F,A,B))for A,B in pairs]
 E=tuple(edg)
 for tup in product(*choices):
  code=sum(tup)
  count['arrays']+=1
  if code in seen:continue
  sel=tuple(v.bits(code))
  for op in flips:
   seen.add(sum(op[k]for k in sel))
  count['orbits']+=1
  a=list(F)
  for k in sel:
   i,j=E[k]
   a[i]|=1<<j;a[j]|=1<<i
  if v.small_graph(a):
   count['incidence']+=1
   yield tuple(a)
 require(len(seen)==count['arrays'],'bad orbit encoding')
def run(name,show=False):
 C=Counter()
 F=bad(name)
 minimal=tuple(v.covers(F))
 print('shape',name,'cover',min(x.bit_count()for x in minimal),flush=True)
 for a in assignments(name,C):
  R=v.cuts(a,minimal)
  if R is None:continue
  C['covers']+=1
  L=v.closure(a)
  if L is None:continue
  C['affine']+=1
  for c in v.colours(a,v.parts(shapes[name])):
   C['colour']+=1
   W=tuple(v.restricted_witnesses(a,c,R,L))
   if not W:continue
   C['remain']+=1
   C['witness']+=len(W)
   if show:print(C['remain']-1,a,c,len(W))
   yield a,c,F,W
 print('counts',name,*(C[t]for t in ('arrays','orbits','incidence','covers','affine','colour','remain','witness')),flush=True)
if __name__=='__main__':
 load(sys.argv[1])
 for name in sys.argv[2:] or shapes:list(run(name,name!='short'))
