"""Deliberately bad data and independent algebra checks for the derivative transfer."""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
from pathlib import Path
from fractions import Fraction as F
from math import factorial, comb, prod
from copy import deepcopy
from profiles import source, profile
from verify import positive, halves, rows, Spherical, S, M, check, tail
import sys

def reject(description, f):
    try:
        f()
    except (AssertionError,ArithmeticError,ValueError):
        print("rejected",description)
        return
    raise RuntimeError("undetected "+description)

def series(d,n):
    x=F(1)
    for j in range(1,n+1):
        x=-x/(2*j*(2*j+d-2))
    return x

def basis(d,r,A):
    c=list(map(F,r['coef']))
    nu=F(d-2,2)
    for b in range(32):
        # Coefficient of s^(2b), on the left by independent power series.
        if r['basis']=='h':
            v=series(d,b)*sum(c[j]*prod(-2*(b-i)/nu for i in range(j)) for j in range(min(b+1,len(c))))
        else:
            v=sum(c[j]*series(d-2*j,b) for j in range(len(c)))
        z=sum(w*series(d,b-j//2)*(2*(b-j//2) if j%2 else 1) for j,w in enumerate(A) if j//2<=b)
        assert v==z,(d,b)
def value(b,x):
    n=len(b)-1
    return sum(v*comb(n,i)*(1-x)**(n-i)*x**i for i,v in enumerate(b))

def main():
    data=source()
    assert __debug__ and set(data)==set(range(5,25))
    for d,r in data.items():
        k,B,z,A,cuts,C=profile(d,r)
        basis(d,r,A)
        if d in (7,11):
            assert A[-1]==0
    print("640 exact power series coefficients agree")
    for d in (5,7,12,17,24):
        for q in (F(1),F(2,7),F(1,4096),F(4)):
            e=Spherical(d,q)
            for t in range(1,5):
                e.step(t-1)
                # Origin series with a direct rational alternating remainder,
                # independent of the local Taylor residual calculation.
                vals=[series(d,b)*(q*t*t)**b for b in range(95)]
                for v,f in [(e.a,vals),(e.b,[s*F(2*i,t) for i,s in enumerate(vals)])]:
                    left,right=sorted((sum(f)*S,sum(f[:-1])*S))
                    # A common bound for value and derivative uses sqrt(q)<=2.
                    assert v-2*e.e<=left<=right<=v+2*e.e
    print("160 Taylor endpoints enclosed by the propagated error")
    for n in (2,9,20,36,91):
        a=[(-1)**i*(i+1)**2 for i in range(n+1)]
        b=[sum(x*y for x,y in zip(r,a)) for r in rows(n)]
        l,r=halves(b)
        for x in (F(0),F(1,7),F(1,2),F(2,3),F(1)):
            assert value(b,x)==factorial(n)*sum(y*x**i for i,y in enumerate(a))
            assert value(l,x)==2**n*value(b,x/2)
            assert value(r,x)==2**n*value(b,(1+x)/2)
    print("75 Bernstein identities verified")
    # A narrow negative interval between a pair of positive endpoints.
    u=2**32
    poly=[u-1,-6*u,9*u]+[0]*88
    assert positive(poly)<0 and positive([u+1]+poly[1:])>=0
    print("rejected interior dip of width less than 1/90000")
    bad=deepcopy(data[6]);bad['cuts'][0][3]='-1'
    reject('negative weight',lambda:profile(6,bad))
    bad=deepcopy(data[11]);bad['cuts'][0][2][0].append(1)
    reject('inconsistent point dimension',lambda:profile(11,bad))
    bad=deepcopy(data[5]);bad['coef'][0]='0'
    reject('zero mode below one',lambda:profile(5,bad))
    bad=deepcopy(data[5]);bad['coef'][1:] = ['0','0']
    profile(5,bad)
    try:
        check(5,bad)
    except ArithmeticError as exc:
        assert exc.args[0][0]=='interval'
        print("rejected profile missing derivative terms at interval",exc.args[0][2])
    else:
        raise RuntimeError('missed invalid profile')
    state=Spherical(5,F(1))
    for i in range(32):
        state.step(i)
    assert tail(5,32,1,[0,0,1],[0,0,0],{},{F(1):state})<0
    print('rejected invalid infinite tail')
    print('all controls passed')
if __name__=='__main__':
    main()
