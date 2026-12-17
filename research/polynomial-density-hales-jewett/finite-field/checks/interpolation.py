"""Rational controls for interpolation and alternating-parity determinacy."""
from fractions import Fraction as F
from math import prod
from itertools import product


def require(condition, message):
    if not condition:raise ValueError(message)


def test():
    checks=0
    for q,m,k0 in product([2,3,4,5,8,9],range(4),range(3)):
        for n in range(m+1,m+13):
            den=prod(q**m-q**i for i in range(m+1,n+1))
            g=prod(1-F(1,q**i) for i in range(1,n-m+1))
            require(abs(den)==q**((n*(n+1)-m*(m+1))//2)*g,'denominator')
            require(g>=F(1,4),'product lower bound')
            for j in range(m,n+8):
                P=F(q**j,q**m)**k0*F(prod(q**j-q**i for i in range(m+1,n+1)),den)
                if j<=n:
                    require(P==int(j==m),'interpolation')
                else:
                    bound=F(q)**(k0*(j-m)+(n-m)*j-(n*(n+1)-m*(m+1))//2)/g
                    require(0<P*P<=bound**2,'point error')
                    if k0==0:
                        tail=F(q)**(-(j-n)**2-n-2*m*j+m*(m+1))/g**2
                        require(F(q)**(-j*j)*P**2<=tail,'borderline square')
                checks+=1
    # Signed finite product at the alternating threshold.
    # It vanishes at the first N geometric test values.
    for q in [2,3,4,9]:
        old=[F(1)]
        for n in range(1,19):
            coeff=[a-b/F(q**(n-1)) for a,b in zip(old+[F(0)],[F(0)]+old)]
            for j,c in enumerate(coeff):
                g=prod(1-F(1,q**i) for i in range(1,j+1))
                pref=prod(1-F(1,q**i) for i in range(n-j+1,n+1))
                require(c==F((-1)**j,q**(j*(j-1)//2))*pref/g,'coefficient')
            def value(x):
                return sum(c*x**j for j,c in enumerate(coeff))
            require(all(value(q**k)==0 for k in range(n)),'vanishing')
            even=sum(coeff[::2]);odd=-sum(coeff[1::2])
            require(even==odd>0,'mass parity')
            require(value(q**n)!=0,'missing power negative control')
            # Moving all roots one step right leaves positive value at one.
            require(value(F(1,q))>0,'missing constant control')
            old=coeff
    print('interpolation comparisons',checks)
    print('alternating signed product checks through degree 18 at q=2,3,4,9')
    print('all controls passed')


if __name__=='__main__':test()
