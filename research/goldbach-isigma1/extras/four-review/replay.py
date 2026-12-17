"""TG-RF numerical checks for the assembled fourth paper.
Run python3 -I -B replay.py ../../v4/drafts/first/goldbach-isigma1.tex.
No floating point, generated proof, manuscript compiler or theorem prover needed.
"""
from pathlib import Path
from fractions import Fraction as R
from hashlib import sha256
from math import gcd, factorial, prod
import re
import sys

if not __debug__:
    raise RuntimeError('Assertions required')

source = Path(sys.argv[1]).read_bytes()
digest = sha256(source).hexdigest()
assert digest in {
    "a2cacd01a232436e5d860094fe80ad3950c9ff75647601f3cdb66494a65f6c86",
}
paper = source.decode()
print('Assembled source',digest)

def numbers(line):
    return tuple(R(x) for x in re.findall(r'(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)',line))

def display(q):
    """Truncate a positive rational down purely for logging."""
    assert q>=0
    x,y = divmod((q*10**9).__floor__(),10**9)
    return f"{x}.{y:09d}"

# RF01. Verify the claims of the finite lemma in a different order.
# Generate the prime list by trial division. Classify each even target
# according to its least first summand, counting only odd prime pairs.
# Early exit at sqrt, avoiding a scan of the entire interval for every prime.
def isprime(p):
    if p<2: return False
    d=2
    while d*d<=p:
        if p%d==0: return False
        d+=1
    return True

X=2**28-1
B=31000
h=30030
assert X==8938*h+27315 and 16383**2<X<16384**2
odd_primes=[p for p in range(3,B+1,2) if isprime(p)]
assert len(odd_primes)==3339
odd_set=set(odd_primes)
winners=[next(p for p in odd_primes if n-p in odd_set) for n in range(6,B+1,2)]
assert len(winners)==B//2-2 and max(winners)==173 and odd_primes[38]==173
assert isprime(2)
M=prod(p for p in odd_primes if p*p<=X)
wheel=[a for a in range(1,108) if gcd(h,a)==1]
assert len(wheel)==23
q=3
trials=0
for i in range(1,8939):
    for a in wheel:
        n=i*h+a
        trials+=1
        if gcd(n,M)==1: break
    else:
        raise ArithmeticError(i)
    assert 16383<n<=X and isprime(n)
    assert q+4<n+4<=q+B+2
    q=n
assert trials==30915 and q+4<=X<=q+B
print('RF01',len(odd_set),len(winners),max(winners),winners.index(173)*2+6,trials,q,X-q)

# Bounds for elementary functions. Rational powers use direct comparison
# to integral powers. For x>=1 use log(x)=k log(2)+log(x/2^k).
# The remainder at 2h^(23)/23 is at most 2h^25/(25(1-h^2)).
def lowerexp(x,n=40):
    x=R(x)
    assert x>=0
    return sum(x**i/factorial(i) for i in range(n+1))

def lpair(x):
    h=(x-1)/(x+1)
    assert 0<=h<=R(1,3)
    a=2*sum(h**j/j for j in range(1,24,2))
    return a,a+2*h**25/(25*(1-h*h))

def logpair(x):
    x=R(x)
    assert x>=1
    k=x.__floor__().bit_length()-1
    return tuple(a+k*b for a,b in zip(lpair(x/(2**k)),lpair(R(2))))

def lo(x): return logpair(x)[0]
def hi(x): return logpair(x)[1]

def power(x,n=1,d=2,upper=True):
    x=R(x)
    assert x>0
    target=x**n
    l,r=0,1
    while r**d<=target: r*=2
    l=R(l)
    for j in range(96):
        m=(l+r)/2
        if m**d<=target: l=m
        else: r=m
    assert l**d<=target<r**d
    return r if upper else l

