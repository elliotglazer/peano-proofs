"""Integer and rational checks for the planar coupling obstruction."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from pathlib import Path
from hashlib import sha256

def check(b,msg):
 if not b:raise ArithmeticError(msg)
def times(a,b):
 r,t=a;x,y=b
 return ((r*x+2*t*y)%5,(r*y+x*t)%5)
K=tuple(product(range(5),repeat=2))
E=tuple(product(K,repeat=2))
zero=(0,0)
U=tuple((x,y) for x,y in E if times(x,y)==(1,0))
def plus(x,y):return tuple((u+v)%5 for u,v in zip(x,y))
def pair(x,y):return tuple((u+2*v)%5 for u,v in zip(x,y)),tuple((u-2*v)%5 for u,v in zip(x,y))
def value(u,v):
 row=Counter((times(u,x)[0]+times(v,y)[0])%5 for x,y in U)
 check(row[1]==row[4] and row[2]==row[3],"sign symmetry")
 return tuple(row[i]for i in (0,1,2))
def eigen(r):
 a,b,c=r
 return (2*a-b-c,b-c)
def positive_or_zero(p,q):
 # Exact p+q sqrt(5) >= 0.
 if q>=0:return p>=0 or p*p<=5*q*q
 return p>=0 and p*p>=5*q*q
def spectrum():
 check(len(U)==24,"normalization")
 A=[pair(x,y) for x,y in E]
 check(len(set(A))==625,"coordinate bijection")
 check({pair(x,y)for x,y in E if plus(times(x,x),times(y,y))==(1,0)}==set(U),"unit steps")
 check(all(times(x,(x[0],-x[1]))!=(0,0)for x in K[1:]),"quadratic field")
 sig=set()
 for a,b in E:
  sig.add(tuple((times(a,x)[0]+times(b,y)[0])%5 for x,y in ((zero,(1,0)),(zero,(0,1)),((1,0),zero),((0,1),zero))))
 check(len(sig)==625,"additive characters")
 table={}
 for a,b in K[1:]:
  arr=Counter((r+(a*r-2*b*t)*pow((r*r-2*t*t)%5,-1,5))%5 for r,t in K[1:])
  table[a,b]=tuple(arr[i]for i in (0,1,2))
  check(table[a,b]==value((1,0),(a,b)),"phase count")
 for a,b in K[1:]:check(table[a,b]==table[a,-b%5],"conjugation")
 expected=[
   [None,(0,6,6),(8,4,4)],
   [(10,2,5),(6,3,6),(4,6,4)],
   [(8,6,2),(4,2,8),(2,5,6)],
   [(8,2,6),(4,8,2),(2,6,5)],
   [(10,5,2),(6,6,3),(4,4,6)]]
 for a in range(5):
  row=[table.get((a,b))for b in range(3)]
  print('phase row',a,*row)
  check(row==expected[a],"table")
 freq=Counter()
 for x,y in E:
  row=value(x,y);p,q=eigen(row)
  if x!=zero and y!=zero:check(row==table[times(x,y)],"orbit formula")
  elif x==y:check((p,q)==(48,0),"constant")
  else:check((p,q)==(-2,0),"one parameter zero")
  check(positive_or_zero(p+2,q+6),"spectral minimum")
  freq[p,q]+=1
 check(freq[-2,-6]==48 and freq[48,0]==1,"extrema")
 check(not positive_or_zero(-1,-1) and not positive_or_zero(2,-1),"comparison controls")
 print('unnormalized eigenvalue pairs (p,q), multiplicities for (p+q sqrt(5))/48')
 print(sorted(freq.items()))
def constants():
 # The proof uses only the elementary inequality pi>3.
 check(48<49 and Q(19,20)**2-Q(3,4)>Q(39,100)**2,"radicals")
 d=7/(3*Q(19,20)**2*Q(39,100))
 check(d<Q(20,3) and Q(20,3)/2*Q(1,20)**2==Q(1,120),"Taylor bound")
 hi=Q(2237,1000)
 check(hi**2>5 and 5>4,"sqrt(5)")
 b=(1+3*hi)/24
 check(Q(1,4)<b<Q(1,3),"spectral gap")
 check(Q(3,4)*(Q(1,3)-b)==(7-3*hi)/32>Q(9,1000),"unit step")
 check(Q(3,4)*(Q(1,3)-Q(1,120)-b)>Q(1,400),"approximate step")
 print('second derivative upper',d,'b upper',b)
 print('unit and annular error bounds using b upper',Q(3,4)*(Q(1,3)-b),Q(3,4)*(Q(1,3)-Q(1,120)-b))
def support_control():
 # Matching the heavy and light atoms on 0--1, independent elsewhere.
 for i,j in product(range(5),repeat=2):
  if i==j:continue
  def label(k,m):return 1-k if m and k<2 else k
  H={(r,s):(9 if r==0 else 1)*(9 if s==0 else 1)for r,s in product((0,1),repeat=2)}
  if max(i,j)==1:H={(0,0):90,(1,1):10}
  check(all(sum(v for (r,s),v in H.items() if (r,s)[side]==a)==[90,10][a] for side in range(2)for a in range(2)),"marginals")
  check((0,0)in H and all(label(i,r)!=label(j,s)for r,s in H),"support and properness")
 check(label(0,0)!=label(0,1),"nonconstant fibre")
 print('tested support-only counterexample on 20 ordered edges')
def text_checks():
 import re
 p=Path(__file__).with_name('obstruction.tex')
 t=p.read_text(encoding='utf-8')
 print('manuscript LF SHA256',sha256(t.encode()).hexdigest())
 labels=re.findall(r'\\label\{([^}]+)\}',t)
 refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t)
 check(len(labels)==len(set(labels)) and set(refs)<=set(labels),"references")
 L=[]
 for op,env in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
  if op=='begin':L.append(env)
  else:check(L.pop()==env,"environments")
 check(not L and t.count('{')==t.count('}'),"nesting")
 print('source labels',len(labels),'references',len(refs))
if __name__=='__main__':
 spectrum();constants();support_control();text_checks()
 print('PASS')
