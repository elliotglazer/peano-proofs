"""Exact arithmetic controls for qfinal-numerical.md.

Run with Python 3.10 or newer. With no arguments the checks use only the
standard library. To compare each trace count with the separate manuscript
implementation, pass the local path of schanuel_trace.py as the sole argument.
"""
import sys
from runpy import run_path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
if len(sys.argv) > 2:
    raise SystemExit("usage: qfinal-controls.py [schanuel_trace.py]")
compare = run_path(sys.argv[1])["count_embeddings"] if len(sys.argv) == 2 else None

# Trace signatures via rational congruences, with independent quadratic signs.
from fractions import Fraction as Q
from itertools import product
from math import comb
def add(t,p):return t[0]+p[0],t[1]+p[1]
def scale(t,v):return (v*t[0],v*t[1])
def conj(t):return (t[0],-t[1])
def mul(t,p):return (t[0]*p[0]-t[1]*p[1],t[0]*p[1]+t[1]*p[0])
def sumgauss(p):
    a=(0,0)
    for t in p:a=add(a,t)
    return a
def signature(M):
    M=[[Q(v) for v in row] for row in M]
    sign=0
    while M:
        n=len(M)
        if (p:=next((i for i in range(n) if M[i][i]),None)) is None:
            if (q:=next(((i,j) for i in range(n) for j in range(i) if M[i][j]),None)) is None: break
            p,b=q
            M[p]=[M[p][i]+M[b][i] for i in range(n)]
            for i in range(n): M[i][p]+=M[i][b]
        a=M[p][p]
        assert a
        sign+=1 if a>0 else -1
        M=[[M[i][j]-M[i][p]*M[j][p]/a for j in range(n) if j!=p] for i in range(n) if i!=p]
    return sign
