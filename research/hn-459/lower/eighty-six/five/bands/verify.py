"""Replay all new steps in the order bound. Python 3.12, NumPy 2.3.5."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
from collections import Counter
from itertools import combinations_with_replacement
import numpy as np
import strip,chain
from strip import req,H,S,W,B
from chain import T

ROOT=Path(__file__).resolve().parent
P=Q(10270161,10**9)
PB=Q(1779531,10**9)
aa,bb,cc=1060000,14210000,11600000

def atan(x,n):
 return sum((-1)**k*x**(2*k+1)/(2*k+1)for k in range(n))
def constants():
 pl=16*atan(Q(1,5),12)-4*atan(Q(1,239),11)
 pu=16*atan(Q(1,5),13)-4*atan(Q(1,239),10)
 p0=Q(31415926535,10**10)
 req(p0<pl<pu<p0+Q(1,10**10),'pi')
 req(Q(1,10**9)+Q(1,10**10)<Q(1,S),'rounding error')
 # First omitted Taylor terms on [0,pi/4] are below 1/10^9.
 from math import factorial
 req(10**9<factorial(16) and pu<4,'Taylor error')
 w=Q(143,145);u=Q(24,145)
 rho=Q(173205080756887,10**14);r=rho+Q(1,10**14)
 tl=2*atan(Q(1,12),10);tu=2*atan(Q(1,12),11)
 R=Q(B,H)
 req(rho*rho<3<r*r and w*u>0 and w*w+u*u==1 and u/(1+w)==Q(1,12),'geometry constants')
 lo=(tl-w*u-r*(1-w)**2)/2
 hi=(tu-w*u-rho*(1-w)**2)/2
 I=Q(7,4)*w*u+(Q(1,4)-2*w*w)*tl+(2*w*w+Q(1,2))*pu/6-rho*(Q(5,4)*w*w-Q(3,2)*w+1)
 req(0<lo<hi<R and 4*R/(pl*w*w)<PB and 4*(I-lo/2)/(pl*w*w)<P,'probabilities')
 print('one-edge upper bounds',P,PB)
def partitions(d,k=6):
 if k==1:
  yield (d,)
 else:
  for i in range(d//k+1):
   for p in partitions(d-i*k,k-1):
    yield p+(i,)
def check_stars(single,double,own,maxima):
 # Enumerate unordered subfamilies by the frequencies of their lengths.
 terms={}
 for k in (2,3,4):
  terms[k]=[(tuple(Counter(L).items()),maxima[L])for L in combinations_with_replacement(range(6),k)]
 least=Q(10**20)
 count=0
 for d in range(5,43):
  this=None
  for n in partitions(d):
   count+=1
   m=sum(n)
   two_e=d-n[0]
   t=sum(u*v for u,v in zip(n,T))
   two_f=2*t-two_e
   # Integer numerator in scale H, with an additional factor 2.
   cost=single*(two_e-two_f)+double*two_f+2*sum(u*v for u,v in zip(n,own))
   k=min(4,m)
   div=comb(m-2,k-2) if k>=2 else 1
   cross=0
   for items,z in terms.get(k,()):
    mult=1
    for i,a in items:
     if n[i]<a:mult=0;break
     mult*=comb(n[i],a)
    cross+=mult*z
   left=(2*(aa*d*d+bb*d+cc)-cost)*div-2*cross
   req(left>=0,('star inequality',d,n,left,div))
   gap=Q(left,2*div)
   if this is None or gap<this[0]:this=(gap,n)
  if this[0]<least:
   least=this[0];point=(d,this[1])
 print('star vectors',count,'least scaled slack',least,'at',point)
 return least

def conclude():
 for m in range(459,465):
  # Either crossing inequality suffices. Here use the weaker conference bound.
  C=7140-4*Q(73*m-305*83,18)
  d2=2*(int(C)+m)
  u=Q(aa*d2+bb*2*m+cc*85,H)
  v=P*m+PB*u/2
  print('m',m,'sum degree squares <=',d2,'weighted incidences <=',u,'mean <=',v)
  req(v<5,('missing contradiction',m,v))
 print('PASS')
def line(z,own,maxima):
 yield 'own '+' '.join(map(str,own))
 for I,v in sorted(maxima.items(),key=lambda item:(len(item[0]),item[0])):
  yield ''.join(str(i+1) for i in I)+' '+str(v)
def run(compare=True):
 constants()
 spec=(2048,64,60,4,11)
 s,d,z=strip.generate(*spec)
 print('strip',*spec,s,d,int(z.max()),flush=True)
 if compare:
  par,s0,d0,z0=chain.data(ROOT/'profile.dat')
  req(spec==par and (s,d)==(s0,d0)and np.array_equal(z,z0),'profile replay')
 own,A=chain.costs(z)
 req(not any(own),'own-chain zero')
 maxima=chain.all_max(A)
 print('maxima',len(maxima),'largest',max(maxima.values()),flush=True)
 expect=list(line(z,own,maxima))
 if compare:req((ROOT/'maxima.txt').read_text().splitlines()==expect,'angular replay')
 else:(ROOT/'maxima.txt').write_text('\n'.join(expect)+'\n',encoding='ascii',newline='\n')
 check_stars(s,d,own,maxima)
 conclude()
if __name__=='__main__':run()
