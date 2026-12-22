"""Check the numerical joins in lower.tex. Standard library, Python 3.12."""
from pathlib import Path
import re
from fractions import Fraction as Q
from hashlib import sha256

def req(ok,what):
    if not ok: raise ArithmeticError(what)

def read(p):return p.read_text(encoding='utf8')

def check():
    here=Path(__file__).resolve().parent
    top=here.parent
    for row in read(here/'INPUTS.sha256').splitlines():
        sig,p=row.split('  ')
        req(sha256((top/p).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==sig,p)
    text=read(here/'lower.tex')
    before=read(top/'ordered/vertex.txt').splitlines()
    prices=next(s for s in before if s.startswith('prices '))
    prices=list(map(int,prices.split()[1:]))
    found=[int(v) for row in re.findall(r'\bq_d&([0-9&]+)',text) for v in row.split('&')]
    req(prices[:38]==found and max(prices)<430*92 and len(prices)==89,'degree table')
    print('degree table',len(found))
    angular={}
    blocks=text.split(r'\label{tab:ordered}')[1].split(r'\end{table}')[0]
    tuples=[re.findall(r'\$(-?\d+)\$',line) for line in blocks.splitlines() if ' & ' in line]
    req(len(tuples)==23 and len(tuples[0])==len(tuples[1])==6,'layout')
    for name,v in zip(tuples[0],tuples[1]):angular[3,name]=int(v)
    for name,*nums in tuples[2:]:
        req(len(nums)==6,'columns')
        for k,v in zip((4,5,6,8,12,15),nums):angular[k,name]=int(v)
    expected={(int(k),name):int(v) for k,name,v in (line.split() for line in
              read(top/'ordered/bounds.txt').splitlines())}
    req(len(angular)==132 and angular==expected,'angular table')
    print('triples and quartets',len(angular))
    table=read(top/'ordered/angles.txt').splitlines()[:6]
    for name in ('22222','12222'):
        line=next(line for line in text.splitlines() if line.strip().startswith(name+'&'))
        values=list(map(Q,line.strip().rstrip('\\').split('&')[1:]))
        req(values==[Q(int(r.split()[2]),10**8)for r in table if r.startswith(name+' ')]
            and len(values)==3,'quintets')
    print('quintets',len(table))
    B=Q(135935,10**8)
    raw=sum(int(line.split(' raw ')[1].split()[0]) for line in before[:2])
    v=Q(raw,12*1024*32*14500000**2)/B
    req(v==Q(26309454636135919,112382445158400000)<Q(235,1000),'single volume')
    print('single volume',v)
    total=int(next(line for line in before if line.startswith('maximum ')).split()[1])
    mean=Q(467*10270161,10**9)+Q(total*1779531,2*10**12)
    req(mean==Q(9999499523517,2000000000000)<5,'degree mean')
    req(mean+Q(10270161,10**9)>5,'threshold control')
    print('mean at 467',mean,'margin',5-mean)
    # Recreate D from the printed fractions, without dual85 or cap86.
    R=[Q(x,840000) for x in (9326,9160)]
    u=[Q(x,10000) for x in (64257,158205)]
    tau=Q(9775,10000)
    A=[86*tau*x for x in R]
    Btau=tau*(Q(85*(1217+100),83)+Q(43*(6529+332),42))/10000
    def D(n):
        return (Q(-337,10000)+2*Q(20643,1328000)+(n-2)*Q(1197,100000)
                +2*sum(x*(y*n/(86*tau)-1) for x,y in zip(A,u))-Btau)
    def bound(n,m):return -Q(1757*n*(n-1),1000)+m*D(n)
    def conf(n,m):return n*(n-1)-Q(2*(73*m-305*(n-2)),9)
    def jour(n,m):return n*(n-1)-Q(4*(37*m-155*(n-2)),9)
    slope=D(1)-D(0)
    req(0<slope<Q(1,2) and D(81)>0,'slope')
    req(D(81)==Q(4175031568287,116200000000),'D81')
    req(D(86)==Q(4465350708797,116200000000),'D86')
    print('slope and intercept',slope,D(0))
    def U(n):return conf(n,5*n+43)
    a=min(45*n+860-U(n)for n in range(3,81))
    b=min(59*n+762-U(n)for n in range(81,87))
    c=min(bound(n,5*n+43)-U(n)for n in range(81,87))
    req(a==Q(358,9) and b==Q(4552,9),'small or wide')
    req(c==Q(2741481348829,1045800000000),'close margin')
    req(bound(81,448)-U(81)==Q(336753114583,2334375000),'margin at 81')
    print('minimum margins',a,b,c)
    req(bound(86,472)<jour(86,472),'472 control')
    print('gap at 472 against journal',bound(86,472)-jour(86,472))
    req(5*85+42==467 and 5*86+42==472,'integer consequences')
    print('PASS')
if __name__=='__main__':check()
