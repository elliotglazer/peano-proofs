"""TG-RF09 independent check of the 2^27 supplement.

Run python3 -I -B appendix.py ../../v4/drafts/first/goldbach-isigma1.tex \
    ../odd-finite/smaller/drafts/02-appendix.tex
This repeats the first paper checks before running the changed arithmetic.
"""
import runpy
import sys
from pathlib import Path
from hashlib import sha256
from math import gcd,prod
from fractions import Fraction as R

if not __debug__: raise RuntimeError('Assertions required')
tools=runpy.run_path(str(Path(__file__).with_name("replay.py")))
(display,lo,hi,power,pow09,lowerexp,antider,isprime,numbers,odd_primes,c,p,P,e,E)=(
    tools[s] for s in "display lo hi power pow09 lowerexp antider isprime numbers odd_primes c p P e E".split())
supp=Path(sys.argv[2]).read_bytes()
key=sha256(supp).hexdigest()
assert key=='95ed06b3b41f0e512c5144438a9c590603af8eb491f882f519bec90978773482'
print('Appendix source',key)
lines=supp.decode().splitlines()
rows=[numbers(line.split('&',1)[1]) for line in lines if line.startswith((' L\\le18.2&',' L\\ge18.2&'))]
assert len(rows)==2 and all(len(r)==6 for r in rows)

# RF09a. Verify the second cover including every translated candidate.
X=2**27-1
T=2**26
assert 11585**2<X<11586**2
B,h=16384,16170
assert X==8300*h+6727
primes=[p for p in odd_primes if p<=B]
assert len(primes)==1899 and primes[38]==173
odds=set(primes)
small=[next(p for p in primes if n-p in odds) for n in range(6,B+1,2)]
assert max(small)==173 and len(small)==8190
wheel=[a for a in range(1,128) if gcd(a,h)==1]
assert len(wheel)==27
M=prod(p for p in primes if p*p<=X)
q=3
trials=0
for i in range(1,8301):
    for a in wheel:
        n=i*h+a
        trials+=1
        if gcd(n,M)==1: break
    else:
        raise ArithmeticError(i)
    assert 11585<n<=X and isprime(n)
    assert q+4<n+4<=q+B+2
    q=n
assert trials==29914 and q+4<=X<=q+B
print('RF09a',len(primes),len(small),max(small),trials,q,X-q)

# RF09b. Horizontal slope, restoration and wave margins.
l,U,a,b,z,w=map(R,"18.02 18.72 .0397 .00221 1.62 5.06".split())
H=8192
assert l<26*lo(2)<27*hi(2)<U and 26*hi(2)/H<b and (26*hi(2))**2/H<a
assert T>66*1000**2 and 15*c+R(35,1000**2)+(R('3.5')*hi(1000**2)+23)/1000<10
assert w*power(2*T)<60000<prod(primes[:6])
assert R(1,2)+sum(R(1,p0-1) for p0 in primes[:5])<R('1.7')
assert 7*U*(U+1)/T<R('.00004')
assert (2*hi(4)+35)*w/4<35*z
rest=(R('1.7')*(1+1/l)+R('3.5')+R(23)/l+35*z/l)/H
assert rest<R('.0012')
u=R('1.15')
dig=lo(2*p/(u+1))+1/(2*(u+1))+1/u
assert dig>R('2.17') and lo(2*p/R('.665'))>R('2.17')
cost=R('2.2')*(9*hi(13200)+45)/13200
assert cost<R('.025') and R('2.17')-R('.025')==R('2.145')
assert z*H>13200 and 32*c*b<R('.0421')
assert R('.0421')/power(R(H,5),1,4,False)+R('.00004')<R('.007')
assert 16*c*b*R('2.41')<R('.051')
assert hi(z)<R('.49') and hi(w)<R('1.625')
print('RF09b',display(rest),display(dig),display(cost))

# RF09c. Endpoints taken in the variable y with y^2=X/sqrt(T).
Q,K=191,19
assert 4*K*Q**2<T and R('1.5')*U/pow09(Q+1)<R('.29') and U/(2*p*K)<R('.157')
assert R('.0018')**2*T/2>100 and R('.01')**2*T/66>100
endpoints=['.812 .434 1.127 1.138','.800 .428 1.106 1.112']
for i,(u,A,D,C,G1,G2) in enumerate(rows):
    v=(l,R('18.2'))[i]
    assert v**4/lowerexp(v/2)<A
    C0=(R('1.0018')*(u+R('.347'))-R('.99')*R('1.469'))/(2*u)
    assert C0<C
    small=R('.29')+(c/2+R('.0012'))*power(A/5)+R('.0422')
    def middle(x):
        return R('1.5')*u/pow09(H*x)+(c*(R('.5')-R('1.68')/u)+R('.0012'))*power(A*x)+R('.007')
    even=(c/2*(R('.5')-R('.52')/u)+R('.0006'))*power(w*A)+R('.00004')
    vals=(small,middle(R('.2')),middle(z),even)
    assert all(x<y<=D for x,y in zip(vals,numbers(endpoints[i])))
    print('RF09c',i+1,*(display(x) for x in vals),display(C0))
