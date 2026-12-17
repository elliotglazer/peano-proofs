"""Exact arithmetic for the finite-difference extension of Uyar's certificate.
The input is record.json as described in SOURCES.md. All indices here are zero-based.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from math import isqrt
import sys, json

PIN='7eb5fea24aa9d011316a80be6042d9242eff58a803b859dba8fe5a98a7434abb'

def check(ok,name):
    if not ok:
        raise ArithmeticError(name)

def ceil(q):
    return -((-q.numerator)//q.denominator)

def load(path):
    v=path.read_bytes()
    check(sha256(v).hexdigest()==PIN,'Stage 2 input')
    s=json.loads(v)
    check(not any(s.get(name) for name in ('exchange','wave','lower','angular')) and not any(s['z']),'extra fields')
    check(s['den']==10**12 and len(s['radii'])==18 and len(s['V'])==len(s['deriv'])==135,'size')
    return s

def profile(s):
    """Collect by argument in thousandths. K and C are in units of 1/D."""
    D=s['den']
    R=s['radii']+[1000]
    n=len(R)-1
    check(len(set(R))==19 and min(R)==48,'shell values')
    B,w,G=s['B'],s['background'][1][0],s['G']
    threshold=Q(s['background'][0],10**6)
    check(threshold==Q(617,5000)<Q(1,8),'density threshold')
    C=Counter({1000:s['lam']})
    K=Q(1241,10000)*D-B[n][n]
    K-=ceil(2*sum(w[:n+1])+(1/threshold-1)*w[-1])
    for i,r in enumerate(R[:-1]):
        C[r]+=2*w[i]-2*B[n][i]-G[i]
    for i,j,k,d,v in s['upper']:
        C[d]-=v
    for kind,sites,edges,v in s['cuts']:
        check(kind in (1,3),'conditional cut')
        if kind==1:
            C[sites[0]]-=v
        else:
            K-=v
            C[edges[0]]+=v
            C[edges[1]]+=v
            C[edges[2]]-=v
            C[sites[0]]+=v
    for kind,d,v in s['linear']:
        check(kind in (1,2),'pair and triple rows')
        if kind==1:C[d]-=v
        else:
            K-=v
            C[d]+=2*v
            C[2*d]-=v
    even,odd=s['tailV']
    for i,r in enumerate(R):
        for j,t in enumerate(R):
            same=Q(even[i][j]+odd[i][j],2)
            if i==j:K-=same
            else:C[abs(r-t)]-=same
            C[r+t]-=Q(even[i][j]-odd[i][j],2)
    origin=K+sum(C.values())+s['cosine']-sum(sum(x) for x in s['V'][0])+sum(sum(x) for x in even)
    check(K==48250630394 and origin-D==10479265,'source constants')
    S=sum(Q(1000*abs(v),D*d) for d,v in C.items())
    P=sum(Q(4*(2*l+1)*abs(v-s['tailV'][l%2][i][j])*10**6,D*R[i]*R[j]) for l,A in enumerate(s['V']) for i,row in enumerate(A) for j,v in enumerate(row))
    deriv=s['deriv']
    H=[sum(Q(v[-1]*(2*l+1),D) for l,v in enumerate(deriv) if l%2==p) for p in (0,1)]
    gamma=Q(s['cosine'],D)
    E,O=H
    check(0<E<O and 0<gamma<2*(O-E),'phase minimizer')
    ph=K/D-O-gamma**2/(4*(O-E))
    print('K, origin excess',K,origin-D)
    print('S, P ceilings',ceil(S),ceil(P))
    print('even, odd, cosine',*H,gamma)
    print('phase floor millionths',int(ph*10**6))
    low=Q(0)
    cross=Q(0)
    diag=Q(0)
    for l,v in enumerate(deriv):
        b=1+l*(l+1)//2
        low+=Q((2*l+1)*b,D)*(sum(map(abs,v[:-1]))+(1+b)*v[-1])
        cross+=Q(4*(2*l+1),D)*sum(Q(1000*abs(z),r) for z,r in zip(v,R))
        diag+=Q(4*(2*l+1)*v[-1]*b,D)
    print('low, cross, diag ceilings',ceil(low),ceil(cross),ceil(diag))
    check(S<6 and P<208059 and low<2671 and cross<31 and diag<7,'matrix estimates')
    check(gamma==Q('0.003136164011') and E==Q('0.038777820464') and O==Q('0.045687400404'),'even and odd')
    check(ph>Q('.002207') and K/D-gamma/8-O/64>Q('.04714'),'phase minima')
    return C,K

def interactions(s):
    D,n=s['den'],len(s['radii'])
    w=s['background'][1][0]
    check(s['lam']==3515182582761 and 0<s['lam']<4*D,'unit multiplier')
    cap=sum(max(abs(A[i][n]) for A in s['V']+s['tailV']) for i in range(n))
    unit=Q(2*(cap+abs(w[n])),D)
    v=s['deriv']
    records=[sum((2*l+1)*row[i]**2 for l,row in enumerate(v)) for i in range(n)]
    norms=Q(sum(isqrt(z)+1 for z in records),D)
    residual=Q(abs(sum(v[0][:n])+2*w[n+1]),D)
    rate=norms+residual+Q(abs(s['cosine']),D)
    print('twice unit charge ceiling (trillionths)',int(unit*D))
    print('kernel norms, residual, combined upper (trillionths)',*(int(z*D) for z in (norms,residual,rate)))
    check(unit<80 and norms<Q('.481') and residual==Q('.020482562876') and rate<Q('.505'),'interaction bounds')

def margins():
    T=2**24
    decay=Q(6+2*31,T)+Q(9*7,4*T)+Q(208059,T*T)
    growth=Q(2*2671,1)+Q('.004')
    check(growth/6/2**32<Q(1,10**6),'low comparison')
    check(2*134*135<Q(48,1000)**2*T*T and 2*134*135<(T//2)**2,'energy threshold')
    check(3*(1+134*135//2)<T,'d amplitude')
    check(decay<Q(1,10**5),'high comparison')
    check(Q('.002207')-decay>Q('.0021') and Q('.04714')-decay>Q('.0471'),'high reserve')
    check(Q(11,7)+Q(1,38)<Q(8,5) and Q(10,9)**20>8,'integral and root')
    check(Q('.505')/750<Q('.045')*Q(9,10)/60,'intermediate cancellation')
    check(Q('.0021')-Q('.045')*4/60==-Q('.0009'),'intermediate slope')
    check(Q(2*64,8*1260)<Q(1,70) and Q('.505')/70<Q('.0471'),'high cancellation')
    eta=Q(1,2**133)
    upper=(Q('.1241')+Q('.0009')*Q(7,8)+Q(1,10**6)+Q('.505')*(Q(1,2**17)+Q(1,2**13))+80*Q(1,2**66)+5*eta)
    print('upper ceiling (millionths)',ceil(10**6*upper))
    check(8*Q(1,2**136)==eta and eta*2**120==Q(1,2**13) and upper<Q(1,8),'contradiction')
    check((136+10)*14==2044<2**11,'transfer')

if __name__=='__main__':
    if len(sys.argv)!=2:
        raise SystemExit("usage: python3 -B -E -I check_nine.py PATH_TO_RECORD_JSON")
    data=load(Path(sys.argv[1]))
    profile(data)
    interactions(data)
    margins()
    print('finite-difference extension passed')
