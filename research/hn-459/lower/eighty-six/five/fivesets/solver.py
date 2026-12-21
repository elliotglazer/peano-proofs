"""Verify the active graph of a three-vertex path and three separate edges."""
from collections import Counter
import sys,graphs as q
from arc import Arcs
from geometry import centres

def setup(path,n=64):
 global A,v,m,g,S
 A=Arcs(n);S=A.S
 q.load(path,S)
 v=q.v;m=q.m;g=q.g

class Search:
 def __init__(self,a,c,F,W):
  G=self.G=g.Support(a)
  self.a=a;self.c=c;self.bad=F;self.W=W
  self.R=v.cuts(a,tuple(v.covers(F)))
  self.allrows=m.remaining_requirements(a,c,self.R,())
  self.one=tuple((tuple(i for i,r in row if r==1),tuple(i for i,r in row if r==-1))for row in G.equalities)
  self.tri=tuple(tuple(tuple(tuple((d+(k+t*r)%3,sg)for t,(d,sg)in enumerate(tr))for k in range(3))for r in(1,-1))for tr in G.triangles)

 def tighten(self,l,h,obs):
  G=self.G
  for j in range(12):
   old=l[:],h[:]
   for pos,neg in self.one:
    a=b=0
    for t in pos:a+=l[t];b+=h[t]
    for t in neg:a-=h[t];b-=l[t]
    if a>0 or b<0:return False
    for t in pos:
     x,y=l[t],h[t]
     if y-b>x:l[t]=y-b
     if x-a<y:h[t]=x-a
    for t in neg:
     x,y=l[t],h[t]
     if y+a>x:l[t]=y+a
     if x+b<y:h[t]=x+b
   for d in G.displacements:
    if not A.reduce(l,h,d):return False
   for tri in self.tri:
    alt=[]
    for step in tri:
     vals={}
     for row in step:
      x=max(l[i]if s==1 else -h[i]for i,s in row)
      y=min(h[i]if s==1 else -l[i]for i,s in row)
      if x>y:break
      for i,s in row:vals[i]=(x,y)if s==1 else(-y,-x)
     else:alt.append(vals)
    if not alt:return False
    for i in alt[0]:
     l[i]=min(s[i][0]for s in alt);h[i]=max(s[i][1]for s in alt)
   for eq,cent in obs:
    lo=[-100*S]*3;hi=[100*S]*3
    for i,d,b in eq:
     for t in range(3):
      L=l[i+t]+(l[d+t]if b==1 else -h[d+t]);H=h[i+t]+(h[d+t]if b==1 else -l[d+t])
      if L>lo[t]:lo[t]=L
      if H<hi[t]:hi[t]=H
    if any(X>Y for X,Y in zip(lo,hi)):return False
    use=[p for p in cent if lo[0]-S<=p[0]<=hi[0]+S and lo[1]-S<=p[1]<=hi[1]+S and lo[2]-S<=p[2]<=hi[2]+S]
    if not use:return False
    for t in range(3):
     left=max(lo[t],min(p[t]for p in use)-S);right=min(hi[t],max(p[t]for p in use)+S)
     for i,d,b in eq:
      u=i+t;r=d+t
      x,y,z,w=l[u],h[u],l[r],h[r]
      if b==1:
       l[u],h[u]=max(x,left-w),min(y,right-z)
       l[r],h[r]=max(z,left-y),min(w,right-x)
      else:
       l[u],h[u]=max(x,left+z),min(y,right+w)
       l[r],h[r]=max(z,x-right),min(w,y-left)
      if l[u]>h[u]or l[r]>h[r]:return False
   if any(l[i]>=x+S or h[i]<=x-S for i,x in enumerate(self.centres)):return False
   if old==(l,h):break
  return True

 def rec(self,l,h,obs,stats,depth=0):
  G=self.G
  stats['boxes']+=1
  stats['depth']=max(depth,stats['depth'])
  if stats['boxes']>=self.limit:return False
  if not self.tighten(l,h,obs):return True
  if depth>=2:
   use=G.coherent(l,h)
   if use is None:return True
   if use:
    more=tuple(t for t in use if t not in obs)
    if more:
     obs=obs+more
     if not self.tighten(l,h,obs):return True
  elif not G.cut_check(l,h):return True
  if depth>100:return False
  d=max(G.displacements,key=lambda i:max(h[i]-l[i],h[i+1]-l[i+1],h[i+2]-l[i+2]))
  i=max(range(d,d+3),key=lambda i:h[i]-l[i])
  if h[i]-l[i]<=1:return False
  if h[i]-l[i]>=S:
   seg=list(A.boxes(l,h,d))
   if 1<len(seg)<=6:
    children=[]
    for row in seg:
     a,b=l[:],h[:]
     for r,x,y in row:a[r]=x;b[r]=y
     if a==l and b==h:break
     children.append((a,b))
    else:
     return all(self.rec(a,b,obs,stats,depth+1)for a,b in children)
  m=(l[i]+h[i])//2
  u,w=h[:],l[:];u[i]=w[i]=m
  return self.rec(l,u,obs,stats,depth+1)and self.rec(w,h,obs,stats,depth+1)

 def test(self,limit):
  G=self.G
  R=self.R
  self.limit=limit
  stats=Counter()
  tables=[m.remaining_requirements(self.a,self.c,R,w)for w in self.W]
  for p,pi in centres(self.a,self.c,self.bad):
   stats['positions']+=1
   G.cells=m.tests_at(p,pi)
   self.centres=tuple(S*x for z in p for x in z)
   l,h=G.initial(p,False)
   if not self.tighten(l,h,()):continue
   G.rows=self.allrows
   if not G.cut_check(l,h):continue
   for idx,(w,req)in enumerate(zip(self.W,tables)):
    if not all(G.possible(t,l,h)for t in w):continue
    G.rows=req
    obs=tuple(G.obligations(p,pi,w))
    stats['tests']+=1
    if not self.rec(l[:],h[:],obs,stats):
     return stats,(p,idx)
  return stats,None

def run(limit,which=()):
 cnt=Counter()
 for i,(a,c,F,W) in enumerate(q.run('short')):
  if which and i not in which:continue
  reach=1
  for _ in a:
   for j in v.bits(reach):reach|=a[j]
  q.require(reach+1==1<<len(a),'disconnected graph')
  T=Search(a,c,F,W)
  s,t=T.test(limit)
  cnt['cases']+=1;cnt['boxes']+=s['boxes'];cnt['open']+=int(t is not None)
  cnt['positions']+=s['positions'];cnt['tests']+=s['tests'];cnt['depth']=max(cnt['depth'],s['depth'])
  print(i,*a,'labels',''.join(map(str,c)),len(W),s['positions'],s['tests'],s['boxes'],s['depth'],'excluded'if t is None else 'open',t or '',flush=True)
 print('summary',dict(cnt))
 return cnt
if __name__=='__main__':
 from arc import controls
 setup(sys.argv[1]);controls()
 if len(sys.argv)==2:
  cnt=run(100000)
  q.require(cnt['open']==0 and cnt['cases']==100,'failed short-path replay')
  print('PASS')
 else:run(int(sys.argv[2]),tuple(map(int,sys.argv[3:])))
