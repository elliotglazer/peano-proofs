"""Finite diagnostics for uniform matrices, linked incidence supports and parity.
No packages outside the standard library. Everything compared exactly.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from functools import lru_cache
from math import prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Field:
    # Prime fields and two independently presented quadratic extensions.
    # For q=4 use t^2=t+1. For q=9 use t^2=-1.
    def __init__(self,q):
        p={4:2,9:3}.get(q,q)
        self.p,self.q=p,q
        self.elts=range(q)
        self.add=[[((x%p+y%p)%p)+p*((x//p+y//p)%p)
                   for y in self.elts] for x in self.elts]
        self.neg=[next(y for y in self.elts if self.add[x][y]==0)
                  for x in self.elts]
        self.mul=[]
        for x in self.elts:
            a,b=x%p,x//p
            row=[]
            for y in self.elts:
                c,d=y%p,y//p
                row.append((a*c-b*d)%p+p*((a*d+b*c+b*d*(q==4))%p))
            self.mul.append(row)
        self.inv=[None]+[next(y for y in self.elts if self.mul[x][y]==1)
                         for x in range(1,q)]
        self.bar=[self.power(x,p) for x in self.elts]
        self.fix=[x for x in self.elts if self.bar[x]==x]
        self.trace=list(self.elts) if p==q else [self.add[x][self.bar[x]] for x in self.elts]
        require(set(self.trace)==set(range(p)),'trace range')
        for x,y,z in product(self.elts,repeat=3):
            require(self.mul[self.add[x][y]][z]==self.add[self.mul[x][z]][self.mul[y][z]],'distributivity')
            require(self.mul[self.mul[x][y]][z]==self.mul[x][self.mul[y][z]],'associativity')
        require(len({tuple(self.trace[t] for t in self.mul[x]) for x in self.elts})==q,'trace degeneracy')
        if p!=q:
            require(len(self.fix)**2==q,'fixed field')
            require(any(self.bar[x]!=x for x in self.elts),'involution trivial')

    def power(self,x,k):
        v=1
        for _ in range(k):v=self.mul[v][x]
        return v

    def dot(self,x,y,herm=False):
        a=0
        for u,v in zip(x,y):
            if herm:u=self.bar[u]
            a=self.add[a][self.mul[u][v]]
        return a

    def image(self,A,x):
        return tuple(self.dot(row,x) for row in A)

    def rank(self,A):
        # Clear columns by elementary operations on rows.
        A=[list(row) for row in A]
        r=0
        for j in range(len(A[0]) if A else 0):
            i=next((i for i in range(r,len(A)) if A[i][j]),None)
            if i is None:continue
            A[r],A[i]=A[i],A[r]
            a=self.inv[A[r][j]]
            A[r]=[self.mul[a][v] for v in A[r]]
            for i in range(r+1,len(A)):
                a=self.neg[A[i][j]]
                A[i]=[self.add[u][self.mul[a][v]] for u,v in zip(A[i],A[r])]
            r+=1
        return r

    def matrices(self,n,kind,c=0):
        if kind=='r':
            for flat in product(self.elts,repeat=n*(n+c)):
                yield tuple(flat[j*n:(j+1)*n] for j in range(n+c))
            return
        diagonal={'s':self.elts,'h':self.fix,'a':[0]}[kind]
        dual={'s':list(self.elts),'h':self.bar,'a':self.neg}[kind]
        pairs=list(combinations(range(n),2))
        for ds in product(diagonal,repeat=n):
            for coeffs in product(self.elts,repeat=len(pairs)):
                A=[[0]*n for _ in range(n)]
                for i,a in enumerate(ds):A[i][i]=a
                for (i,j),v in zip(pairs,coeffs):A[i][j]=v;A[j][i]=dual[v]
                yield tuple(map(tuple,A))

    def compatible(self,basis,kind):
        m=len(basis[0])//2 if basis else 0
        for i,x in enumerate(basis):
            for j,y in enumerate(basis):
                a=self.dot(x[:m],y[m:],kind=='h')
                b=self.dot(x[m:],y[:m],kind=='h')
                if kind=='a':
                    if a!=self.neg[b] or (i==j and a):return False
                elif a!=b:return False
        return True

    def subspaces(self,n,m):
        # Generate all m-spaces in dimension n by distinct row-echelon bases.
        for pivs in combinations(range(n),m):
            free=[(i,j) for i,r in enumerate(pivs) for j in range(r+1,n) if j not in pivs]
            for digits in product(self.elts,repeat=len(free)):
                basis=[[0]*n for _ in range(m)]
                for i,p in enumerate(pivs):basis[i][p]=1
                for (i,j),a in zip(free,digits):basis[i][j]=a
                yield tuple(map(tuple,basis))

    def planes(self,m,kind):
        out={}
        for basis in self.subspaces(2*m,m):
            if not self.compatible(basis,kind):continue
            vectors=frozenset(tuple(self.dot(coeffs,col) for col in zip(*basis))
                              for coeffs in product(self.elts,repeat=m))
            t=self.rank([v[:m] for v in basis])
            require(len(vectors)==self.q**m,'plane size')
            require(vectors not in out,'duplicate plane')
            out[vectors]=t
        return out


def g(q,j):
    return prod(1-F(1,q**i) for i in range(1,j+1))


def bs(q,k,n):
    # Number of linked forms by free-entry enumeration, using integer powers.
    d={'s':q,'a':1,'h':{4:2,9:3}.get(q,0)}[k]
    return d**n*q**(n*(n-1)//2)


def a_pow(q,k,n):
    return q**(n*n)//bs(q,k,n)


@lru_cache(None)
def u(q,k,n):
    if n==0:return F(1)
    lam=1/F(bs(q,k,1))
    if n==1:return 1-lam
    return (1-lam)*u(q,k,n-1)+lam*(1-F(1,q**(n-1)))*u(q,k,n-2)


def null(q,k,c,n,j):
    a=g(q,n)/(g(q,j)*g(q,n-j))
    if k=='r':
        if j+c<0:return F(0)
        return a*g(q,n+c)/g(q,j+c)/F(q**(j*(j+c)))
    return a*u(q,k,n-j)/bs(q,k,j)


def plane_mass(q,k,n,m,t,j):
    h=j+m-t; r=n-m
    if h>r:return F(0)
    return null(q,k,0,r,h)*g(q,h)/g(q,j)/q**(t*h)/bs(q,k,t)


def expected_moment(q,kind,n,m,k,d,v):
    # d is the rank of prescribed d-columns, v of the full prescribed rows.
    ans=F(0)
    for s in range(v,k+1):
        if s-d>n-m: continue
        multiplicity=F(q**((s-v)*(k-s)))*g(q,k-v)/(g(q,s-v)*g(q,k-s))
        exact=prod(1-F(q**l,q**(n-m)) for l in range(s-d))
        ans+=multiplicity*exact*F(a_pow(q,kind,s),q**(m*s))
    return ans


def check_law(f,kind,n,m,maxlen,A_list):
    q=f.q
    planes=f.planes(m,kind)
    require(planes,'empty plane list')
    laws=Counter()
    values=list(product(f.elts,repeat=n))
    exps={q**j:j for j in range(n+1)}
    zero=(0,)*(2*m)
    for A in A_list:
        freq=Counter()
        for x in values:
            y=f.image(A,x)
            if not any(y[m:]):freq[x[:m]+y[:m]]+=1
        L=frozenset(freq)
        j=exps[freq[zero]]
        require(L in planes and set(freq.values())=={q**j},'fiber')
        laws[L,j]+=1
    denom=len(A_list)
    for L,t in planes.items():
        for j in range(n-m+1):
            expected=plane_mass(q,kind,n,m,t,j)
            require(laws[L,j]==denom*expected,('mass',q,kind,n,m,t,j))
            if kind=='a' and expected:
                require((j+t-n)%2==0,'alternating support parity')
        if kind=='a':
            for S,r in planes.items():
                require((exps[len(S&L)]-m-r-t)%2==0,'alternating plane parity')
    gamma=list(product(f.elts,repeat=2*m))
    checks=0
    for k in range(1,maxlen+1):
        moments=Counter()
        for (L,j),weight in laws.items():
            for row in product(L,repeat=k):moments[row]+=q**(k*j)*weight
        cache={}
        for z in product(gamma,repeat=k):
            if not f.compatible(z,kind):expect=0
            else:
                d=f.rank([x[:m] for x in z]);v=f.rank(z)
                if (d,v) not in cache:
                    cache[d,v]=denom*expected_moment(q,kind,n,m,k,d,v)
                expect=cache[d,v]
            require(moments[z]==expect,('moment',q,kind,n,m,k,z,expect,moments[z]))
            checks+=1
    return checks,len(planes)


def run():
    total=0
    for q in [2,3,4,9]:
        f=Field(q)
        trials=0;matrices=0;supports=0
        for kind in (['r','s','a'] if q in (2,3) else ['h','r']):
            limit={2:4,3:3,4:3,9:2}[q]
            if kind=='a' and q==3:limit=4
            for n in range(limit+1):
                for c in (range(-min(n,2),3) if kind=='r' else [0]):
                    if kind=='r' and q**((n+c)*n)>22000:continue
                    A=list(f.matrices(n,kind,c))
                    matrices+=len(A)
                    size=q**((n+c)*n) if kind=='r' else bs(q,kind,n)
                    require(len(A)==size,'matrix table size')
                    hist=Counter(n-f.rank(M) for M in A)
                    for j in range(n+1):
                        require(hist[j]==size*null(q,kind,c,n,j),('nullity',q,kind,n,c,j))
                    for l in range(1,min(n,2)+1):
                        X=[tuple(int(i==0 or i==r) for i in range(n)) for r in range(l)]
                        # x_0=e_0 and x_r=e_0+e_r for r>0.
                        M=Counter(tuple(f.image(B,x) for x in X) for B in A)
                        expect=size//q**((n+c)*l) if kind=='r' else bs(q,kind,n-l)
                        require(set(M.values())=={expect},'image fiber')
                        if kind!='r':
                            require(all(f.compatible([x+y for x,y in zip(X,w)],kind) for w in M),'image signs')
                    if kind=='r':continue
                    for m in range(min(n,2)+1):
                        if q==9 and m>1:continue
                        k=3 if q**(6*m)<=5000 else 2 if q**(4*m)<=12000 else 1
                        checks,p=check_law(f,kind,n,m,k,A)
                        trials+=checks;supports+=p
        print('q',q,'matrices',matrices,'tested planes',supports,'moment lists',trials)
        total+=trials
    # A line isotropic for the polar pairing in characteristic two need
    # not be singular for the quadratic form.
    f=Field(2)
    require([f.add[f.mul[1][1]][f.mul[1][1]],f.dot([1],[1])]==[0,1],'char two control')
    require(not f.compatible([(1,1)],'a'),'missing diagonal test')
    require(not any(f.image(B,(1,))==(1,) for B in f.matrices(1,'a')),'alternating diagonal')
    require(f.compatible([(1,1)],'s'),'symmetric exception')
    # At n=2, m=1 and zero A the horizontal plane has j=1.
    require(plane_mass(2,'a',2,1,1,1)>0 and (1-2)%2==1,'parity loss')
    print('total moment lists',total,'all comparisons and negative controls passed')


if __name__=='__main__':run()
