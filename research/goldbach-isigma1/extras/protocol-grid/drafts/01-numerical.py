#!/usr/bin/env python3
"""Independent rational inequalities for the fifth text.
Positive series and box endpoint bounds. No floating-point decisions.
"""
import math
from fractions import Fraction as F

def check(test, desc):
    if not test:
        raise ArithmeticError(desc)

def below(desc, x, upper):
    check(x<upper, (desc,x,upper))

def root(x):
    x=F(x)*10**28
    return F(math.isqrt(x.numerator//x.denominator),10**14)

eps=F(1,10**14)
def up(x): return root(x)+eps

def power(x):  # upper bound for x^(-.9), x >= 1
    l,r=0,10**14
    x=F(x)
    check(x>=1,'power range')
    while l+1<r:
        h=(l+r)//2
        if h**10*x**9>=10**140: r=h
        else: l=h
    return F(r,10**14)

def exp0(x,m=40):
    x=F(x)
    check(x>=0,'exp range')
    return sum(x**j/math.factorial(j) for j in range(m+1))

def lnlo(x):
    x=F(x)
    check(x>=1,'log range')
    a=0
    while x>=2:
        x/=2
        a+=1
    def m(v): return 2*sum(v**j/j for j in range(1,32,2))
    return a*m(F(1,3))+m((x-1)/(x+1))

def lnhi(x): # 3*(1/3)^33 for each log
    x=F(x)
    check(x<2**30,'log upper range')
    return lnlo(x)+F(90,3**33)

def six(x):
    k=x*10**6
    return '['+str(math.floor(k))+','+str(math.ceil(k))+']'

def atan5(x):
    x=F(x)
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(5))

c=F('.595')
pl,pu=F('3.14159'),F('3.14160')
el,eu=F('2.71828'),F('2.71829')
p0=16*atan5(F(1,5))-4*atan5(F(1,239))
pe=(F(16,5**11)+F(4,239**11))/11
check(pl<p0-pe<p0+pe<pu and pe<F('4e-8'),'Machin')
check(el<exp0(1,9)<exp0(1,9)+F(2,math.factorial(10))<eu,'exp')
check(F('.6931')<lnlo(2)<lnhi(2)<F('.6932'),'log2')
check(lnlo(4)>F(4,3) and lnhi(18432)<10,'growth')
check(F(25)*36*2*2*up(2)<5400,'log derivative remainder')
check(11*1600**2+10<2*10**8,'horizontal coefficient')
check(F(1,32)<F(1,2)*F(1,8)*root(pl)/2,'value at 2')
check((lnhi(2)/(2*root(2))+2*(lnhi(2)+2)/root(2))/2<F('2.1'),'Euler slope')
check(3+4*3**3<135,'rotation constant')

# Four gamma comparisons, including both endpoints of the small range.
a,b=F('1.57'),F('.93')
k=2*a*F('.47')-F('1.5')*b*b
check(a*a-(2*a*F('.07'))**2/(4*k)>F('2.39'),'small angle')
check(2*F('2.39')>F('4.75') and F(2,3)*F('2.39')**2>F('3.7'),'small quartic')
p=F('.744')
check(2*(1+p)**2-p*p>F('4.75') and F(2,3)*(1+p)*(1+3*p)>F('3.7'),'large quartic')
t=F('.571')
check(F('3.14')*(1-t*t/2)*(F(1,2)-t*t/24)>F(5,4),'envelope I')
check(F(5,24)*exp0('1.66',4)>1,'envelope II')
check(1+F(4,5)*(F(2,3)+F(2,81)+F(2,1215))>F('1.5544'),'secant')
la=F('.65')
vals=[]
for x in [F(0),F('.56')]:
    vals.append(up(pu)*(la*la+x*x)/(2*la*root(1+F('4.75')*x*x+F('3.7')*x**4)))
vals.append(up(pu/2)*(la*la+x*x)/(la*exp0(F('1.5544')*x,6)))
vals.append(up(pu/2)*max(la*la,F('3.52')/exp0('1.75',6))/(2*la))
check(max(vals)<c,'gamma maximum')
print('upper majorants in millionths',*(six(x) for x in vals))
# The parity bound, active and unbalanced.
u=F('1.15')
check(lnlo(2*pl*F('.65')/(u+1))+1/(2*(u+1))+1/u>F('2.17'),'psi')
check(lnlo(2*pl/F('.665'))>F('2.17'),'unbalanced')
check(F('2.6')/(la**2-F('.25'))<F('15.1'),'pole')
for x,r in ((18500,'.02'),(13500,'.022'),(9300,'.032')):
    check(F('2.2')*(9*lnhi(x)+45)/x<F(r),'active progression')
check(la*lnlo(3)>F('.7'),'active decay')
check(F('1.1')*F('.245')*4*F('.1')>F('.23')**2,'active discriminant')
for n in [700,1000,1400]:
    check(15*c+F(35,n*n)+(7*lnhi(n)+23)/n<10,'mass')
# Mean logarithm correction
h=2*sum(F(1,j*(j+2)) for j in range(1,65))
check(h>F('1.469'),'square subtraction')
for a,b,p,q in ((F('1.26'),F('1.31'),F('1.3'),F(1)),):
    for k in (3,5):
        a,b,p,q=(a+(a-b+lnlo(k))/(k*(k-1)),b+(b-a+lnhi(k))/(k*(k-1)),
                 p+(p+k*q)/(k-1),q+(q+k*p)/(k-1))
    check(a>F('1.51') and p==F('8.625'),'cumulative bound')
print('cumulative lower constant in millionths',six(a))

def Fmin(j,y):
    y=F(y)
    return 2*y*lnlo(y/j)-F('.49')*y+F('8.7')*j*j/y
def Fmax(j,y):
    y=F(y)
    return 2*y*lnhi(y/j)-F('.49')*y+F('8.7')*j*j/y
def dFmin(j,y):
    return 2*lnlo(F(y,j))+F('1.51')-F('8.7')*j*j/(y*y)
def credit(j,D,n):
    if n==26:
        k=max(4,F(5*j,2))
        return (D-F('.36'))*dFmin(j,64)+F('.26')/7*(2*(k-4)+Fmin(j,11)-Fmax(j,k))
    v=F('.02')*(2*j+Fmin(j,14)-Fmax(j,2*j))
    if n==27:
        return v+(D-F('.84'))*dFmin(j,64)+F('.48')/37*(Fmin(j,64)-Fmax(j,27))
    k=F('.36')/34
    return v+(D-76*k)*dFmin(j,76)+k*(Fmin(j,76)-Fmax(j,34))

def weights(n):
    if n==28: return list(map(F,['.316','.125']))
    if n==27: return list(map(F,['.315','.124']))
    return list(map(F,['.314','.125','.034']))

def check_row(n,line,limits,a,b,first=False,last=False):
    y,U,A,D,C,J,smin,margin,*Gs=map(F,line.split())
    major,pp,e,rootT,m,t=map(F,limits.split())
    tail=F('.000004' if n==28 else '.00004' if n==27 else '.00007')
    testA=((n-1)*lnhi(2))**4/root(2**(n-1)) if first else y**4/exp0(y/2)
    check(testA<A,'scale A')
    check(((F(a)*(U+F('.347'))-F(b)*F('1.469'))/(2*U) if not last else F(a)/2)<C,'square')
    h=(F(0) if last else F('1.66')/U)
    k=(F(0) if last else F('.488' if n==26 else '.50')/U)
    small=F('.29')+(c/2+e)*up(A/5)+m
    def mid(x):
        return F('1.5')*U*power(rootT*x)+ (c*(F('.5')-h)+e)*up(A*x)+t
    va=(F('.0015') if n==28 else e/2)
    big=(c/2*(F('.5')-k)+va)*up(F('5.19')*A)+tail
    four=(small,mid(F('.2')),mid(F('1.65')),big)
    below('minor',max(four),D)
    # Shares for all active supports
    for j,g in zip((1,2,4),Gs):
        check(credit(j,D,n)>g,'harmonic credits')
    score=J-major-pp-D*C+sum(w*g for w,g in zip(weights(n),Gs))/U
    below('normalized score',margin,score)
    ell=F('.657') if n==28 and U<=F('19.41') else F('.6932') if n==28 else F('.7')
    count=6 if n==28 else 100
    below('ordered count',4*ell**3,count*el**2*margin)
    # Model cap. In the last row Q+1 <= .381 L^2, K>=L
    K,Q=({26:(14,155),27:(19,191),28:(24,215)})[n]
    cap=4*smin/eu**2
    if last:
        cap-=F('.381')/216+64*F('.381')*24**2/exp0(12)**4
    else:
        cap-=F(Q+1,216*K*K)+F(64*(Q+1),2**(2*n-2))
    below('periodic model',J,cap)
    print(n,str(U),'maximum minor estimates in millionths',*(math.ceil(x*10**6) for x in four),'score',score)


for i,line in enumerate([
        "18.7 18.9 10.6 1.057 .472 .3576 .664 .0258 7.91 6.51",
        "18.9 19.41 10.05 1.032 .473 .3576 .664 .0266 7.66 6.30",
        "19.4 20.5 8.69 .970 .474 .357 .663 .0327 7.04 5.76",
        "20.5 24 6.25 .850 .478 .357 .663 .0441 5.84 4.73",
        "24 24 2.05 .60 .501 .350 .65 .0412"]):
    # last deliberately uses U=24 only for the decreasing middle term
    check_row(28,line,(".0021 .006 .0043 160000 .0321 .0048" if i==4 else
             ".0021 .006 .0043 11585 .0321 .0048"),'1.0013','.992',i==0,i==4)
for i,line in enumerate([
        "18.02 18.2 12.89 1.155 .4705 .3569 .664 .0019 8.724 7.179",
        "18.2 18.72 12.26 1.128 .4714 .3569 .664 .0019 8.459 6.952"]):
    check_row(27,line,".0044 .007 .0012 8192 .0422 .007",'1.0018','.99')
for i,line in enumerate([
        "17.32 17.55 15.61 1.273 .470 .3557 .664 .003 10.33 8.57 6.93",
        "17.55 18.03 14.67 1.236 .471 .3557 .664 .003 9.97 8.26 6.67"]):
    check_row(26,line,".0041 .0095 .00172 5792 .0573 .010",'1.0025','.985',i==0)
for k in (26,27,28):
    rootT={26:5792,27:8192,28:11585}[k]
    L0=F({26:"17.32",27:"18.02",28:"18.7"}[k])
    e=F({26:".00172",27:".0012",28:".0043"}[k])
    ell=(k-1)*lnhi(2)
    dmax=F({26:".003",27:".00221",28:".00162"}[k])
    Bmax=F({26:".052",27:".0397",28:".0303"}[k])
    check(ell/rootT<dmax and ell*ell/rootT<Bmax,'log ratios')
    if k<28:
        u=(F('1.7')*(1+1/L0)+F('3.5')+23/L0+35*F('1.65')/L0)/rootT
        below('secondary allowance',u,e)
        check((2*lnhi(4)+35)*F('5.19')/4<35*F('1.65'),'active allowance')
        check(F('7')*dmax*dmax*(1+1/L0)<F('.00007' if k==26 else '.00004'),'deletion')
    else:
        check(4*F('5.19')/rootT+F('1.54')*dmax<e,'full allowance')
        check(2*F('5.19')/(4*rootT)+F('.77')*dmax<F('.0015'),'half allowance')
        check(2*(L0/2+F('2.06'))*(L0+1)+F('3.5')*L0+23<F('1.54')*L0**2,'coefficient')
    K,Q=({26:(14,155),27:(19,191),28:(24,215)})[k]
    small2=F({26:'1.87',27:'2',28:'2'}[k])
    e1=F({26:'.0275',27:'.025',28:'.019'}[k])
    a1=F({26:4096,27:4100,28:5800}[k])*(25 if k==28 else 20)
    for j,w,v,r in zip((1,2,4),weights(k),map(F,['.319','.129','.0374']),
                       (small2,F('6.4'),F('25.2'))):
        adjust=1-r*(e1/(18 if k==27 else L0)+a1/(2**(k-1)*(j*j if k==26 else 1)))
        check(adjust>0 and v*adjust**2>w,'local weight')
    pp=F({26:'.0095',27:'.007',28:'.006'}[k])
    sq=F({26:'.471',27:'.472',28:'.478'}[k])
    h=F({26:'1.58',27:'1.55',28:'1.8'}[k])
    check(3*sq*h*up(2)*dmax<pp,'powers')
    check(2*(ell+1)/(2**(k-1))<F('.000002' if k==26 else '.000001'),'periodic replacement')
    remainder=F({26:'.0041',27:'.0044',28:'.0021'}[k])
    cubic=F('2.5' if k==28 else '4.75')
    rate=F({26:'.10',27:'.09',28:'.08'}[k])
    check(cubic*rate**3*2*K*(Q+1)/L0**3<remainder,'cubic remainder')
    check(4*K*Q*Q<2**(k-1),'disjoint base arcs')
print('direct wave, energy, proper power and cubic allowances pass')
primes=[11,13,17,19,23,29,31,37,41,43]
check(2*eu**19/F('.59')<math.prod(primes[:7]),'negative entries 6')
check(2*eu**24<math.prod(primes[:9]),'negative entries 8')
def loss(K): return sum(F(1,(p-1)**2) for p in primes[:K])
def bound(K): return F('.68359375')-F('.705')*loss(K)
check(bound(6)>F('.664') and bound(8)>F('.663') and
      loss(10)<F('.031') and bound(10)-F(1,88)>F('.65'),'singular loss')
check(F(1,36**2)< F('.705')/28**2 and F(1,46**2)< F('.705')/36**2,'late losses')
print('singular bounds, in millionths',six(bound(6)),six(bound(8)),six(bound(10)-F(1,88)))
print('all comparisons passed')
