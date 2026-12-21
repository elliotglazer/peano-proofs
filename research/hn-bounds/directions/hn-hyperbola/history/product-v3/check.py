"""Finite checks for the entropy and complete-sum arguments. Python 3.11+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import log2, gcd
from pathlib import Path
from random import Random
import re
from hashlib import sha256

rng=Random(7834251)

def entropy(A):
    c=Counter(A)
    n=sum(c.values())
    return sum(-v/n*log2(v/n) for v in c.values())

def thresholds():
    # ln 2 < 7/10, and the two Jensen costs in bits.
    q=F(7,10)
    assert 1+q+q*q/2+q**3/6>2
    assert F(96,640)*q<F(13,40)**2
    assert F(7,5)*F(10,19)+F(2,5)>1
    assert F(12,5)*(3*(F(1,5)+F(1,375))-F(1,2))>F(1,4)
    assert F(14*2)*F(12,5)/640==F(168,1600)
    loss=F(13,40)+F(168,1600)+F(1,32)
    gain=(1-loss)*F(31,16)-1
    assert 1-loss==F(431,800) and gain>F(1,25)
    for j in range(1000):
        h=112+16*j
        assert (40+7*j-F(h,7))/4>=6+j
        assert 3-((h-15)//2)+(40+7*j)==-5-j
    print("loss, conditional lower bound, squared margin",loss,gain,gain**2)
    count=0
    for p in (2,3,5,6,12,13,31,101,206,3003):
        for v in [[1]*p,[0]*(p-1)+[1],[1]*(p-1)+[1000]]+[
             [rng.randrange(33) for _ in range(p)] for _ in range(90)]:
            if not any(v):v[0]=1
            n=sum(v)
            q=[x/n for x in v if x]
            D=sum(x*log2(x*p) for x in q)
            z=max(0,log2(sum(x*min(x*p,1.5) for x in q)))
            r=[z+max(0,log2(x*p/1.5)) for x in q]
            assert sum(x*m for x,m in zip(q,r))<=2.4*D+1e-11
            assert sum(x*x*p*2**(-m) for x,m in zip(q,r))<=1+1e-11
            count+=1
    print("conditional digit tests",count)

def check_probabilities(p,m,L,S):
    # No extra digits are needed for tested depths h <= m-L+1.
    N=p**m
    def pre(x,i):return x%p**i
    n=len(S); loss=log2(N*N/n)
    labels=[(i,j) for i,j in S]
    a=1
    def axes(XY):
        parents=[];costs=[];rvals=[]
        for i in range(m+1):
            parents.append(Counter((pre(x,i),y) for x,y in XY))
        for i in range(m):
            rr=Counter();cs=Counter()
            for (x,y),v in parents[i+1].items():
                k=(pre(x,i),y);q=v/parents[i][k]
                rr[k]+=q*min(p*q,1.5)
                cs[k]+=q*log2(p*q)
            rvals.append({(x,y):max(0,log2(rr[pre(x,i),y]))+
                max(0,log2((p/1.5)*v/parents[i][pre(x,i),y]))
                for (x,y),v in parents[i+1].items()})
            costs.append(sum(v*parents[i][k] for k,v in cs.items())/n)
        assert sum(costs)<=loss+1e-11
        return parents,rvals,costs
    px,rx,dx=axes(labels)
    py,ry,dy=axes([(y,x) for x,y in S])
    def joint(i,j):
        return Counter((pre(x,i),pre(y,j)) for x,y in S)
    tests=0
    for h in range(1,m-L+2):
        tv=0
        for t in range(L):
            s=L-1-t
            B=joint(t,s); BX=joint(t+h,s); BV=joint(t+h,s+h)
            zz=[0.]*4; deficit=0.
            bitcost=sum(dx[t:t+h])+sum(dy[s:s+h])
            for x,y in S:
                b=B[pre(x,t),pre(y,s)]; c=BX[pre(x,t+h),pre(y,s)]
                d=BV[pre(x,t+h),pre(y,s+h)]
                phat=p**(2*h)*d/b
                tv+=max(0,1-1/phat)/(n*L)
                deficit+=log2(phat)/n
                qx=px[t+h][pre(x,t+h),y]/px[t][pre(x,t),y]
                qy=py[s+h][pre(y,s+h),x]/py[s][pre(y,s),x]
                r=sum(rx[i][pre(x,i+1),y] for i in range(t,t+h))
                v=sum(ry[i][pre(y,i+1),x] for i in range(s,s+h))
                Z=(c/b/qx,d/c/qy,(p**h*qx)**a/2**r,(p**h*qy)**a/2**v)
                for i,z in enumerate(Z):zz[i]+=z/n
                assert abs((Z[0]*Z[1])**a*Z[2]*Z[3]-phat**a/2**(r+v))<1e-9
                tests+=1
            assert max(zz)<1+1e-10
            assert deficit<=bitcost+1e-10
        assert tv*tv<=.694*h*loss/L+1e-10
    return tests

def probability_tests():
    n=0
    for p,m in [(2,5),(3,3),(4,3),(5,2),(6,2),(12,1)]:
        N=p**m; pts=list(product(range(N),repeat=2))
        for L in range(1,m+1):
            for s in [pts,pts[:1],[(x,x) for x in range(N)],pts[::p]]+[
                 rng.sample(pts,rng.randrange(1,len(pts))) for _ in range(6)]:
                n+=check_probabilities(p,m,L,s)
    print('joint probabilities and Holder factorizations',n)

def complete():
    # Exact tests of the number of possible surviving classes
    # and cancellation inside each orbit of the translations.
    total=0
    for p in [2,3,5,7,11,13,17,19]:
        for k in range(1,18):
            if p**k>150000: break
            c=Counter(x*x%p**k for x in range(p**k) if x%p)
            assert max(c.values())<=4
            total+=len(c)
    lifts=0
    for p in [2,3,5,7]:
        for h in range(2,12):
            n=p**h
            if n>64000:break
            k=h//2; a=p**k; b=n//a
            for _ in range(25):
                u=rng.randrange(1,b)
                if u%p==0:u+=1
                x,y=rng.randrange(n),rng.randrange(n)
                j=pow(u,-1,n); step=(x-y*j*j)%a
                phases=Counter(((u+b*v)*x+pow(u+b*v,-1,n)*y)%n for v in range(a))
                expected=Counter((x*u+y*j+b*v*step)%n for v in range(a))
                assert phases==expected
                assert (len(phases)==1)==((x*u*u-y)%a==0)
                lifts+=a
    print("classes of unit squares and complete-sum lifts",total,lifts)

def exact_pairs():
    # The same pair probability is obtained after discarding
    # the t,s prefix digits and extending the shorter tails.
    cases=0
    for p,m in ((2,3),(3,2),(5,1)):
        n=p**m; pts=list(product(range(n),repeat=2))
        units=[u for u in range(n) if u%p]
        for L in range(1,m+1):
            for _ in range(7):
                S=set(rng.sample(pts,rng.randrange(1,n*n+1)))
                for t in range(L):
                    s=L-1-t; b=rng.choice(units)
                    raw=0; local=0
                    for u in units:
                        v=b*pow(u,-1,n)%n
                        raw+=sum(((x+p**t*u)%n,(y+p**s*v)%n) in S for x,y in S)
                        for X in range(p**t):
                            for Y in range(p**s):
                                B={(x,y) for x,y in pts if ((X+p**t*x)%n,(Y+p**s*y)%n) in S}
                                local+=sum(((x+u)%n,(y+v)%n) in B for x,y in B)
                    assert local==raw*p**(L-1)
                    cases+=1
    print("finite lift and prefix identities",cases)

if __name__=='__main__':
    thresholds()
    probability_tests()
    complete()
    exact_pairs()
    tex=Path(__file__).with_name('hyperbola.tex').read_text(encoding='utf-8')
    L=re.findall(r'\\label\{([^}]+)\}',tex)
    R=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',tex)
    assert len(set(L))==len(L) and set(R)<=set(L)
    print("labels and cross-references",len(L),len(R))
    print("source SHA-256 with LF",sha256(tex.encode('utf8')).hexdigest())
