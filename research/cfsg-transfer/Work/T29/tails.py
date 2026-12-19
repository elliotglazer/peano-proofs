"""Lifts of a finite ordered p-group generating sequence to a central extension."""
from functools import lru_cache


class Linear:
    """A small row space over F_p. Binary vectors are packed low coordinate first."""
    def __init__(self,p,n):
        self.p,self.n,self.piv = p,n,{}
        if p==2:
            self.zero=0
            self.add=int.__xor__
            self.neg=lambda a:a
            self.scale=lambda k,a:a if k&1 else 0
            self.one=lambda j:1<<j
            self.pivot=lambda a:a.bit_length()-1
            self.entry=lambda a,j:(a>>j)&1
            self.dot=lambda a,b:(a&b).bit_count()&1
        else:
            self.zero=(0,)*n
            self.add=lambda a,b:tuple((x+y)%p for x,y in zip(a,b))
            self.neg=lambda a:tuple((-x)%p for x in a)
            self.scale=lambda k,a:tuple(x*k%p for x in a)
            self.one=lambda j:tuple(int(i==j) for i in range(n))
            self.pivot=lambda a:max((j for j,x in enumerate(a) if x),default=-1)
            self.entry=lambda a,j:a[j]
            self.dot=lambda a,b:sum(x*y for x,y in zip(a,b))%p

    def insert(self,a):
        while a!=self.zero:
            j=self.pivot(a)
            assert 0<=j<self.n
            if j not in self.piv:
                self.piv[j]=self.scale(pow(self.entry(a,j),-1,self.p),a)
                return
            a=self.add(a,self.scale(-self.entry(a,j),self.piv[j]))

    def __len__(self):
        return len(self.piv)


def relations(p,n,sift,mul,basis,identity):
    """Full power and inversion-pair rules verified on actual group elements."""
    def value(w):
        z=identity
        for j in w:
            z=mul(z,basis[j])
        return z
    for j in range(n):
        for i in range(j+1):
            left=(j,i) if i<j else (i,)*p
            right=sift(value(left))
            assert value(right)==value(left)
            assert right==tuple(sorted(right)) and all(right.count(t)<p for t in right)
            assert all(0<=x<n for x in right)
            if i<j:
                assert right[:2]==(i,j) and all(x>j for x in right[2:])
            else:
                assert all(x>j for x in right)
            yield left,right


def change(p,n,rules):
    # Row for each relator. Columns parametrize changes of generator lifts.
    return [[(u.count(i)-v.count(i))%p for i in range(n)] for u,v in rules]


class Lifts:
    def __init__(self,p,n,rules):
        self.p,self.n=p,n
        assert p in (2,3,5,7,11,13)
        assert len(rules)==n*(n+1)//2
        self.rules=dict(rules)
        self.index={u:j for j,u in enumerate(self.rules)}
        self.dim=len(self.rules)
        assert self.dim==n*(n+1)//2
        assert set(self.rules)=={(j,i) if j!=i else (i,)*p for j in range(n) for i in range(j+1)}
        self.F=F=Linear(p,self.dim)
        self.gauge=Linear(p,self.dim)
        for d in zip(*change(p,n,self.rules.items())):
            self.gauge.insert(sum(x<<j for j,x in enumerate(d)) if p==2 else tuple(d))
        self.target=self.dim-len(self.gauge)
        self.associativity()

    def add(self,row):
        F=self.F
        assert all(F.dot(row,b)==0 for b in self.gauge.piv.values())
        F.insert(row)

    @lru_cache(maxsize=50000)
    def collect(self,w):
        """Return one collected word and linear central tail."""
        F=self.F
        tail=F.zero
        t=list(w)
        i=0
        for _ in range(50000):
            if i+1>=len(t):
                assert t==sorted(t) and all(t.count(j)<self.p for j in set(t))
                return tuple(t),tail
            if t[i]>t[i+1]:
                u=tuple(t[i:i+2])
            elif t[i]==t[i+1] and t[i:i+self.p]==[t[i]]*self.p:
                u=(t[i],)*self.p
            else:
                i+=1
                continue
            tail=F.add(tail,F.one(self.index[u]))
            t[i:i+len(u)]=self.rules[u]
            i=max(i+1-self.p,0)
        raise ValueError('collection limit')

    def difference(self,a,b):
        u,x=self.collect(a)
        v,y=self.collect(b)
        assert u==v
        return self.F.add(x,self.F.neg(y))

    def associativity(self):
        F=self.F
        for u,a in self.rules.items():
            for v,b in self.rules.items():
                for k in range(1,min(len(u),len(v))):
                    if u[-k:]!=v[:k]:
                        continue
                    d=self.difference(a+v[k:],u[:-k]+b)
                    d=F.add(d,F.one(self.index[u]))
                    self.add(F.add(d,F.neg(F.one(self.index[v]))))

    def fuse(self,B,source,target):
        """Each source word is conjugated to its matching target by one group element."""
        n=len(source)
        assert len(target)==n
        assert len(B)==n*(n+1)//2
        p,F=self.p,self.F
        pivots={}
        def discrepancy(u,v,L):
            return self.difference(sum((L[j] for j in u),()),sum((L[j] for j in v),()))
        for (u,v),r in zip(B,change(p,n,B)):
            d=F.add(discrepancy(u,v,source),F.neg(discrepancy(u,v,target)))
            for j in range(n):
                if r[j]==0:
                    continue
                if j not in pivots:
                    m=pow(r[j],-1,p)
                    pivots[j]=([x*m%p for x in r],F.scale(m,d))
                    break
                a,b=pivots[j]
                d=F.add(d,F.scale(-r[j],b))
                r=[(x-r[j]*y)%p for x,y in zip(r,a)]
            else:
                self.add(d)

    def done(self):
        return len(self.F)==self.target

    def counts(self):
        return self.dim,len(self.gauge),len(self.F)
