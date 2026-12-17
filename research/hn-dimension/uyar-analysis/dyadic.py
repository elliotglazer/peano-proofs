from fractions import Fraction as Q
from math import comb,factorial
q=Q(33,32)
for n in [9,11,13,15,17]:
 P=[Q(-1,2)/(q*q*(2*q-1))]+[(-1)**k*sum(Q(2**((2*k-1)*i),factorial(2*k))/q**i for i in range(3)) for k in range(1,n+1)]
 P[1]-=q/(2*(2-q))
 # x multiplier. x∈[1,2]; set P(x^2)+127x/50
 p=[Q(0)]*(2*n+1)
 p[1]=Q(127,50)
 p[::2]=P
 for a,b in [(1,2),(1,Q(3,2)),(Q(3,2),2)]:
  m=2*n
  A=[sum(c*sum(comb(h,t)*a**(h-t)*b**t*comb(m-h,j-t) for t in range(max(0,j+h-m),min(h,j)+1))for h,c in enumerate(p))/comb(m,j)for j in range(m+1)]
  print(n,a,b,float(min(A)),min(A)*10**6//1,A.index(min(A)), float(A[0]),float(A[-1]))
