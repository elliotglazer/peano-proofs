"""Rational checks and small combinatorial controls for the paired-valuation proof."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from hashlib import sha256
import sys
import refine46
from check import small_lifts
from check_rotations import exponential, check
import check_windows as old
import revision

here=Path(__file__).resolve().parent

def congruences():
    k=12288
    d=k*(k+1)//2
    l=65*k//64
    s=k*l
    w=s+k
    rho=Q(1,2**40)
    nu=Q(1,2**100)
    p=2*w-d+rho
    check(k==old.B and w==153366528 and 64*l==65*k,'moment')
    check(65**4095>2**42*(d+1)*64**4095,'enough iterations')
    check(65**639<2**42*d*64**639,'old iteration control')
    check((2*k)**4096<2**61440 and 2*k*2**61440<2**65535,'prime powers')
    check(k*k*2**65536<2**65600,'Vandermonde list')
    check(d*2**67000<2**67100 and 2*w*14<2**100,'initial scales')
    check(2+131200<2**100 and 2+2*s*14<2**100,'conditioning costs')
    check(s<2**28 and 2*l*(1+28*k)+k*14+p<2**100,'residue costs')
    check(nu<rho/4 and rho*(1-Q(1,l))-nu>rho/2,'growth gain')
    check(2*(s-k+1)-nu>4*d and -nu+4*d>2*d+nu,'doubling')
    for a,b in ((1,0),(0,1)):
        lift=(d-k)*(a+b)+k*(k*b-a)+(2*k-d)*a+2*s*b-Q((2*k-d)*b+2*s*k*b,l)-p*(1-Q(1,l))*b
        check(lift==-rho*(1-Q(1,l))*b,'lifting exponent')
        top=(2*k-d)*a+2*s*b-p*(a+l*b)/(l+1)
        check(top==(d-rho)*(a+l*b)/(l+1)-d*a,'crude exponent')
    print('k',k,'w',w,'ratio',Q(l,k),'rounds',4096,'old 640 insufficient at this ratio')
    print('Both coefficients of the two normalized exponents agree.')
    return k,w,rho

def valuation():
    # Consecutive valuation blocks of length 32 on each side, with all
    # relative offsets, gaps, collisions, negative starts and empty cases.
    n=0
    for offset in range(32):
        seq=[-64+32*i for i in range(4)]+[-64+32*i+offset for i in range(4)]
        for mask in range(256):
            vals=[z for j,z in enumerate(seq)if mask>>j&1]
            starts=sorted(set(vals))
            digits={z+i for z in starts for i in range(32)}
            gaps=sum(min(32,b-a)for a,b in zip(starts,starts[1:]))+(32 if starts else 0)
            check(len(digits)==gaps and 32*len(starts)<=2*gaps,'union and overlap')
            total=0
            for o in range(32):
                block=[(z-o)//32 for z in vals]
                occ=set(block)
                check(len(block)<=2*len(occ),'blocks')
                check({o+32*j+31 for j in occ}=={z for z in digits if (z-o)%32==31},'digit count')
                total+=len(occ)
            check(total==gaps,'shift mean')
            n+=1
    print('Paired block check',n,'occupancy patterns times',32,'shifts.')
    e0,e1=exponential(1,24)
    check(e0>Q(271,100) and e1**20<2**29 and e1**39<866*10**14,'exponentials')
    v=Q(25,16*5**32)
    left=Q(271,100)*39*2**12*Q(3,4)
    check(left**200>2**3661,'gross line rate')
    mgf=Q(753,1000)*2**13*v*866*10**14*Q(29,20)
    check(mgf<Q(52,1000),'occupancy')
    check(Q(39,2)*Q(29,20)<29 and (Q(16,100)-mgf)*341>31,'exception')
    check(256*4//3==341 and Q(3,4)*Q(342,341)<Q(753,1000),'flooring')
    print('Gross line rate above 36.61, occupancy cost below',mgf,', fixed cost below 29.')

def sampling(k,w,rho):
    m=old.m
    omega=old.omega
    check(180*m-27>100000 and 2**67100+2*w+k*22<2**99980,'inverse fixed charge')
    check(2*(80+4*m+200*k*m+2**67101)<2**99980,'large fixed cost')
    check(rho+Q(100*w+50*k,2**47)+Q(1,2**20)<Q(1,180),'inverse range')
    check(Q(1,180)+Q(50,2**47)+Q(3,2**100)<Q(1,160),'sigma')
    check(6*k*51<2**22 and 100*2**13>60*k,'prime costs')
    check(3*k*(Q(50,2**13)+Q(17,m))<2**25,'prime power exponent')
    check(3*(4*5**31*2**14+1)<2**91 and 2*91*4<244*3,'support')
    check(488*m//2**13+30+2*m.bit_length()<m,'determinants')
    small=488+4*2**22+2*(200*2**14+50+2+4*2**14)+1+4
    check(small<2**26 and small+6*2**26<2**30,'small count')
    check((omega/3)**20*2**303>1,'empirical moment')
    check((Q(612,100)+2*Q(1515,100))==Q(3642,100),'threshold')
    check(Q(3645,100)*Q(4,3)<50 and 341*Q(3,100)>1,'two images')
    check(3*(2**14*4*5**31*3+1)<2**100 and 75*2**14*3+1<2**22,'large support')
    check(2**(27+21)*rho==2**8,'rho term')
    high=Q(1458,10)*w+2**9+6*2**22+2**20
    check(high<21*2**30,'parent entropy')
    check(Q(335,1000)-Q(1,1000)>Q(1,3),'rounded parent')
    check(Q(605,100)*Q(663,1000)-Q(145,100)/(2**23*341*omega)>4,'Markov')
    check(63*2**40*omega>Q(535,100)*2**30 and 2**35*omega>2**21,'T')
    root=2*(1+k*(75*2**14+4)+2**21)
    check(root<Q(2825,100)*2**30 and 4*Q(535,100)*Q(1333,1000)>Q(285,10),'root')
    check(4*Q(535,100)-21*Q(101,100)>Q(1,8),'large transition')
    check(4*Q(535,100)-2*(4+1)>1 and 4*2**21==2*2**22,'small transition')
    check(2**11*k**2*2*4<2**64 and 256*2**27>64,'union')
    j=63*2**40+2**35*old.h
    y=j+1400*m+4
    check(y==69993723068420 and y<2**46 and 2*y+2<2**47,'order')
    print('Large count in units of 2^30 r <=',high/2**30)
    print('Root count in units of 2^30 R <=',Q(root,2**30))
    print('J',j,'m',m,'h',old.h,'inner exponent',y,'<',2**46)

def main():
    print('Python',sys.version.split()[0])
    src=refine46.revise()
    check(src==(here/'final.tex').read_text(encoding='utf8'),'assembled source')
    print('Source',sha256(src.encode()).hexdigest())
    revision.validate(src)
    check(src.count(r'\begin{document}')==src.count(r'\end{document}')==1,'document')
    check(src.count('2^{2^{2^{46}}}')==5 and '2^{2^{2^{50}}}' not in src,'updated order')
    check(src.count('2^{2^{2^{47}}}')==1,'bit-length grid')
    for token in ('sel-line','2^{-13r}','2^{-45r','-3.9r','-36t','35.9r','11100}','11101}'):
        check(token not in src,'stale '+token)
    check(src.split(r'\section{Cancellation and rounding}')[1].split(r'\section{The finite graph}')[0]==
          (here.parent/'double.tex').read_text(encoding='utf8').split(r'\section{Cancellation and rounding}')[1].split(r'\section{The finite graph}')[0],
          'unchanged post-selection estimates')
    old.cancellation()
    k,w,rho=congruences()
    small_lifts()
    valuation()
    sampling(k,w,rho)
    print('PASS')

if __name__=='__main__':
    main()
