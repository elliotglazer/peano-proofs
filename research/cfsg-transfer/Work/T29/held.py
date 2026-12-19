"""Fixed lift, class and simplicity checks for the Held position."""
import numpy as np
from hashlib import sha256
from pathlib import Path
import json

from tails import Lifts,relations

ROOT=Path(__file__).resolve().parents[2]
def data(path,digest):
    source=(ROOT/path).read_bytes()
    assert sha256(source).hexdigest()==digest
    return json.loads(source)

raw=data('B6/held-data.json','a5afb77e755c7930eae5974ee497c9c700694f646340cfa904f5b6625b8a83a8')
row=data('Shared/catalogue_data/words.json','49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198')['rows'][11]
n=8330
I=np.arange(n,dtype=np.uint16)
base=[0,1,3,4,2]
def inv(A):
    B=np.empty_like(A)
    B[A]=I
    return B

def eq(A,B):
    return np.array_equal(A,B)

def val(x):
    return tuple(int(x[i]) for i in base)

def gen():
    seeds=np.array([[int(x) for x in a] for a in raw['seeds']],dtype=np.int16).reshape(2,50,50)
    v0=np.array([int(x) for x in raw['root']],dtype=np.int16)
    pos={v0.tobytes():0}
    L=[v0]
    G=np.zeros((2,n),dtype=I.dtype)
    for j,x in enumerate(L):
        for i,y in enumerate((seeds@x)%7):
            t=y.tobytes()
            if t not in pos:
                pos[t]=len(L)
                L.append(y)
            assert len(L)<=n
            G[i,j]=pos[t]
    assert len(L)==n
    return list(G)
