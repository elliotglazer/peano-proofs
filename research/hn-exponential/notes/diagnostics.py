"""Optional floating-point probes of the root locations and products.

These are tests for sign, scale, endpoint and normalization mistakes only.
The proof of Corollary 18 does not depend on this program.
"""
from math import acos, cos, exp, fsum, lgamma, log, pi, sin, sqrt
from functools import lru_cache

def upper(r):
    if r==0:
        return .5
    def primitive(u):
        y=min(1.,u*r)
        return u*acos(y)-sqrt(1-y*y)/r
    return (primitive(min(2.,1/r))-primitive(1))/pi

def quantile(order,i):
    a,b=0.,1.
    for _ in range(55):
        c=(a+b)/2
        if upper(c)*order>i-.5:
            a=c
        else:
            b=c
    return (a+b)/2

def test(order):
    assert order%2==1
    # Trapezoidal Fourier integral, with cancelling endpoints.
    count=512
    tab=[(sin(i*pi/count),order*i*pi/count) for i in range(1,count)]
    def j(s):
        return fsum(cos(s*x-y) for x,y in tab)/count
    roots=[]
    left=order
    f=j(left)
    for i in range(1,2*order+1):
        t=order+i/2
        g=j(t)
        if f*g<0:
            a,b=left,t
            for _ in range(43):
                mid=(a+b)/2
                if f*j(mid)>=0:
                    a=mid
                else:
                    b=mid
            roots.append((a+b)/2)
        left,f=t,g
    r=[quantile(order,i) for i in range(1,(order+1)//2)]
    bs=[order/v for v in roots]+[min(.5,t) for t in r[len(roots):]]
    assert len(r)==len(bs) and all(t<=v+1e-13 for t,v in zip(bs,r))
    errors=[i+1-order*upper(order/t) for i,t in enumerate(roots)]
    assert max(errors)<.5 and min(roots)>order
    def error(x,A):
        if x==0 or x in A: return -float('inf')
        return log(x)+fsum(log(abs(x*x-t*t)) for t in A)-order*(1-3*log(2))
    center=[x/4096 for x in range(1,2049)]
    pure=max(error(x,r) for x in center)
    moved=max(error(x,bs) for x in center)
    assert moved<=pure+1e-10 and pure<log(2*sqrt(15))
    lowest=0
    for a in range(320):
        t=order*2+a*.5
        x=order/t
        logmult=lgamma(order+1)+order*log(2/order)+log(x)+2*order*log(2)
        if x not in bs:
            logmult+=fsum(log(abs(x*x-b*b)) for b in bs)
            v=j(t)*exp(logmult)*(-1)**sum(b>x for b in bs)
            lowest=min(lowest,v)
    assert lowest>-15
    print(f'{order} {len(roots)} {max(errors):.5f} {pure:.5f} {moved:.5f} {lowest:.5f}')

if __name__=='__main__':
    print('Floating point diagnostics only')
    print('nu roots max_count_excess log_product_excess after_move scaled_minimum')
    for n in (7,9,11,15,19,31,63,95,127,191):
        test(n)
