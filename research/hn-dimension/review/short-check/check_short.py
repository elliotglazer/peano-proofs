"""Additional independent finite checks for the condensed alternative to C18."""
from fractions import Fraction as F
from math import prod, factorial


def check(ok):
    if not ok:
        raise ValueError("bound failed")


def poly(n,j,x):
    return sum(F((-x*x)**i,(2**i)*factorial(i)*prod(n+2*k for k in range(i)))
               for i in range(j+1))


for n,L,M in ((4,F(2,15),F(9,64)),(5,F(1,12),F(4,45))):
    b=3+F(n,2)
    m=n+6
    check(F(1,4*m*m)-F(1,2*m*(m+2))<0)
    check(poly(n+4,3,b)>0 and b*b<8*(n+10))
    check(0<poly(n+2,5,b)<poly(n+2,6,b)<F(3*n,100)/b)
    check(-L<poly(n,7,b)<poly(n,6,b)<0)
    check(L*L+F(3,100)**2<M*M)
    print("n",n,"cubic endpoint",poly(n+4,3,b),"degree-five endpoint",poly(n+2,5,b))


# Rebuild the marked tetrahedron certificate directly from the radii.
parts=[(128,1000),(48,400),(27,170),(251,510)]
V=factorial(159)*(128*16**2)**79
c=[(-1)**l*sum(w*q**l for q,w in parts)*(V//(factorial(2*l+1)*(128*16**2)**l))
   for l in range(80)]
c[0]+=91*V
vals=[sum(a*(j*j)**i for i,a in enumerate(c)) for j in range(513)]
check(vals.index(min(vals))==73 and min(vals)*5>8*V)
check(251*512**2<160*161*128*16**2)
check(sum(w*q for q,w in parts)<3*128*1000)
check(F(8,5000)-F(1,8*16**2)>F(1,1000))
r=[F(1),F(3,5),F(9,20),F(7,5)]
check(all(b*b<=F(q,128) for (q,w),b in zip(parts,r)))
check(sum(w/b for (q,w),b in zip(parts,r))<2500)
check(91-F(2500,32)>1)
check(F(91,1000)-F(131,50*5)+F(8,5)*F(27,100)==-F(1,1000))
check(F(5,6)*F(1,1000)/F(131,50)==F(1,3144))
check(3144*1024<2**32)
print("marked tetrahedra nodes",len(vals),"minimum at",vals.index(min(vals)),
      "floor millionths",min(vals)*1000//V,"gap",F(1,3144))
