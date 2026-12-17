"""Independent coefficient check for the related latitude refinement.
Assemble in the power basis directly by Rodrigues, integrate at rational
endpoints and integrate the squared polynomial by coefficient convolution.
"""
from math import comb, isqrt, lcm
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json,sys

def demand(ok,msg):
    if not ok:
        raise ArithmeticError(msg)

def root(x):
    demand(x>=0,'negative radicand')
    return Q(1+isqrt(x.numerator*10**24//x.denominator),10**12)

def profile(s):
    m,N,D=128,134,s['den']
    G=lcm(*range(1,N+2))
    scale=2**N*D
    unit=G*scale*m**(N+1)
    q=s['deriv']
    w=s['background'][1][0][-2]
    gamma=s['cosine']
    C=B=direction=magnitude=rough=Q(0)
    for i,r in enumerate(s['radii']):
        c=[0]*(N+1)
        for l,v in enumerate(q):
            for j in range(l//2+1):
                c[l-2*j]+=((-1)**j * 2**(N-l) * comb(l,j)*comb(2*l-2*j,l))*v[i]*(2*l+1)
        a=[0]*(2*N+1)
        for k,x in enumerate(c):
            for l,y in enumerate(c):
                a[k+l]+=x*y
        squared=sum(Q(a[k],k+1) for k in range(0,len(a),2))/scale**2
        demand(squared==Q(sum((2*l+1)*v[i]**2 for l,v in enumerate(q)),D**2),'Rodrigues norm')
        C+=root(squared)
        h=[(G//(k+1))*x*m**(N-k) for k,x in enumerate(c)]
        y=[]
        for endpoint in range(-m,m+1):
            v=0
            for coeff in reversed(h):
                v=endpoint*(coeff+v)
            y.append(v)
        demand(Q(y[-1]-y[0],2*unit)==Q(q[0][i],D),'constant moment')
        beta=[1 if max(abs(k),abs(k-1))**2*r*r <= m*m*(r*r-500**2) else 2
              for k in range(1-m,m+1)]
        delta=[v-u for u,v in zip(y,y[1:])]
        direction+=Q(sum(al*z for al,z in zip(beta,delta)),4*unit)
        magnitude+=Q(sum(al*abs(z) for al,z in zip(beta,delta)),4*unit)
        residual=squared-Q(m*sum(z*z for z in delta),2*unit**2)
        B+=root(Q(sum(al*al for al in beta),8*m)*residual)
        rough+=Q(sum(map(abs,delta)),2*unit)
    offset=abs(direction+Q(2*w-gamma,D))
    total=magnitude+B+offset
    rough+=abs(Q(sum(q[0][:-2])+2*w-gamma,D))
    print('trillionths, rounded down')
    for label,x,cap in [('ordinary',C,'.481'),('offset',offset,'.004387'),
                       ('absolute mean',magnitude,'.262622'),('variation',B,'.008076'),
                       ('sum',total,'.28')]:
        print(label,x*10**12//1)
        demand(x<Q(cap),label)
    print('unrestricted lower',rough*10**12//1)
    demand(rough>Q('.37'),'no chord')
    demand(magnitude+B+C+abs(direction+Q(2*w,D))<2,'unit remainder')

def stability():
    # All constants here are conservative one-sided bounds from the manuscript.
    eta=Q(1,2**64)
    H,T=2**21,2**15
    p=(eta+Q('.22')*Q(7,8)-Q(1,8))/(Q('.22')-Q(1,H))
    demand(p<Q('.31'),'high mass')
    gain=Q('.0456')/Q('.08')-Q('.0912')-Q('.28')*Q(5,3)
    demand(gain>0,'positive weight')
    a=Q('.008')/Q('.84')/H
    b=Q('.008')/Q('1.84')/H**2
    low=b*max((5342+Q('.004'))*512**2,(8*Q('1.001')+Q('.004'))*T**2)/6
    near=low+Q('.28')*a*T/2
    mid=Q('.0022')-Q(26,T)-Q(54000,T*T)-Q('.28')*a*H/2
    far=Q('.00456')-Q('.0022')+Q(26,H)+Q(54000,H*H)
    demand(low<Q('.000002') and near<Q('.000023') and mid>0 and far<Q('.00238'),'net errors')
    density=Q('.1241')+Q('.000023')+Q('.31')*Q('.00238')+Q(80,2**32)+6*eta+Q('.761')*eta*Q('.088')*2**54
    print('density ceiling in trillionths',-((-density*10**12)//1))
    demand(density<Q('.124927'),'last strict threshold')
    demand(Q(1,2**67)-Q(1,32*2**63)==Q(1,2**68)>0 and (63+10)*14==1022,'finite transfer')

if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes()
    demand(sha256(raw).hexdigest()=='7eb5fea24aa9d011316a80be6042d9242eff58a803b859dba8fe5a98a7434abb','input')
    profile(json.loads(raw))
    stability()
    print('independent latitude check passed')
