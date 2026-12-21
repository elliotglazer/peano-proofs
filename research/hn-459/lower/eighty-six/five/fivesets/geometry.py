"""Interval replay for the three-component shapes.
Other shapes can be investigated with an explicit option.
"""
from collections import Counter
from pathlib import Path
from itertools import permutations
import sys,graphs as q

def centres(a,c,F):
 v=q.v
 for p,pi in v.placements(a,c,set()):
  if pi!=(0,1,2,3):continue
  if p<tuple(tuple(-x for x in z)for z in p):continue
  yield p,pi
def options(G,l,h,name):
 if name!='long':
  yield l,h,()
  return
 S=q.v.S
 d=G.delta[1,2][0]
 for i,j,k in permutations(range(3)):
  # The extreme entries of an in-cell unit step exceed 5/4 in magnitude,
  # the central entry has magnitude below 3/4. The centre in direction k
  # has the label of the two equilateral completions.
  a,b=l[:],h[:]
  a[d+i]=max(a[d+i],5*S//4)
  b[d+j]=min(b[d+j],-5*S//4)
  a[d+k]=max(a[d+k],-3*S//4)
  b[d+k]=min(b[d+k],3*S//4)
  if all(a[d+t]<=b[d+t] for t in range(3)):
   ap=q.v.label(tuple(2 if r==k else -1 for r in range(3)))
   yield a,b,((1,2,-1,ap),)

def run(name,lim=10**6,which=(),explore=False):
 v,m,g=q.v,q.m,q.g
 total=Counter()
 for index,(a,c,F,W)in enumerate(q.run(name)):
  if which and index not in which:continue
  G=g.Support(a);G.limit=lim
  # A connected active graph is needed when deferred cuts are used
  # after quotienting by the period lattice.
  reach=1
  for _ in a:
   for j in v.bits(reach):reach|=a[j]
  if reach+1!=1<<len(a):
   if not explore:raise ArithmeticError('disconnected')
   print(index,'separate components',flush=True)
   total['disconnected']+=1
   continue
  cuts=v.cuts(a,tuple(v.covers(F)))
  s=Counter()
  unresolved=False
  for p,pi in centres(a,c,F):
   s['positions']+=1
   G.prepare((),set(),p)
   G.cells=m.tests_at(p,pi)
   l,h=G.initial(p,False)
   if not G.tighten(l,h,()):continue
   for L,H,extra in options(G,l,h,name):
    if not G.tighten(L,H,()):continue
    for w in W:
     req=tuple(G.obligations(p,pi,w))
     G.rows=m.remaining_requirements(a,c,cuts,w+extra)
     if not G.exclude(L[:],H[:],req,s):
      if not explore:raise ArithmeticError(('budget or unresolved',name,index,p,pi,w,extra,s))
      unresolved=True;break
    if unresolved:break
   if unresolved:break
  total['open']+=int(unresolved)
  total['cases']+=1
  total['positions']+=s['positions'];total['boxes']+=s['boxes']
  total['depth']=max(total['depth'],s['depth'])
  print(name,index,*a,'labels',''.join(map(str,c)),len(W),s['positions'],s['boxes'],s['depth'],'OPEN'if unresolved else 'excluded',flush=True)
 print('summary',name,dict(total),flush=True)
 return total
def controls():
 v=q.v
 # An independent choice of one endpoint of each pair repairs a matching.
 F=v.paths((2,)*5)
 q.require(v.cuts(F,tuple(v.covers(F)))is None,'matching control')
 # Three distinct common neighbours cannot occur.
 a=(28,28,3,3,3)
 q.require(not v.small_graph(a),'circle-intersection control')
 q.require(v.small_graph((6,5,3)),'triangle control')
 q.require(len(tuple(v.covers(v.paths((3,3,2)))))==8,'cover count')
 # Every permutation of the three nonzero labels is induced by a
 # coordinate permutation.
 V=((2,-1,-1),(-1,2,-1),(-1,-1,2))
 images={tuple(v.label(tuple(z[i]for i in p))for z in V)for p in permutations(range(3))}
 q.require(images==set(permutations((1,2,3))),'label permutations')
 print('controls passed')
if __name__=='__main__':
 q.load(sys.argv[1])
 controls()
 if len(sys.argv)==2:
  q.require(run('star')['cases']==0,'star changed')
  t=run('two')
  q.require(t['cases']==2 and t['open']==0 and t['positions']==10,'two-path replay')
  t=run('long')
  q.require(t['cases']==19 and t['open']==0 and t['positions']==113,'long-path replay')
  print('PASS')
 else:run(sys.argv[2],int(sys.argv[3]),tuple(map(int,sys.argv[4:])),True)
