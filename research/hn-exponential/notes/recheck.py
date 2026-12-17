"""Second integer implementation of the 20 full-line checks.

No imports from the main verifier. This uses rational elimination at the
origin, ordered cut pairs, a coarser a priori residual bound and dyadic
subdivision in the power basis. See VERIFICATION.md.
"""
if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')
import json
from pathlib import Path
from fractions import Fraction as R
from math import comb, prod, lcm, isqrt

THRESHOLDS = [24,54,110,180,357,756,1501,2819,5616,13123,24547,44827,
              86558,180289,340061,696407,1485502,3042087,5790982,10515016]
LIMITS = [32,64,304,32,56,432,928,512,472,968,704,672,1120,424,96,
          248,1416,624,392,112]
PREC = 1 << 460
DEG = 100

def coeff(d,i):
    if i<0:
        return R(0)
    return prod((R(-1,2*r*(d+2*r-2)) for r in range(1,i+1)), start=R(1))

def normalize(d,entry,K):
    # The columns are coefficients of the independent functions s^j phi^(j mod 2).
    m=(d-1)//2
    mat=[]
    c=list(map(R,entry['coef']))
    for i in range(m+1):
        r=[coeff(d,i-j//2)*(2*(i-j//2) if j%2 else 1) for j in range(m+1)]
        if entry['basis']=='h':
            assert len(c)==m+1
            b=coeff(d,i)*sum(w*prod(R(-4*(i-a),d-2) for a in range(j)) for j,w in enumerate(c))
        else:
            assert entry['basis']=='phi' and len(c)==m and d in (7,11)
            b=sum(w*coeff(d-2*j,i) for j,w in enumerate(c))
        mat.append(r+[b])
    for j in range(m+1):
        i=next(i for i in range(j,m+1) if mat[i][j]!=0)
        mat[i],mat[j]=mat[j],mat[i]
        mat[j]=[b/mat[j][j] for b in mat[j]]
        for i in range(m+1):
            if i!=j:
                a=mat[i][j]
                mat[i]=[b-a*c for b,c in zip(mat[i],mat[j],strict=True)]
    A=[r[-1] for r in mat]
    if d in (7,11):
        assert not A[m]
    assert sum(abs(w)*prod(R(d+2*j,2*j+1) for j in range((i+1)//2))
               for i,w in enumerate(A))<=2
    k=K-1
    density=R(entry['bound'])
    assert 1<=k<2**24 and k*density<1<=K*density
    B=(density+R(1,k))/2
    assert R(1,k)-B>=R(1,1<<52)
    L={R(0):B}
    for b,den,coords,weight in entry['cuts']:
        w=R(weight)/2
        assert w>=0 and type(den) is int and den>0
        assert len(coords)==len(b)>0 and all(type(x) is int for x in b)
        assert all(len(p)<=d and all(type(x) is int for x in p) for p in coords)
        L[0]+=w*sum(b)
        for p,x in zip(coords,b):
            for r,y in zip(coords,b):
                q=sum(R(a-c,den)**2 for a,c in zip(p,r,strict=True))
                L[q]=L.get(q,0)-x*y*w
    assert sum(L.values())+A[0]>=1
    z=L.pop(0)
    C={q:a for q,a in L.items() if a}
    assert z>=R(1,1<<30) and sum(abs(w) for w in C.values())<=1024
    assert all(R(1,1<<20)<=q<=4 for q in C)
    scale=lcm(*(a.denominator for a in [z]+A+list(C.values())))
    def exact(x):
        assert (x*scale).denominator==1
        return int(x*scale)
    return list(map(exact,A)),exact(z),{q:exact(a) for q,a in C.items()}

def evolve(d,c,q,state):
    x,y,e=state
    a,b=q.as_integer_ratio()
    v=[x,y]
    # Nearest integer coefficients. The first two are passed to this interval.
    for j in range(2,DEG+1):
        if c:
            numer=-(j-1)*(j+d-3)*b*v[-1]-a*(c*v[-2]+(v[-3] if j>2 else 0))
            denom=c*j*(j-1)*b
        else:
            numer=-a*v[-2]
            denom=b*j*(j+d-2)
        v.append((numer+denom//2)//denom)
    # Upper bound on the residual divided by (c+t), in units 1/PREC.
    # Interior equations each have rounding cost bounded by (DEG+24)^2.
    # Terms beyond the solved equations are bounded by the last 3 coefficients.
    r=DEG*(DEG+24)**2+DEG*(DEG+d-2)*abs(v[-1])
    r+=4*(2*abs(v[-1])+2*abs(v[-2])+abs(v[-3]))
    e+=1024*r
    return v,(sum(v),sum(j*a for j,a in enumerate(v)),e)

def test_poly(v,depth=0):
    # For nonnegative u <= 1, debit every negative power coefficient.
    if v[0]<0 or depth>40:
        return -1
    if v[0]+sum(x for x in v[1:] if x<0)>=0:
        return depth
    n=len(v)-1
    a=[x<<(n-i) for i,x in enumerate(v)]
    b=a.copy()
    # Taylor shift by 1 via repeated cumulative addition.
    for i in range(n-1,-1,-1):
        for j in range(i,n):
            b[j]+=b[j+1]
    l=test_poly(a,depth+1)
    if l<0:
        return -1
    r=test_poly(b,depth+1)
    return max(l,r) if r>=0 else -1

def whole(v):
    if v[0]>=sum(-x for x in v[1:] if x<0):
        return 0
    for n in (16,32,56,len(v)-1):
        if n>len(v)-1:
            continue
        a=v[:n+1]
        a[0]-=sum(-x for x in v[n+1:] if x<0)
        result=test_poly(a)
        if result>=0:
            return result
    raise ArithmeticError('could not prove nonnegativity')

def finish(d,T,A,z,C,states):
    beta=R(d-1,2)
    m=(d-1)//2
    env={}
    lam=beta*(beta-1)/T**2
    for q,(x,y,e) in states.items():
        assert q>lam
        w=(abs(x)+e)**2+(abs(y+x*beta/T)+(2+beta/T)*e)**2/(q-lam)
        env[q]=isqrt(int(w))+1
        assert env[q]**2>=w
    Z=z*PREC-sum(env[q]*abs(w) for q,w in C.items())
    assert Z>0
    even=[R(0)]*(m+1)
    odd=even.copy()
    for j,v in enumerate(A):
        if j%2:
            odd[m-j]+=v*T**j
            even[m-j+1]-=beta*v*T**(j-1)
        else:
            even[m-j]+=v*T**j
    out=[R(Z**2)]+[R(0)]*(d+1)
    for i in range(m+1):
        for j in range(m+1):
            a=i+j+(d-1)%2
            out[a]-=env[1]**2*(even[i]*even[j]+odd[i]*odd[j])
            out[a+2]+=env[1]**2*lam*odd[i]*odd[j]
    l=lcm(*(x.denominator for x in out))
    return whole([int(x*l) for x in out])

def replay(d,entry,K,T):
    A,z,C=normalize(d,entry,K)
    states={q:(PREC,0,0) for q in set(C)|{R(1)}}
    max_depth=0
    for c in range(T):
        out=[0]*(DEG+len(A))
        out[0]=z*PREC
        for q,state in states.items():
            v,states[q]=evolve(d,c,q,state)
            e=states[q][2]
            if q in C:
                for i,w in enumerate(v):
                    out[i]+=w*C[q]
                out[0]-=abs(C[q])*e
            if q==1:
                f=[0]*len(A)
                g=[0]*len(A)
                for j,a in enumerate(A):
                    for i in range(j+1):
                        (g if j%2 else f)[i]+=a*comb(j,i)*c**(j-i)
                    out[0]-=abs(a)*e*(c+1)**j
                for i,w in enumerate(v):
                    for j in range(len(A)):
                        out[i+j]+=w*f[j]
                        if i:
                            out[i+j-1]+=i*w*g[j]
        max_depth=max(max_depth,whole(out))
    return max_depth,finish(d,T,A,z,C,states)

if __name__=='__main__':
    assert __debug__
    data=json.loads(Path(__file__).with_name('coefficients.json').read_text('utf8'))
    assert test_poly([1,-5,5])<0 and test_poly([1,-4,5])>=0
    print('dimension colours intervals depth tail_depth')
    for d,(K,T) in enumerate(zip(THRESHOLDS,LIMITS,strict=True),5):
        print(d,K,T,*replay(d,data[str(d)],K,T),flush=True)
    print('power basis recheck passed for',sum(LIMITS),'unit intervals and',len(data),'tails')
