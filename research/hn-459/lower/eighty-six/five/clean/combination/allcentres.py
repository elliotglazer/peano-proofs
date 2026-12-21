"""Four exceptional edges. Exact replay by Python 3.12, standard library."""
from collections import Counter
from pathlib import Path
from time import perf_counter
import sys
folder=Path(__file__).resolve().parents[2]/'fivesets'
sys.path.insert(0,str(folder.parent/'active'))
sys.path.insert(0,str(folder))
import solver
from graphs import require

def connected(a):
 S=1
 for _ in a:
  for j in solver.v.bits(S):S|=a[j]
 return S+1==1<<len(a)

def check(D,limit=20000,hi=1,debug=False):
 v,g,m=solver.v,solver.g,solver.m
 Count=Counter()
 for idx,(shape,a,c,F,W) in enumerate(D):
  if len(F)>hi:continue
  Count['graphs']+=1
  X=solver.Search(a,c,v.paths(shape),W)
  conn=connected(a)
  if not conn:
   X.allrows=X.R=()
   Count['disconnected']+=1
  G=X.G
  tables=[m.remaining_requirements(a,c,X.R,w)for w in W]
  for b in g.representatives(shape,a,c,F,4):
   Count['marking '+str(len(b))]+=1
   Count['orbits']+=1
   for p,pi in v.placements(a,c,set(b)):
    if tuple(sorted(pi[max(c)+1:]))!=pi[max(c)+1:]:continue
    if conn and tuple((x,z,y)for x,y,z in p)<p:continue
    Count['positions '+str(len(b))]+=1
    Count['positions']+=1
    X.centres=tuple(solver.S*q for z in p for q in z)
    l,h=G.initial(p,False)
    if not X.tighten(l,h,()):continue
    Count['tight']+=1
    G.cells=m.tests_at(p,pi);G.rows=X.allrows
    if not G.cut_check(l,h):continue
    Count['cuts']+=1
    for w,req in zip(W,tables):
     if not all(G.possible(t,l,h)for t in w):continue
     G.rows=req;X.limit=limit
     obs=tuple(G.obligations(p,pi,w))
     Count['lists']+=1
     stats=Counter()
     ok=X.rec(l[:],h[:],obs,stats)
     Count['boxes']+=stats['boxes']
     Count['depth']=max(Count['depth'],stats['depth'])
     if not ok:
      if debug:
       print(idx,shape,a,c,F,b,p,pi,'open',stats,flush=True)
       Count['open']+=1;break
      raise ArithmeticError(('unresolved',shape,a,c,b,p,pi,w))
  if debug:print(idx,dict(Count),flush=True)
 return Count
def main(proof):
 solver.setup(proof)
 from relative import boost
 solver.g.Support=boost(solver)
 D=list(solver.v.candidate_list(1))
 print('forced and shape',dict(Counter((len(f),s)for s,a,c,f,W in D)),flush=True)
 Count=check(D)
 print('summary',dict(Count),flush=True)
 require(Count['graphs']==42 and Count['open']==0 and Count['orbits']==307,'case count')
 print('PASS')
if __name__=='__main__':main(sys.argv[1])
