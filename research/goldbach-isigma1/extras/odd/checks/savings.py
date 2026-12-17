"""TG-T12. Direct lower sums for the four low rows as a diagnostic.

Bound sqrt(q) from above by integer arithmetic at 12 decimal places,
then compare the resulting exact finite weighted sum with the printed
lower bound in short.tex. Inject a ninth term into the singular bound
to check that a false factor-count allowance really would fail.
"""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def dec(v):
    return int(v*10**8)/10**8  # display only


def mobius_phi(q):
    m,mu,h=q,1,q
    for p in range(2,isqrt(q)+1):
        if m%p:
            continue
        m//=p
        if m%p==0:
            return 0,1
        h=h//p*(p-1)
        mu*=-1
    if m>1:
        h=h//m*(m-1)
        mu*=-1
    return mu,h


def masses(j):
    count=0
    W=Z=F()
    for q in range(1,8100//(j*j)+1,2):
        mu,h=mobius_phi(q)
        if mu==0:
            continue
        count+=1
        y0=isqrt(j*j*q*10**24)
        s=F(y0+1,10**12)
        assert (s-F("1e-12"))**2<=j*j*q<s*s
        d=F(".08")+F(".28")*s/F("14.5") if s<=F("14.5") else max(F(".36"),F(".009")*s)
        W+=F(2,h)
        Z+=F(2,h)*d
    return count,W,Z


def check():
    a,Wi,Zi=masses(1)
    b,Wo,Zo=masses(2)
    print("T12 odd squarefree denominators",a,b)
    rows=["1.05 8.05 6.63", "1.025 7.79 6.40", ".975 7.28 5.95", ".855 6.03 4.88"]
    for row in rows:
        d,u,v=map(F,row.split())
        x,y=Wi*d-Zi,Wo*d-Zo
        assert x>u and y>v
        print("T12 direct lower estimates",str(d),dec(x),dec(y))
    loss=[F(".705")/(p-1)**2 for p in [11,13,17,19,23,29,31,37,41]]
    lo=F(".68359375")-sum(loss[:8])
    broken=lo-loss[-1]
    assert broken<F(".663")<lo
    print("T12 eight-prime bound, invalid ninth-term bound",dec(lo),dec(broken))


if __name__=="__main__":
    check()

