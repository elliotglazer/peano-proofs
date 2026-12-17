"""Exact rational challenges to the parity lattice and both sharpness claims.

Use python3 -I -B parity.py from this directory. Requires Python 3.8+.
No external libraries or analytic evaluations.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from collections import Counter


def insist(test, text):
    if not test:
        raise ValueError(text)


def nearest(num,den):
    return (2*num+den)//(2*den)


def phi(q):
    return sum(gcd(j,q)==1 for j in range(q))


def choice(num,den,N):
    # In this function alpha = num/den, T=N/2, B=1571N/1000.
    # Length squares are multiplied by (1000*den)^2.
    U=1000*den
    V=1571*N

    def vector(k,a):
        return k*U,(2*k*num-a*den)*V

    def norm(x):
        return x[0]**2+x[1]**2

    best=norm(vector(0,1))
    k=0
    for q in range(1,(V//1000)+2):
        if (q*U)**2>best:
            break
        b=nearest(2*q*num,den)
        s=norm(vector(q,b))
        if s<best:
            k,a,best=q,b,s
    insist(k and gcd(k,a)==1,"primitive positive")
    t=0 if k==1 else (-pow(a,-1,k))%k
    j=(1+t*a)//k
    v=vector(k,a)
    w=vector(t,j)
    fac=nearest(sum(x*y for x,y in zip(v,w)),best)
    t,j=t-fac*k,j-fac*a
    if t<0:
        t,j=-t,-j
    w=vector(t,j)
    insist(abs(k*j-a*t)==1 and 2*abs(sum(x*y for x,y in zip(v,w)))<=best,
            "determinant and reduction")
    insist(norm(w)>=best,"shortest")
    if k%2:
        branch="primitive"
        take=k,a
    elif 4*best<=norm(w):
        branch="double"
        take=2*k,2*a
    else:
        branch="companion"
        take=t,j
    q,c=take
    eps=c%2
    insist(q>0 and (eps==0 or q%2),"parity")
    b=(c+q*eps)//2
    q0=(F(b,q)-F(eps,2)).denominator
    insist(gcd(b,q)==1 and 2*b-eps*q==c and q0==q*(1+eps),
            "center and orientation")
    if q<3000:
        insist(phi(q0)==phi(q),"totient")
    value=norm(vector(q,c))
    insist(4*value<13*N*U**2,"6.5 target")

    # Independently minimize over both shifted frequencies. For each
    # denominator use a nearest numerator in ordinary fraction coordinates.
    # A non-reduced minimizer would improve after canceling a common factor.
    opt=value
    for den2 in range(1,isqrt(value)//U+1):
        for shift in (0,1) if den2%2 else (0,):
            j=nearest(den2*(2*num+shift*den),2*den)
            val=norm(vector(den2,2*j-shift*den2))
            if val<opt:
                opt=val
    insist(opt==value,("direct optimum",num,den,N,branch,opt,value))
    return branch,eps,F(value,U**2)*2/N


def sharp(k,N,shifted,threshold):
    # alpha=a/(2k) if shifted, a/k otherwise. For all q, without a scan,
    # use the displacement modulo k and the lower bound on pi.
    a=k//2-1
    T=F(N,2)
    den=k*(1+shifted)
    insist(k%4==0 and (a*a-1)%k==0 and gcd(a,den)==1,
            "sharpness arithmetic")
    insist(all(5*phi(q)>=q for q in range(1,691)), "small totients")
    insist(2**32<N<2**38 and N%2 and den>690 and T>2*27*5*den,
            "sample in the minor range")
    unit=F("3.14159")*T/k*(2-shifted)
    bounds=[F(den*den,T),F(a*a+unit**2,T),F((2*unit)**2,T)]
    insist(min(bounds)>F(threshold), ("lower bound",bounds))
    branch,e,r=choice(a,den,N)
    insist(r>=F(threshold) if shifted else e==1,"special sample")
    print("sample",a,den,"N",N,"without" if not shifted else "including",
          "shifts, all X^2/T exceed",threshold)
    print("chosen branch",branch,e,"surrogate ratio",r)


insist(8**2*F("3.142")**2 < 15*F("6.5")**2,"comparison")
# Smaller N values test all ranks and branches without assuming any
# analytic Goldbach input. Only the two last examples require N>=2^32.
cases=Counter()
for den in range(1,45):
    for num in range(den+1):
        if gcd(num,den)==1:
            for N in (17,129,317,2501):
                b,e,r=choice(num,den,N)
                cases[(b,e)]+=1
print("exact exhaustive small tests",sum(cases.values()))
for key,val in sorted(cases.items()):
    print(*key,val)
insist(len(cases)==5,"unexercised branch")
# alpha=1/4 makes the raw shortest pair (2,1) fail both conversions.
insist(choice(1,4,2**32+1)[:2]==("double",0),"forced double")
insist(choice(1,2,2**32+1)[:2]==("primitive",1),"half frequency")
sharp(65536,5294873857,True,"6.4892")
sharp(131072,4735879151,False,"7.2551")
print("all parity checks passed")

