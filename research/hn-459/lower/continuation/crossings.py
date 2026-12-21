"""Recheck the distance-certificate extrapolation and a biased arc-selection test."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
from hashlib import sha256

def digest(p):
    return sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()

def gap(m):
    s=F(-1757,500)*3570 + F(3804238486867,99600000000)*m
    c=85*84-s
    g=c/4-F(37*m-155*83,9)
    return s,c,g

def objective(supports,crossings,q):
    # Include a sole arc with probability q. For a second arc use the complement.
    ps=[q[i]if j==0 else 1-q[i]for i,n in enumerate(supports) for j in range(n)]
    return F(37,9)*sum(ps)-sum(ps[x]*ps[y]for x,y in crossings)

def diagnostic():
    # All ordered support-size lists of length three and all simple crossing graphs.
    count=0
    for sizes in product([1,2],repeat=3):
        src=[i for i,n in enumerate(sizes) for j in range(n)]
        edges=[(x,y)for x,y in combinations(range(len(src)),2) if src[x]!=src[y]]
        for a in product([False,True],repeat=len(edges)):
            cross=[e for e,f in zip(edges,a)if f]
            deg=[0]*len(src)
            for x,y in cross:
                deg[x]+=1
                deg[y]+=1
            coeff=[]
            for i,n in enumerate(sizes):
                j=sum(sizes[:i])
                coeff.append(F(37,9)-F(deg[j],2) if n==1 else F(deg[j+1]-deg[j],2))
            baseline=objective(sizes,cross,[F(1,2)]*3)
            for t in [F(1,10),F(1,2)]:
                q=[F(1,2)+(t if c>=0 else -t)for c in coeff]
                lhs=objective(sizes,cross,q)-baseline
                rhs=t*sum(map(abs,coeff))-t*t*len(cross)
                if lhs<rhs:raise ArithmeticError((sizes,cross,t))
            count+=1
    return count

if __name__=='__main__':
    p=Path(__file__).resolve().parent.parent/'lower.tex'
    if digest(p)!='662f53e8560d3d68e546aca80dd2da2015c575464a71e5e8b9b4a3214f21a718':
        raise ArithmeticError('source mismatch')
    print('Source',digest(p))
    for m in range(459,466):
        s,c,g=gap(m)
        print(m,'S+2F >=',s,'C <=',c,'gap <=',g,'approx.',round(float(g),6))
    assert gap(464)[2]>0>gap(465)[2]
    s,c,g=gap(459)
    for b in range(1000):
        if F(b*b,4)>c*g:
            break
    print('Sufficient L',b)
    s,c,g=gap(464)
    for b in range(1000):
        if F(b*b,4)>c*g:
            break
    print('Sufficient at m=464',b)
    print('Signs checked on',diagnostic(),'small crossing graphs')