p,P,e,E=map(R,['3.14159','3.14160','2.71828','2.71829'])
assert R('.693')<lo(2)<=hi(2)<R('.6932')
# RF02. The exact gamma constant and slope comparison.
c=R('.595')
k=R('.65')
a=R('.744')
assert 2*(1+a)**2-a*a>R('4.75') and R(2,3)*(1+a)*(1+3*a)>R('3.7')
v=2*R('1.57')*R('.47')-R('1.5')*R('.93')**2
assert v>0 and R('1.57')**2-(R('1.57')*R('.07'))**2/v>R('2.39')
assert 2*R('2.39')>R('4.75') and R(2,3)*R('2.39')**2>R('3.7')
assert 1/R(2)-R('.8')**2/24>R('.47') and 1-R('.448')**2/3>R('.93')
assert R('4.75')-R('7.4')*k**2>0
gamma=[]
for x in (R(0),R('.56')):
    gamma.append(power(P*(k*k+x*x)**2/(4*k*k*(1+R('4.75')*x*x+R('3.7')*x**4))))
assert p*(1-R('.571')**2/2)*(R(1,2)-R('.571')**2/24)>R(5,4)
assert 5*(p-2)/8>hi(2)
assert 5*(p-2)*7/24>R('1.66') and lowerexp('1.66',4)>R(24,5)
assert 1+R(4,5)*(R(2,3)+R(2,81)+R(2,1215))>R('1.5544')
assert R('1.5544')*k>1 and R('.75')**2<1-k*k<R('.76')**2
x=R('.56')
gamma.append(power(P/2)*(k*k+x*x)/(k*lowerexp(R('1.5544')*x,6)))
gamma.append(power(P/2)*k/2)
gamma.append(power(P/2)*R('3.52')/(2*k*lowerexp('1.75',6)))
assert max(gamma)<c
assert R('1.075')*E<p
assert E*E/lowerexp('.31',3)<2*p/R('1.15')
assert R('2.12')-R(10,23)<R('1.69')
assert R('.665')*E**2/R('.88')<2*p
assert R('2.6')/(k*k-R('.25'))<16
print('RF02',*(display(x) for x in gamma))

# RF03. Exact scale and two wave budgets.
H=11585
T=2**27
L=R('18.7')
upperL=R('.6932')*27
a=R('.0303')
b=R('.00162')
assert H*H<T and L<27*lo(2)
assert upperL**2/H<a and upperL/H<b and upperL*(upperL+1)/T<R('.000004')
assert T>66*1400**2
assert 15*c+R(35,1400**2)+(R('3.5')*hi(1400**2)+23)/1400<10
assert hi('5.06')<R('1.63') and hi('1.62')<R('.49')
assert R('5.06')**2<26
assert 3*(R('.5')+R('1.63')/L)*(1+1/L)+R('3.5')/L+23/L**2<R('2.2')
assert 2*R('1.63')+35<3*L
wave=4*R('5.06')/H+R('2.2')*b
assert wave<R('.0054') and wave/2<R('.0028') and 32*c*b<R('.032')
assert R('6.4')<lowerexp(2) and hi(100)<R('4.61')
first=(c/L+R('.0054'))*a*power('6.4')+16*c*b+R('.000004')
second=(c*R('3.61')/L+R('.0054'))*a*10+16*c*b+R('.000004')
assert first<R('.019') and second<R('.053')
assert k*lo(3)>R('.7')
assert R('.23')**2<4*R('.1')*R('1.1')*R('.245')
assert 2+R(20,3)<9 and R(400,9)<45
exceptional=R('2.2')*(9*hi(18500)+45)/18500
assert exceptional<R('.02')
print('RF03',*(display(x) for x in [wave,wave/2,first,second,exceptional]))

# RF04. Read the actual schedule and endpoint cells from the target paper.
table=paper.split(r'\label{cf:rows}')[1].split(r'\midrule')[1].split(r'\bottomrule')[0]
rows=[]
for line in table.splitlines():
    if '&' not in line: continue
    fields=line.split('&')[1:]
    rows.append(tuple(R(x.strip().strip('\\')) if '---' not in x else R(0) for x in fields))
