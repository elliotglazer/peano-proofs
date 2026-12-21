"""Exact coefficient and arithmetic checks for the efficient congruencing revision."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import factorial
from hashlib import sha256
import sys
import assemble
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from check_rotations import exponential,check
import check_windows as old
import revision

def constants():
    k=12288
    d=k*(k+1)//2
    l=9*k//8
    s=k*l
    w=s+k
    rho=Q(1,2**40)
    nu=Q(1,2**100)
    n=2*w-d+rho
    check(k==old.B and w==169881600 and s==l*k,'moment')
    check((9**639)>2**42*(d+1)*8**639,'iterations')
    check((9**200)<2**42*d*8**200,'short iteration control')
    check((2*k)**640<2**9600 and 2*k*2**9600<2**9999,'power range')
    check(k*k*2**10000<2**10100,'Vandermonde')
    check(d*2**11000<2**11100 and 2*w*14<2**100,'initial constants')
    check(2+20200<2**100 and 2+2*s*14<2**100,'conditioning constants')
    check(s<2**28 and 2*l*(1+28*k)+k*14+n<2**100,'lifting constants')
    check(2*(s-k+1)-nu>4*d and rho*(1-Q(1,l))-nu>rho/2,'increments')
    check(nu<rho/4 and -nu+4*d>2*d+nu,'start')
    # Check both coefficients of every linear exponent.
    for a,b in ((1,0),(0,1)):
        lift=(d-k)*(a+b)+k*(k*b-a)+(2*k-d)*a+2*s*b-Q((2*k-d)*b+2*s*k*b,l)-n*(1-Q(1,l))*b
        check(lift==-rho*(1-Q(1,l))*b,'lifting exponent')
        top=(2*k-d)*a+2*s*b-n*(a+l*b)/(l+1)
        check(top==(d-rho)*(a+l*b)/(l+1)-d*a,'upper exponent')
        check(lift-k*b != -rho*(1-Q(1,l))*b or b==0,'planted exponent')
    print('Efficient congruencing: degree',k,'w',w,'expansion',Q(l,k),'rounds',640)
    print('Lifting and upper exponents agree. A shortened iteration and an altered exponent fail.')
    check(180*old.m0-27>20000,'large cutoff')
    check(rho+Q(72*w+36*k,2**47)+Q(1,2**20)<Q(1,180),'inverse cutoff')
    check(2**11100+2*w+k*22<2**19980,'fixed moment charge')
    check(2*(80+4*old.m0+200*k*old.m0+2**11101)<2**19980,'fixed grid charge')
    d0=4*5**31
    v=Q(9,2**40)
    check(v*v*d0>=1 and 2**37*v>1,'residue')
    elo,ehi=exponential(1,24)
    check(elo>Q(271,100) and ehi**20<2**29 and exponential(14,77)[1]<1203000,'exp')
    check((Q(271,100)*14*2**13)**25>2**456,'36.48 exponent')
    mgf=v*Q(101,100)*2**14*1203000*Q(29,20)
    check(mgf<Q(237,1000) and 256*(Q(48,100)-mgf)>39,'line loss')
    print('Line exponent above 36.48 minus',mgf,'before 37 fixed bits.')
    check(3*old.omega/16>Q(1,2**16) and 256>10,'true threshold')
    check(3*(2**14*d0*3+1)<2**100 and 75*2**14*3+1<2**22,'large supports')
    check(144*w+2**9+6*2**22+2**20<24*2**30,'parent count')
    check(2**(27+21)*rho==2**8,'rho loss')
    check(Q(38,10)*Q(809,1000)-Q(145,100)/(2**25*256*old.omega)>3,'tail')
    check(61*2**41*old.omega>10*2**30 and 2**36*old.omega>2**22,'T')
    check(2*(1+k*(75*2**14+4)+2**21)<29*2**30,'root')
    check(3*10-24*Q(101,100)>1 and 3*10-2*(4+1)>1,'sampling')
    check(2**11*k*k*2*4<2**64 and 256*2**30>64,'union')
    J=61*2**41+2**36*old.h
    W=J+1400*old.m+4
    check(W==135586463612932 and W<2**47 and 2*W+2<2**48,'new exponent')
    print('J',J,'m',old.m,'h',old.h,'inner exponent',W,'<',2**47)
    print('All parameter checks passed.')

def small_lifts():
    # Exact checking on several small degrees. This is a diagnostic for
    # the combinatorics of the proof. The theorem uses no sampled counts.
    for k,q,a,b,equal in ((2,3,0,1,False),(2,3,1,2,False),(2,5,1,2,False),
                          (2,3,1,2,True),(2,5,1,2,True),(3,5,0,1,False)):
        d=k*(k-1)//2
        bound=factorial(k)*q**(d*(a+b))
        xi=q**a-1
        eta=xi if equal else (q**b-1)//2
        rows=Counter()
        mod=q**(a+1)
        tables={x:tuple(pow(x-eta,j,q**(j*b)) for j in range(1,k+1))
                for x in range(xi,q**(k*b),q**a)}
        mods=[q**(j*b) for j in range(1,k+1)]
        for z in product(tables,repeat=k):
            if len({x%mod for x in z})!=k:continue
            sig=tuple(sum(tables[x][i]for x in z)%mods[i] for i in range(k))
            rows[sig]+=1
        top=max(rows.values())
        check(top<=bound,'toy lifting bound')
        if equal or a==0:
            check(top==bound and top>bound//q,'sharp lifting control')
        print('Degree',k,'prime',q,'a,b',a,b,'centres',xi,eta,'systems',len(rows),'maximum fibre',top,'bound',bound)
    print('Small lifting tests reject reducing the multiplicity by a prime factor.')

def main():
    print('Python',sys.version.split()[0])
    src=assemble.revise()
    check(src==(here/'double.tex').read_text(encoding='utf8'),'assembled source')
    print('Source',sha256(src.encode()).hexdigest())
    revision.validate(src)
    check(src.count(r'\begin{document}')==src.count(r'\end{document}')==1,'document')
    check(src.count('2^{2^{2^{47}}}')==5 and '2^{2^{2^{50}}}' not in src,'updated order')
    check(src.count('2^{2^{2^{48}}}')==1,'bit-length grid')
    check('sel-line' not in src and '2^{-13r}' not in src and '2^{-45r' not in src,'updated thresholds')
    check(src.split(r'\section{Cancellation and rounding}')[1].split(r'\section{The finite graph}')[0]==
          (here.parent/'double.tex').read_text(encoding='utf8').split(r'\section{Cancellation and rounding}')[1].split(r'\section{The finite graph}')[0],
          'unchanged post-selection estimates')
    old.cancellation()
    constants()
    small_lifts()
    print('PASS')

if __name__=='__main__':
    main()
