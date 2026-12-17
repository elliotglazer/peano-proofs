"""Exact constants for the indicator form of the upper and lower costs."""
from itertools import product
from units import Q, ONE, check, powu, unit, mul, bar, scale, sub, plus, norm


def charges():
    K,C=1,64
    for d in range(2,39):
        c=Q(1,2**d)
        a=1-2*c
        KU=128*K
        CU=2**16*K*K*C/c
        M=2**11*K/(c*c)
        sigma=c/(32*M)
        check(16*(K+1)+5<=37*K and 2*K+3<=5*K)
        check(74*K<KU)
        upper=1+8*(10*K)**2*(4+4*C)
        check(upper<=2**12*K*K*C)
        check((2+2**(d+2))*upper<=CU)
        check(2/(a*a)*(2+1/(2*c*c))<=5/(c*c))
        check((2+1/(2*c*c))/a<=2/(c*c))
        check(2+4/c+(5*KU+2*K)/(c*c)<=M)
        check((12*M+4)*sigma<=c/2)
        check(2*sigma*sigma*(8+CU/C)<=1)
        check(2000*M*M*sigma**4/c**4<=1)
        lower=2*(8*C+CU)/sigma**2+2*C/sigma**4
        per=1+18*(2*M/c)**2*(4+C+8*C)
        check(per<=1000*C*(M/c)**2)
        lower+=per*2/(c*c)
        CL=16*C/sigma**4
        check(lower<=CL)
        new=2**25*C/(sigma*c)**4
        check(100*C/(c*sigma/8)**4+2*(CU+CL)+16*C<=new)
        K,C=int(1/sigma),int(new)
        check(K.bit_length()==1+sum(16+3*i for i in range(2,d+1)))
        check(C.bit_length()==7+sum(25+4*i+4*sum(16+3*j for j in range(2,i+1))
                                    for i in range(2,d+1)))
    print("indicator recurrence checks",d-1,"final bit lengths",K.bit_length(),C.bit_length())


def alignment():
    tests=0
    data=[unit(Q(t,11)) for t in (-3,0,5,11,23)]
    data+=[scale(-1,u) for u in data]
    for d in (2,3,6):
        c=Q(1,2**d)
        a=1-2*c
        for z,v in product(data,data):
            w=sub(v,(2*c,0))
            R,S=w
            D=abs(a-mul(z,w)[0])+max(0,norm(w)-a*a+4*c*c*S*S)
            disp=norm(sub(w,scale(a,bar(z))))
            check(disp+4*c*c*S*S<=2*D)
            check(z[1]**2<=5*D/(c*c))
            check(max(0,a-abs(R))<=2*D/(c*c))
            check(abs(R*z[1]-a*powu(z,2)[1]/2)<=4*D/c)
            tests+=1
    # The square is necessary for the exact first-order term.
    z=data[2]
    a=Q(1,2)
    check(a*z[0]*z[1]==a*powu(z,2)[1]/2!=0)
    print("contact alignments",tests,"nonzero square contribution confirmed")


def inputs():
    # The single square already needs more denominator capacity than
    # a bound preserved under contact alone.
    z=unit(Q(1,2))
    n=1
    for d in range(1,13):
        w=powu(z,2**d)
        largest=max(v.denominator for v in w)
        check(largest==5**(2**d))
        n+=1
    check(powu(z,2)[0].denominator>5)
    print("squaring checks",n-1,"unchanged denominator rejected")


if __name__=="__main__":
    charges()
    alignment()
    inputs()
