"""Independent finite checks of bounded powers, masks and signed records.

Run with Python 3.10 or later. No external libraries or data files are
required apart from the three TeX fragments in this directory.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial
from pathlib import Path
import re

here = Path(__file__).resolve().parent
labels, refs = [], set()
for f in ("prices", "boxes", "records"):
    s = (here / (f+".tex")).read_text(encoding="utf-8")
    assert s.isascii()
    assert s.startswith("\\begingroup\n") and s.strip().endswith("\\endgroup")
    assert s.count("\\begingroup") == s.count("\\endgroup") == 1
    stack=[]
    for cmd,tag in re.findall(r"\\(begin|end)\{([^}]+)\}",s):
        if cmd=="begin":
            stack.append(tag)
        else:
            assert stack.pop()==tag
    assert not stack
    depth=0
    for brace in re.findall(r"(?<!\\)[{}]",s):
        depth += 1 if brace=="{" else -1
        assert depth>=0
    assert depth==0 and s.count("$")%2==0
    assert s.count("\\[")==s.count("\\]")
    labels += re.findall(r"\\label\{([^}]+)\}",s)
    refs.update(re.findall(r"\\(?:eq)?ref\{([^}]+)\}",s))
assert len(set(labels))==len(labels) and refs<=set(labels)
print("TeX definitions and distinct referenced labels",len(labels),len(refs))

def menus():
    count=0
    for m in range(1,5):
        for Q in (1,2,4,9):
            for nums in product(range(11),repeat=m):
                if sum(nums)!=10:
                    continue
                a=[F(n,10) for n in nums]
                r=[ceil(Q*t) for t in a]
                assert Q<=sum(r)<=Q+m and max(r)<=Q
                low=[(i+1)**2 for i in range(m)]
                # Put a very large value at each zero of the normal.
                vals=[-l if h else 10**8 for h,l in zip(r,low)]
                t=max(range(m), key=lambda j:r[j])
                vals[t]-=F(sum(b*v for b,v in zip(r,vals)),r[t])
                assert sum(b*v for b,v in zip(r,vals))==0
                assert all(v>=-l for v,l in zip(vals,low))
                assert sum(b*v for b,v in zip(a,vals))<=F(sum(low),Q)
                count+=1
    return count

def vertices(m):
    a=(2*m-1).bit_length()
    v=[0]
    used=set()
    for j in range(m):
        w=next(t for t in range(2**a) if t not in v and t^v[-1] not in used)
        used.add(w^v[-1])
        v.append(w)
    assert len(used)==m
    return [x+2**a for x in v],a

def binary_rank(rows):
    piv={}
    for z in rows:
        while z:
            t=z.bit_length()
            if t not in piv:
                piv[t]=z
                break
            z^=piv[t]
    return len(piv)

def samples():
    pairs=0
    for m in [*range(1,50),96,128]:
        v,a=vertices(m)
        assert 2**(a+1)<=8*m
        for j,k in combinations(range(m),2):
            if k-j>=2:
                assert binary_rank(v[j:j+2]+v[k:k+2])==4
                pairs+=1
        # The Toeplitz rows for a nonzero input difference are shifts
        # of one nonzero bit mask, up to a reversal of the input digits.
        for bits in (1,2,3,5,8,11):
            for diff in range(1,1<<m.bit_length()):
                assert binary_rank([diff<<j for j in range(bits)])==bits
    m,k=4,3
    v,a=vertices(m)
    r=m.bit_length()
    K=1<<k
    edges=((0,2),(0,3),(1,3))
    freq={e:Counter() for e in edges}
    for h in range(1<<(k+r-1)):
        for u in range(K):
            vals=[]
            for j in range(m):
                y=u
                for i in range(k):
                    for l in range(r):
                        y^=(((h>>(i+r-1-l)) & (j>>l))&1)<<i
                vals.append(y)
            for seed in range(1<<(a+1)):
                bits=[(x&seed).bit_count()&1 for x in v]
                triples=[(bits[j],bits[j+1],t) for j,t in enumerate(vals)]
                for i,j in edges:
                    freq[i,j][triples[i]+triples[j]]+=1
    for c in freq.values():
        assert len(c)==16*K*K and len(set(c.values()))==1
    return pairs,sum(sum(c.values()) for c in freq.values())

def bins():
    count=0
    for E in (1,2,4,8,16,32):
        for j in range(8):
            p=[F((n*n+3*j*n+5*j)%14,13) for n in range(E)]
            cum=[0]
            for w in p:
                cum.append(cum[-1]+w)
            a=[int(x) for x in cum]
            for b,c in combinations(range(E+1),2):
                true=cum[c]-cum[b]
                measured=a[c]-a[b]
                assert abs(measured-true)<1
                assert measured==sum(a[b]<=t<a[c] for t in range(E))
                count+=1
    for m in range(1,161):
        E=2**ceil(F(m,8)); D=2**(8*m)
        assert D%(2*E)==0
        for j in (0,m-1):
            for v in (0,E//2,E-1):
                s=F(2*j*E+2*v+1,16*E)+F(1,16*D)
                w=v*(D//E)+D//(2*E)
                assert 0<=w<D and s==F(2*j*D+2*w+1,16*D)
                assert F(j*E+v,8*E)<s<F(j*E+v+1,8*E)
        assert 512*m**3*(E+1)*E**6<8192*m*(m*D+1)*D**10
        # Rational certificate for Y exp(Y/2)/E <= 7.
        assert F(m+1,8)*F(16,15)/(1+F(m,48))<=7
    return count

def group():
    def det(g):
        a,b,c,d=g
        return (a*d-b*c)%3
    def mul(g,h):
        a,b,c,d=g
        e,f,x,y=h
        return ((a*e+b*x)%3,(a*f+b*y)%3,(c*e+d*x)%3,(c*f+d*y)%3)
    G=[g for g in product(range(3),repeat=4) if det(g)]
    def lift(g):
        a,b,c,d=g
        sig=(0,1,-1)
        if b==c==0 and a==d:
            return 2*sig[a],0
        v=sig[(a+d)%3]
        return (v,0) if det(g)==1 else (0,v)
    assert len(G)==48 and all(sum(lift(g)[i] for g in G)==0 for i in range(2))
    for c in G:
        r=s=0
        for g in G:
            x,y=lift(mul(c,g)); u,v=lift(g)
            r+=x*u+2*y*v
            s+=y*u-x*v
        a,b=lift(c)
        assert (r,s)==(24*a,24*b)
    return len(G)**2

def records():
    count=0
    for k in range(20):
        for h in (1,3,8):
            H=F(h+2)
            R=F(1,2)
            A=F(h,2)
            r=min(F(1,16),R/4,A*R**(k+1)/(32*H))
            mu=min(F(1),A*r**k)
            tail=2*H*(r/R)**(k+1)/(1-r/R)
            change=mu/16
            assert tail<=A*r**k/12 and A*r**k-tail-change>mu/2
            assert 5*mu/64<mu/2
            count+=1
    for n in range(1,65):
        for U in (1,2,5,17,31):
            x=F(n-1,n+1)
            b=2*x**(2*U+1)/((2*U+1)*(1-x*x))
            assert b<=F(n+1,2*U+1)
    for V in range(2,80,2):
        assert factorial(V)>=(V//2)**(V//2)
    return count

print("one-sided normal tests",menus())
print("disjoint edges, histogram entries",samples())
print("contiguous occupancy ranges",bins())
print("character convolution products",group())
print("local dominance bounds",records())