block=paper.split(r'y^2>1.62\\\hline')[1].split(r'\end{array}')[0]
cells=[numbers(line) for line in block.splitlines() if '&' in line]
assert len(cells)==5==len(rows)
B=R('3.142')
height=R('5.06')
W=R('1.62')
assert 4*(B*B/(W*W)+W**2)<height**2 and 4*7*B*power(3)/6<height**2
assert 8*B<power(3,upper=False)*height**2
assert p<B and H*W>18500
def pow09(x): return power(x,9,10,False)
assert R(15)**9<R(12)**10 and R(7)**9<R(6)**10
assert 36/pow09(216)<R('.29')
assert R(1,2)/p<R('.16')
assert R('.032')/power(H*R('.2'),1,4,False)+R('.000004')<R('.0048')
assert lowerexp(12)>160000
assert E**24>0 and R(3,8)*R('1.003')**2+R(2,24**2)<R('.381')
assert 4*24*215**2<T
assert 4*R('1.003')*R('.381')**2*24**5<lowerexp(12)**2
assert R('1.0013')>1+R(10,8192) and R('.992')<1-R(10,1400)
assert sum(R(2,j*(j+2)) for j in range(1,65))>R('1.469')
assert power(3)*R('.3029')*24**3/lowerexp(12)+R('.0321')<R('.08')
assert R('.381')+4*P*R('1.003')*power(R('.381')/(24**2),1,4)<3
assert 3*a<W
assert 2*R('1.003')*R('.381')<R('.77')
assert R('2.5')*R('.08')**3*10368/L**3<R('.0021')
assert R('2.5')*R('.08')**3*R('.77')<R('.0021')
assert 2*b/H<R('.000001')
for i,row in enumerate(rows):
    U,A,D,C,G1,G2,J=row
    if i==0: assert upperL**4/H<A
    else:
        prev=rows[i-1][0] if i!=2 else R('19.4')
        assert prev**4/lowerexp(prev/2)<A
    assert D==cells[i][0]
    small=R('.29')+(c/2+R('.0054'))*power(A/5)+R('.0321')
    def middle(y2):
        main=R('1.5')*U/pow09(H*y2) if U else 36/pow09(160000*y2)
        return main+(c*(R('.5')-(R('1.63')/U if U else 0))+R('.0054'))*power(A*y2)+R('.0048')
    doubled=(c/2*(R('.5')-(R('.47')/U if U else 0))+R('.0028'))*power(A*height)+R('.000004')
    energy=R('1.0013')/2+(R('1.0013')*R('.347')-R('.992')*R('1.469'))/(2*U) if U else R('1.0013')/2
    costs=(small,middle(R('.2')),middle(W),doubled)
    assert all(costs[j]<cells[i][j+1]<D for j in range(4))
    assert energy<C
    print('RF04 row',i+1,*(display(x) for x in costs),display(energy))

# RF05. The actual local charge, including both translated arcs.
assert 215**2+(48*P*35/16)**2<400**2
assert R(1155,480)<R('2.41')
assert 16*c*b*R('2.41')<R('.0375')
assert 4*76**4<T and 2*25*215*76**2<T and 2*76**2<height*H
assert R('1.86')**2<1+(p/2)**2<4 and 1+(2*P)**2<R('6.4')**2
assert p/4>0
xx=(p-2)/(p+2)
XX=(P-2)/(P+2)
assert R(1,4)+(xx-XX**3/3)/P>R('.319')
assert R(1,4)+(XX-xx**3/3+XX**5/5)/p<R('.320')
assert R(1,2)-1/(2*p*p)>R('.449')
loss=R('.019')/L+R(5800*25,T)
assert 1>R('6.4')*loss
assert (1-2*loss)**2*R('.319')>R('.316')
assert (1-R('6.4')*loss)**2*R('.129')>R('.125')
def majorbudget(x):
    y=power(x)
    return a*y*(c/L*max(0,hi(x)-R('2.12'))+R('.0054'))+R('.0375')/power(x,upper=False)+R('.000004')
assert majorbudget(3)<R('.022') and majorbudget(400)<R('.0799')
assert R('4.5')*(R('.019')+R('.000001'))<R('.10')
assert R('4.5')*R('.0221')<R('.10')
assert R('4.5')*(majorbudget(6)+R('.000001'))<R('.1')
assert R('4.5')*(majorbudget(2*14**2)+R('.000001'))<R('.36')
assert R('9.7')**2<96 and R('14.7')**2>215 and R('14.65')**2<216
assert R('24')*R('2.41')<58 and 4*58/R('1.86')<125
assert R('.08')+R('.16')<R('.08')+R('.02')*R('9.7')
def charge(s):
    if s<14: return R('.08')+R('.02')*s
    return max(R('.36'),R('.36')*s/34)
