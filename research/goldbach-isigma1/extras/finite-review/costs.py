"""Independent rational bounds for the shifted wave applications.

Run python3 -I -B costs.py. Inputs are explicitly transcribed in this file.
No estimate depends on floating point or on the prime-wave values.
"""
from fractions import Fraction as F
from math import isqrt


def need(b, name):
    if not b:
        raise ArithmeticError(name)


def array(t):
    return list(map(F,t.split()))


def root(t):
    t=F(t)
    scale=10**15
    return F(isqrt((t.numerator*scale**2)//t.denominator)+1, scale)


pi0,pi1,k,L0,S0,s,hi,lo=array("3.14159 3.1416 .607 21.48 46340 2.55 .000076 .000465")
need(2**31>S0**2 and 2**37>350000**2 and
     F(13,2)<s*s and F("3.142")>pi1 and 8*F("3.142")<F("6.5")*F("3.8729")
     and F("3.8729")**2<15,"lattice")
need(4*F(".01")<F("2.5") and 7*F(".00189")<F("2.5") and
     F("6.4")*16384<F("2.5")*S0 and F("6.4")*65536<F("2.5")*350000 and
     F("2.5")**2<F("6.5")<F("2.7")**2, "unshifted inputs")
need(F("1.4")**2*F(".6932")**2*F(13,4)<F("1.7496")**2 and
     F("1.4")**2*F(".7")**2*F(13,4)>F("1.75")**2,"height comparison")
need(F("20.48")*hi+2*hi*(hi+F(1,350000))<F(".0016") and
     2*lo*(lo+1/S0)<F(".000001") and k*32*lo<F(".0091"),
     "shift and pole")
# Bound log(2.55) by the odd expansion at (s-1)/(s+1).
z=(s-1)/(s+1)
loghigh=2*(z+z**3/3+z**5/5+z**7/(7*(1-z*z)))
need(loghigh<F(".94"), "logarithmic drop")
need(F(".0091")+F(".000001")<F(".0093") and
     F(".0091")/9+F(".000001")<F(".0011") and
     F(".2")*S0>9**4 and F(".2")*S0>200, "pole gain")
need(3**5<F(".26")**5*L0**4 and 1/(4*pi0)<F(".08")
     and 78**10<F(".022")**10*(S0/5)**9
     and 78**10<F(".003")**10*(S0*s)**9, "principal")
need(2**32>40**6 and 32*F(".6932")<40*F(".6") and
     3*F(".494")*2*root(2)*lo<F(".002"),"powers")

# Prime-product support for odd and even cutoffs, checked by direct
# coprime trial divisions on a diagnostic range.
from math import comb,prod
primes=[]
for m in range(2,513):
    if all(m%p for p in primes):
        primes.append(m)
    j=m//2
    block=prod(x for x in primes if x>m-j)
    need(prod(primes)<=4**m and comb(m,j)%block==0 and comb(m,j)<=4**j,
         ("prime induction",m))
print("geometry, height, additive costs and prime blocks passed")

mass=array("4.23 5.05 5.80 6.53 7.11 7.44 7.94 8.64 9.33 10.02 10.72")
inside=array(".07 .09 .12 .17 .24 .30 .36 .36 .36 .36 .47")
outside=array(".11 .15 .23 .33 .36 .36 .36 .36 .43 .62 .91")
need(inside==sorted(inside) and outside==sorted(outside),"monotone allowances")
rows=[
"21.7 4.61 3.43  .94 .493 7.9968 6.9540 .038 .646",
"22.5 4.31 3.317 .91 .493 7.6752 6.6324 .040 .6612",
"26   3.34 2.92  .82 .494 6.7104 5.7306 .048 .665",
]
for j,row in enumerate(rows,1):
    U,A,P,D,C,G,H,a,v=array(row)
    need(P*P>A*s and D>F("4.5")*F(".078"),("column",j))
    b=k/2+F(".0013")
    h=b-k*(F("2.12")-F(".94"))/U
    tests=(F(".2693")+b*root(A/5),
           F(".0231")+h*root(A/5),
           F(".0041")+h*P)
    need(max(tests)<D,("minor",j))
    if j==2:
        need(max(tests)>F(".909"),"negative control at .909")
    for charges,value in ((inside,G),(outside,H)):
        weights=[max(0,D-c) for c in charges]+[0]
        need(sum(m*(w-w0) for m,w,w0 in zip(mass,weights,weights[1:]))==value,
             ("cumulative",j))
    need(G==F("8.64")-mass[-1]*(1-D) and
         H==F("7.5972")-mass[-1]*(1-D)+F(".70")*max(0,F(".91")-D),
         ("last band clipping",j))
    bound=F(".3506")-D*C-F(".007")+(F(".3177")*G+F(".1277")*H)/U
    need(bound>a and a*F("2.71828")**2>v**3,("count",j))
    print("row",j,"spare in last minor test",D-tests[-1],
          "normalized lower score",bound,"rounded count margin",a*F("2.71828")**2-v**3)
need(3*F(".038")*F("2.71829")**2<4*F(".646")**3,"negative control at three")
print("all shifted costs and negative controls passed")