assert Q**2+(2*K*P*35/16)**2<324**2
assert 16*c*b+(c/18+R('.0012'))*a*power('6.4')+R('.00004')<R('.025')
assert 16*c*b+(c*R('3.61')/18+R('.0012'))*a*10+R('.00004')<R('.07')
def f2(x):
    return (a*power(x)*(c/18*max(0,hi(x)-R('2.17'))+R('.0012'))
            +R('.051')/power(x,upper=False)+R('.00004'))
assert f2(3)<R('.03') and f2(324)<R('.0899') and 2*b/H<R('.000001')
assert 4*R('.6')*R('3.75')==9
assert R('4.75')*R('.09')**3*2*K*(Q+1)/18**3<R('.0044')

# RF09d. The 64-unit window and a translated final linear segment.
assert 4*64**4==T and 2*(1+K)*Q*64**2<T and 2*64**2<z*H
loss=R('.025')/18+R(4100*20,T)
assert (1-2*loss)**2*R('.319')>R('.315')
assert (1-R('6.4')*loss)**2*R('.129')>R('.124')
def charge(s):
    if s<=14: return R('.08')+R('.02')*s
    return R('.36')+R('.48')*max(0,s-27)/37
def penalty(x):
    return R('3.6')*(x+R('.000001'))
assert penalty(R('.025'))<charge(1)
assert penalty(max(R('.03'),f2(6)))<charge(power(3,upper=False))
assert penalty(max(R('.03'),f2(2*R('12.25')**2)))<charge(R('12.25'))
assert penalty(R('.09'))<charge(R('12.25'))
assert R('.09')+R('.157')<charge(R('8.7')) and R('8.7')**2<4*K
assert 2*12**2<324 and R('6.4')*Q<1223
assert max(f2(x)+R(46,x) for x in [324,1223])<R('.27')<charge(12)
assert U*R('2.41')<46 and U*R('2.41')*4<R('1.86')*98
assert Q+1>R('13.7')**2 and 2*R('13.7')>27
for j,m,cost,pts,caps in [
    (1,R(2),46,'13.7 14 27 64','.345 .338 .323 .829'),
    (2,R('1.6'),98,'27 64','.357 .732')]:
    tests=[]
    for s,bound in zip(numbers(pts),numbers(caps)):
        v=max(R('.03'),f2(m*s*s))+cost/s**2
        assert v<bound<charge(s)
        tests.append(v)
    print('RF09d',j,*(display(v) for v in tests))

# RF09e. Keep the last segment's intercept. An old checker merged
# the coefficient of log(64/j) as if the segment passed through zero.
def saving(D,j):
    assert D>charge(64)==R('.84')
    return ((D-R('.84'))*(2*lo(R(64,j))+R('1.37')-R('8.5')*j*j/64**2)
            +R('.02')*(2*j+antider(14,j,lo)-antider(2*j,j,hi))
            +R('.48')/37*(antider(64,j,lo)-antider(27,j,hi)))
assert 2*(R('.84')-R('.48')*64/37)>R('.019')
for j in (1,2):
    intercept=2*(R('.84')-R('.48')*64/37)*lo(R(64,j))
    assert intercept>R('.067')
    print('RF09e corrected for',display(intercept))
assert Q>=105 and Q//37>=5 and R(1,40**2)<R('.705')/28**2
assert 2**28<prod(primes[3:10])
assert R('.68359375')-sum(R('.705')/(x-1)**2 for x in primes[3:9])>R('.664')
J=4*R('.664')/E**2-R(Q+1,216*K**2)-R(64*(Q+1),T*T)
assert J>R('.3569')
assert lowerexp(R(1,2))*R('.607')>1 and R('1.607')*hi(2)<R('1.12')
assert 2**27>22**6 and 2**27>11000**2
assert 27*hi(2)*(R(1,44)+R(1,11000))<R('.43')
assert 3*R('.472')*R('1.55')*power(2)*b<R('.007')
nets=[R(11777,5687500),R(4931,2250000)]
for i,(u,A,D,C,G1,G2) in enumerate(rows):
    gains=[saving(D,j) for j in [1,2]]
    assert gains[0]>G1 and gains[1]>G2
    net=R('.3569')-R('.0044')-R('.007')-D*C+(R('.315')*G1+R('.124')*G2)/u
    assert net==nets[i] and net>R('.002')
    print('RF09e row',i+1,display(gains[0]),display(gains[1]),net)
assert 100*e**2*R('.002')>4*R('.7')**3
print('All RF09 comparisons passed.')

