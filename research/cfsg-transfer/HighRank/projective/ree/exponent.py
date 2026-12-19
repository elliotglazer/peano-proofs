"""Exact finite checks for 05-exponent.md. Run python -B -X utf8 exponent.py.

The first part specializes polynomial coefficients at elements of small fields.
The last part works in quotients of F3[X] with literal integer convolution.
NumPy is used only for the latter, with arrays of signed 32-bit integers.
"""
from array import array
import json
from math import gcd
from pathlib import Path

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# A small field element is packed as the integer with the given ternary digits.
def add_raw(x,y):
    s=0; r=1
    while x|y:
        s+=((x+y)%3)*r
        r*=3; x//=3; y//=3
    return s

def mul_raw(x,y,p,n):
    r=0
    while y:
        for _ in range(y%3):r=add_raw(r,x)
        y//=3;x*=3
        if x>=p:
            x=add_raw(x%p,n if x//p==1 else add_raw(n,n))
    return r


def field(k):
    global ADD,MUL,INV,NEG,Q
    Q=3**k
    n={3:5,4:4,5:5,6:4,7:11}[k]
    # Verify the powers of X modulo X^k - n(X) give every nonzero residue.
    logs=[0]*Q
    exps=[]
    v=1
    for i in range(Q-1):
        logs[v]=i
        exps.append(v)
        v=mul_raw(v,3,Q,n)
    assert v==1 and sorted(exps)==list(range(1,Q))
    exps*=2
    # Digitwise sums, and products from the verified powers.
    old=[array("H",[0])]
    for j in range(k):
        q=3**j
        new=[]
        for d in range(3):
            for row in old:
                a=array("H")
                for e in range(3):
                    a.extend(x+(d+e)%3*q for x in row)
                new.append(a)
        old=new
    ADD=old
    MUL=[array("H",[0]*Q)]
    for i in range(1,Q):
        MUL.append(array("H",[0]+[exps[logs[i]+logs[j]] for j in range(1,Q)]))
    NEG=[ADD[i][i] for i in range(Q)]
    INV=[0]+[exps[Q-1-logs[i]] for i in range(1,Q)]


# Univariate polynomial coefficients are in increasing order, with [] for zero.
def pack(x):
    while x and not x[-1]:x.pop()
    return x

def add(x,y):
    if len(x)<len(y):x,y=y,x
    return pack([ADD[a][b] for a,b in zip(x,y)]+x[len(y):])

def sub(x,y):
    return add(x,[NEG[a] for a in y])

def mul(x,y,*more):
    if not x or not y:return []
    r=[0]*(len(x)+len(y)-1)
    m=[(i,a) for i,a in enumerate(x) if a]
    for j,b in enumerate(y):
        if b:
            mb=MUL[b]
            for i,a in m:r[i+j]=ADD[r[i+j]][mb[a]]
    return mul(r,*more) if more else r

def sq(v):
    return mul(v,v)

def rem(x,y):
    assert y
    x=x.copy()
    while len(x)>=len(y):
        f=MUL[x[-1]][INV[y[-1]]];b=len(x)-len(y)
        sf=MUL[NEG[f]]
        for j,a in enumerate(y):x[b+j]=ADD[x[b+j]][sf[a]]
        pack(x)
    return x

def coprime(x,y):
    while y:x,y=y,rem(x,y)
    return len(x)==1

def power(x,k,mod=None):
    y=[1]
    while k:
        if k&1:
            y=mul(y,x)
            if mod is not None:y=rem(y,mod)
        k//=2
        if k:
            x=sq(x)
            if mod is not None:x=rem(x,mod)
    return y


def elimination(z):
    # Y_0 = Y. y,d store the numerator and denominator for Y_i.
    H,V,R,J=[],[],[],[]
    y,d=[0,1],[1]
    for i,r in enumerate(z[:4]):
        H.append([mul(d,r),sub(y,mul(d,add(r,[1]))),sub([],y),d])
        if i<3:
            c=add([1],mul(r,r,z[i+1]))
            u=sub(mul(r,z[i+1],y),mul(c,d))
            p,q,s,t=(sq(a) for a in [sub(u,y),u,add(u,y),y])
            V.append([mul(p,t),mul(q,t),mul(s,t),mul(p,s)])
            R.append([mul(q,s),mul(p,s),mul(p,q),mul(q,t)])
            J.extend([p,q,s])  # gcd with each square tests the same roots
            y,d=mul(c,sq(d)),sq(y)

    def minors(*args):
        # Entrywise products of the supplied factors for each of two rows.
        M,N=([mul(*v) if len(v)>=2 else v[0] for v in zip(*arg)] for arg in args)
        return {(i,j):sub(mul(M[i],N[j]),mul(M[j],N[i]))
                for i in range(4) for j in range(i+1,4)}
    E=minors([H[1]],[H[3],V[2],R[1]])
    O=minors([H[0],V[0]],[H[2],V[1]])

    def quad(i):
        a,b=E[i,2],E[i,3]
        c,d=O[i,2],O[i,3]
        return mul(a,d),sub(add(mul(a,c),mul(b,d)),mul(E[0,1],O[0,1])),mul(b,c)
    a,b,c=quad(0)
    d,e,h=quad(1)
    res=sub(sq(sub(mul(a,h),mul(c,d))),
            mul(sub(mul(a,e),mul(b,d)),sub(mul(b,h),mul(c,e))))
    assert len(res)<=457
    return [res]+J


def spec(values,ell,A,sign):
    assert len(values)==ell and all(0<x<Q for x in values)
    t=max(3,ell)
    z=[]
    for i in range(t+1):
        exponent=i//ell if sign>0 else t//ell-i//ell
        z.append(power([values[i%ell]],3**(A*exponent)))
    R=[1]
    for i in range(ell):
        D=add([1],mul(z[i],z[i],z[i+1]))
        if not D:
            return False
        R=mul(D,power(R,Q-3))
    m=(-2)**ell
    if sign<0:
        R=power(R,3**A)
        m=1-m*3**A
    else:
        m=3**A-m
    if m<0:
        R=power(R,Q-2)
        m=-m
    assert m>0 and len(R)==1
    # The binomial Y^m - R has no common root with any required factor.
    for factor in elimination(z):
        if not factor or not coprime(factor,sub(power([0,1],m,factor),R)):
            return False
    return True


def specializations(rows):
    key={(ell,A,sign) for ell in range(1,8) for A in range(1,15)
         for sign in (1,-1) if not (ell==2 and (A%2==0 or (A==1 and sign==1)))}
    assert len(key)==181
    current=None
    counts={}
    for k,ell,A,sign,values in rows:
        if k!=current:
            field(k)
            current=k
        assert (ell,A,sign) in key
        assert spec(values,ell,A,sign)
        key.remove((ell,A,sign))
        counts[k]=counts.get(k,0)+1
    assert not key
    return counts


def prime_power(n):
    p=next(d for d in range(2,n+1) if n%d==0)
    m=n
    while m%p==0:m//=p
    return p if m==1 else 0

def candidates():
    for f in range(3,358,2):
        p=prime_power(f)
        if not p:continue
        for j in range(1,f):
            if (2*j-1)%f==0 or gcd(j,f)>1 or (2*j-1)%(f//p)!=0:
                continue
            if gcd(3**j+2,3**f-1)>1:
                continue
            rels=[]
            good=f<=7
            for l in range(1,8):
                a=(l*j)%f
                a=min(a,f-a)
                if not 1<=a<=14 or (l==2 and a%2==0): continue
                power=max(1,3//l)
                B=507*2**(l+2)*3**(a*(power+1))+2
                M=next(m for m in range(100) if 3**m>B)
                e=next((k for k in range(1,l) if min(k*j%f,f-k*j%f)<M),f)
                rels.append((l,a,M,e))
                if e==f and f>=M:break
            else:good=good or bool(rels)
            if good:
                yield f,j


class Quotient:
    def __init__(self,f,d):
        assert 3<=f<=357 and 1<=len(d)<=5
        assert max(d)<=f//2 and min(d)==0 and set(d.values())<={1,2}
        self.f=f
        self.d=d
        self.one=np.zeros(f,dtype=np.int32);self.one[0]=1
        self.z=np.zeros(f,dtype=np.int32);self.z[1]=1
    def reduce(self,v):
        f=self.f
        while len(v)>f:
            r=v[f:]%3
            m=max(f,len(r)+max(self.d))
            w=np.zeros(m,dtype=np.int32)
            w[:f]=v[:f]
            for k,c in self.d.items():w[k:k+len(r)]+=c*r
            v=w
        return v%3
    def cube(self,x):
        t=np.zeros(3*len(x)-2,dtype=np.int32)
        t[::3]=x
        return self.reduce(t)
    def mul(self,x,y):
        return self.reduce(np.convolve(x,y))
    def power(self,x,n):
        r=self.one
        for b in bin(n)[2:]:
            r=self.mul(r,r)
            if b=='1':r=self.mul(r,x)
        return r
    def valid(self):
        a=self.z
        for _ in range(self.f):a=self.cube(a)
        return np.array_equal(a,self.z)
    def fails(self,j):
        z=self.z
        n=3**self.f-1
        s=3**j
        e=pow((s+1)//2,-1,n//2)
        if e%2:e+=n//2
        assert 0<e<n and e%2==0 and (e*(s+1)-2)%n==0
        x=self.power(z,s+2)
        y=self.power((self.one+x)%3,pow(s+2,-1,n))
        u=(self.power(z,s+1)-self.power(y,s+1))%3
        a,b,c=[self.power((u+i*self.one)%3,e)for i in [-1,0,1]]
        v=self.mul(z,a)+self.mul((y-z-self.one)%3,b)-self.mul(y,c)+self.mul(a,c)
        return bool((v%3).any())


def rejected(test,*args):
    try:
        test(*args)
    except AssertionError:
        return
    raise ValueError("negative test unexpectedly passed")


def main():
    obj=json.loads(Path(__file__).with_name('witnesses.json').read_text())
    rows=obj['specializations']
    raw=obj['moduli']
    field(3)
    # Target direction and an invalid field coefficient.
    assert not spec([3,4],2,1,1)
    rejected(spec,[0],1,1,1)
    rejected(specializations,[])
    print("specializations",specializations(rows),flush=True)
    pairs=list(candidates())
    fields={int(f):Quotient(int(f),{int(i):c for i,c in d.items()})
            for f,d in raw.items()}
    assert sorted(fields)==sorted({f for f,j in pairs})
    assert all(F.valid() for F in fields.values())
    print("quotients",len(fields),flush=True)
    # A repeated-factor modulus fails the Frobenius test.
    assert not Quotient(3,{0:1}).valid()
    # Actual target field powers should not be excluded by these witnesses.
    assert all(not fields[f].fails((f+1)//2) for f in [3,5,7,9,11])
    for f,j in pairs:
        assert fields[f].fails(j),(f,j)
    print("contradictions",len(pairs),"largest degree",max(fields))
    print("negative checks 5")


if __name__=='__main__':
    main()
