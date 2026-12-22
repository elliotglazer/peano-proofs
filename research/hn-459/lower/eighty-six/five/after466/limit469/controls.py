"""Rational checks for both estimates. The two interval replays are separate."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
from hashlib import sha256
from ast import literal_eval
import re
if not __debug__:raise ValueError('enable assertions')
here=Path(__file__).resolve().parent
article=(here/'distances.tex').read_text(encoding='utf8')
N=86
kappa=Q(29,40)
t=Q(233,100)

def tr(k,last):
    return sum((-1)**i*t**(2*i+k)/factorial(2*i+k) for i in range(last+1))

assert kappa*t-1+tr(0,7)>Q(9,10**4)
assert max(abs(kappa-tr(1,i))for i in (6,7))<Q(4,10**4)
assert kappa*3>2
assert t-Q(3,2)<1 and Q(22,7)-t<1
print('tangent values certified')

def data_check(d,folder,listname,design,dg,db,report):
    def file(name):return (folder/name).read_text(encoding='ascii')
    v=[round(Q(t)*10**7)for t in file(design).split()]
    q=16*(1+d)
    assert len(v)==10+7*(4*q+3)
    rows=[[q],[v[7]-dg,v[8]-db,v[9]],v[:2],v[2:7]]
    rows.extend(v[i:i+7]for i in range(10,len(v),7))
    raw='\n'.join(' '.join(map(str,row))for row in rows)+'\n'
    assert raw==file(listname)
    assert sha256(raw.encode('ascii')).hexdigest()==(
        '74c60d74442a2ac1968d44b5206a0aa1f468ff38267dc7fc239fe05f6e51b3a5',
        '0ca1128049f2fbcaef64293f8dcf014f7f1a7818be965c6d37102e1d76c25c6f')[d]
    # Parse the printed scaled coefficients independently of article.py.
    params=re.findall(r'^(?: \\(?:gamma|beta|eta)| [AB]_\d)&(-?\d+)&(-?\d+)\\\\$',article,re.M)
    assert [int(z[d]) for z in params]==rows[1]+rows[2]+rows[3]
    printed=[]
    for table in article.split(r'\begin{table}')[1:]:
        table=table.split(r'\end{table}')[0]
        if f'\\delta={d}$' not in table:continue
        for line in table.splitlines():
            if not re.match(r'^(?:unit|\d+)&',line):continue
            index,*vs=line[:-2].split('&')
            assert index==('unit' if len(printed)==4*q+2 else str(len(printed)%(2*q+1)))
            printed.append(list(map(int,vs)))
    assert printed==rows[4:]
    out=file(report)
    stats=[literal_eval(a)for a in re.findall(r'check[^{\n]*(\{[^\n]+\})',out)]
    assert [(r['leaves'],r['max_depth'])for r in stats]==(
        [(69883,5),(779,15),(27581,16),(28181,16),(3843,18)],
        [(170820,5),(1850,17),(100580,18),(106209,18),(38504,20)])[d]
    assert out.endswith('PASS\n')
    print('delta',d,'printed entries',len(printed)*7+10,'report counts checked')
    return [[Q(x,10**7)for x in row] for row in rows]

def conclusion(d,rows):
    g,b,e=rows[1]
    A,B=rows[2:4]
    U=rows[-1]
    h=2*sum(a*z for a,z in zip(A,U))/N+sum(a*z/q for a,z,q in zip(B,U[2:],(43,85,43,85,43)))
    L=(Q(31,5),Q(16))
    def D(n):return e+2*h+(n-2)*g+2*sum(a*(l*n/N-1) for a,l in zip(A,L))-sum(B)
    assert (D(1)-D(0),D(0))==(
        (Q(275700829,537500000),-Q(853602214203,182750000000)),
        (Q(219495283,430000000),-Q(17110886078826413,3655000000000000)))[d]
    assert D(1)-D(0)<Q(514,1000) and b<-Q(358,100)
    assert Q(4,27*N)*(5-Q(22,7)*kappa)<Q(5,1000)
    assert Q(-358,200)+5*Q(514,1000)+Q(5,1000)-1<0
    def parts(n,m,journal=d):
        U=n*(n-1)-(Q(4,9)*(37*m-155*(n-2)) if journal else Q(2,9)*(73*m-305*(n-2)))
        Y=b*(n*(n-1)//2)+m*D(n)
        G=Q(4*n,27*N)*(m-Q(22,7)*kappa*n)*d
        return U,Y,G,Y+G-U
    small=[]
    far=[]
    for n in range(3,87):
        m=5*n+41-d
        U,Y,G,margin=parts(n,m)
        if n<=79:
            small.append(20*m-55*n-U)
            assert small[-1]>0
            continue
        far.append(20*m-55*n+14*(n-7)-U)
        assert far[-1]>0 and D(n)>0 and margin>0
        if n in (80,86):
            print('delta',d,'order',n,'margin',margin)
            assert margin>((162,3),(157,1))[d][n==86]
    assert min(small)==(67,Q(377,9))[d] and min(far)==(Q(1300,3),Q(3674,9))[d]
    if d:
        assert (U,Y,G,margin)==(Q(48310,9),Q(1947726031170158589,365500000000000),Q(38366,945),Q(121369491159973321,69079500000000000))
        assert parts(86,470,0)[-1]<0
    neg=parts(86,470-d,1)[-1]
    assert neg<0
    print('one fewer pair, journal margin',neg)

for d,folder,name,design,dg,db,rep in [
    (0,here.parent/'limit470','line.txt','new16-4.txt',2600,1400,'linecap.txt'),
    (1,here,'biased.txt','touch1.txt',600,900,'results.txt')]:
    conclusion(d,data_check(d,folder,name,design,dg,db,rep))
print('PASS')
