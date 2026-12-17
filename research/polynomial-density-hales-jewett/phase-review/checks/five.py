#!/usr/bin/env python3
"""CR-X03. Integer test of a supplementary odd-order detector."""
from itertools import product


# Coefficients in Z[X]/(1+X+X^2+X^3+X^4).
def reduce5(c):
    v=[0]*5
    for j,x in enumerate(c):
        v[j%5]+=x
    return tuple(v[j]-v[4] for j in range(4))


def monomial(j):
    return reduce5(int(i==j%5) for i in range(5))


def mul(*args):
    v=monomial(0)
    for item in args:
        c=[0]*7
        for j,x in enumerate(v):
            for k,y in enumerate(item):
                c[j+k]+=x*y
        v=reduce5(c)
    return v


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def require(ok,why):
    if not ok:
        raise ArithmeticError(why)


Z=(0,)*4
I=monomial(0)
rt5=add(I,add((0,2,0,0),tuple(2*x for x in monomial(4))))
require(mul(rt5,rt5)==(5,0,0,0),'radical arithmetic')
r=sub(rt5,(2,0,0,0))
rbar=sub((-2,0,0,0),rt5)


def factors(x,e):
    a=mul(sub(x[1],x[2]),sub(I,x[0]),add(I,e[0]),
          add(I,e[1]),sub(I,e[2]))
    b=mul(sub(x[1],x[2]),add(I,x[0]),sub(I,e[0]),
          sub(I,e[1]),add(I,e[2]))
    return a,b


edges=((0,1),(0,2),(1,2))
for a0,c in ((4,r),(2,rbar)):
    active=0
    for u in product(range(5),repeat=3):
        x=[monomial(a0*v*v) for v in u]
        e=[monomial(2*a0*u[i]*u[j]) for i,j in edges]
        a,b=factors(x,e)
        require(a==mul(c,b),'wrong eigenratio')
        active+=int(b!=Z)
    require(active==32,'wrong support')
    print('C5 leading coefficient',a0,'tested',125,'nonzero',active)

for u in product(range(4),repeat=3):
    x=[I if v==0 else sub(Z,I) for v in u]
    e=[sub(Z,I) if u[i] and u[j] and u[i]!=u[j] else I for i,j in edges]
    require(factors(x,e)==(Z,Z),'Walsh class survived')
print('binary label tests',64)

# Exact comparison (A-rB)^2 <= phi^16(A-rbar B)^2, phi=(1+sqrt5)/2.
def nonnegative(a,b):
    if a>=0 and b>=0:
        return True
    if a<0 and b<0:
        return False
    return a*a>=5*b*b if a>=0 else a*a<=5*b*b

hits=[]
for a,b in product(range(-8,9),repeat=2):
    A,B=2*(a+b),2*(a-b)
    C=A+2*B
    x,y=C*C+5*B*B,2*B*C
    # phi^16=(2207+987 sqrt(5))/2.
    u,v=(2207-2)*x+5*987*y, (2207+2)*y+987*x
    require(nonnegative(u,v),'sign amplification')
    if u==0 and v==0 and (a or b):
        hits.append((a,b))
require(hits==[(-5,-8),(5,8)],'extremal integer pairs')
print('sharp squared ratio phi^16, equality pairs',hits)
print('PASS  negative controls: wrong eigenratio has 32 failing inputs')

