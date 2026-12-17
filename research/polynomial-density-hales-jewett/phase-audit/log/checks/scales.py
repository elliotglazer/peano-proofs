"""Numerical edge cases and negative controls for the summed estimates."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from units import check


def h(x):
    check(0<x<=1)
    return (x.denominator//x.numerator).bit_length()-1


@lru_cache(None)
def cost(x,d):
    if x==0:
        return Q(0)
    return (1 << (h(x) >> d))*x*x


def dyadic():
    cases = mean_cases = bins = 0
    nonmonotone = nonconvex = False
    for d in range(7):
        values = [Q(0),Q(1),Q(5,6),Q(4,9)] + [
            Q(r,100*(1<<j)) for j in
            (1,2,3,1<<d,(1<<d)+1,(1<<(d+1)),(1<<(d+2)))
            for r in (99,100,101)]
        for x in values:
            check(x*x<=cost(x,d)<=x)
            for z in values:
                if z:
                    check(cost(x,d)<=2*max(1,x/z)**2*cost(z,d))
                if x and x<=z:
                    check(cost(x,d)<=2*x/z*cost(z,d))
                    if cost(x,d)>cost(z,d):
                        nonmonotone=True
                if 2*z>=x and x:
                    check(cost(z,d)>=z/(2*x)*cost(x,d))
                cases+=1
                for p in (Q(1,257),Q(1,3),Q(1,2)):
                    left=cost(x*p+z*(1-p),d)
                    right=cost(x,d)*p+cost(z,d)*(1-p)
                    check(left<=4*right)
                    if left>right:
                        nonconvex=True
                    mean_cases+=1
        if d==0:
            continue
        total=total2=Q(0)
        for r in range(0,64*(1<<d)):
            t=Q(1,1<<(r>>d))
            t2=Q(1,1<<(max(0,(r-1)//2)>>d))
            total+=t
            total2+=t2
            # Include both lower and upper ends after dyadic flooring.
            for x in (Q(1,1<<r),Q(3,4<<r)):
                check(cost(x,d)<=t*cost(x,d-1))
                bins+=1
            check(total<=2**(d+1) and total2<=1+2**(d+2))
    check(nonmonotone and nonconvex)
    print("dyadic comparisons",cases,"mean checks",mean_cases,"bin tests",bins)
    print("negative controls: ordinary monotonicity and convexity both fail")


def bin_algebra():
    count = used = swallowed = 0
    for d in (2,3,4,8):
        c=Q(1,2**d)
        a=1-2*c
        for q in (4,9,14):
            for u,v in product(range(-q,q+1),repeat=2):
                x,y=Q(u,q),Q(v,q)
                s=x*x+y*y
                if s>1:
                    continue
                r=(x-c)**2+y*y-(1-c)**2
                D=(s-a*a)*(1-s)
                T=s*((x-2*c)**2+y*y)-a*a
                check(T==D+2*s*r==(a+r)**2-a*a+4*c*c*y*y)
                check((2*c*y)**2==D+2*(s-a)*r-r*r)
                count+=1
                if s<=a*a:
                    check(r<=0 and (2*c*y)**2<=4*(-r))
                    swallowed+=1
                    continue
                for J in (2,7,65):
                    # Worst drift compatible with the theoretical bound.
                    worst=T-D/2-Q(4,J)
                    check(r<=2*max(0,worst)+Q(8,J))
                    check((2*c*y)**2-4*max(0,-r)<=2*max(0,worst)+Q(8,J))
                    used+=1
                if r+c*c*y*y>0:
                    check(T>=2*c*c*y*y)
                    if x>=-a:
                        check(min(1-x,x+a)<=2*y*y)
    print("scalar tests",count,"interior bounds",used,"small modulus",swallowed)


def strict_constants():
    count = 0
    K,C=1,64
    for d in range(2,40):
        c=Q(1,1<<d)
        a=1-2*c
        M=(1<<10)*K/(c*c)
        sigma=c/(32*M)
        U=(1<<14)*K*K*C/c
        # Upper cost accumulated per bin then across both the small
        # and the extra large bin X in (1,2].
        check(16*K+21<=64*K and 2*K+3<=5*K)
        fee=1+8*(5*K)**2*(4+4*C)
        check(fee*(2+4/c)<=U)
        # Pointwise lower contact estimates and absorption.
        check(2/(a*a)*(2+1/(2*c*c))<=5/(c*c))
        check((2+1/(2*c*c))/a<=2/(c*c))
        check(4/c+5*64*K/(c*c)+2*K/(c*c)+2<=M)
        check(12*sigma*M+4*sigma<=c/2)
        low=2*(8*C+U)/sigma**2+2*C/sigma**4
        low+=(1+18*(2*M/c)**2*(4+C+8*C))*2/c**2
        L=16*C/sigma**4
        check(low<=L)
        full=2**25*C/(c*sigma)**4
        check(100*C/(c*sigma/8)**4+8*(U+L)+24*C<=full)
        K,C=int(1/sigma),int(full)
        check(K==1<<(15*(d-1)+3*(d*(d+1)//2-1)))
        check(C.bit_length()<=128*d**3)
        count+=1
    print("tangent recursion tests",count,"through degree",d)
    print("final K and C bit lengths",K.bit_length(),C.bit_length())


def transfer():
    cases=0
    for J in range(2,1024):
        suffix=J-J//2
        check(Q(1,suffix)<=Q(4*(J//2),J*(J-1)))
        check(Q(1,J-1)+Q(20,3*J)<=Q(64,J))
    for d in range(2,17):
        t=Q(1,2**d)
        a=1-2*t
        for A,xi in product((Q(0),Q(1,67),Q(99)),
                            (Q(0),Q(1,42),Q(1))):
            D=2*xi+9*A
            result=4/(a*a)*(2*A+2*D+(10*A+8*D)/(16*t*t))
            check(result<=(20*xi+102*A)/(t*t))
            cases+=1
    print("suffix laws",1022,"signed moment coefficients",cases)


if __name__=="__main__":
    dyadic()
    bin_algebra()
    strict_constants()
    transfer()
