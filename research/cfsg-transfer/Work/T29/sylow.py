"""Binary Sylow and conjugation constraints for the central extension test."""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json

from tails import Lifts,relations

ROOT=Path(__file__).resolve().parents[2]


def data(name,h):
    raw=(ROOT/name).read_bytes()
    assert sha256(raw).hexdigest()==h
    return json.loads(raw)


def matrices():
    v=data('B7/data/sporadic.json','72ad64167e7df3ad8f18a97ff68eb1e2a273b9ed0ff9fed8bc01b1fd1c162a75')['Co2']
    return [tuple(int(s[::-1],2) for s in rows) for rows in v['seeds']]


def bits(v):
    while v:
        b=v&-v
        yield b.bit_length()-1
        v^=b


def row(x,M):
    y=0
    while x:
        b=x&-x
        y^=M[b.bit_length()-1]
        x^=b
    return y


def mul(A,B):
    return tuple(row(x,B) for x in A)


def ident(n):
    return tuple(1<<i for i in range(n))


def columns(A):
    return tuple(sum(((v>>i)&1)<<k for k,v in enumerate(A)) for i in range(len(A)))


@lru_cache(maxsize=20000)
def inv(M):
    n=len(M)
    E=ident(n)
    X=list(M)
    Y=list(E)
    for i in range(n):
        k=next(j for j in range(i,n) if X[j]&E[i])
        for Z in (X,Y):
            Z[i],Z[k]=Z[k],Z[i]
        for j in range(n):
            if j!=i and X[j]&E[i]:
                X[j]^=X[i]
                Y[j]^=Y[i]
    N=tuple(Y)
    assert mul(M,N)==mul(N,M)==E
    return N


def conj(x,g):
    return mul(inv(g),mul(x,g))


def evaluate(G,w):
    x=ident(len(G[0]))
    for s in w:
        y=G[ord(s.lower())-97]
        x=mul(x,y if s.islower() else inv(y))
    return x


def span(xs):
    base={}
    for x in xs:
        while x:
            j=x.bit_length()
            if j not in base:
                base[j]=x
                break
            x^=base[j]
    return list(base.values())


def flag(Q):
    n=len(Q[0])
    A=list(ident(n))
    layers=[]
    while A:
        layers.append(A)
        B=span(row(x,g)^x for x in A for g in Q)
        assert len(B)<len(A)
        A=B
    # Deepest row spaces first, yielding lower triangular matrices.
    W=[]
    for L in reversed(layers):
        W=span(W+L)
        assert len(W)==len(L)
    assert len(W)==n
    return tuple(W)


def lead(x):
    # The first nondiagonal nonzero entry by distance, then row.
    n=len(x)
    z=n*n
    for i,r in enumerate(x):
        if r>>i!=1:
            return -1
        s=r^(1<<i)
        if s:
            z=min(z,n*(i-s.bit_length()+1)+i)
    return z


class Chain:
    def __init__(self,n):
        self.n=n
        self.I=ident(n)
        self.d={}

    def reduce(self,x):
        used=[]
        while x!=self.I:
            i=lead(x)
            if i not in self.d:
                return used,x,i
            used.append(i)
            x=mul(inv(self.d[i]),x)
            assert lead(x)>i
        return used,x,None

    def sift(self,x):
        used,y,i=self.reduce(x)
        assert y==self.I and i is None
        keys=sorted(self.d)
        return tuple(keys.index(j) for j in used)

    def close(self,gens):
        for g in gens:
            _,x,j=self.reduce(g)
            assert j!=-1
            if j is None:
                continue
            new=[mul(x,x)]
            new+=[mul(inv(mul(x,y)),mul(y,x)) for y in self.d.values()]
            self.d[j]=x
            self.close(new)

    def matches(self,x):
        return self.reduce(x)[2] is None

    def basis(self):
        return tuple(self.d[j] for j in sorted(self.d))

    def rules(self):
        return list(relations(2,len(self.d),self.sift,mul,self.basis(),self.I))


def pair_words(Q,S,h,depth=2):
    B=Chain(S.n)
    for n in range(1,depth+1):
        for t in combinations(range(len(Q)),n):
            a=S.I
            for j in t:
                a=mul(a,Q[j])
            if S.matches(conj(a,h)):
                B.close([a])
    b=B.basis()
    return B.rules(),[S.sift(x) for x in b],[S.sift(conj(x,h)) for x in b]


def c2():
    G=matrices()
    q=data('HighRank/balance/binary_ap.json','3395c9742c53bc6ab499cdba113e311fab170d6b2ecd1eda8ad58b1b8bd8a424')['Co2']
    L=G[:]
    for i,j in q['prog']:
        assert 0<=i<len(L) and 0<=j<len(L)
        L.append(mul(L[i],L[j]))
    Q=[L[i] for i in q['Q']]
    B=inv(flag(Q))
    G=[conj(x,B) for x in G]
    Q=[conj(x,B) for x in Q]
    S=Chain(22)
    S.close(Q)
    assert len(S.d)==18
    E=Lifts(2,18,S.rules())
    assert E.counts()==(171,13,141)
    print('2 Sylow basis',*sorted(S.d),'initial',*E.counts())
    z=Q[0]
    assert S.sift(z)==(17,)
    a=G[0]
    w=evaluate(G,'bab')
    u=mul(conj(a,w),z)
    w=mul(w,mul(u,u))
    assert conj(a,w)==z
    HQ=[conj(x,w) for x in G]
    L=[conj(x,B) for x in L]
    hs=[]
    for j in range(2):
        t,y,r=[L[k] for k in q['proof'][3*j:3*j+3]]
        assert inv(y)==r
        u=mul(conj(z,y),t)
        h=mul(y,mul(u,u))
        assert conj(z,h)==t
        hs.append(h)
    h=evaluate(HQ,'baBBAbbABabaBB')
    assert conj(z,h)==z
    hs.append(h)
    for i,h in enumerate(hs):
        T,R,U=pair_words(S.basis(),S,h,3)
        E.fuse(T,R,U)
        print('2 fusion',i,'generators',len(R),'counts',*E.counts())
    assert E.done()
    print('2 split')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    c2()
