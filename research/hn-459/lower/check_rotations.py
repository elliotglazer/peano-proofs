"""Integer and rational checks for Sampling rational rotations. Standard library only."""
from fractions import Fraction as Q
from math import factorial

m0=2**19
B=2**14
w=2**33
J0=63*2**48
e=259025
m=3*e+1184
h=(m-1).bit_length()
J=J0+2**42*h
W=J+1400*m+4
omega=Q(1,2**16)

def check(result,name):
    if not result:
        raise ArithmeticError(name)

def exponential(a,r):
    # For positive arguments, truncate after r and use a geometric majorant.
    s=sum(Q(a**k,factorial(k)) for k in range(r+1))
    return s,s+Q(a**(r+1),factorial(r+1))/(1-Q(a,r+2))

def run():
    check(m==778259 and h==20 and W==17820885552556012 and W<2**54,'numerical exponent')
    check(J0<2**62 and 2**42<2**43,'smaller J')
    print('J =',J,'m =',m,'h =',h,'J + 1400m + 4 =',W)
    delta=Q(197,1000)
    check(2*((delta**2/8-Q(1,4*B))**2-Q(1,4*B))>omega,'discard threshold')
    check(150*2**14+4<2**22 and 64*2**14*2>=(2**21),'log L')
    # For m>=2^19 all polynomial terms below are dominated at the lower end.
    check(20*m0*(89+180*m0)<2**100,'D upper')
    check(Q(1,2**20)+Q(1,2**18)+Q(72*w+36*B,2**47)<Q(1,180),'meeting boxes')
    check(Q(1,180)+Q(36,2**47)+Q(3,2**100)<Q(1,160),'sigma')
    check(Q(2,160)+Q(4+200*B*m0,2**100)<Q(1,32),'inverse range')
    # Collect per-t contributions after the 2^34 term from 4*2^38/t.
    # log(2t)<=t, log m <=m<2^14*t and t>=64.
    small=364+4*2**22+2*(200*2**14+36+2+4*2**14)+6*2**26+1+4
    check(small<2**30 and 6*2**19<2**22,'small counts')
    print('Small-list fixed remainder per t <=',small,'<',2**30)

    d=4*5**31
    v0=Q(9,2**40)
    elo,ehi=exponential(1,24)
    check(elo>Q(271,100) and ehi<3 and ehi**20<2**29,'e')
    check(exponential(11,66)[1]<60000,'exp 11')
    check(v0**2*d>=1 and v0*2**37>1,'unit probabilities')
    cap=Q(1901,100)
    # 2*log2(left) > 44.28 = 1107/25
    left=Q(271,100)*11*19*2**13
    check(left**50>2**1107,'line exponent')
    mgf=v0*cap*2**14*60000*Q(29,20)
    check(mgf<Q(222,1000),'moment generating function')
    check((Q(28,100)-mgf)*2**100>39,'extra digits')
    print('Line bound exponent > 44.28 minus',mgf)
    check(3*(2**14*d*39+1)<2**100,'difference count')
    check(75*2**14*39+1<2**26,'large denominator')
    high_other=400+2+4*2+2*(80+4*m0+200*B*m0+2**53+2**35)
    # For r>=a/20, in particular r>2^100 and r>m^2.
    check(high_other<2**100,'remaining counts at m0')
    high=88+2*cap/16+Q(6,256)+Q(1,2**14)
    check(high<91,'parent exponent')
    check(Q(129,128)*(1+Q(1,2**100))<Q(101,100),'stage ratio')
    print('High-list count in units of 2^34 r <',high)

    coeff=Q(63,4)
    root=2*(1+B*(150*2**14+4)+2**21)
    check(root<19*2**32,'root count')
    check(Q(592,100)*63/cap-19>Q(1,4),'root tail')
    check(Q(592,100)*coeff-Q(101,100)*91>1,'large transition')
    check(coeff/3-Q(91,19)>Q(1,16),'stationary transition')
    check(63*2**32//6-2*(2**34+2**30)>2**32 and 2**26>6*2**23,'small transition')
    check(Q(747,1000)*Q(799,100)-Q(145,100)/(2**40*omega)>Q(592,100),'large Markov')
    check(Q(2,10)-Q(145,100)/(2**32*omega*64)>Q(1,6),'small Markov')
    check(Q(47,100)*Q(9,10)-Q(145,100)/(2**40*omega)>Q(1,3),'change of scale')
    check(2**11*(2*B)**2*2*4<2**64 and 64*2**25>64,'union')
    print('Log root count <=',root,'R <',19*2**32,'R')
    print('All arithmetic checks passed.')

if __name__=='__main__':
    run()
