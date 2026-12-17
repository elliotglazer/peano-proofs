"""TG-Y03. Independent arithmetic review of narrow.tex.
Separate checks of the small-angle polynomials use Bernstein coefficients
computed from the unfactored lower bounds. All operations are rational.
"""
from fractions import Fraction as F
from math import comb, factorial


def check(label,cond):
    if not cond:
        raise ArithmeticError(label)
    print("pass",label)


def elow(x):
    return sum(x**k/factorial(k) for k in range(7))


def mul(*f):
    ans=[F(1)]
    for g in f:
        h=[F(0)]*(len(ans)+len(g)-1)
        for i,x in enumerate(ans):
            for j,y in enumerate(g):
                h[i+j]+=x*y
        ans=h
    return ans


def add(*f):
    return [sum(t[i] for t in f if len(t)>i) for i in range(max(map(len,f)))]


def bern(f):
    n=len(f)-1
    return [sum(f[k]*F(4,5)**k*comb(i,k)/comb(n,k) for k in range(i+1))
            for i in range(n+1)]


s,h,x=F(".93"),F(".8"),F(".56")
pi=F("3.1416")
a,b=F(".65"),F(".595")
check("small angle comparison",1-(h*x)**2/3>s and F(1,2)-h*h/24>F(".47"))
A=[F("1.57"),-1,F(".47")]
p=[0,s]
# Coefficients respectively of u^2 and u^4 in the denominator ratio.
f=add(mul([2],A,A),mul([4],A,p),mul(p,p),[-F("4.8")])
g=add(mul([F(2,3)],A,A,A,A),mul([F(8,3)],A,A,A,p),
      mul([2],A,A,p,p),[-F("3.6")])
for poly in [f,g]:
    print("Bernstein coefficients",", ".join(map(str,bern(poly))))
    check("positivity",min(bern(poly))>0)
check("large angle", 2+4*s*h+(s*h)**2>F("4.8") and
      F(2,3)*(1+s*h)*(1+3*s*h)>F("3.6"))
check("old coefficient expansion",mul(A,A,add(A,mul([3],p)))==
      [F(i,10**6) for i in [3869893,-517629,-575091,1480082,-172161,-46389,103823]])
check("small x",F("4.8")>F("7.2")*a*a and
      all(pi*(a*a+y)**2<4*a*a*b*b*(1+F("4.8")*y+F("3.6")*y*y)
          for y in [0,x*x]))
c=F("1.5544")
check("secant",c*a>1 and c==1+F(".693")*F(".8") and
      pi*(a*a+x*x)**2<2*a*a*b*b*elow(c*x)**2)
check("large x",F(".75")**2<1-a*a<F(".76")**2 and
      pi*max(a*a,F("3.52")/elow(F("1.75")))**2<8*a*a*b*b)
v=F(".21")
chi=F(".607")
check("strip",v/32<F(".01") and F(".2")**2*32>1 and
      F("1.4")**2*F(".6932")**2*F(13,4)<F("1.7496")**2 and
      F(4,2**32)<F(".0004"))
check("digamma",F("2.7")**3*elow(F(".4"))>29 and F("1.4")/29<F(".27"))
loss=(F(26,400)+F("1.27")**2/2)*F(".7")**2*v*v
check("low residues",loss<F(".01884") and b<chi*(1-F(".01884")))
check("high residues",10*28**3<chi*F("2.7")**13)
check("control: prevent a larger low exponent",b>chi*(1-F(".02")))
check("control: insufficient logarithm precision",F(".7")**2*F("1.4")**2*F(13,4)>F(7,4)**2)

