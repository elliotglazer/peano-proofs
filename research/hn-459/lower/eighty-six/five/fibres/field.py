"""Exact arithmetic in the field of order 25."""
from itertools import product
from collections import Counter
def add(x,y):return tuple((u+v)%5 for u,v in zip(x,y))
def mul(x,y):return ((x[0]*y[0]+2*x[1]*y[1])%5,(x[0]*y[1]+x[1]*y[0])%5)
K=set(product(range(5),repeat=2));zero=(0,0)
E=tuple(sorted(product(K,repeat=2)))
U=tuple((x,y)for x,y in E if mul(x,y)==(1,0))
def plus(x,y):return add(x[0],y[0]),add(x[1],y[1])
def eigen(c):
 counts=Counter((x[0]+mul(c,y)[0])%5 for x,y in U)
 a,b,c=(counts[i]for i in (0,1,2))
 return 2*a-b-c,b-c
def eig(s):
 if s==(zero,zero):return (48,0)
 return eigen(mul(*s))
S=set(s for s in E if eig(s)==(-2,-6))
if __name__=='__main__':
 print('minimum',len(S))
 A=Counter(plus(x,y)for x,y in product(S,repeat=2))
 print('S+S',Counter((eig(s),n)for s,n in A.items()))
 print('in S',Counter(A[s]for s in S))
 print('one',[(x,y)for x,y in product(S,repeat=2)if plus(x,y)==min(S)])