for j,cost,m,cap in [(1,58,R(2),'.355 .320 .778'),(2,125,R('1.6'),'.336 .341 .688')]:
    # Window with q<=215 on a minor interval.
    assert max(majorbudget(m*14**2),majorbudget(m*(R('14.7')*j)**2))+R('.16')<R('.36')
    # Same j when q>215.
    vals=[]
    for s,ceiling in zip((j*R('14.65'),R(34),R(76)),numbers(cap)):
        val=max(R('.022'),majorbudget(m*s**2))+cost/s**2
        assert val<ceiling<charge(s)
        vals.append(val)
    print('RF05 j',j,*(display(v) for v in vals))

# RF06. Endpoint error in the harmonic comparison and integrated savings.
assert R('.5')+lo(2)+lo(3)/6>R('1.37')
def antider(y,j,LN):
    return 2*y*LN(R(y,j))-R('.63')*y+R('8.5')*j*j/y
def gain(D,j):
    return ((D-charge(76))*(2*lo(R(76,j))+R('1.37')-R('8.5')*j*j/76**2)
            +R('.02')*(2*j+antider(14,j,lo)-antider(2*j,j,hi))
            +R('.36')/34*(antider(76,j,lo)-antider(34,j,hi)))
for i,row in enumerate(rows[:4]):
    U,A,D,C,G1,G2,J=row
    assert D>charge(76)
    assert gain(D,1)>G1 and gain(D,2)>G2
    print('RF06 row',i+1,display(gain(D,1)),display(gain(D,2)))

# RF07. Independent determinant-free check of the singular sum and survival.
eta=[R(1,(p0-1)**2) for p0 in odd_primes]
assert len([p0 for p0 in odd_primes if 11<=p0<=43])==10
product=prod(1-x for x in eta[:3])
assert product==R('.68359375')
assert R(3,4)*R(15,16)<R('.705') and sum(eta[3:13])<R('.031')
assert product-R('.705')*R('.031')-R(1,88)>R('.65')
assert R(1,46**2)<R('.705')/36**2
assert 2*E**19/R('.59')<prod(odd_primes[3:10])
assert 2*E**24<prod(odd_primes[3:12])
assert product-R('.705')*sum(eta[3:9])>R('.664')
assert product-R('.705')*sum(eta[3:11])>R('.663')
assert 2*R('.99')*p*(1-P*P/600)>6 and 1-P**2/24>R('.5')
assert R(216,216*24**2)+R(64*216,T*T)<R('.0018')
assert R('.381')/216+64*R('.381')*(R(24,T))**2<R('.0018')
assert 2**28>25**6 and R(28)*hi(2)*(R(1,50)+R(1,16384))<R('.4')
assert hi(4)+R('.4')<R('1.8')
assert 3*R('.478')*R('1.8')*power(2)*b<R('.006')
assert 3*R('.501')*R('1.8')*power(2)*24/lowerexp(12)<R('.006')
assert R('19.41')+hi(2)<30*lo(2)
assert R('.6932')-lo(3)/30<R('.657')
goals=numbers('.0258 .0266 .0327 .0441 .0412')
for i,(U,A,D,C,G1,G2,J) in enumerate(rows):
    factor=R('.664') if i<2 else (R('.663') if U else R('.65'))
    assert 4*factor/(E*E)-R('.0018')>J
    net=J-R('.0021')-D*C-R('.006')
    if U: net+=(R('.316')*G1+R('.125')*G2)/U
    assert net>goals[i]
    bound,ratio=(R('.0258'),R('.657')) if i<2 else (R('.031'),R('.6932'))
    assert goals[i]>=bound and 6*e*e*bound>4*ratio**3
    print('RF07 row',i+1,display(net),display(6*e*e*bound-4*ratio**3))
print('All RF01-07 comparisons passed.')

