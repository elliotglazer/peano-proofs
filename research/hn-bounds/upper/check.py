"""Reproduce the numerical checks for the block construction. CPython 3.11+."""
from fractions import Fraction as F
from math import factorial

def require(b):
    if not b:
        raise ValueError("failed comparison")

def line_test(bits=36, positions=14):
    # Sum exp(12) through degree 100, then majorize the tail.
    eu = sum(F(1,factorial(i)) for i in range(8))
    upper = sum(F(12**i,factorial(i)) for i in range(101))
    upper += F(12**101,factorial(101))/(1-F(12,102))
    require(eu>F(271,100) and upper<163000)
    require(4*5**31 > 2**(2*bits))
    x=F(163000*2**positions,2**bits)
    require(x<1)
    c=(2/(F(271,100)*12*2**positions))**2/(1-x)
    require(c**10 * 2**359 < 1)
    require((bits+2)*10 <= 9*64)
    require((3*(4*5**31*2**positions+1))**2 < 2**182)

def scalar(B=2**14):
    w=32*B*B
    require(16*B**3*14 < 2**51)
    require(2**51+128*B**3 < 2**52)
    require(F(B*(B+1),2) * F(100,271)**32 < F(1,2**18))
    require(F(1,2**18)+F(72*w+36*B,2**52)+F(1,2**20)<F(1,500))
    require(384*B**2+2*B**2*29<2**38)
    require(6*B*37<2**22)
    require(3*B*(36+17)<2**25)
    require(200*B*2**14<2**36)
    require(72*w+2**34+2**36+200000<2**40)
    require(2*(2**38//64+2**22)+230*2**14+1000<2**40)
    require(75*2**14+20*(89*2**14+1)<2**26)
    require(20*2**14<2**19)
    require(2*75*2**14+4<2**22)
    require(364+2**41+6*2**26+10<2**42 and 6*2**19<2**22)
    require((2**22*B+2**21+1)*2<2**38)
    require(2**46>6*(2**43+2**40) and 2**27>6*2**23)
    require(F(2,2**32)<F(64,30*2**16))

def operators(delta=F(197,1000), n=2**15):
    a=delta**2/8-F(1,2*n)
    require(a>0 and 2*(a*a-F(1,2*n))>F(1,2**16))
    tau=F(99,500)
    kappa=1-5*tau
    require(1/kappa+1/kappa**2<=10100)
    require(1/(tau*kappa)+1/kappa**2<=11000 and 7*10100<71000)
    require(delta+F(1,8192)<F(1972,10000))
    require((1-F(1,1024))*F(31,32)/36>F(1,38))
    rel=(F(300,2**39)+F(1024,2**64))*38
    require(1/tau+rel<F(5051,1000))
    require(5*82000**2<(184000-7)**2 and 38*F(5051,1000)<16**2)
    error=38*F(1,2**54)+184000*16*(F(1,2**47)+F(1,2**320))
    require(error<F(1,10000) and 1-rel-error>F(999,1000))
    require(F(999,1000)-F(5051,1000)*F(1972,10000)>F(2,1000))
    require(F(2,1000*49*38)>F(1,2**20))

def size(E=259025):
    m=max(2**19,3*E+1184)
    h=(m-1).bit_length()
    J=2**62+2**43*h
    require(m==778259 and h==20)
    require(J+1400*m+4<2**63)
    require(2*J+2800*m+10<2**64)
    require(2**72*m>2**91)
    require(31*2**25>4*2**27)
    print('e, m, h, J, J+1400m+4:',E,m,h,J,J+1400*m+4)

def bad():
    for f,args in [(line_test,(37,14)),(line_test,(36,13)),(scalar,(2**15,)),
                   (operators,(F(190,1000),)),(operators,(F(197,1000),2**14))]:
        try:
            f(*args)
        except ValueError:
            continue
        raise AssertionError((f,args))

if __name__=='__main__':
    line_test()
    scalar()
    operators()
    bad()
    size()
    print('Block, scalar, reflection and norm comparisons passed. Five altered inputs rejected.')
