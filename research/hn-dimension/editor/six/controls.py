"""Negative tests and independent checks on exact values for verify_six.py."""
from collections import Counter
from contextlib import redirect_stdout
from copy import deepcopy
from fractions import Fraction as Q
from io import StringIO
from math import factorial,comb
from pathlib import Path
import runpy,sys,tempfile

U=runpy.run_path(str(Path(__file__).resolve().parent/'verify_six.py'))
check=U['check']

def reject(label,call,*args):
    try:
        with redirect_stdout(StringIO()):
            call(*args)
    except ArithmeticError:
        print('rejected',label)
        return
    raise ArithmeticError('accepted '+label)

def mutations(path):
    s=U['read'](path)
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'harmonics.json'
        p.write_bytes(path.read_bytes()+b'\n')
        reject('altered file',U['read'],p)
    reject('singular matrix',U['pivot'],[[4,2],[2,1]])
    reject('indefinite matrix',U['pivot'],[[4,2],[2,0]])
    reject('asymmetry',U['pivot'],[[4,2],[1,4]])
    reject('angle violation',U['angular'],101,100)
    for key,k,j,x in [('lam',None,None,0),('angular',1,4,-1),('angular',0,2,10**6),
                      ('z',1,None,-1),('G',0,None,-10**10),('linear',1,0,3)]:
        z=deepcopy(s)
        if k is None:z[key]=x
        elif j is None:z[key][k]=x
        else:z[key][k][j]=x
        reject(key+' '+str((k,j)),U['build'],z)
    with redirect_stdout(StringIO()):
        K,C,M,r,D=U['build'](s)
    reject('insufficient tail margin',U['estimates'],K//2,C,M,r,D)
    reject('out-of-range angular step',next,U['trig'](1661,10**50))

def exact_nodes():
    R=U['R']
    for a,b in [(1,1),(-1,1),(999,1000),(0,1),(-3,7),(4,5)]:
        v,t=U['angular'](a,b)
        x=Q(a,b)
        p=[Q(1),x]
        for k in range(1,260):
            p.append(((2*k+1)*x*p[-1]-k*p[-2])/(k+1))
        check(all(R*z//1==f for z,f in zip(p,v)) and all(R*abs(z)<=t for z in p[61:]),'Legendre values')
    print('Legendre signs and tails match six rational cases')
    n=U['ORDER']-1
    M,D=U['basis']()
    for i,row in enumerate(M):
        for j in range(n+1):
            lhs=sum(v*(2*k-n)**j for k,v in enumerate(row))
            rhs=D*sum((-1)**(j-a)*comb(j,a)*comb(n-j,i-a) for a in range(max(0,i+j-n),min(i,j)+1))
            check(lhs==rhs,'cardinal identity')
    print('all homogeneous cardinal identities passed')
    F=U['F']
    m=0
    for r in [250,830,1000]:
        for idx,(c,s) in enumerate(U['trig'](r,10**260)):
            if idx>51:break
            if idx not in (0,1,5,12,51):continue
            x=Q(idx*r,3000)
            y=U['bessel'](idx,r,c,s,10**260)
            for j in [0,1,2,9,40,60]:
                term=x**j*2**j*factorial(j)/factorial(2*j+1)
                v=Q(0)
                for k in range(100):
                    v+=term
                    term*=-(x*x)/(2*(k+1)*(2*j+2*k+3))
                check(abs(v-Q(y[j],F))+abs(term)<Q(2,F),'Bessel samples')
                m+=1
    print(m,'Bessel comparisons with direct series passed')

if __name__=='__main__':
    mutations(Path(sys.argv[1]))
    exact_nodes()
