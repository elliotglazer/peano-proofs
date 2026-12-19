"""Exploratory search used in Part VI. Two runs combined, input path parameterized.
For the separate bounded proof tests see ../../Abelian/seven.py.
"""
import sys
import numpy as np
import json
from pathlib import Path
W=json.loads(Path(sys.argv[1]).read_bytes())['rows'][5]['words']
I=np.eye(7,dtype=np.int32)
D=np.diag(np.array([10,1,1,10,1,10,10],dtype=np.int32))
c=I[:,(np.arange(7)+1)%7]
t=I[:,(2*np.arange(7))%7]
Y=np.array([[ [9,1,1,3,1,3,3][(i+j)%7] for j in range(7)] for i in range(7)],dtype=np.int32)
g={'D':D,'c':c,'C':c.T,'t':t,'T':t.T,'Y':Y}
def mul(a,b):return (a@b)%11
def eq(a,b):return (a==b).all()
def ev(l,ww):
 v=I
 for x in ww:v=mul(v,l[x])
 return v
def check(u):
 l=[D,D,u,mul(u,u)]
 return all(eq(ev(l,w),I) for w in W)
q=[(t,'')];seen={t.tobytes()}
for b,w in q:
 if check(b):print(w,len(q),b);break
 for x,h in g.items():
  r=g[x.swapcase()] if x not in 'DY' else h
  v=mul(mul(r,b),h)
  if v.tobytes() not in seen:
   q.append((v,w+x))
   seen.add(v.tobytes())
else: print('NO',len(q))

a=D
b=ev(g,'YDCtcDY')
print('relations',check(b),eq(mul(mul(t,c),t.T),mul(c,c)))
def gen(l,bound=200000):
 q=[I];seen={I.tobytes():0};words=['']
 for idx,x in enumerate(q):
  for y,h in l.items():
   z=mul(x,h);k=z.tobytes()
   if k not in seen:
    assert len(q)<bound
    seen[k]=len(q);q.append(z);words.append(words[idx]+y)
 return q,seen,words
q,seen,words=gen({'a':a,'b':b})
print(len(q))
for x in (c,t,Y):
 print(seen[x.tobytes()],words[seen[x.tobytes()]])
C=[i for i,x in enumerate(q) if eq(mul(x,D),mul(D,x))]
print(len(C),C[:25])
import itertools
def order(x):
 u=I
 for j in range(1,21):
  u=mul(u,x)
  if eq(u,I):return j
 raise Exception()
print('C order',[(i,order(q[i])) for i in C[:20]])
for i,j in itertools.combinations(C[1:],2):
 if order(q[i])!=2 or order(q[j])!=3 or order(mul(q[i],q[j]))!=5:continue
 v,s,w=gen({'d':q[i],'e':q[j]},121)
 if len(s)==60 and D.tobytes() not in s:
  print(i,j,words[i],words[j]);break
else:print("NO")