G=gen()
A,B=G
V=[A,inv(A),B,inv(B)]
def power(x,k):
    if k==0:return I
    if k==1:return x
    a=power(x[x],k//2)
    if k%2:return a[x]
    return a

def order(x,cap=100):
    v=x
    for j in range(1,cap):
        if eq(v,I):return j
        v=v[x]
    return None

def evaluate(w):
    x=I
    for j in w:
        x=x[V['aAbB'.index(j)]]
    return x
def conjugate(x,g):
    return inv(g)[x[g]]
def orbit(gs,u):
    P={u:()}
    L=[u]
    for x in L:
        for i,t in enumerate(gs):
            y=int(t[x])
            if y not in P:
                P[y]=(i,)+P[x]
                L.append(y)
    return L,P

def full(G,w):
    x=I
    for j in w:x=x[G[j]]
    return x


def levels(G):
    chain=[]
    for b,l in zip(base,[8330,4480,27,2,2]):
        L,P=orbit(G,b)
        assert len(L)==l, (b,len(L))
        chain.append((b,P,G))
        gg=[]
        for j in range(1,100):
            k=L[(108*j+19*j*j)%l]
            g=G[(j+1)%len(G)]
            h=inv(full(G,P[int(g[k])]))[g[full(G,P[k])]]
            assert h[b]==b
            if not eq(h,I) and not any(eq(h,z) for z in gg):
                gg.append(h)
                if len(gg)>=7:break
        G=gg
    return chain

def member(chain,signature):
    h=I
    for j,(b,P,gs) in enumerate(chain):
        t=int(inv(h)[signature[j]])
        h=h[full(gs,P[t])]
    assert val(h)==signature
    return h
def fixed(chain):
    D=[gg for gg in chain[1][2]]
    left=set(range(n))
    sizes=[]
    while left:
        L,P=orbit(D,min(left))
        left.difference_update(L)
        sizes.append(len(L))
    return sizes


def closure(S,m):
    L=[I]
    seen={val(I):I}
    for x in L:
        for y in S:
            z=x[y]
            k=val(z)
            if k in seen:
                assert eq(z,seen[k])
            else:
                if len(L)==m:return []
                L.append(z);seen[k]=z
    return L

def findSylow(x,p,n):
    C=solve(x)
    L=[x]
    S=closure(L,n)
    for y in C:
        if len(S)==n:break
        if not eq(power(y,n),I):continue
        T=closure(L+[y],n)
        if len(T)>len(S):
            L.append(y)
            S=T
    print('sylow',len(S),*map(val,L))
    return C,L,S

def pc(S,p):
    H={val(I):()}
    B=[]
    while len(H)<len(S):
        for x in S:
            if val(x) not in H and val(power(x,p)) in H and all(
                val(inv(x[y])[y[x]]) in H for y in S):break
        else:raise ValueError('no pc basis')
        V={val(y):y for y in S}
        old=list(H.items())
        v=I
        for k in range(1,p):
            v=v[x]
            for z,w in old:
                u=val(v[V[z]])
                assert u not in H
                H[u]=(len(B),)*k+w
        B.append(x)
    assert len(H)==len(S)
    idx={x:tuple(len(B)-1-j for j in w) for x,w in H.items()}
    def mul(x,y):return val(V[x][V[y]])
    return list(relations(p,len(B),idx.__getitem__,mul,list(map(val,B[::-1])),val(I))),idx,B[::-1]


def lift(p,S,C,ranks):
    R,words,basis=pc(S,p)
    E=Lifts(p,len(basis),R)
    assert len(S)==p**len(basis)
    record=[E.counts()[-1]]
    print(p,'order',len(S),'initial',*E.counts())
    for h in C:
        B=inv(h)
        def key(x):return tuple(int(B[x[h[j]]]) for j in base)
        A=[x for x in S if key(x) in words]
        T,_,X=pc(A,p)
        E.fuse(T,[words[val(x)] for x in X],[words[key(x)] for x in X])
        record.append(E.counts()[-1])
        print(p,'fusion',len(A),*E.counts())
    assert E.done() and record==ranks

def conjugates():
    # Positive products w, comparing the images under w a w^-1.
    seen=set()
    def label(w):
        pts=list(base)
        for j in w:pts=[V[2*j+1][x] for x in pts]
        pts=[A[x] for x in pts]
        for j in reversed(w):pts=[V[2*j][x] for x in pts]
        return tuple(pts)
    L=[()]
    seen.add(label(()))
    for w in L:
        for j in range(2):
            t=(j,)+w
            p=label(t)
            if p not in seen:
                L.append(t)
                assert len(L)<=24990
                seen.add(p)
    assert len(L)==24990
    print('first class',len(L),'max length',max(map(len,L)))

def held():
    assert row['name']=='He' and row['generators']==2 and len(row['words'])==7
    for g in G:
        assert eq(g[inv(g)],I) and eq(inv(g)[g],I)
    assert all(eq(full(V,w),I) for w in row['words'])
    assert not eq(A[B],B[A])
    C=levels(G)
    dims=fixed(C)
    assert dims==[1,4480,1344,840,840,720,105]
    totals=[1]
    for k in dims[1:]:totals+=[j+k for j in totals]
    assert sorted(j for j in totals if not n%j)==[1,1666,1666,8330]
    print('literal relators 7, stabilizer subgroup orbits',*dims)
    conjugates()
    def decode(signatures):
        return [member(C,w) for w in signatures]
    L=G[:]
    for i,j in raw['prog']:
        assert 0<=i<len(L) and 0<=j<len(L)
        L.append(L[i][L[j]])
    Q=[L[i] for i in raw['q']]
    S=closure(Q,1024)
    assert len(S)==1024
    z=S[5]
    Z=[i for i,x in enumerate(S) if all(eq(x[g],g[x]) for g in Q)]
    assert Z==[0,5]
    K=[conjugate(z,L[j]) for j in [0,1,3,5,7,10,20,25,30,33,37,39]]
    levels(K)
    print('center',len(Z),'normal closure orbit factors 8330 4480 27 2 2')
    lift(2,S,decode([(1158,5426,1562,6291,4332),(6778,6121,154,2425,2334),
                       (7252,7630,1460,3826,6801)]),[37,45,48,49])
    instances=[
        (3,power(evaluate('ababb'),5),
         [(0,4795,5275,7491,5234),(4297,7633,1178,1741,1498)],
         [(0,7277,810,1741,965)],27,[1,5]),
        (5,power(evaluate('ababb'),3),
         [(96,7736,2543,3600,462)],
         [(61,1316,7010,3156,4013),(9,8098,2095,6778,3237)],25,[0,2,3]),
        (7,B,
         [(2,4,8,5472,6248),(26,43,69,3497,2861)],
         [(281,439,673,2246,3002)],343,[1,5])]
    for p,x,extra,trans,bound,ranks in instances:
        S=closure([x]+decode(extra),bound)
        assert len(S)==bound
        lift(p,S,decode(trans),ranks)
    assert not closure(Q,1000)
    assert not eq(full(V,[0,2]),I)
    try:
        member(C,(0,0,0,0,0))
    except (KeyError,AssertionError):pass
    else:raise AssertionError('false label')
    print('11 all lift tests passed, 3 rejections')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    held()
