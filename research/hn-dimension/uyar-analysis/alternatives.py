"""Exact checks for the superseded estimates in L1-L2, no input files."""
from fractions import Fraction as Q
from math import comb, factorial


def check(flag, label):
    if not flag:
        raise ValueError(label)


q=Q(33,32)
rate=Q(".505")
limit=Q(".0009")
epsilon=Q(1,2**36)
# L1. It suffices to use the weaker eta<=2^-133 for the small additive terms.
base=5*Q(1,2**133)+80*Q(1,2**66)+Q(1,10**6)
check(90>72 and 3-(49+90*2**72)+100+90*(2**72-1)==-36,"bands")
check(base+rate*(3*epsilon+2*epsilon**2)<limit,"band error")
check(14*(59+90*2**72)==826+1260*2**72<2**83,"band size")
print("band and transfer estimates passed")
# L2, first estimate.
check(1839-40+1==1800 and 3-1858+1839==-16,"unweighted scales")
check(base+rate*(Q(3,1800)+Q(1,2**16))<limit,"unweighted error")
check(14*(1858+10)==26152<2**15,"unweighted transfer")
print("uniform dyadic estimates passed")
# L2, polynomial control. Expand x=(1+2z)/(1+z), building powers by Horner.
p=[Q(0)]*23
p[0]=-1/(2*q*q*(2*q-1))
p[1]=Q(127,50)
p[2]=-q/(2*(2-q))
for k in range(1,12):
    p[2*k]+=sum((-1)**k*Q(2**((2*k-1)*j),factorial(2*k))/q**j for j in range(3))
h=[p[-1]]
for j,coefficient in enumerate(reversed(p[:-1]),1):
    h=[a+2*b+coefficient*comb(j,k) for k,(a,b) in enumerate(zip(h+[0],[0]+h))]
w=[x/comb(22,k) for k,x in enumerate(h)]
check(min(w)>0 and min(w)*10**6//1==19645 and w.index(min(w))==22,"dyadic polynomial")
print("degree 22 normalized minimum floor in millionths",min(w)*10**6//1)
# L2, geometric weighting.
S=(q**75-1)/(q-1)
R=Q(".045")
A=Q(".0021")
B=Q(".002871")
check(R/(q-1)/q**2 > rate*Q("2.54"),"positive coefficient")
check(A-R/(q**75-1)>-B,"high net")
tail=Q(1,2**76)*((2*q)**75-1)/(S*(2*q-1))
check(Q(".009")<tail<Q(".017") and rate*Q(".017")<R+A,"last scale")
loss=base+Q(".31")*B+rate*(Q(1,2**19)+Q(1,2**17))
check(loss<limit,"final weighted loss")
print("last geometric bound, ceiling in millionths",-((-tail*10**6)//1))
print("total geometric loss, ceiling in billionths",-((-loss*10**9)//1))
print("geometric dyadic estimates passed")
