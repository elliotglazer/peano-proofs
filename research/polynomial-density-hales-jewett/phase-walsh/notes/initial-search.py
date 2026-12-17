from itertools import product
from math import sqrt
A=range(8)
def entry(x,y):
 a,b,c=(((x>>i)&1)-((y>>i)&1) for i in range(3))
 D=a*b-c*c
 return 1 if x==y else -1/sqrt(5) if D==0 else (1 if D+2 else -1)/5
def Walsh(x,y):
 z=x^y
 return 1 if not z else -0.5 if z in [1,2,7] else 1/4
def vec(C):
 return sum(C[i]*C[j]*K[i][j] for i in A for j in A)
K=[[entry(i,j) for i in A] for j in A]
W=[[Walsh(i,j) for i in A] for j in A]
def dot(C,K=K):
 return sum(C[i]*C[j]*K[i][j] for i in A for j in A)
best=1
for C in product([-2,-1,0,1,2],repeat=8):
 if sum(C)%2:
  s=vec(C)
  if s<best-1e-7:
   best=s
   print(C,s,dot(C,W))
print('best',best)
