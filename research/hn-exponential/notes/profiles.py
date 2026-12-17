"""Exact normalization of the 20 multipliers. Uses rational input data only."""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
from fractions import Fraction as F
from pathlib import Path
from math import prod, comb
from collections import defaultdict
import json

def op_add(A,B):
    return [x+y for x,y in zip(A,B,strict=True)]
def scale(A,c):
    return [x*c for x in A]
def mul_sqr(A):
    assert A[-2:]==[0,0]
    return [F(0),F(0)]+A[:-2]
def reduce_basis(d,a):
    # Even entries multiply s^j phi_d(s), odd entries multiply s^j phi_d'(s).
    n=(d-1)//2
    nu=F(d-2,2)
    terms=[ [F(1)]+[F(0)]*n ]
    c=list(map(F,a['coef']))
    if a['basis']=='h':
        assert len(c)==n+1
        terms.append([F(0),-1/nu]+[F(0)]*(n-1))
        for j in range(1,n):
            terms.append(op_add(scale(terms[j],2*(nu+j)/nu),scale(mul_sqr(terms[j-1]),-1/nu**2)))
    else:
        assert a['basis']=='phi' and d in (7,11) and len(c)==n
        for D in range(d,3,-2):
            y=terms[-1]
            x=scale(y,F(0))
            for j,u in enumerate(y[:-1]):
                x[j]+=u*(j if j%2==0 else j-d+1)
                x[j+1]+=u if j%2==0 else -u
            terms.append(op_add(y,scale(x,F(1,D-2))))
    assert len(terms)==len(c)
    assert all(all(v==0 for v in t[i+1:]) for i,t in enumerate(terms))
    return [sum(x[j]*y for x,y in zip(terms,c)) for j in range(n+1)]

def source():
    return {int(d):v for d,v in json.loads(Path(__file__).with_name('coefficients.json').read_text('utf8')).items()}

def profile(d,a):
    assert 5<=d<=24
    k=(1/F(a['bound'])).__ceil__()-1
    B=(F(1,k)+F(a['bound']))/2
    z=B
    A=reduce_basis(d,a)
    if d in (7,11):
        assert not A[-1]
    cuts=defaultdict(F)
    for b,q,pts,w in a['cuts']:
        assert type(q)==int and q>0 and len(pts)==len(b) and len(b)>0
        assert all(type(bi)==int for bi in b)
        assert len(pts[0])<=d and all(len(p)==len(pts[0]) and all(type(x)==int for x in p) for p in pts)
        W=F(w)
        assert W>=0
        z-=W*sum(x*x-x for x in b)/2
        for i,p in enumerate(pts):
            for j in range(i):
                dist=F(sum((x-y)**2 for x,y in zip(p,pts[j],strict=True)),q*q)
                assert dist>0
                cuts[dist]-=W*b[i]*b[j]
    cuts={q:v for q,v in cuts.items() if v}
    zero=z+A[0]+sum(cuts.values())
    assert zero>=1
    assert all(F(1,2**20)<=r2<=4 for r2 in cuts)
    assert sum(map(abs,cuts.values()))<=2**10
    assert z>=F(1,2**30) and 1<=k<2**24 and F(1,k)-B>=F(1,2**52)
    C=sum(abs(v)*prod(F(d+2*i,1+2*i) for i in range((j+1)//2)) for j,v in enumerate(A))
    assert C<=2
    return k,B,z,A,cuts,C

if __name__=='__main__':
    import math
    for d,a in source().items():
        k,B,z,A,cuts,C=profile(d,a)
        m=(d-1)//2
        sp=lambda v: '%.2f'%math.log2(v) if v else '-'
        M=2**m*math.factorial(m)
        print(d,k+1,len(cuts),sp(C),sp(z),sp((1/k-float(B))/k),sp(max(abs(v)*M for v in A)),[sp(abs(v)) for v in A[-2:]])
