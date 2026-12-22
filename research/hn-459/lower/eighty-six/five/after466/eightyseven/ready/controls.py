"""Independent rational samples of the kernel, plus checks on the paper."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import re
import numpy as np
from verify87 import Verify, EPS, Q, check

here=Path(__file__).resolve().parent
v=Verify(here/'witness.txt')

def actual(r):
    return F(1) if r is None else r

def vec(r):
    if r is None:
        return [[F(x,10**17) for x in z]for z in v.U]
    i=min(95,int(16*r))
    u=16*r-i
    def cast(rows):
        z=[[F(x,10**17)for x in row]for row in rows]
        for j in range(5):
            z=[[(1-u)*x+u*y for x,y in zip(a,b)]for a,b in zip(z,z[1:])]
        return z[0]
    return [cast(c[i])for c in v.B]

def extra(r):
    if r is None:return F(int(v.q[-1]),10**9)
    if r>2:return F(0)
    i=min(int(16*r),31)
    u=16*r-i
    return ((1-u)*int(v.q[i])+u*int(v.q[i+1]))/10**9

def scalar(r):
    A=sum(actual(r)**(2*k)*sum(x*x for x in Y) for k,Y in enumerate(vec(r)))
    return (F(-39422,10000)+F(423526,10000)*(r is None)+extra(r)+A-2*(actual(r)>2))/84

def inner(r,s,t):
    L=(actual(r)**2+actual(s)**2-actual(t)**2)/2
    V=(actual(r)*actual(s))**2
    def P(k):
        # Real part of (L + i sqrt(V-L^2))^k.
        return sum(comb(k,2*i)*L**(k-2*i)*(L*L-V)**i for i in range(k//2+1))
    return sum(P(k)*sum(a*b for a,b in zip(U,W))
               for k,(U,W) in enumerate(zip(vec(r),vec(s))))

def D(r,s,t):
    return inner(r,s,t)+inner(s,t,r)+inner(t,r,s)+scalar(r)+scalar(s)+scalar(t)

def points():
    grid=64
    v.grid(grid)
    vals=[(0,0,0),(0,127,127),(0,384,384),(1,2,3),
          (1,64,65),(44,89,123),(64,64,64),(64,100,123),(64,128,192),
          (91,117,181),(128,129,253),(207,256,361),(320,341,384),
          (0,64,-1),(1,65,-1),(32,32,-1),(41,97,-1),
          (64,64,-1),(90,126,-1),(320,384,-1)]
    z=v.val(np.array(vals,dtype=np.int64))
    errs=[]
    for sample,a in zip(vals,z):
        args=[None if x==-1 else F(x,grid) for x in sample]
        expected=D(*args)
        check(expected<0)
        errs.append(abs(expected*Q-int(a)))
    check(max(errs)<EPS)
    print('triangle samples',len(errs),'error in scaled units below',int(max(errs))+1)
    i=[0,1,14,33,47,64,71,85,111,127,128,-1]
    a,b=v.pairdata(np.asarray(i[:-1],np.int64),grid)
    e=[]
    for t,x,y in zip(i,a,b):
        r=None if t==-1 else F(t,grid)
        h=1-D(r,None,None)/(3 if r is None else 1)
        e.extend((abs((extra(r)+h)*Q-int(x)),abs((extra(r)+2*h)*Q-int(y))))
    check(max(e)<EPS)
    print('pair scores',len(e),'error in scaled units below',int(max(e))+1)
    check(D(F(0),F(0),F(0))+F(3,84)*F(6,1000)>0)
    print('increasing beta by .006 violates the origin test')

def paper():
    t=(here/'order87.tex').read_text(encoding='utf8')
    check(t.count('{')==t.count('}'))
    check(len(re.findall(r'(?<!\\)\\\[',t))==t.count(r'\]'))
    check(t.count('$')%2==0)
    a=set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t))
    b=set(re.findall(r'\\label\{([^}]+)\}',t))
    check(a==b)
    a=set(re.findall(r'\\cite(?:\[[^\]]+\])?\{([^}]+)\}',t))
    b=set(re.findall(r'\\bibitem\{([^}]+)\}',t))
    check(a==b)
    stack=[]
    for name,env in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
        if name=='begin':stack.append(env)
        else:check(stack.pop()==env)
    check(not stack)
    print('labels and environments checked')
    r=(here/'verify87.txt').read_text().splitlines()
    expected=[]
    for j in range(7):
        b=r[j+7].split()
        a=r[j+1].split() if j<6 else None
        row=[b[2],a[3] if a else '0',a[6] if a else '0',b[4],b[6]]
        expected.append('&'.join(row))
    check([line.rstrip('\\')for line in t.splitlines()if re.match(r'^\d+&',line)]==expected)
    for j in [1,2]:
        for n in r[13+j].split()[3::2]:check(n in t)
    check('2kp^{k-1}(ya_re_s+xe_ra_s)' in t)
    print('all seven count rows, pair minima and corrected derivative present')

if __name__=='__main__':
    points()
    paper()
    print('PASS')
