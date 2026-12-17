"""Finite exact checks of pa:onesite, including a cancellation test."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

def demand(ok):
    if not ok:
        raise ArithmeticError("failed linearity diagnostic")

def value(mask, labels):
    # In dimension 2 the coefficient equals one for a nonzero singleton
    # or a pair of distinct nonzero labels.
    n=len(labels)
    terms=list(labels)+[int(x!=y and x*y!=0) for x,y in combinations(labels,2)]
    k=sum(bool(x) for j,x in enumerate(terms) if mask & (1<<j))
    return 1-2*(k%2)

def fast_transform(a):
    n=len(a)
    step=1
    while step<n:
        for start in range(0,n,step*2):
            for i in range(start,start+step):
                x,y=a[i],a[i+step]
                a[i],a[i+step]=x+y,x-y
        step*=2
    return a

def expectations(n, laws):
    # All signed product expectations of all masks by one Walsh transform.
    count=1<<(n*(n+1)//2)
    mass=[Q(0)]*count
    for labels in product(range(4), repeat=n):
        terms=list(labels)+[int(x!=y and x*y!=0) for x,y in combinations(labels,2)]
        pos=sum((1<<j) for j,x in enumerate(terms) if x)
        w=1
        for x,law in zip(labels,laws):
            w*=law[x]
        mass[pos]+=w
    return fast_transform(mass)

def average(arrays):
    return [sum(xs)/len(arrays) for xs in zip(*arrays)]

def check():
    u=[Q(1,4)]*4
    num=first=second=0
    for n in range(1,5):
        base=expectations(n,[u]*n)
        for numer in [[4,4,4,4],[4,5,3,4],[4,0,6,6],[8,1,2,5],[0,0,8,8]]:
            nu=[Q(x,16) for x in numer]
            h=[v-Q(1,4) for v in nu]
            f=expectations(n,[nu]*n)
            alpha=h[0]
            b=sum(x*x for x in h)
            linear=[n*x for x in average(
                [expectations(n,[h if i==j else u for i in range(n)])
                 for j in range(n)])]
            if n in (1,2):
                for mask,x in enumerate(f):
                    raw=Q(0)
                    for ys in product(range(4),repeat=n):
                        w=value(mask,ys)
                        for v in ys:w*=nu[v]
                        raw+=w
                    demand(raw==x)
            for x in linear:
                demand(x*x*3<=16*n*alpha**2)
                first+=1
            # Average over positions to match the symmetric multilinear form.
            rem=[Q(0)]*len(f)
            for k in range(2,n+1):
                outside=n-k
                terms=[]
                for lead in combinations(range(n),outside):
                    for pair in combinations([i for i in range(n) if i not in lead],2):
                        terms.append(expectations(n,
                            [nu if i in lead else h if i in pair else u for i in range(n)]))
                for i,x in enumerate(average(terms)):
                    demand(x*x*comb(k,2)<=(4*b)**2)
                    rem[i]+=(k-1)*x
                    second+=1
            for x,y,z,higher in zip(f,base,linear,rem):
                demand(x-y==z+higher)
                demand(higher*higher<=2*(n-1)**2*(4*b)**2)
                num+=1
    s=Q(1,64)
    nu=[Q(1,4),Q(1,4)+s,Q(1,4)-s,Q(1,4)]
    demand(expectations(1,[nu])[-1]==Q(-1,2))
    excess=expectations(2,[nu]*2)[-1]+Q(1,2)
    demand(excess==4*s*s)
    # Moving probability to zero invalidates any bound omitting the linear term.
    nu=[Q(1,4)+s,Q(1,4)-s,Q(1,4),Q(1,4)]
    demand(expectations(1,[nu])[-1]!=Q(-1,2))
    print("entry expansions",num,"linear bounds",first,"pair bounds",second)
    print("two-site sharp perturbation excess",excess)
    print("omitting the linear term rejected by a one-site test")

if __name__=="__main__":
    check()