def trace(f,W,d,c1,c2):
    h=len(f)-1
    assert f[-1]==1 and len(W)==h
    S=[h]
    for m in range(1,4*h-3):
        S.append(-sum(f[h-i]*S[m-i] for i in range(1,min(m-1,h)+1))-(m*f[h-m] if m<=h else 0))
    WW=[sumgauss(mul(W[i],W[j]) for i in range(h) for j in range(h) if i+j==l) for l in range(2*h-1)]
    V=[[sumgauss(scale(w,S[l+t]) for l,w in enumerate(P)) for t in range(2*h-1)] for P in ([(1,0)],W,WW)]
    basis=[[(i,i,(1,0))] for i in range(h)]
    for l in range(h):
        for j in range(l):
            basis += [[(j,l,(1,0)),(l,j,(1,0))],[(j,l,(0,1)),(l,j,(0,-1))]]
    def entry(s,I,J):
        out=sumgauss(scale(mul(mul(e1,e2),mul(V[j][l+q],conj(V[j][l2+q2]))),comb(s,j)*c2**j*(-c1*d*d)**(s-j)) for l,l2,e1 in I for q,q2,e2 in J for j in range(s+1))
        assert out[1]==0
        return out[0]
    A,B=[[[entry(s,I,J) for J in basis] for I in basis] for s in [1,2]]
    v=signature(A);w=signature(B)
    assert (w-v)%2==0
    if compare is not None:
        assert compare(f,W,d,c1,c2)==((w-v)//2,h-w,(w+v)//2)
    return (w-v)//2,(v,w)
def sign(x):return int(x>0)-int(x<0)
def radical_sign(a,b,n):
    if a*b>=0:return sign(a+b)
    return sign(a)*sign(a*a-b*b*n)
def direct(n,a,b,c,d,e,C,D):
    p=((a*a+b*b)+(c*c+d*d)*abs(n))*D-C*e*e
    q=2*(a*c+b*d if n>0 else b*c-a*d)*D
    u,v=radical_sign(p,q,abs(n)),radical_sign(p,-q,abs(n))
    return int(u<0)+int(v<0),(u+v,abs(u)+abs(v))
total=0
for n in (-1,-2,-3,-5,2,3,5):
    for a,b,c,d in product(range(-1,2),repeat=4):
        for e,C,D in ((1,1,1),(1,1,4),(1,4,1),(2,1,4),(3,1,9),(3,4,5)):
            got=trace([-n,0,1],[(a,b),(c,d)],e,C,D)
            assert got==direct(n,a,b,c,d,e,C,D),(n,a,b,c,d,e,C,D,got,direct(n,a,b,c,d,e,C,D))
            total+=1
print(total,'quadratic trace checks')
for f in [[-2,0,0,1],[-1,-1,0,1],[1,0,0,0,1],[1,1,1,1,1]]:
    h=len(f)-1
    for e,c1,c2 in ((1,1,1),(2,1,1),(1,1,2)):
        got=trace(f,[(1,0)]+[(0,0)]*(h-1),e,c1,c2)
        s=sign(c2-e*e*c1)
        assert got==(int(s<0)*h,(s*h,abs(s)*h)),got
        total+=1
print(total,'total')
print('nontrivial controls', trace([1,0,1],[(0,-1),(1,0)],1,1,4),trace([1,0,1],[(0,0),(1,0)],1,1,1))
for f,W,d,c1,c2,want in (
([-2,0,0,1],[(1,0),(0,0),(1,0)],3,1,4,2),
([1,0,0,0,1],[(1,0),(1,0),(0,0),(0,0)],1,1,1,2),
([1,0,0,0,1],[(0,0),(1,0),(0,0),(0,0)],1,1,1,0),
([-1,1],[(0,0)],1,1,1,1),
([-1,1],[(1,0)],1,1,1,0)):
    got=trace(f,W,d,c1,c2)
    print(f,W,got)
    assert got[0]==want
    total+=1
print(total,'including mixed')

if compare is not None:
    print("All trace counts agree with schanuel_trace.py")

# Sparse determinant with indeterminates (u, T) and integer coefficients.
from itertools import product
from collections import defaultdict
from math import factorial
from fractions import Fraction
def poly_mul(P,Q):
    O=defaultdict(int)
    for (i,j),p in P.items():
        for (k,l),q in Q.items(): O[(i+k,j+l)]+=p*q
    return {k:v for k,v in O.items() if v}
def det(A):
    n=len(A)
    M={0:{(0,0):1}}
    for row in range(n):
        u=defaultdict(lambda:defaultdict(int))
        for key,P in M.items():
            for col,Q in enumerate(A[row]):
                if key & (1<<col): continue
                sign=(-1)**(key>>(col+1)).bit_count()
                for t,c in poly_mul(P,Q).items(): u[key|(1<<col)][t]+=sign*c
        M=u
    return {k:v for k,v in M[(1<<n)-1].items() if v}
def test(F,R,V):
    r=len(next(iter(F)))
    N=R**r
    L=(r+1)*R
    basis=list(product(range(R),repeat=r))
    A=[[defaultdict(int) for _ in basis] for _ in basis]
    for i,x in enumerate(basis):
        P={(tuple(a+b for a,b in zip(x,m)),0):w for m,w in F.items()}
        for step in range(L):
            Q=defaultdict(int)
            for (m,p),w in P.items():
                k=next((j for j in range(r) if m[j]>=R),None)
                if k==None: Q[m,p+1]+=(R+1)*w
                else:
                    for n,v in F.items():
                        if n[k]:
                            q=tuple(a+b-(R+1)*(j==k) for j,(a,b) in enumerate(zip(m,n)))
                            Q[q,p]-=w*v*n[k]
            P=Q
        for (m,p),w in P.items(): A[i][basis.index(m)][p,0]-=w
        A[i][i][L,1]+=(R+1)**L
    C=det(A)
    assert C[L*N,N]==(R+1)**(L*N)
    v=min(i for i,j in C)
    D={j:p for (i,j),p in C.items() if i==v}
    assert D and sum(p*V**j for j,p in D.items())==0,(R,F,D,V)
    return v,max(D),len(C)
cases=[({(0,0):1,(2,0):-1,(0,2):-1},2,1),({(0,0):1,(2,0):-1,(0,2):-1},3,1),({(0,):1,(1,):1,(2,):-1},2,Fraction(5,4)),({(0,):1,(1,):1,(2,):-1},16,Fraction(5,4)),({(0,0):1,(2,0):-1,(1,1):2,(0,2):-1},2,1),({(0,0):4,(1,0):2,(2,0):-1,(0,2):-1},3,5),({(0,0):3},4,3)]
for F,R,V in cases:
    print(len(next(iter(F))),R,V,test(F,R,V))

ct=0
for H,a in product(range(2,27),range(1,31)):
    for M in (100*(H+a+2),1000*(H+a+2)):
        B=M;m=B**5;N=(H+1)**a
        assert a + M*(2*a+1)**(a+1)*(2*M+1)**(a*a)<=M**(3*(a+1)**2)
        assert 2*B+8*H**3*N+2*H*m*m.bit_length()+1+2*N.bit_length()+10*H**3+6*H<=M**(a+10)
        assert 2*H**2*M**(a+10)<=M**(a+13)
        assert 4*H**3*M**5<= M**10
        d=factorial(a)*(a*M*M)**a
        rv=a**3*M*M*factorial(a)*(a*M*M)**(a-1)
        assert 10*B*B+(d*d+4*rv*rv).bit_length()<=M**(a+13)
        assert 3*(a+1)**2+a+13<=8*(a+1)**2
        ct+=1
print(ct,'bound checks')
