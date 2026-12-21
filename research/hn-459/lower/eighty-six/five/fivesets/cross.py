"""All minimal systems of cross edges forbidding independent transversals."""
from itertools import combinations, permutations, product
from collections import Counter

def bits(x):
 while x:
  b=x&-x
  yield b.bit_length()-1
  x-=b

def require(ok,reason):
 if not ok:raise ArithmeticError(reason)

def search(n):
 patterns=tuple(product(range(2),repeat=n))
 side=[sum(1<<a for a,p in enumerate(patterns) if p[j//2]==j%2) for j in range(2*n)]
 edges=[(i,j)for i,j in combinations(range(2*n),2) if i//2<j//2]
 ids={e:i for i,e in enumerate(edges)}
 cover=[side[i]&side[j] for i,j in edges]
 avoid=[(1<<ids[i^1,j]) | (1<<ids[i,j^1]) for i,j in edges]
 groups=[sum(1<<i for i,v in enumerate(cover) if v>>t&1) for t in range(1<<n)]
 selected=[]
 def dfs(U,left,private):
  if not U:
   yield tuple(selected)
   return
  active=groups[(U&-U).bit_length()-1]&left
  for k in bits(active):
   left^=1<<k
   updated=tuple(v&~cover[k] for v in private)
   if all(updated):
    selected.append(k)
    yield from dfs(U&~cover[k],left&~avoid[k],updated+(U&cover[k],))
    selected.pop()
 return edges,ids,dfs((1<<(1<<n))-1,(1<<len(edges))-1,())

def independent_check(n,X):
 for i,j in X:
  require((i^1,j)not in X and (i,j^1)not in X,'forbidden active apex')
 singles=set()
 for p in product((0,1),repeat=n):
  hit=[(i,j) for i,j in X if p[i//2]==i%2 and p[j//2]==j%2]
  if not hit:return False
  if len(hit)==1:singles.add(hit[0])
 return len(singles)==len(X)

def run(n):
 edges,ids,sol=search(n)
 rows=[]
 for p in permutations(range(n)):
  for sig in product(range(2),repeat=n):
   m=[2*p[i//2]+(sig[i//2]^(i&1))for i in range(2*n)]
   rows.append(tuple(1<<ids[tuple(sorted((m[i],m[j])))]for i,j in edges))
 seen=set();actual=set()
 stats=Counter()
 for r in sol:
  code=sum(1<<i for i in r)
  require(code not in actual,'duplicate labelled solution')
  actual.add(code)
  if code in seen:continue
  X=tuple(edges[e]for e in sorted(r))
  require(independent_check(n,X),'transversal control')
  orbit={sum(row[e]for e in r) for row in rows}
  require(orbit.isdisjoint(seen),'inconsistent orbit')
  seen.update(orbit)
  v=len(set(i//2 for pair in X for i in pair))
  d=len(X)-len(set((i//2,j//2) for i,j in X))
  stats[v,len(X),d]+=1
  print('pairs',v,'edges',len(X),'doubled',d,'labelled',len(orbit),'representative',*X)
 require(seen==actual,'orbit expansion')
 print('all minimal families',n,len(seen),sum(stats.values()))
 print('classes',sorted(stats.items()))
 return len(seen),stats

if __name__=='__main__':
 prism=((0,2),(0,4),(1,3),(1,5),(2,4),(3,5))
 require(independent_check(5,prism) and not independent_check(5,prism[:-1]),'prism control')
 require(run(2)[0]==0,'two-pair control')
 count,classes=run(5)
 require(count==30832 and sum(classes.values())==24,'family count')
 require(min(e for n,e,d in classes)==6,'six cross edges')
 require(Counter(n for (n,e,d),k in classes.items() for _ in range(k))==Counter({3:1,4:5,5:18}),'component count')
 print('PASS')
